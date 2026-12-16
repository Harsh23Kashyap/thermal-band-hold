"""Verify saved science and complete interface projections without new simulation."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[1]
def read(n):return json.loads((R/n).read_text())
s=read('SCIENTIFIC_SEALS.json')['files']
for name,digest in s.items():assert hashlib.sha256((R/name).read_bytes()).hexdigest()==digest,name
assert read('results/terminal.json')['complete'] and read('analysis/independent-check.json')['passed']
a=read('analysis/first-analysis.json');c=read('cohort.json');count=0;points=0;totals={str(x):{} for x in [.001,.005]}
for line in (R/'results/scenarios.jsonl').read_text().splitlines():
 row=json.loads(line);assert read('site/data/'+row['id']+'.json')==row;count+=1
 for e in row['evaluation']:
  points+=len(e['actual_ranges_m']);assert len(e['frequency_rate_bounds_bps'])==128 and all(len(v)==33 for v in e['frequency_rate_bounds_bps'])
  for method,values in e['rates'].items():
   assert len(values)==128 and e['outages'][method]==[v<row['relative_service_target_bps'] for v in values]
   t=totals[str(e['radius_m'])].setdefault(method,{'points':0,'outages':0,'rates':[]});t['points']+=128;t['outages']+=sum(e['outages'][method]);t['rates'].extend(values)
assert count==104 and points==26624
for radius,methods in totals.items():
 for method,t in methods.items():
  saved=a['radii'][radius]['policies'][method];assert t['points']==saved['points'] and t['outages']==saved['outages'];assert abs(sum(t['rates'])/len(t['rates'])-saved['mean_rate_bound_bps'])<1e-8
for name in ['measurement-replay.json','capacity.json']:assert read('site/data/'+name)==read('results/'+name)
summary=read('site/data/summary.json');assert summary['radii']==a['radii'] and summary['per_scenario']==a['per_scenario'];assert summary['cohort_sha256']==hashlib.sha256((R/'cohort.json').read_bytes()).hexdigest();assert summary['frequencies_hz']==c['frequencies_hz']
for name,digest in read('site/data/hashes.json').items():assert hashlib.sha256((R/'site/data'/name).read_bytes()).hexdigest()==digest,name
print(json.dumps({'passed':True,'protected_science_files':len(s),'scenarios':count,'evaluation_points':points,'measurement_rows':501,'capacity_rows':1000,'scope':'Saved-byte integrity, exact projections and policy totals; not a fresh physical/numerical experiment.'}))
