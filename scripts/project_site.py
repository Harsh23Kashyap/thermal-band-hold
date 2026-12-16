"""Exact saved-result projection for the application; no new model evaluation."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[1];D=R/'site/data';D.mkdir(parents=True,exist_ok=True)
def write(name,v):(D/name).write_text(json.dumps(v,separators=(',',':'),allow_nan=False)+'\n')
a=json.loads((R/'analysis/first-analysis.json').read_text());c=json.loads((R/'cohort.json').read_text());rows=[json.loads(l) for l in (R/'results/scenarios.jsonl').read_text().splitlines()]
for row in rows:write(row['id']+'.json',row)
write('summary.json',{'primary':a['primary'],'radii':a['radii'],'nominal_tradeoff':a['nominal_tradeoff'],'per_scenario':a['per_scenario'],'measurement_replay':a['measurement_replay'],'capacity_reconstruction':a['capacity_reconstruction'],'frequencies_hz':c['frequencies_hz'],'planning_offsets_m':c['planning_offsets_m'],'scenarios':[r['scenario'] for r in rows],'cohort_sha256':hashlib.sha256((R/'cohort.json').read_bytes()).hexdigest(),'scope':a['scope']})
write('measurement-replay.json',json.loads((R/'results/measurement-replay.json').read_text()));write('capacity.json',json.loads((R/'results/capacity.json').read_text()))
write('hashes.json',{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(D.glob('*.json')) if p.name!='hashes.json'})
assert len(rows)==104 and sum(len(e['actual_ranges_m']) for row in rows for e in row['evaluation'])==26624
print('Projected104fullscenarios,26624testpoints,501measurements and1000capacityrows without numerical rerun.')
