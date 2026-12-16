"""Separate scalar phasor, source-calibration and quadrature checks."""
from pathlib import Path
import json,math,cmath,hashlib
import numpy as np
from scipy.special import roots_hermitenorm
R=Path(__file__).resolve().parents[1]
def scalar_rate(r,f,phase):
 c=3e8;band=50e6;ambient=290;forward=99;backward=55
 h=(math.sqrt(10**(28.37/10))*c/f/(4*math.pi*r))*cmath.exp(-2j*math.pi*f*r/c)
 tau=2*(r+.42)/c;x=band*tau;sinc=math.sin(math.pi*x)/(math.pi*x) if x else 1.
 common=ambient+forward+(backward-ambient)*abs(h)**4
 cross=2*math.sqrt(forward*backward)*(h*h*cmath.exp(1j*phase)).real*sinc
 open_power=common+cross;short_power=common-cross;assert open_power>0 and short_power>0
 contrast=abs(open_power-short_power)/(open_power+short_power)
 return contrast**2*band/(2*math.log(2))
def close(a,b):return abs(a-b)<=1e-8+2e-10*max(abs(a),abs(b))
def main():
 assert json.loads((R/'results/terminal.json').read_text())['complete'];c=json.loads((R/'cohort.json').read_text());manifest=json.loads((R/'sources/upstream-manifest.json').read_text())
 for n,h in manifest['files'].items():assert hashlib.sha256((R/'sources/upstream'/n).read_bytes()).hexdigest()==h,n
 replay=json.loads((R/'results/measurement-replay.json').read_text());raw=c['matched_measurements'];cal=389/(math.fsum(raw['50 Ohm'])/501);xs=[];ys=[]
 for i,(position,a,b) in enumerate(zip(raw['Position [mm]'],raw['50 Ohm'],raw['LNA Input'])):
  p0=1.38e-23*982e6*cal*a;p1=1.38e-23*982e6*cal*b
  assert math.isclose(p0,replay['measured_matched_W'][i],rel_tol=1e-12);assert math.isclose(p1,replay['measured_lna_W'][i],rel_tol=1e-12)
  assert ((p0-p1)>1e-14)==replay['upstream_plot_mask'][i]
  if replay['upstream_plot_mask'][i]:xs.append(math.log10((position+20.6)/1000));ys.append(math.log10((p0-p1)*1000))
 mx=math.fsum(xs)/len(xs);my=math.fsum(ys)/len(ys);slope=math.fsum((x-mx)*(y-my) for x,y in zip(xs,ys))/math.fsum((x-mx)**2 for x in xs);assert abs(slope-replay['loglog_slope_on_original_mask'])<1e-12
 cap=json.loads((R/'results/capacity.json').read_text());nodes,weights=roots_hermitenorm(256);weights=weights/math.sqrt(2*math.pi);capacity_checks=[]
 for index in c['independent_capacity_indices']:
  row=cap[index];rate=row['modulation_rate_bps'];mu=np.array([.98,1.02]);sd=mu*np.sqrt(rate/50e6);loss=[]
  for i in [0,1]:
   j=1-i;y=mu[i]+sd[i]*nodes;logratio=np.log(sd[i]/sd[j])-.5*((y-mu[j])/sd[j])**2+.5*nodes**2
   loss.append(float(np.dot(weights,np.logaddexp(0,logratio)/math.log(2))))
  bits=1-math.fsum(loss)/2;difference=abs(bits-row['mutual_information_bits_per_use']);assert difference<=c['independent_capacity_tolerance_bits_per_use'],(index,difference)
  capacity_checks.append({'index':index,'absolute_difference_bits_per_use':difference})
 frequencies=c['frequencies_hz'];predictions=0;max_difference=0.;policy_checks=0;totals={str(radius):{} for radius in c['evaluation_radii_m']};worst_margin=math.inf
 for line in (R/'results/scenarios.jsonl').read_text().splitlines():
  row=json.loads(line);r=row['scenario']['nominal_range_m'];phase=row['scenario']['phase_rad'];planning=[];nominal=[]
  for actual,saved in [(r,row['nominal_rate_bounds_bps'])]+[(r+offset,vals) for offset,vals in zip(c['planning_offsets_m'],row['planning_rate_bounds_bps'])]:
   independently=[scalar_rate(actual,f,phase) for f in frequencies]
   for a,b in zip(independently,saved):assert close(a,b),(row['id'],actual,a,b);max_difference=max(max_difference,abs(a-b));predictions+=1
   if not nominal:nominal=independently
   else:planning.append(independently)
  n=row['selection']['nominal'];s=row['selection']['robust_single'];pair=row['selection']['robust_pair'];scale=max(nominal);tol=1e-8+2e-10*scale
  assert nominal[n]>=max(nominal)-tol
  best_single=max(min(p[j] for p in planning) for j in range(33));assert min(p[s] for p in planning)>=best_single-tol
  best_pair=-math.inf
  for a in range(33):
   for b in range(a+1,33):best_pair=max(best_pair,min(math.fsum([p[a],p[b]])/2 for p in planning))
  assert min(math.fsum([p[pair[0]],p[pair[1]]])/2 for p in planning)>=best_pair-tol;policy_checks+=1
  assert close(row['relative_service_target_bps'],.25*max(nominal));target=row['relative_service_target_bps']
  for e in row['evaluation']:
   t=totals[str(e['radius_m'])]
   for i,(actual,saved) in enumerate(zip(e['actual_ranges_m'],e['frequency_rate_bounds_bps'])):
    independent=[scalar_rate(actual,f,phase) for f in frequencies]
    for a,b in zip(independent,saved):assert close(a,b),(row['id'],actual,a,b);max_difference=max(max_difference,abs(a-b));predictions+=1
    p=math.fsum([independent[pair[0]],independent[pair[1]]])/2
    values={'nominal':independent[n],'robust_single':independent[s],'pair_0pct':p,'pair_1pct':p*.99,'pair_5pct':p*.95,'fixed_center':independent[16],'adaptive_oracle':max(independent)}
    assert all(v<=max(independent)+tol for v in values.values())
    for method,value in values.items():
     assert close(value,e['rates'][method][i]);assert (value<target)==e['outages'][method][i],(row['id'],method,'outage')
     t.setdefault(method,{'points':0,'outages':0,'sum_rates':0.});t[method]['points']+=1;t[method]['outages']+=int(value<target);t[method]['sum_rates']+=value
    if e['radius_m']==.005:worst_margin=min(worst_margin,values['pair_1pct']-target)
 report=json.loads((R/'analysis/first-analysis.json').read_text())
 for radius,methods in totals.items():
  for method,t in methods.items():
   a=report['radii'][radius]['policies'][method];assert a['points']==t['points'] and a['outages']==t['outages'];assert close(a['mean_rate_bound_bps'],t['sum_rates']/t['points'])
 result={'passed':True,'source_files_unchanged':len(manifest['files']),'source_measurement_rows_checked':501,'slope_independent':slope,'capacity_checks':capacity_checks,'independent_frequency_predictions':predictions,'largest_rate_difference_bps':max_difference,'policy_scenarios_checked':policy_checks,'smallest_pair_primary_margin_above_target_bps':worst_margin,'scope':'Independent scalar complex-phasor implementation of same declared model, planning enumeration, source-calibration arithmetic and256-nodeGaussian quadrature. Not independent RF measurements, physical model validation or a formal bound.'}
 with (R/'analysis/independent-check.json').open('x') as f:json.dump(result,f,indent=2,allow_nan=False)
 print(json.dumps({k:v for k,v in result.items() if k!='capacity_checks'},indent=2))
if __name__=='__main__':main()
