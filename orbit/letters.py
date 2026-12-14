import moderngl as gl
import numpy as np
from PIL import ImageFont,Image,ImageDraw
from engine import rgb,uniforms
vert="""#version 430
out vec2 uv;
uniform vec4 rect;
uniform float angle;
void main(){
 uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
 vec2 p=(uv-.5)*rect.zw;
 float a=cos(angle),b=sin(angle);
 p.x*=1.777778;
 p=mat2(a,b,-b,a)*p;
 p.x/=1.777778;
 gl_Position=vec4((p+rect.xy-.5)*vec2(2.,-2.),0.,1.);
}
"""
frag="""#version 430
in vec2 uv;
out vec4 frag;
uniform sampler2D im;
uniform vec3 color;
uniform float alpha,crop;
void main(){ if(any(lessThan(uv,vec2(0.)))||any(greaterThan(uv,vec2(crop,1.))))discard;
 float a=texture(im,uv).r;frag=vec4(color,a*alpha);}
"""
class Letters:
 def __init__(self,c):
  self.c=c;self.items={};self.p=c.program(vertex_shader=vert,fragment_shader=frag);self.vao=c.vertex_array(self.p,[])
 def make(self,text,font,weight,sp):
  key=(text,font,weight,sp)
  if key in self.items:return self.items[key]
  h=244 if len(text)<20 else 108
  if font=='box':
   im=Image.new('L',(64,64),255)
  else:
   f=ImageFont.truetype('tmp/'+font+'.ttf',h)
   if font in ['serif','sans']:
    f.set_variation_by_axes([int(a['maximum'] if a['name']==b'Optical size' else max(a['minimum'],min(a['maximum'],weight))) for a in f.get_variation_axes()])
   im=Image.new('L',(min(14000,int(f.getlength(text)+(len(text)*sp+2)*h)),int(h*2.24)),0)
   d=ImageDraw.Draw(im)
   if sp>.001:
    x=h*.46
    for letter in text:
     d.text((x,h*.24),letter,255,font=f);x+=f.getlength(letter)+sp*h
   else:d.text((int(h*.41),h*.24),text,255,font=f)
   box=im.getbbox();im=im.crop((box[0]-4,box[1]-4,box[2]+4,box[3]+4))
  tex=self.c.texture(im.size,1,im.tobytes(),alignment=1);tex.repeat_x=tex.repeat_y=False;tex.build_mipmaps()
  self.items[key]=(tex,im.width/im.height)
  return self.items[key]
 def put(self,text,x,y,width,font='mono',color='fff7ec',opacity=1.,spacing=.0,weight=520,angle=0.,align=.5,crop=1.,height=None,shadow=0.):
  if opacity<.002 or width<.0001:return
  tex,aspec=self.make(text,font,weight,spacing)
  tex.use(0);h=width*16/9/aspec if height is None else height
  cx=x+(.5-align)*width
  if shadow>.001:
   uniforms(self.p,im=0,rect=(cx+.0009,y+.0022,width,h),color=(.11,.055,.175),alpha=opacity*shadow,angle=angle,crop=crop)
   self.vao.render(vertices=3)
  uniforms(self.p,im=0,rect=(cx,y,width,h),color=rgb(color),alpha=opacity,angle=angle,crop=crop)
  self.vao.render(vertices=3)
 def draw(self,e):
  c=self.c;c.enable(gl.BLEND);c.blend_func=(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA)
  for args,kw in e.texts:self.put(*args,**kw)
  c.disable(gl.BLEND)
