from pathlib import Path
import json,hashlib,numpy as np
from scipy.io import loadmat
from inspect_inputs import load_array
R=Path(__file__).resolve().parents[1];U=R/'sources/upstream'
def convert(v):
 if isinstance(v,np.ndarray):return v.tolist()
 if isinstance(v,dict):return {k:convert(x) for k,x in v.items()}
 if isinstance(v,np.generic):return v.item()
 return v
def main():
 measurements=load_array(U/'rawmeasurements/rawFig2cd.npy');released=load_array(U/'data/Figure2/Fig2cd.npy');cap={}
 for name in ['Fig4d','Fig4e']:
  d=loadmat(U/f'data/Figure4/{name}.mat');cap[name]={k:v.ravel().tolist() for k,v in d.items() if not k.startswith('__')}
 scenarios=[]
 for ri,r in enumerate(np.linspace(.30,.80,26)):
  for pi,phase in enumerate([0,np.pi/2,np.pi,3*np.pi/2]):
   i=len(scenarios);draws=np.random.default_rng(2026121700+i).uniform(-1,1,128)
   scenarios.append({'id':f'r{ri:02d}-p{pi}','index':i,'nominal_range_m':float(r),'phase_rad':float(phase),'seed':2026121700+i,'unit_offset_draws':draws.tolist()})
 result={'constants':{'c_m_per_s':3e8,'bandwidth_hz':50e6,'ambient_K':290,'forward_K':99,'backward_K':55,'combined_gain_dB':28.37,'electrical_length_m':.42,'correlation_magnitude':1},'frequencies_hz':np.linspace(11e9-466e6,11e9+466e6,33).tolist(),'planning_offsets_m':np.linspace(-.002,.002,17).tolist(),'evaluation_radii_m':[.001,.005],'scenarios':scenarios,'matched_measurements':convert(measurements),'released_matched_figure':convert(released),'released_capacity_figures':cap,'capacity_rates_bps':np.linspace(100,200000,1000).tolist(),'independent_capacity_indices':np.linspace(0,999,100,dtype=int).tolist(),'independent_capacity_tolerance_bits_per_use':5e-7}
 (R/'cohort.json').write_text(json.dumps(result,separators=(',',':'),allow_nan=False)+'\n');print('Frozen104scenarios,26624evaluationpoints,501releasedmeasurementrows,1000capacityrates.')
if __name__=='__main__':main()
