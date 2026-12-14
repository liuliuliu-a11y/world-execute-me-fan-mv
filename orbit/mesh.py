import numpy as np
from math import sin,cos,pi,sqrt,atan2,acos,exp,tau
from functools import lru_cache
v3=lambda x:np.asarray(x,dtype='f')
def T(x=0,y=0,z=0):
 return v3([[1,0,0,x],[0,1,0,y],[0,0,1,z],[0,0,0,1]])
def S(x,y=None,z=None):
 if y is None:y=z=x
 return v3([[x,0,0,0],[0,y,0,0],[0,0,z,0],[0,0,0,1]])
def rx(a):
 c=cos(a);s=sin(a);return v3([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1]])
def ry(a):
 c=cos(a);s=sin(a);return v3([[c,0,s,0],[0,1,0,0],[-s,0,c,0],[0,0,0,1]])
def rz(a):
 c=cos(a);s=sin(a);return v3([[c,-s,0,0],[s,c,0,0],[0,0,1,0],[0,0,0,1]])
I=T()
def unit(a):
 return a/np.maximum(1.e-9,np.linalg.norm(a,axis=-1,keepdims=True))
def look(eye,focus,roll=0):
 eye=v3(eye);z=unit(eye-v3(focus));x=unit(np.cross(v3([0,1,0]),z));y=np.cross(z,x)
 A=rz(roll);m=T();m[:3,:3]=np.array([x,y,z]);return A@m@T(*(-eye))
def perspective(fov,aspect,near=.05,far=220):
 k=1/np.tan(np.radians(fov)/2)
 return v3([[k/aspect,0,0,0],[0,k,0,0],[0,0,-(far+near)/(far-near),-2*far*near/(far-near)],[0,0,-1,0]])
def vstack(x,y,z):return np.stack(np.broadcast_arrays(x,y,z),axis=-1)
def uv(n,m,vrange=(-pi/2,pi/2),urange=(0,tau)):
 return np.meshgrid(np.linspace(*urange,n+1),np.linspace(*vrange,m+1))
def sgnpow(x,p):return np.sign(x)*np.power(np.abs(x),p)
def surf(p,n=None,cp=True,cv=False):
 if n is None:
  xu=np.gradient(p,axis=1);xv=np.gradient(p,axis=0)
  if cp:xu[:,0]=xu[:,-1]=p[:,1]-p[:,-2]
  if cv:xv[0]=xv[-1]=p[1]-p[-2]
  n=unit(np.cross(xu,xv))
 a,b=p.shape[:2]; f=(np.arange((a-1)*b).reshape(-1,b)[:,:-1]).ravel()
 idx=(f[:,None]+np.array([0,1,b+1,0,b+1,b])).astype('i').ravel()
 return np.ascontiguousarray(np.concatenate([p,n],axis=-1).reshape(-1,6),dtype='f'),idx
def lathe(profile,steps=64,power=1.):
 u=np.linspace(0,tau,steps+1)[None,:]
 r,y=np.array(profile).T
 p=vstack(sgnpow(np.sin(u),power)*r[:,None],y[:,None],sgnpow(np.cos(u),power)*r[:,None])
 return surf(p)
def ball(n=48,m=30,px=1.,py=1.):
 u,v=uv(n,m,(-1.5707,1.5707));r=sgnpow(np.cos(v),py)
 p=vstack(sgnpow(np.sin(u),px)*r,sgnpow(np.sin(v),py),sgnpow(np.cos(u),px)*r)
 if px==1 and py==1:return surf(p,p)
 return surf(p)
def cube(bevel=.10):
 p=[];f=[];ofs=0;u=np.r_[np.linspace(-1,-1+bevel,4),np.linspace(1-bevel,1,4)]
 a,b=np.meshgrid(u,u)
 for M in [I,ry(pi/2),ry(pi),ry(-pi/2),rx(pi/2),rx(-pi/2)]:
  base=vstack(a,b,1.)@M[:3,:3].T
  c=np.clip(base,-1+bevel,1-bevel); n=unit(base-c)
  vs,ids=surf(c+bevel*n,n);p.append(vs);f.append(ids+ofs);ofs+=len(vs)
 return np.concatenate(p),np.concatenate(f)
def torus(rad=.03,n=120,m=10,arc=tau,a0=0):
 u,v=uv(n,m,(0,tau),(a0,a0+arc));r=1+rad*np.cos(v)
 return surf(vstack(r*np.cos(u),r*np.sin(u),rad*np.sin(v)),vstack(np.cos(v)*np.cos(u),np.cos(v)*np.sin(u),np.sin(v)))
