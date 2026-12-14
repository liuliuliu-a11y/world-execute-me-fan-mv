from live_plan import *
from ions import Engine as Base
# Post effect on the composite, before the lyrics. Work at native resolution.
FX="""#version 430
uniform sampler2D scene;
uniform vec2 pivot;
uniform vec3 accent;
uniform float zoom,hit,push,ripple,clock,line,amount,flare,slash,black;
in vec2 uv;out vec4 color;
void main(){
 vec2 scale=vec2(1.777778,1.);
 vec2 shape=(uv-pivot)*scale;
 vec2 p=pivot+(uv-pivot)/zoom;
 float r=length(shape);
 float dist=(r-ripple)*40.;
 float ring=exp(-dist*dist*.35)*hit;
 p-=shape/scale*.015*ring;
 vec2 drift=normalize(shape+vec2(.0001))*vec2(.00035,.00065)*(ring*7.+push*2.8);
 vec3 result=texture(scene,p).rgb;
 if(hit+push>.001){
  result=vec3(texture(scene,p+drift).r,result.g,texture(scene,p-drift).b);
 }
 // the button launches a scan; the final sweep runs below the new image
 float stripe=abs(uv.y-line);
 float lens=abs((uv.x-.5)*1.3+(uv.y-.5)*.44-slash);
 result+=accent*(exp(-stripe*150.)+.14*exp(-stripe*15.))*amount;
 result+=accent*(ring*.45+.09*push);
 result+=flare*(accent+.27)*(.06/(.024+lens*lens*12.)+.21);
 result=mix(result,vec3(.002,.006,.017),black);
 color=vec4(result,1.);
}"""
def easeio(x):
 x=clamp(x);return (x*x*(3.-2.*x))
def down(t,target):return t>=(round(target*60.)-.1)/60.
def action(t):
 for s in plan:
  if s.start<=t<s.end:return s
 return None
class Engine(Base):
 def __init__(self,w,h,*args):
  super().__init__(w,h,*args)
  self.fbuf=self.out
  tex=self.ctx.texture((w,h),4)
  tex.repeat_x=tex.repeat_y=False
  self.stage=self.ctx.framebuffer([tex])
  self.prog=self.ctx.program(vertex_shader=QUAD,fragment_shader=FX)
  self.full=self.ctx.vertex_array(self.prog,[])
  self.bg=self.ctx.program(vertex_shader=QUAD,fragment_shader=Path("live_back.frag").read_text(encoding="utf8"))
  self.bgv=self.ctx.vertex_array(self.bg,[])
 def flush(self):
  if self.geom or self.lns or self.texts:self.layers.append((self.geom,self.lns,self.texts))
  self.geom=[];self.lns=[];self.texts=[]
 def drawtext(self):
  self.flush()
  for self.geom,self.lns,self.texts in self.layers:super().drawtext()
  if self.out is self.stage:
   self.out=self.fbuf;self.out.use()
   self.ctx.disable(gl.BLEND)
   self.stage.color_attachments[0].use(0)
   uniforms(self.prog,scene=0,clock=self.t,**self.fx)
   self.full.render(vertices=3)
 def draw(self,t):
  from live_edit import compose
  from live_show import release
  from ion_score import direct
  self.start(t);self.geom=[];self.layers=[]
  self.out=self.fbuf
  k=action(t)
  if k is not None:
   self.out=self.stage
   self.fx=dict(zoom=1.,pivot=(.5,.60),accent=rgb(k.accent),hit=0.,push=0.,ripple=-.25,line=-.1,amount=0.,flare=0.,slash=-.2,black=0.)
   j=plan.index(k)
   self.a=t-k.start;self.p=clamp(self.a/(k.end-k.start));self.cut=exp(-self.a*7.)
   self.enter=1.-ease(self.a/.28);self.exit=sm((t-k.end+.28)/.28)
   if down(t,k.drop):release(self,k,j)
   else:compose(self,k,j)
  else:direct(self)
  self.composite()
def poly(e,pts,c,a=1.):
 if a<=.001:return
 pts=np.array(pts,dtype='f')
 geo=np.empty((len(pts)-2,3,6),dtype='f')
 geo[:,0,:2]=pts[0];geo[:,1,:2]=pts[1:-1];geo[:,2,:2]=pts[2:]
 geo[:,:,2:]=[*rgb(c),a]
 e.geom.append(geo.reshape(-1,6))
def box(e,x,y,w,h,color,alpha=1.,r=0):
 if w<.05 or h<.05 or alpha<.002:return
 r=min(r,w*.5,h*.5)
 if r<.3:
  poly(e,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],color,alpha)
  return
 points=[]
 for j,(u,v) in enumerate([(x+w-r,y+r),(x+w-r,y+h-r),(x+r,y+h-r),(x+r,y+r)]):
  angles=np.linspace((j-1)*.5*pi,j*.5*pi,12)
  points.extend(np.vstack([u+r*np.cos(angles),v+r*np.sin(angles)]).T)
 poly(e,points,color,alpha)
def pointer(e,x,y,h=53.,angle=0.,alpha=1.):
 # Draw the pointer in two convex parts with an outline.
 if alpha<=.001:return
 def draw(c,size,offx,offy):
  def m(u,v):
   u*=h*size;v*=h*size
   return (x+offx+u*cos(angle)-v*sin(angle),y+offy+u*sin(angle)+v*cos(angle))
  poly(e,[m(0.,0.),m(.035,.91),m(.269,.67),m(.747,.63)],c,alpha)
  poly(e,[m(.157,.57),m(.373,1.046),m(.53,.974),m(.329,.52)],c,alpha)
 draw('030713',1.175,-h*.054,-h*.076)
 draw('ffffff',1.,0.,0.)
def play(e,x,y,sz,c,a=1.):
 poly(e,[(x-sz*.34,y-sz*.52),(x+sz*.52,y),(x-sz*.34,y+sz*.52)],c,a)
def ctext(e,text,x,y,sz,c=WHITE,a=1.,align=1):
 label_small(e,text,x,y,c,sz,a,align)
def pulse(t,interval=1.):
 return exp(-6.9*(((t-.218)/beat/interval)%1.))
def tint(c1,c2,fac):
 return tuple(mix(a,b,clamp(fac)) for a,b in zip(rgb(c1),rgb(c2)))
