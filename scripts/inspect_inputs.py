"""Read array shapes and field names without running an evaluation."""
from pathlib import Path
import json,numpy as np,pickle,io
from scipy.io import whosmat
R=Path(__file__).resolve().parents[1]
class ArrayOnly(pickle.Unpickler):
 def find_class(self,module,name):
  if module in ('numpy.core.multiarray','numpy._core.multiarray') and name in ('_reconstruct','scalar'):return getattr(np._core.multiarray,name)
  if module=='numpy' and name in ('ndarray','dtype'):return getattr(np,name)
  raise pickle.UnpicklingError((module,name))
def load_array(path):
 with open(path,'rb') as f:
  version=np.lib.format.read_magic(f)
  header=np.lib.format.read_array_header_1_0(f) if version==(1,0) else np.lib.format.read_array_header_2_0(f)
  if header[2].hasobject:return ArrayOnly(f).load().item()
 return np.load(path,allow_pickle=False)
def main():
 rows=[]
 for path in sorted((R/'sources/upstream').rglob('*')):
  if path.suffix=='.npy':
   d=load_array(path);schema={k:{'shape':list(np.asarray(v).shape),'dtype':str(np.asarray(v).dtype)} for k,v in d.items()};rows.append({'path':str(path.relative_to(R)),'fields':schema})
  elif path.suffix=='.mat':rows.append({'path':str(path.relative_to(R)),'fields':[{'name':n,'shape':list(s),'dtype':t} for n,s,t in whosmat(path)]})
 (R/'sources/data-schema.json').write_text(json.dumps(rows,indent=2)+'\n');print('Inventoried',len(rows),'array files without fitting/scoring')
 for r in rows:
  if r['path'].endswith('rawFig2cd.npy'):print(json.dumps(r,indent=2))
if __name__=='__main__':main()
