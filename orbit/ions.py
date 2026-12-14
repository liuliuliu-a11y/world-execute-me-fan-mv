from vocal_lines import *
from engine import rgb,sm,ease,clamp,mix,ramp,QUAD
from math import sin,cos,exp,pi,sqrt
import random
DURATION=212.35047619
def at(bar):return .218+bar*(240/130.)
F=np.load('tmp/features.npy')
def palette(s):return tuple(rgb(a) for a in s.split())
ice=palette('207dff 3ddaff dbfbff')
fire=palette('ff1143 ff5111 ffd377')
song=palette('ff4323 ffafa2 1ddfff')
nova=palette('5b37ff 18bdff e2ffea')
lilac=palette('4817f9 af45ff ff86dd')
magma=palette('ff182f ff0883 ffa367')
aqua=palette('106d90 01ffdd aaff8a')
gold=palette('ff6618 ffbc28 fffebe')
pearl=palette('759bff c7dfff fff4db')
dawn=palette('4125ef ff377f ffb338')
rose=palette('ff2510 fe0962 ce74ff')
acid=palette('37c866 e3ff2d fffbb3')
red=palette('af0013 ff1c07 ff794b')
sn=palette('ff380a ad44fe 17d9ff')
frost=palette('0951ff 06b4ee e7feff')
MIX="""#version 430
uniform sampler2D src;
uniform float up;
in vec2 uv;out vec4 color;
void main(){
 vec2 h=1./vec2(textureSize(src,0));
 vec3 c=texture(src,uv+vec2(1.,1.)*h*.70).rgb;
 c+=texture(src,uv+vec2(-1.,1.)*h*.70).rgb;
 c+=texture(src,uv+vec2(1.,-1.)*h*.70).rgb;
 c+=texture(src,uv+vec2(-1.,-1.)*h*.70).rgb;
 if(up>0.){
   c+=.55*texture(src,uv+vec2(1.81,.0)*h).rgb;
   c+=.55*texture(src,uv-vec2(1.81,.0)*h).rgb;
   c+=.55*texture(src,uv+vec2(.0,1.81)*h).rgb;
   c+=.55*texture(src,uv-vec2(.0,1.81)*h).rgb;
   c*=.119;
 }else c*=.25;
 color=vec4(c,0.);
}
"""
TYPE_V="""#version 430
uniform vec4 rect;
uniform float rot;
out vec2 tex;
void main(){
 vec2 uv=vec2(gl_VertexID%2,gl_VertexID/2);
 tex=uv;
 vec2 off=(uv-.5)*rect.zw;
 vec2 p=rect.xy+mat2(cos(rot),sin(rot),-sin(rot),cos(rot))*off;
 gl_Position=vec4(p.x/960.-1.,1.-p.y/540.,0.,1.);
}"""
TYPE_F="""#version 430
uniform sampler2D mask;
uniform vec3 tint;
uniform float opacity,crop,split,when;
in vec2 tex;out vec4 color;
void main(){
 vec2 uv=tex;
 float k=fract(sin(floor(tex.y*21.)+floor(when*20.))*3133.);
 uv.x+=split*.13*step(.69,k)*(k-.34);
 float f=texture(mask,uv).r;
 if(uv.x>crop||uv.x<.0) f=0.;
 color=vec4(tint,f*opacity);
}"""
LINES_V="""#version 430
in vec2 pos;in vec4 shade;out vec4 c;
void main(){gl_Position=vec4(pos.x/960.-1.,1.-pos.y/540.,0.,1.);c=shade;}
"""
LINES_F="""#version 430
in vec4 c;out vec4 color;void main(){color=c;}
"""
@lru_cache(70)
def font(f,s):
 ft=ImageFont.truetype('tmp/'+{'m':'mono','d':'display','i':'serif','s':'sans','b':'sans'}[f]+'.ttf',s)
 if f=='i':ft.set_variation_by_axes([540,88])
 if f in ['s','b']:ft.set_variation_by_axes([490 if f=='s' else 795])
 return ft
@lru_cache(95)
def raster(s,f,dh,track):
 if f=='c':
  ft=font('m',dh)
  im=Image.new('L',(round(ft.getlength('0')*len(s)),round(dh*1.42)))
  dr=ImageDraw.Draw(im)
  for j,c in enumerate(s):dr.text((j*ft.getlength('0'),round(dh*1.06)),c,font=ft,fill=255,anchor='ls')
  return im
 ft=font(f,dh)
 if track==0:
  x0,y0,x1,y1=ft.getbbox(s)
  im=Image.new('L',(x1-x0+10,y1-y0+12))
  ImageDraw.Draw(im).text((5-x0,5-y0),s,font=ft,fill=255)
 else:
  lengths=[ft.getlength(ch)+track*dh for ch in s]
  im=Image.new('L',(int(sum(lengths)+2*dh),int(dh*2.2)))
  dr=ImageDraw.Draw(im)
  x=dh*.5
  for ch,w in zip(s,lengths):dr.text((x,dh*.2),ch,font=ft,fill=255);x+=w
 return im.crop(im.getbbox())
