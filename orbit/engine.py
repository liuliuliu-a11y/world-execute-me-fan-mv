from mesh import *
import moderngl as gl,os
from pathlib import Path
from PIL import Image
import math
clamp=lambda v:min(1.,max(0.,v))
mix=lambda a,b,t:a+(b-a)*t
def sm(v):v=clamp(v);return v*v*(3.-2.*v)
def ramp(t,a,b):return sm((t-a)/(b-a))
def ease(v):return 1-(1-clamp(v))**3
@lru_cache(None)
def rgb(c):
 if type(c)==str:return tuple(x/255. for x in bytes.fromhex(c.replace('#','')))
 return c
QUAD="""#version 430
out vec2 uv;
void main(){vec2 a=vec2((gl_VertexID<<1)&2,gl_VertexID&2); uv=a;gl_Position=vec4(a*2.-1.,0.,1.);}
"""
SHADOW="""#version 430
uniform mat4 mvp;
in vec3 vp;
in mat4 model;
void main(){gl_Position=mvp*model*vec4(vp,1.);}
"""
def uniforms(p,**vals):
 for name,val in vals.items():
  if name in p:
   if isinstance(val,np.ndarray) and val.ndim==2:p[name].write(val.T.astype('f').tobytes())
   elif isinstance(val,np.ndarray):p[name].value=tuple(val.tolist())
   else:p[name].value=val
class Draw:
 def __init__(self,eng,geo,stream=False):
  self.e=eng;c=eng.ctx;self.rows=[];self.stream=stream;self.reset()
  v,f=geo
  if stream:
   self.buf=c.buffer(reserve=24*120000,dynamic=True);self.ind=c.buffer(reserve=24*120000,dynamic=True)
  else:self.buf=c.buffer(v);self.ind=c.buffer(f)
  self.count=f.size
  self.ins=c.buffer(reserve=96*48,dynamic=True)
  self.full=c.vertex_array(eng.shader,[(self.buf,'3f 3f','vp','vn'),(self.ins,'16f 4f 4f /i','model','tint','pr')],self.ind)
  self.void=c.vertex_array(eng.shadow,[(self.buf,'3f 12x','vp'),(self.ins,'16f 32x /i','model')],self.ind)
 def update(self):
  if not self.rows:return
  if self.stream:
   a=[];b=[];o=0
   for v,f in self.pieces:a.append(v);b.append(f+o);o+=len(v)
   va=np.concatenate(a);fa=np.concatenate(b);self.count=len(fa)
   self.buf.write(va);self.ind.write(fa)
  arr=np.vstack(self.rows).astype('f',copy=False)
  if arr.nbytes>self.ins.size:self.ins.orphan(arr.nbytes*2)
  self.ins.write(arr)
 def show(self,shadow=False):
  if self.rows:(self.void if shadow else self.full).render(vertices=self.count,instances=self.n)
 @property
 def n(self):return self.num
 def reset(self):self.rows.clear();self.num=0;self.pieces=[]
