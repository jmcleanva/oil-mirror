#!/usr/bin/env python3
"""Static PBIP integrity checks. Does not execute Power Query, DAX or visuals.

Run: python tools/validate_project.py [--baseline <git-ref>]
The optional baseline additionally checks preserved ingestion/model files.
"""
from pathlib import Path
import argparse
import collections
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'Oil Mirror v0.4.Report/definition'
MODEL = ROOT / 'Oil Mirror v0.4.SemanticModel/definition'
errors = []
def check(condition, message):
    if not condition: errors.append(message)
def parse(path):
    try: return json.loads(path.read_text(encoding='utf-8-sig'))
    except (ValueError, OSError) as exc: errors.append(f'{path}: {exc}'); return {}
def nodes(value):
    if isinstance(value, dict):
        yield value
        for child in value.values(): yield from nodes(child)
    elif isinstance(value, list):
        for child in value: yield from nodes(child)
def literal(expression): return expression.get('expr', {}).get('Literal', {}).get('Value', '').strip("'")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline',help='Existing git reference for unchanged-source checks')
    args=parser.parse_args()
    json_files=list(REPORT.rglob('*.json'))
    documents={p:parse(p) for p in json_files}
    pages={d['name']:(p,d) for p,d in documents.items() if p.name=='page.json' and 'name' in d}
    check(len(pages)==12,'Expected the existing 12-page report')
    order=parse(REPORT/'pages/pages.json')
    check(set(order.get('pageOrder',[]))==set(pages),'Page order must include each current page')
    check(len(order.get('pageOrder',[]))==len(pages),'Duplicate page-order entry')
    check(order.get('activePageName') in pages,'Missing active page')
    fields={};measure_names=[]
    for p in (MODEL/'tables').glob('*.tmdl'):
        text=p.read_text(encoding='utf-8-sig')
        check(not re.search(r'^\t\tdescription:', text, re.M),
              f'Unsupported TMDL description property in {p.name}; use /// immediately above the declaration')
        fields[p.stem]=set(m.strip("'") for m in re.findall(r'^\s*(?:measure|column) (.+?)(?:\s*=.*)?$',text,re.M))
        measure_names.extend(re.findall(r"^\tmeasure '([^']+)' =",text,re.M))
    check(len(measure_names)==len(set(measure_names)),'Duplicate measure names')
    check(len(measure_names)==15,'Expected nine existing plus six new explicit measures')
    links=0;visual_count=0;visual_ids=[]
    expected_roles={'lineChart':{'Category','Y'},'clusteredBarChart':{'Category','Y'},'slicer':{'Values'},'tableEx':{'Values'},'card':{'Values'}}
    for page_name,(path,pd) in pages.items():
        per_page=[]
        for vp in (path.parent/'visuals').glob('*/visual.json'):
            d=documents[vp];v=d.get('visual',{});kind=v.get('visualType');visual_count+=1
            visual_ids.append(d.get('name'))
            check(vp.parent.name==d.get('name'),f'Visual folder/name mismatch: {vp}')
            for n in nodes(d):
                for typ in ['Measure','Column']:
                    if typ not in n or not isinstance(n[typ],dict):continue
                    ref=n[typ];entity=ref.get('Expression',{}).get('SourceRef',{}).get('Entity');prop=ref.get('Property')
                    if entity:check(prop in fields.get(entity,set()),f'Unresolved field {entity}.{prop}: {vp}')
            for link in v.get('visualContainerObjects',{}).get('visualLink',[]):
                target=literal(link.get('properties',{}).get('navigationSection',{}));links+=1
                check(target in pages,f'Broken navigation target {target}: {vp}')
            if kind in expected_roles:
                roles=set(v.get('query',{}).get('queryState',{}))
                check(roles==expected_roles[kind],f'Unexpected role mapping for {kind}: {vp}')
                if kind=='slicer':
                    projections=v['query']['queryState']['Values']['projections']
                    check(len(projections)==1 and 'Column' in projections[0]['field'],f'Slicer requires one column: {vp}')
            if pd['displayName'] in ['Overview','Imports','Exports','Trade Explorer','About the Data']:
                b=d['position'];per_page.append((vp,b))
                check(b['x']>=0 and b['y']>=0 and b['width']>0 and b['height']>0,f'Invalid bounds: {vp}')
                check(b['x']+b['width']<=pd['width'] and b['y']+b['height']<=pd['height'],f'Visual outside canvas: {vp}')
        for i,(pa,a) in enumerate(per_page):
            for pb,b in per_page[i+1:]:
                overlap_x=min(a['x']+a['width'],b['x']+b['width'])-max(a['x'],b['x'])
                overlap_y=min(a['y']+a['height'],b['y']+b['height'])-max(a['y'],b['y'])
                check(overlap_x<=0 or overlap_y<=0,f'Overlapping independent visuals: {pa} and {pb}')
    check(len(visual_ids)==len(set(visual_ids)),'Visual names must be unique in this build')
    for relation in re.split(r'(?m)^relationship ',(MODEL/'relationships.tmdl').read_text())[1:]:
        for table,a,b in re.findall(r"(?:fromColumn|toColumn): '([^']+)'\.(?:'([^']+)'|(\w+))",relation):
            check((a or b) in fields.get(table,set()),f'Unresolved relationship endpoint: {table}.{a or b}')
    expressions=(MODEL/'expressions.tmdl').read_text()
    before_tests=expressions.split("expression 'TEST - Latest Import Month'")[0]
    check(before_tests.count('StartDate = "2016-01"')==2,'Both source queries must retain January 2016')
    check(before_tests.count('EndDate = "2026-06"')==2,'Both source queries must retain June 2026')
    check(set(re.findall(r'RelativePath = "([^\"]+)"',expressions))=={'v2/crude-oil-imports/data/','v2/petroleum/move/expcp/data/','v2/petroleum/move/expcp/facet/duoarea/','v2/crude-oil-imports/facet/originId/'},'Unexpected source route expansion')
    body='\n'.join(p.read_text() for p in REPORT.rglob('visual.json'))
    check(not any(term in body for term in ['Freight Mirror','Freight Tonnage','FAF 6.0','Mode & Trade']),'Inherited freight methodology remains')
    if args.baseline:
        for p in MODEL.rglob('*.tmdl'):
            if p.name=='_CALCS.tmdl':continue
            name=p.relative_to(ROOT).as_posix()
            old=subprocess.check_output(['git','show',f'{args.baseline}:{name}'],cwd=ROOT)
            check(old==p.read_bytes(),f'Ingestion or structural model file changed: {name}')
        calc=MODEL/'tables/_CALCS.tmdl'
        old=subprocess.check_output(['git','show',f'{args.baseline}:{calc.relative_to(ROOT).as_posix()}'],cwd=ROOT).decode('utf-8-sig').replace('\r\n','\n')
        new=calc.read_text()
        check(old.split('\tpartition _CALCS = m',1)[1]==new.split('\tpartition _CALCS = m',1)[1],'Measure-table M partition changed')
    if errors:
        for e in errors:print('FAIL:',e)
        raise SystemExit(1)
    print(f'PASS: {len(json_files)} JSON files; {len(pages)} pages; {visual_count} containers; {links} valid navigation targets; {len(measure_names)} measures.')
    print('PASS: field bindings, relationship endpoints, role mappings, page bounds, non-overlap, historical scope and source-route checks.')
    if args.baseline:print('PASS: all ingestion and structural model TMDL files, and the measure-table M partition, match the specified baseline.')
    print('Not tested: DAX execution, M refresh/completeness, actual Power BI rendering or interaction behavior.')

if __name__=='__main__':main()
