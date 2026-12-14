from vocal_lines import *
from engine import sm,ramp,clamp
# Fixed typographic baselines. Animated masks are composited after tone mapping.
vert="""#version 430
out vec2 uv;
uniform vec4 rect;
void main(){
 uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
 vec2 p=uv*rect.zw+rect.xy;
 gl_Position=vec4(p.x*2.-1.,1.-p.y*2.,0.,1.);
}
"""
frag="""#version 430
uniform sampler2D ink;
uniform float pos,alpha,tone,edge;
uniform int style;
in vec2 uv;
out vec4 color;
void main(){
 if(any(greaterThan(uv,vec2(1.0)))) discard;
 if(style==0){
    float opacity=smoothstep(0.,.64,uv.y)*.46+.091*uv.y;
    color=vec4(.016,.027,.094,opacity*alpha);
 }else{
    vec3 layer=texture(ink,uv).rgb;
    float glow=layer.b,fill=layer.r,outline=layer.g;
    float coverage=max(outline,glow*.924)*.956;
    float a=fill+coverage*(1.-fill);
    vec3 shadow=vec3(.025,.029,.074);
    vec3 base=style==1?vec3(.994,.99,.984):vec3(1.,1.,1.);
    vec3 high=mix(vec3(1.,.828,.389),vec3(.51,1.,.931),tone);
    float current=1.-smoothstep(pos-edge,pos+edge,uv.x);
    vec3 body=mix(base,high,current);
    vec3 rgb=mix(shadow,body,clamp(fill/max(a,.001),0.,1.));
    color=vec4(rgb,alpha*a);
 }
}
"""
@lru_cache(None)
def face(isCN,size):
 f=ImageFont.truetype(cjk_font() if isCN else 'tmp/sans.ttf',size)
 f.set_variation_by_axes([610 if isCN else 696])
 return f
def get_ink(text,cn):
 pad=50;h=178;size=101 if cn else 91
 f=face(cn,size)
 while f.getlength(text)>3096:size-=1;f=face(cn,size)
 width=int(math.ceil(f.getlength(text)))+2*pad
 im=Image.new('L',(width,h),0)
 edge=Image.new('L',(width,h),0)
 for mask,s in [(im,0),(edge,5 if cn else 5)]:
  ImageDraw.Draw(mask).text((pad,119 if not cn else 125),text,font=f,anchor='ls',fill=255,stroke_width=s,stroke_fill=255)
 shade=Image.new('L',(width,h),0);shade.paste(edge,(0,5));shade=shade.filter(ImageFilter.GaussianBlur(8))
 tex=Image.merge('RGB',(im,edge,shade))
 ws=[(pad+float(f.getlength(text[:i.start()])))/width for i in re.finditer(r'\S+',text)]
 ws.append((width-pad+1)/width)
 return tex,ws
class Overlay:
 def __init__(self,ctx):
  self.c=ctx;self.p=ctx.program(vertex_shader=vert,fragment_shader=frag);self.vao=ctx.vertex_array(self.p,[]);self.cache={}
  self.blank=ctx.texture((2,2),3,bytes(12))
 def phrase(self,s,cn):
  key=(s,cn)
  if key not in self.cache:
   tex,bounds=get_ink(s,cn)
   im=self.c.texture(tex.size,3,tex.tobytes(),alignment=1)
   im.repeat_x=im.repeat_y=False;im.build_mipmaps()
   self.cache[key]=im,bounds
   if len(self.cache)>14:self.cache.pop(next(iter(self.cache)))[0].release()
  return self.cache[key]
 def draw(self,t):
  line=current(t)
  if line is None or not line.en or not line.cn:return
  c=self.c;p=self.p
  c.enable_only(gl.BLEND);c.blend_func=(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA)
  self.blank.use(0)
  for lo,hi in [(0.,14.943),(29.25,133.399),(147.499,192.36),(205.49,206.695)]:
   if lo-.001<=t<hi:break
  vig=ramp(t,lo-.02,lo+.19)*ramp(t,hi,hi-.17)
  if line.i==0:vig=1.
  uniforms(p,rect=(0.,.716,1.,.284),ink=0,style=0,alpha=vig,tone=0.,edge=.003,pos=0.)
  self.vao.render(vertices=3)
  alpha=min(1.,(t-line.start)*23.+.35,(line.end-t)*25.+.31)
  if line.i in (7,64,90,91):alpha*=ramp(t,line.end,line.end-.156)
  if line.i==0:alpha=ramp(t,0.,.064)
  times=line.words+[line.finish]
  j=max(0,min(bisect.bisect_right(times,t)-1,len(times)-2))
  u=clamp((t-times[j])/max(.05,(times[j+1]-times[j])*.85))
  if line.i==71:u=sm(u*2.5)
  else:u=u*.56+.44*sm(u)
  for iscn,text in [(False,line.en),(True,line.cn)]:
   tex,positions=self.phrase(text,iscn)
   tex.use(0)
   w=tex.width/3840.;h=tex.height/2160.
   center=.913 if iscn else .849
   if iscn and (not (65<=line.i<=71) or len(times)!=len(positions)):pt=-.25
   else:
    assert len(times)==len(positions),(line.i,len(times),len(positions))
    pt=(1.-u)*positions[j]+u*positions[j+1]
   cool=float(52<=line.i<=64 or line.i in [88,89,90])
   uniforms(p,rect=(.5-w*.5,center-h*.5,w,h),style=(2 if iscn else 1),alpha=alpha,pos=pt,edge=11./tex.width,tone=cool)
   self.vao.render(vertices=3)
  c.disable(gl.BLEND)
