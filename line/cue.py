import math, json, bisect
from math import sin,cos,pi,exp,sqrt
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from pathlib import Path
N=12740
FPS=60
def beat(t):return (t-.244)*130/60
def at(b):return round((b*60/130+.244)*60)
def sat(x):return min(1.,max(0.,x))
def s(x,y,t):
 k=sat((t-x)/(y-x))
 return k*k*(3.-2.*k)
def window(x,y,t,e=1.):return s(x-e,x+e,t)*s(y+e,y-e,t)
def pulse(d,rate=6.):return exp(-abs(d)*rate)
def lin(k,a,b):return a+(b-a)*k
cues=json.loads(Path('../duet/out/lyrics/timing.json').read_text(encoding='utf8'))['cues']
letter=json.loads(Path('tmp/type/measure.json').read_text(encoding='utf8'))
starts=[k['start'] for k in cues]
audio=json.loads(Path('../music/features.json').read_text())
amp={k:gaussian_filter1d(np.array(audio[k]),1.61) for k in ['low','mid','hi','rms']}
def typecue(i,b):
 j=bisect.bisect_right(starts,i)-1
 if j<0 or i>=cues[j]['end']:
  k=s(38.,40.,b)*s(48.,46.,b)
  return 0,(0.,k,0.,.91+.012*(b-39))
 cue=cues[j]
 start=cue['start']; end=cue['end']; n=cue['n']
 edges=letter[str(n)]['edges']
 stamps=cue['marks']+[end]
 j=bisect.bisect_right(stamps,i)-1
 u=sat((i-stamps[j])/max(1.,(stamps[j+1]-stamps[j])*.8))
 x=lin(.65*u+.35*s(0,1,u),edges[j],edges[j+1])
 a=min(.69+.31*s(0,4,i-start),.71+.29*s(0,5,end-i))
 if n==59:a=.19+.81*s(0,5,i-start)*s(0,15,end-i)
 if n==49:x=lin(s(0,.33,u),edges[j],edges[j+1])
 return n,(a,0.,x,1.)
