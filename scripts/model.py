"""Analytical paper model and prospectively specified band policies."""
import numpy as np
from scipy.integrate import quad
C=3e8;B=50e6;TAMB=290.;TFW=99.;TBK=55.;GAIN=10**(28.37/10)
def rate_proxy(ranges,frequencies,phase,rho=1.):
 r=np.asarray(ranges,dtype=float)[...,None];f=np.asarray(frequencies,dtype=float)
 h2=GAIN*(C/f)**2/(4*np.pi*r)**2
 common=TAMB+TFW+(TBK-TAMB)*h2*h2
 term=2*np.sqrt(TFW*TBK)*h2*np.sinc(B*2*(r+.42)/C)*np.cos(phase-4*np.pi*f*r/C)*rho
 assert np.all(common>abs(term)) and np.all(h2<1)
 contrast=abs(term/common)
 return contrast*contrast*B/(2*np.log(2))
def choose(planning,nominal):
 single=int(np.argmax(np.min(planning,axis=0)));best=-np.inf;pair=None
 for a in range(planning.shape[1]):
  for b in range(a+1,planning.shape[1]):
   score=float(np.min((planning[:,a]+planning[:,b])/2))
   if score>best:best=score;pair=[a,b]
 return {'nominal':int(np.argmax(nominal)),'robust_single':single,'robust_pair':pair,'planning_pair_minimum':best}
def capacity_per_use(rate,contrast=.02,bandwidth=B):
 mu=[1-contrast,1+contrast];sigma=[m*np.sqrt(rate/bandwidth) for m in mu]
 def conditional(i):
  j=1-i
  def integrand(z):
   y=mu[i]+sigma[i]*z
   logratio=np.log(sigma[i]/sigma[j])-.5*((y-mu[j])/sigma[j])**2+.5*z*z
   return np.exp(-.5*z*z)/np.sqrt(2*np.pi)*np.logaddexp(0,logratio)/np.log(2)
  value,error=quad(integrand,-12,12,epsabs=1e-11,epsrel=1e-11,limit=200)
  return value,error
 a,ea=conditional(0);b,eb=conditional(1)
 return 1-(a+b)/2,(ea+eb)/2