class Engine:
 def __init__(self,w=960,h=540,scale=1.,ss=2048,context=None):
  self.w=w;self.h=h
  ctx=self.ctx=context or gl.create_standalone_context(require=430)
  ctx.gc_mode='auto'
  print('Renderer',ctx.info['GL_RENDERER'],w,h,scale,flush=True)
  src=Path('surface.glsl').read_text(encoding="utf8")
  self.shader=ctx.program(vertex_shader=src.replace('#version 430','#version 430\n#define VERT'),fragment_shader=src)
  self.shadow=ctx.program(vertex_shader=SHADOW,fragment_shader='#version 430\nvoid main(){}')
  self.sky=ctx.program(vertex_shader=QUAD,fragment_shader=Path('sky.glsl').read_text(encoding="utf8"))
  self.svao=ctx.vertex_array(self.sky,[])
  self.post=ctx.program(vertex_shader=QUAD,fragment_shader=Path('post.glsl').read_text(encoding="utf8"))
  self.pvao=ctx.vertex_array(self.post,[])
  self.noise=ctx.texture((256,256),1,np.random.default_rng(293).integers(0,255,(256,256),dtype=np.uint8))
  self.noise.filter=gl.LINEAR,gl.LINEAR
  self.dp=ctx.depth_texture((ss,ss));self.dp.repeat_x=self.dp.repeat_y=False;self.dp.compare_func='<='
  self.shad=ctx.framebuffer(depth_attachment=self.dp)
  dims=(int(w*scale),int(h*scale));self.pic=ctx.texture(dims,4,dtype='f2');self.pic.repeat_x=self.pic.repeat_y=False
  self.frame=ctx.framebuffer([self.pic],ctx.depth_renderbuffer(dims))
  self.out=ctx.framebuffer([ctx.texture((w,h),4)])
  self.lib={k:Draw(self,g) for k,g in library().items()}
  self.dynamic=[]
  self.time=0
  self.features=np.load('tmp/features.npy')
  self.begin(0)
 def begin(self,t):
  self.time=t; self.beat=(t-.218)*130/60; self.bar=self.beat/4.
  self.pulse=exp(-5.4*(self.beat%1))
  self.off=exp(-6.*((self.beat+.5)%1))
  i=min(self.features.shape[1]-1,max(0,round(t/self.features[0,1])))
  self.attack,self.low,self.mid,self.high,self.vol=map(float,self.features[1:,i])
  self.eye=(0,0,6);self.focus=(0,0,0);self.fov=36.;self.roll=0.;self.focal=None
  self.skies=['081334','246295','1c143d','ffc587']
  self.sun=(.52,.31,-1.,.12);self.env=(1.,0.,1.,0.)
  self.ambient='bfddff';self.haze=.62;self.lit=(-.58,.81,.51);self.shadowspan=5.4
  self.blur=3.;self.bloom=.68;self.tear=0.;self.flash=0.;self.flashcol='fff8e3';self.fade=1.;self.punch=.21*self.pulse;self.iris=1.3;self.black=0.
  self.texts=[];self.dynN=0
  for d in self.lib.values():d.reset()
  for d in self.dynamic:d.reset()
 def camera(self,eye,target=(0,0,0),fov=36.,roll=0.,focus=None):
  self.eye=eye;self.focus=target;self.fov=fov;self.roll=roll;self.focal=focus
 def orb(self,r,az,el=0,target=(0,0,0),fov=36.,roll=0.):
  self.camera(v3(target)+v3((r*sin(az)*cos(el),r*sin(el),r*cos(az)*cos(el))),target,fov,roll)
 def obj(self,geo,M,c,m=0.,e=0.,r=.45,kind=0.):
  d=self.lib[geo];data=np.empty(24,'f');data[:16]=M.T.ravel();data[16:19]=rgb(c);data[19:]=1,m,e,r,kind
  d.rows.append(data);d.num+=1
 def batch(self,geo,M,c,m=0.,e=0.,r=.45,kind=0.):
  d=self.lib[geo];data=np.empty((len(M),24),'f');data[:,:16]=M.transpose(0,2,1).reshape(-1,16);data[:,16:19]=rgb(c) if type(c)==str else c;data[:,19:]=1,m,e,r,kind
  d.rows.append(data);d.num+=len(M)
 def dyn(self,geometry,c,m=0.,e=0.,r=.45,kind=1.):
  key=(c,m,e,r,kind)
  for dr in self.dynamic[:self.dynN]:
   if dr.key==key:dr.pieces.append(geometry);return
  if len(self.dynamic)<=self.dynN:self.dynamic.append(Draw(self,geometry,True))
  d=self.dynamic[self.dynN];self.dynN+=1;d.key=key;d.pieces.append(geometry);d.num=1
  d.rows.append(np.array([*I.ravel(),*rgb(c),1,m,e,r,kind],dtype='f'))
 def path(self,pts,c,width=.025,e=0.,m=.0,axis=(0,0,1),segments=7):
  self.dyn(tube(pts,width,segments,axis),c,m,e,.38,1.)
 def text(self,*args,**kwargs):self.texts.append((args,kwargs))
 def render(self,grab=True):
  c=self.ctx; eye=v3(self.eye);aim=v3(self.focus)
  view=look(eye,aim,self.roll)
  proj=perspective(self.fov,self.w/self.h)
  self.mvp=proj@view
  light=unit(v3(self.lit));span=self.shadowspan
  lmat=S(1/span,1/span,-1/26.)@T(0,0,26.)@look(aim+light*26.,aim)
  active=[g for g in (*self.lib.values(),*self.dynamic[:self.dynN]) if g.rows]
  for dr in active:dr.update()
  c.enable_only(gl.DEPTH_TEST)
  self.shad.use();self.shad.clear(depth=1)
  uniforms(self.shadow,mvp=lmat)
  for dr in active:dr.show(True)
  self.frame.use();self.frame.clear(0,0,0,1,depth=1)
  c.disable(gl.DEPTH_TEST);self.noise.use(0)
  uniforms(self.sky,noiseTex=0,time=self.time,eye=eye,cam=view[:3,:3].T,lens=(1/proj[0,0],1/proj[1,1]),skyA=rgb(self.skies[0]),skyB=rgb(self.skies[1]),skyC=rgb(self.skies[2]),sunCol=rgb(self.skies[3]),sun=self.sun,env=self.env)
  self.svao.render(vertices=3)
  c.enable(gl.DEPTH_TEST)
  self.dp.use(0)
  uniforms(self.shader,mvp=self.mvp,eye=eye,light=light,sh=0,lightmat=lmat,fog=rgb(self.skies[1]),ambient=rgb(self.ambient),haze=self.haze,time=self.time)
  for dr in active:dr.show()
  c.disable(gl.DEPTH_TEST)
  self.pic.build_mipmaps(0,7);self.pic.use(0)
  self.out.use()
  uniforms(self.post,src=0,time=self.time,focus=self.focal or float(np.linalg.norm(eye-aim)),blur=self.blur,bloom=self.bloom,tear=self.tear,lighten=self.flash,flashColor=rgb(self.flashcol),fade=self.fade,black=self.black,punch=self.punch,iris=self.iris)
  self.pvao.render(vertices=3)
  if self.texts:
   if not hasattr(self,'type'):
    from letters import Letters
    self.type=Letters(c)
   self.type.draw(self)
  if grab:return self.out.read(components=4)
 def still(self):return Image.frombytes('RGBA',(self.w,self.h),self.render()).transpose(Image.Transpose.FLIP_TOP_BOTTOM).convert('RGB')
def arrayM(x,y,z,s,vertical=None,deep=None,angle=None,spin=None):
 x,y,z,s=np.broadcast_arrays(x,y,z,s)
 a=np.zeros((len(x),4,4),'f');a[:,0,3]=x;a[:,1,3]=y;a[:,2,3]=z;a[:,3,3]=1.
 a[:,0,0]=s;a[:,1,1]=s if vertical is None else vertical;a[:,2,2]=s if deep is None else deep
 if angle is not None:
  c=np.cos(angle);d=np.sin(angle);a[:,0,1]=-d*a[:,1,1];a[:,1,1]*=c;a[:,1,0]=d*s;a[:,0,0]*=c
 if spin is not None:
  c=np.cos(spin)[:,None];d=np.sin(spin)[:,None];p=a[:,:3,0].copy();q=a[:,:3,2].copy();a[:,:3,0]=p*c-q*d;a[:,:3,2]=q*c+p*d
 return a