def annulus(a,b,c,arc=tau,n=128):
 e=min((b-a)*.22,c*.38,.012)
 profile=[(b-e,-c),(b,-c+e),(b,c-e),(b-e,c),(a+e,c),(a,c-e),(a,-c+e),(a+e,-c),(b-e,-c)]
 u=np.linspace(0,arc,n+1)[None,:]
 r,h=np.array(profile).T
 return surf(vstack(r[:,None]*np.cos(u),r[:,None]*np.sin(u),h[:,None]),cp=arc==tau,cv=True)
def charm(kind='star'):
 u,v=uv(128,40,(-1.5698,1.5698));r=np.cos(v)
 x=np.cos(u);y=np.sin(u)
 if kind=='heart':
  x=np.sin(-u)**3;y=(13*np.cos(u)-5*np.cos(2*u)-2*np.cos(3*u)-np.cos(4*u)+2)/16
 elif kind=='star':
  f=(.635+.24*np.cos(4*u)+.082*np.cos(8*u)+.035*np.cos(12*u))
  x=x*f;y=y*f*1.13
 elif kind=='shard':
  x=sgnpow(x,1.55)*.6;y=sgnpow(y,1.55)
 elif kind=='moon':
  return surf(vstack(.38-.68*np.cos(v)+.34*np.cos(u)*np.cos(v),np.sin(v),-np.sin(u)*np.cos(v)))
 elif kind=='bolt':
  f=.8+.18*np.cos(6*u);x*=f;y*=f
 return surf(vstack(x*r,y*r,sgnpow(np.sin(v),.8)))
def gear(k=24):
 u,v=uv(k*12,8,(0,1));h=np.array([-.11,-.11,-.092,.092,.11,.11,.091,-.091,-.11])[:,None]
 t=np.cos(k*u);ro=np.where(t>.4,1,np.where(t<-.4,.874,.936))
 r=np.stack([ro[0]-.012,ro[0]-.005,ro[0],ro[0],ro[0]-.012,ro[0]*0+.74,ro[0]*0+.723,ro[0]*0+.723,ro[0]*0+.74])
 return surf(vstack(r*np.cos(u),r*np.sin(u),h),cv=True)
def tube(points,width=.04,segments=8,axis=(0,0,1)):
 p=v3(points);d=unit(np.gradient(p,axis=0));u=unit(np.cross(d,v3(axis)));v=unit(np.cross(d,u))
 a=np.arange(segments+1)*tau/segments
 ns=u[:,None,:]*np.cos(a)[None,:,None]+v[:,None,:]*np.sin(a)[None,:,None]
 return surf(p[:,None,:]+ns*np.asarray(width).reshape(-1,1,1),ns)
def cylinder(n=56):
 return lathe([(.0001,-1),(.86,-1),(.951,-1),(.986,-.975),(1,-.924),(1,-.87),(1,.87),(1,.924),(.986,.975),(.951,1),(.86,1),(.0001,1)],n)
def library():
 return {'ball':ball(64,40),'bead':ball(20,12),'dot':ball(10,6),'pillow':ball(72,44,.83,.83),'box':cube(.13),'tile':cube(.029),'brick':cube(.32),
 'cyl':cylinder(),'rod':cylinder(16),'donut':torus(.078,88,12),'ring':torus(.024),'thread':torus(.006,176,6),'line':torus(.0022,180,6),
 'halo':annulus(.94,1,.022),'wide':annulus(.84,1,.04),'arch':annulus(.84,1,.06,pi,64),'arc':torus(.019,48,8,pi),'sweep':torus(.008,96,7,pi*1.6),'gear':gear(26),'cog':gear(12),
 'star':charm(),'heart':charm('heart'),'shard':charm('shard'),'bolt':charm('bolt'),'moon':charm('moon'),
 'coat':lathe([(.001,-1),(.68,-1),(.92,-.96),(.99,-.89),(1,-.78),(.97,-.52),(.92,-.23),(.85,.09),(.80,.42),(.76,.68),(.68,.87),(.55,.96),(.01,1)],48,.91),
 'ear':lathe([(.001,-1),(.36,-.977),(.56,-.905),(.66,-.79),(.77,-.62),(.91,-.32),(.99,.04),(1,.32),(.965,.56),(.855,.77),(.72,.875),(.48,.957),(.25,.991),(.01,1)],48,.91),
 'leaf':lathe([(.001,-1),(.43,-.82),(.75,-.55),(.94,-.22),(1,0),(.92,.3),(.72,.58),(.4,.82),(.002,1)],28),
 'aubergine':lathe([(.002,-1),(.28,-.98),(.49,-.93),(.73,-.82),(.91,-.68),(.989,-.51),(1.,-.37),(.98,-.21),(.911,.025),(.82,.27),(.754,.48),(.65,.665),(.56,.758),(.38,.853),(.21,.889),(.01,.902)],56),
 'shell':lathe([(.001,-1),(.43,-.98),(.8,-.88),(.98,-.73),(1,-.6),(.95,-.28),(.9,.18),(.78,.6),(.61,.82),(.31,.961),(.01,1)],56)}
