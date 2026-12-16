from pathlib import Path
import json,numpy as np
R=Path(__file__).resolve().parents[1]
def main():
 assert json.loads((R/'results/terminal.json').read_text())['complete'];c=json.loads((R/'cohort.json').read_text());rows=[json.loads(l) for l in (R/'results/scenarios.jsonl').read_text().splitlines()];replay=json.loads((R/'results/measurement-replay.json').read_text());cap=json.loads((R/'results/capacity.json').read_text());report={'primary':'Pair with1percentretuningoverhead minus nominal-single proxy-outage fraction,±5mm,service target25percent of nominal best rate bound. Fixed model census, not measured goodput.','scenario_count':len(rows),'evaluation_points':26624,'measurement_replay':{k:v for k,v in replay.items() if k in ['retained','all_points','loglog_slope_on_original_mask','released_comparison']},'radii':{},'nominal_tradeoff':{},'per_scenario':[]}
 methods=list(rows[0]['evaluation'][0]['rates'])
 for radius in c['evaluation_radii_m']:
  rs=[next(e for e in r['evaluation'] if e['radius_m']==radius) for r in rows];policies={}
  for method in methods:
   rates=np.concatenate([e['rates'][method] for e in rs]);outage=np.concatenate([e['outages'][method] for e in rs]);policies[method]={'points':len(rates),'outages':int(outage.sum()),'outage_fraction':float(np.mean(outage)),'mean_rate_bound_bps':float(np.mean(rates))}
  comparisons={}
  candidate=np.concatenate([e['outages']['pair_1pct'] for e in rs])
  for base in ['nominal','robust_single','fixed_center','adaptive_oracle']:
   baseline=np.concatenate([e['outages'][base] for e in rs]);comparisons[base]={'candidate_minus_baseline_outage_fraction':float(np.mean(candidate)-np.mean(baseline)),'fixes':int(np.sum(baseline&~candidate)),'regressions':int(np.sum(~baseline&candidate)),'ties':int(np.sum(baseline==candidate))}
  report['radii'][str(radius)]={'policies':policies,'pair_1pct_comparisons':comparisons}
 ratios=[]
 for row in rows:
  n=np.array(row['nominal_rate_bounds_bps']);pair=row['selection']['robust_pair'];ratios.append(.99*np.mean(n[pair])/max(n))
  report['per_scenario'].append({'id':row['id'],'nominal_range_m':row['scenario']['nominal_range_m'],'phase_rad':row['scenario']['phase_rad'],'selection':row['selection'],'relative_target_bps':row['relative_service_target_bps'],'pair_nominal_rate_ratio':ratios[-1],'evaluations':[{ 'radius_m':e['radius_m'],'outages':{m:sum(e['outages'][m]) for m in methods},'mean_rate_bound_bps':{m:float(np.mean(e['rates'][m])) for m in methods}} for e in row['evaluation']]})
 report['nominal_tradeoff']={'pair_1pct_mean_fraction_of_nominal_best':float(np.mean(ratios)),'minimum_fraction':float(min(ratios)),'maximum_fraction':float(max(ratios))}
 rd=c['released_capacity_figures']['Fig4d'];re=c['released_capacity_figures']['Fig4e'];rates=np.array(c['capacity_rates_bps']);report['capacity_reconstruction']={'sweep_rows':len(cap),'axes_max_abs_difference_bps':float(max(np.max(abs(rates-rd['Rb'])),np.max(abs(rates-re['Rb'])))),'ber_max_abs_difference':float(np.max(abs(np.array([r['uncoded_ber'] for r in cap])-rd['BER']))),'rate_max_abs_difference_bps':float(np.max(abs(np.array([r['rate_bps'] for r in cap])-re['R']))),'asymptotic_rate_bound_bps':cap[0]['asymptotic_rate_bound_bps']}
 report['scope']='Released measurement/curve reconstruction plus authored ideal-channel sensitivity. No new RF measurement, polar decoding, observed goodput, switching energy, interference robustness or population inference.'
 with (R/'analysis/first-analysis.json').open('x') as f:json.dump(report,f,indent=2,allow_nan=False)
 print(json.dumps({k:v for k,v in report.items() if k not in ['per_scenario','radii']},indent=2));print(json.dumps(report['radii']['0.005'],indent=2))
if __name__=='__main__':main()
