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
# downbeat, geometry, transition length in beats, intensity, zoom
shots=[
 (-1,0,0,1,1),(4,1,1.6,.77,1.18),(8,2,1.3,1,1),(12,3,1.45,.88,.88),(16,4,1.7,1,1),(21,5,1.3,1,1),(24,6,1.38,.86,.91),(32,7,.83,1,1),
 (39,8,2.5,1,1),(48,9,2.65,.94,1),(56,7,1.3,1.4,1.65),
 (64,10,1.6,.83,1),(72,11,1.84,1,1),(80,12,1.71,1,1),(88,13,1.91,1,1),
 (96,14,1.32,1,1),(104,16,1.65,1,1),(112,17,1.2,1,1),(120,30,1.54,1,1),
 (128,18,1.53,1,.89),(136,19,1.88,1,1),(144,20,1.89,1,1),(152,15,1.64,1,.82),
 (160,21,1.65,1,1),(168,22,1.7,.96,1),(176,23,1.82,1.35,.94),(184,24,1.5,1,.94),
 (192,25,1.3,1,.939),(200,26,1.38,1.33,1),(208,27,1.84,1,1),(216,28,1.84,1.12,1),
 (224,29,1.51,1,1),(232,30,1.6,1,1),(240,32,.08,1,1),(256,33,1.83,.82,1),
 (264,34,1.36,.86,1),(272,24,1.8,.98,1.15),(280,35,1.46,1,1),(288,36,1.76,1,1),
 (312,28,1.17,1.17,1.27),
 *[(320+j*2,typ,.68,.92,1.+(j%3)*.17) for j,typ in enumerate([11,13,4,16,17,18,25,19,24,35,38,48])],
 (344,46,.64,1,1),(350,47,.34,1,1),(352,18,.89,1.21,1.37),(360,19,1.54,1.,1.02),
 (368,45,1.76,1,1),(376,48,1.75,1,.95),(384,3,1.58,.94,.92),(392,39,1.91,1,.87),
 (400,38,1.7,.98,.94),(416,40,1.21,1,1.23),(420,41,1.9,1,1),(432,44,2.4,.85,1),
 (441,43,1.83,.58,.72),(446,42,.71,.54,.8),(448,49,1.,0.,1),(465,49,.1,0.,1)]