def dims(text,f='m',dh=136,track=0):
 im=raster(text,f,dh,track)
 return im.width/im.height
class Engine:
 def __init__(self,w,h,*etc):
  from ion_overlay import Overlay
  c=self.ctx=gl.create_standalone_context(require=430)
  self.wh=w,h;self.vscale=w/1920.
  self.sub=Overlay(c)
  def target(w,h,dtype='f2'):
   tex=c.texture((w,h),4,dtype=dtype)
   tex.repeat_x=tex.repeat_y=False
   return c.framebuffer([tex])
  self.out=target(w,h,'f1')
  self.src=target(w,h)
  self.chain=[target(w>>n,h>>n) for n in range(1,8)]
  self.pr=c.program(vertex_shader=Path('ion.vert').read_text(encoding="utf8"),fragment_shader=Path('ion.frag').read_text(encoding="utf8"))
  self.va=c.vertex_array(self.pr,[])
  self.blur=c.program(vertex_shader=QUAD,fragment_shader=MIX)
  self.bva=c.vertex_array(self.blur,[])
  self.post=c.program(vertex_shader=QUAD,fragment_shader=Path('ion_post.frag').read_text(encoding="utf8"))
  self.pva=c.vertex_array(self.post,[])
  self.tx=c.program(vertex_shader=TYPE_V,fragment_shader=TYPE_F)
  self.tva=c.vertex_array(self.tx,[])
  ln=c.program(vertex_shader=LINES_V,fragment_shader=LINES_F)
  self.buf=c.buffer(reserve=11000000,dynamic=True)
  self.gva=c.vertex_array(ln,[(self.buf,'2f 4f','pos','shade')])
  arr=np.random.default_rng(4801).integers(0,256,(96,96,3),dtype=np.uint8)
  self.noise=c.texture((96,96),3,arr.tobytes())
  self.noise.build_mipmaps()
  self.clouds={};self.typecache={}
  self.empty=c.texture((1,1),3,bytes(3))
  self.empty.use(3)
  self.fac=1.
 def start(self,t):
  self.t=self.time=t
  j=min(F.shape[1]-1,round(t/F[0,1]))
  self.hit,self.low,self.mid,self.hi,self.vol=map(float,F[1:,j])
  self.beat=(t-.218)*130/60
  self.bp=self.beat%1
  self.pulse=exp(-5.3*self.bp)
  self.bar=self.beat/4
  self.wash=(.0016,.0028,.009)
  self.grade=0.;self.exposure=1.;self.fade=1.;self.maskzone=0.;self.graph=0.;self.console=0.
  self.fault=0.;self.beam=0.;self.star=0.
  self.fp=(.5,.59);self.fc=ice[1]
  self.quiet=float(current(t)!=None)
  self.src.use();self.src.clear()
  self.ctx.enable_only(gl.BLEND)
  self.ctx.blend_func=(gl.ONE,gl.ONE)
  self.texts=[];self.lns=[]
 def light(self,x,y,pal,beam=0.,star=0.):
  self.fp=(x/1920,1.-y/1080);self.fc=rgb(pal)
  self.beam=beam;self.star=star
 def cloud(self,s,f,n,track=0):
  key=(s,f,n,track)
  if key not in self.clouds:
   im=raster(s,f,445 if f!='m' else 294,track)
   idx=np.flatnonzero(np.array(im).ravel()>100)
   count=math.ceil(n/512)*512
   rng=np.random.default_rng(72)
   a=rng.choice(idx,count)
   x=(a%im.width+rng.random(count)-im.width*.5)/(im.width*.5)
   y=-(a//im.width+rng.random(count)-im.height*.5)/(im.width*.5)
   coords=np.stack([x,y,x*0],axis=-1).astype('f')
   tex=self.ctx.texture((512,count//512),3,coords.tobytes(),dtype='f4')
   tex.filter=(gl.NEAREST,gl.NEAREST)
   self.clouds[key]=tex
   if len(self.clouds)>10:self.clouds.pop(next(iter(self.clouds))).release()
  self.clouds[key].use(3)
 def flow(self,k,pal=ice,n=110000,loc=(960,444),size=352,rot=(0.,0.,0.),shape=(),v=1.,tm=None,seed=19,sc=0.,spin=0.,power=1.,d=1.35,trail=.016,kind=0,z=.55,age=None,ph=None):
  if power<.003 or size<.1 or n<1:return
  t=self.t if tm is None else tm
  n=int(n*self.fac) if k!=26 else int(n)
  if n<1:return
  form=tuple(shape)+(0.,)*(4-len(shape))
  uniforms(self.pr,A=pal[0],B=pal[1],C=pal[2],rot=rot,origin=(loc[0],1080-loc[1]),shape=form,audio=(self.hit,self.low,self.mid,self.hi),
    tick=t*v,age=self.a if age is None else age,phase=self.p if ph is None else ph,scale=size,diam=d,power=power*(.265 if k!=0 else .59),
    scatter=sc,spin=spin,shutter=trail*max(.24,abs(v)),seed=seed,zfocus=z,mode=k,kind=kind,total=n,cloud=3)
  self.va.render(gl.TRIANGLE_STRIP,vertices=4,instances=n)
 def words(self,s,f='d',w=1100,pal=ice,n=99000,form=(0.,1.,0.),track=0,**kw):
  self.cloud(s,f,n,track);self.flow(26,pal,n,shape=form,size=w*.5,**kw)
 def label(self,s,x,y,h,f='m',col='f5f5ff',alpha=1.,track=0.,align=0,crop=1.,angle=0.,split=0.,w=None):
  if alpha<=.005 or crop<=0.:return
  dh=472 if h==0 else 108 if h<36 else 196 if h<88 else 472 if h<250 else 754
  self.texts.append((s,f,dh,track,x,y,w,h,angle,alpha,col,crop,align,split))
 def line(self,x,y,X,Y,col='f5faff',a=1.,width=1.):
  if a<.01:return
  dx=X-x;dy=Y-y
  s=width*.5/max(.001,sqrt(dx*dx+dy*dy));c=(*rgb(col),a)
  m=-s*dy;n=s*dx
  self.lns.extend([(u,v,*c) for u,v in ((x+m,y+n),(x-m,y-n),(X+m,Y+n),(X+m,Y+n),(x-m,y-n),(X-m,Y-n))])
 def ring(self,x,y,r,col,a=.6,width=1.,start=0.,end=pi*2,steps=190):
  if a<.01 or abs(end-start)<.001:return
  theta=np.linspace(start,end,steps)
  co=np.stack([np.cos(theta),np.sin(theta)],axis=1)
  q=np.empty((steps,2,6),dtype='f')
  q[:,:,:2]=co[:,None,:]*np.array([r-width*.5,r+width*.5])[None,:,None]+[x,y]
  q[:,:,2:]=[*rgb(col),a];idx=np.array([[0,1,2,2,1,3]])+np.arange(steps-1)[:,None]*2
  self.geom.append(q.reshape(-1,6)[idx].reshape(-1,6))
 def drawtext(self):
  c=self.ctx;c.enable_only(gl.BLEND);c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
  if self.lns:self.geom.append(np.asarray(self.lns,dtype='f'))
  if self.geom:
   data=np.concatenate(self.geom,axis=0)
   self.buf.write(data.tobytes())
   self.gva.render(vertices=len(data))
  for s,f,dh,track,x,y,w,h,angle,alpha,col,crop,align,split in self.texts:
   key=(s,f,dh,track)
   if key not in self.typecache:
    im=raster(*key)
    tex=c.texture(im.size,1,im.tobytes())
    tex.repeat_x=tex.repeat_y=False;tex.build_mipmaps()
    self.typecache[key]=tex
    if len(self.typecache)>88:self.typecache.pop(next(iter(self.typecache))).release()
   tex=self.typecache[key];tex.use(0)
   if w==None:w=tex.width/tex.height*h
   if h==0:h=w*tex.height/tex.width
   uniforms(self.tx,rect=(x+align*w*.5,y,w,h),rot=angle,tint=rgb(col),opacity=alpha,crop=crop,mask=0,split=split,when=self.t)
   self.tva.render(gl.TRIANGLE_STRIP,vertices=4)
 def composite(self):
  c=self.ctx;c.disable(gl.BLEND)
  src=self.src
  self.blur['up'].value=0.
  for t in self.chain:
   t.use();src.color_attachments[0].use(0);self.bva.render(vertices=3);src=t
  c.enable_only(gl.BLEND)
  c.blend_func=(gl.ONE,gl.ONE)
  self.blur['up'].value=1.
  for t in reversed(self.chain[:-1]):
   t.use();src.color_attachments[0].use(0);self.bva.render(vertices=3);src=t
  self.out.use();c.disable(gl.BLEND)
  self.src.color_attachments[0].use(0);src.color_attachments[0].use(1);self.noise.use(2)
  uniforms(self.post,field=0,glow=1,noiseTex=2,wash=self.wash,flarecol=self.fc,time=self.t,fault=self.fault,flare=self.beam,lum=self.exposure,star=self.star,fade=self.fade,fp=self.fp,grade=self.grade,quiet=self.quiet,maskzone=self.maskzone,graph=self.graph,console=self.console)
  self.pva.render(vertices=3)
  self.drawtext()
  self.sub.draw(self.t)
 def draw(self,t):
  from ion_score import direct
  self.start(t);self.geom=[]
  direct(self)
  self.composite()
 def still(self,t):
  self.draw(t)
  return Image.frombytes('RGB',self.wh,self.out.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
