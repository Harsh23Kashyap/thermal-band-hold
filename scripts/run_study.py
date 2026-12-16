"""One-shot saved measurement replay and frozen model sensitivity census."""
from pathlib import Path
import json,time,platform,subprocess,hashlib,resource
import numpy as np,scipy
from scipy.special import erfc
from model import rate_proxy,choose,capacity_per_use
R=Path(__file__).resolve().parents[1]
def dump(p,v):p.write_text(json.dumps(v,separators=(',',':'),allow_nan=False)+'\n')
def main():
 out=R/'results';out.mkdir(exist_ok=False);started=time.monotonic();c=json.loads((R/'cohort.json').read_text());counts={'measurement_rows':0,'capacity_rows':0,'scenarios':0,'evaluation_points':0}
 def budget():
  rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*(1 if platform.system()=='Darwin' else 1024)
  if time.monotonic()-started>1800 or rss>2*1024**3:raise RuntimeError('Frozen resource budget exceeded')
 dump(out/'execution.json',{'protocol_commit':'215ad64','implementation_commit':'cb740fc','runner_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),'cohort_sha256':hashlib.sha256((R/'cohort.json').read_bytes()).hexdigest(),'numpy':np.__version__,'scipy':scipy.__version__,'python':platform.python_version(),'machine':platform.machine(),'started_unix':time.time(),'scope':'CPU numerical analysis; no RF hardware, polar decoding, MATLAB or Monte Carlo voltage reproduction.'})
 try:
  raw=c['matched_measurements'];ranges=np.array(raw['Position [mm]'])+20.6;matched=np.array(raw['50 Ohm']);load=np.array(raw['LNA Input']);cal=389/np.mean(matched);k=1.38e-23;bw=982e6
  p0=k*bw*cal*matched;p1=k*bw*cal*load;diff=p0-p1;mask=diff>1e-14;h2=10**(28.37/10)*(3e8/11.2e9)**2/(4*np.pi*(ranges/1000))**2
  t0=k*bw*389*np.ones_like(p0);t1=k*bw*(389+(55-290)*h2);slope,intercept=np.polyfit(np.log10(ranges[mask]/1000),np.log10(diff[mask]*1000),1)
  observed={'range_mm':ranges.tolist(),'measured_matched_W':p0.tolist(),'measured_lna_W':p1.tolist(),'difference_W':diff.tolist(),'upstream_plot_mask':mask.tolist(),'theoretical_matched_W':t0.tolist(),'theoretical_lna_W':t1.tolist(),'retained':int(mask.sum()),'all_points':len(mask),'loglog_slope_on_original_mask':float(slope),'loglog_intercept_on_original_mask':float(intercept),'calibration_slope':float(cal)}
  release=c['released_matched_figure'];observed['released_comparison']={'range_max_abs_difference_mm':float(np.max(abs(ranges[mask]-np.array(release['distances_mm'])))),'matched_dBm_per_Hz_max_abs_difference':float(np.max(abs(10*np.log10(p0[mask]*1000)-10*np.log10(bw)-np.array(release['measured_50_dBm_per_Hz'])))),'lna_dBm_per_Hz_max_abs_difference':float(np.max(abs(10*np.log10(p1[mask]*1000)-10*np.log10(bw)-np.array(release['measured_LNAInput_dBm_per_Hz']))))}
  dump(out/'measurement-replay.json',observed);counts['measurement_rows']=len(mask);print('Measurement replay recorded',flush=True)
  capacities=[]
  for i,rate in enumerate(c['capacity_rates_bps']):
   budget();bits,error=capacity_per_use(rate);ber=.5*erfc(np.sqrt(50e6/(2*rate))*.02)
   capacities.append({'index':i,'modulation_rate_bps':rate,'mutual_information_bits_per_use':float(bits),'rate_bps':float(bits*rate),'quadrature_error_estimate_bits':float(error),'uncoded_ber':float(ber),'asymptotic_rate_bound_bps':float(.02**2*50e6/(2*np.log(2)))})
  dump(out/'capacity.json',capacities);counts['capacity_rows']=len(capacities);print('Capacity sweep recorded',flush=True)
  f=np.array(c['frequencies_hz']);offsets=np.array(c['planning_offsets_m'])
  with (out/'scenarios.jsonl').open('x') as stream:
   for scenario in c['scenarios']:
    budget();r=scenario['nominal_range_m'];phase=scenario['phase_rad'];planning=rate_proxy(r+offsets,f,phase);nominal=rate_proxy([r],f,phase)[0];selection=choose(planning,nominal);selection['fixed_center']=16;target=.25*max(nominal);evaluation=[]
    for radius in c['evaluation_radii_m']:
     actual=r+radius*np.array(scenario['unit_offset_draws']);curves=rate_proxy(actual,f,phase);pair=np.mean(curves[:,selection['robust_pair']],axis=1)
     rates={'nominal':curves[:,selection['nominal']],'robust_single':curves[:,selection['robust_single']],'pair_0pct':pair,'pair_1pct':pair*.99,'pair_5pct':pair*.95,'fixed_center':curves[:,16],'adaptive_oracle':np.max(curves,axis=1)}
     evaluation.append({'radius_m':radius,'actual_ranges_m':actual.tolist(),'frequency_rate_bounds_bps':curves.tolist(),'rates':{k:v.tolist() for k,v in rates.items()},'outages':{k:(v<target).tolist() for k,v in rates.items()},'oracle_indices':np.argmax(curves,axis=1).tolist()});counts['evaluation_points']+=len(actual)
    record={'id':scenario['id'],'scenario':scenario,'selection':selection,'nominal_rate_bounds_bps':nominal.tolist(),'planning_rate_bounds_bps':planning.tolist(),'relative_service_target_bps':float(target),'evaluation':evaluation}
    stream.write(json.dumps(record,separators=(',',':'),allow_nan=False)+'\n');stream.flush();counts['scenarios']+=1
    if counts['scenarios']%13==0:print('Scenarios',counts['scenarios'],'/104',flush=True)
  dump(out/'terminal.json',{'complete':True,'counts':counts,'elapsed_seconds':time.monotonic()-started});print('Collection terminal complete',flush=True)
 except BaseException as e:
  dump(out/'terminal.json',{'complete':False,'counts':counts,'failure':type(e).__name__+': '+str(e),'elapsed_seconds':time.monotonic()-started});raise
if __name__=='__main__':main()