indices=[i[0] for i in shots]
def geometry(b):
 i=bisect.bisect_right(indices,b)-1
 if b<indices[i]+shots[i][2]*.5 and i>0:i-=1
 a,u,_,p,z=shots[i]; d,v,du,q,xx=shots[i+1]; end=shots[i+2][0] if i+2<len(shots) else 490
 f=sat((b-a)/(d-a));g=sat((b-d)/(end-d))
 strength=p
 mix=sat(.5+(b-d)/max(du,.01))
 if mix==0:v=u
 offset=.122-.122*window(30,63,b,2.)-.122*window(286,319,b,2.)
 return (u,v),(f,g),mix,lin(mix,p,q),(.0,offset,lin(mix,z,xx))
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
# cyan and amber endpoints of a pair of comets
def star(b,j):
 side=1 if j else -1
 u=side
 w=1.
 y=.12
 def orbit(a,r,h,z=0.,k=1.0):
  return cos(a)*r*u,sin(a+z)*h*u+y,k
 if b<3.62:return -1.85+3.6*s(-.4,2.3,b),.117,(0 if j else 1.27*s(-.56,.31,b))
 if b<8:return orbit(.92*b,.58,.55,k=1.05*s(3.47,4.8,b) if j else 1.07)
 if b<15:return orbit(b*.61,.74-.053*(b-8),.44)
 if b<21:return (b-18.4)*.46,.36*side*cos((b-18.4)*1.32-b*.56)+y,.77
 if b<32:return orbit(.93*b,.8+.22*cos(b*.75),.31,.31)
 if b<38:return orbit(.79*b,.93,.55)
 if b<48:return orbit(.34*b,1.34,.61,.32,.83)
 if b<64:return orbit(.55*b,.86+.21*sin(.76*b),.54)
 if b<72:return orbit(.52*b,.75,.53)
 if b<80:
  a=(b-72)*pi*.25
  X=.67*cos(a)*side
  Y=.67*sin(a)*side
  m=.3*sin(b*.62)
  theta=.17*b
  return (X*cos(theta)-Y*cos(m)*sin(theta)),y+X*sin(theta)+Y*cos(m)*cos(theta),1.18
 if b<88:
  x=-1.58+3.16*s(79.6,88.45,b) if j else -1.73+3.46*s(88.,79.25,b)
  return x,.423*sin(x*3.7-.53*b)+y,1.
 if b<96:
  a=(b-88)*pi*.34+j*pi
  x=1.05*sin(a);z=.34*cos(a);h=.485*sin(2*a)
  d=.105*sin(.4*b);e=.62*sin(.68*b)
  X=cos(d)*x-sin(d)*h;Y=cos(e)*(sin(d)*x+cos(d)*h)-sin(e)*z
  return X,Y+y,1.18
 if b<104:
  x=u*(1.86-3.72*s(96,104,b))
  return x,y+.41*sin(x*4-b*1.73)*(1-s(100,102.32,b)),1.
 if b<112:return orbit(b*.7,.32,.38,k=s(109.7,108.77,b))
 if b<120:return orbit(.514*b,.48,.58)
 if b<128:return orbit(.97*b,.65*s(128,124,b),.41*s(128,124,b))
 if b<144:return orbit(.61*b,.93,.59,k=1.32)
 if b<152:return -.018,-.332,(.6 if j else 0.)
 if b<192:return orbit(b*.58,.92,.39,.33,.97)
 if b<208:return orbit(.56*b,.73,.61)
 if b<224:return orbit(b*.92,.84,.51)
 if b<232:return .58*side,.13+.12*cos(b*2.1+side),1.13
 if b<240:return orbit(.74*b,.66,.32)
 if b<256:
  k=s(240,253,b)
  if j:return .46+1.49*k,.12+.48*k+.09*cos(1.37*b),1.27*s(253.6,249.8,b)
  return -.46+.32*k,.113-.21*k+.12*sin(.57*b)*(1.-k),1.21-.29*k
 if b<272:return (b-264)*.14,.04-.18*sin(.36*b), .0 if j else 1.
 if b<288:return orbit(b*.71,.69,.54,k= .0 if j else 1.25)
 if b<320:return orbit(b*.89,1.08*s(321,312,b),.63*s(321,312,b),k=1.16 if not j else s(313,320,b))
 if b<344:return orbit(.97*b,.48,.38,k= .0 if j else 1.12)
 if b<352:
  phi=pi/2.-(b-344)*pi/3.
  return .61*cos(phi),.125+.61*sin(phi),.0 if j else s(350.,349.3,b)
 if b<384:return orbit(.75*b,.79,.47,k=1.1 if not j else .0)
 if b<400:return orbit(.74*b,.69,.54,k=1.3*s(399.,384.,b) if j else 1.15)
 if b<416:
  a=.716*(b-400)
  x=.736*sin(a)**3
  Y=.045*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a)+2.)
  leave=s(408.5,414,b)
  if j:return lin(leave,x,1.98),lin(leave,Y+y,.78),1.24*s(414,413,b)*s(399,402,b)
  return lin(leave,-x,-.19),lin(leave,Y+y,.08),1.18
 if b<420:return orbit(.71*b,.87,.49,k=1.21)
 if b<432:return -1.14,.54, (.69 if j else .0)
 if b<446:return side*(.09+.065*(b-431)),.12+.048*(b-432)+.14*sin(b*.46), (s(442.,435.,b) if j else 1.05)
 return 0.,.115,( .0 if j else 1.15*s(447.2,446.,b))
T=np.arange(-240,N+300)*1./60
STARS=np.array([[star(beat(t),j) for t in T] for j in range(2)],np.float32)
STARS=gaussian_filter1d(STARS,sigma=5.,axis=1)
def stars(i,b):
 a=STARS[:,i+240-96:i+240+1][:,::-1].copy()
 a[0,:,2]*=s(453,446,b)
 return a
