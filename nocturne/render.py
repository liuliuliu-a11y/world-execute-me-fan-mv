import sys, argparse, subprocess as sp, os, time, json
from pathlib import Path
import moderngl as gl
import cv2, numpy as np
from score import *
from cat import drawing
cv2.setNumThreads(2)

def source(*files):return '\n'.join(Path(f+'.glsl').read_text('utf-8') for f in files)
def bind(program,**props):
 for name,x in props.items(): program[name].value=x

class Stage:
 def __init__(self,W,H):
  self.w=W; self.h=H; self.scale=H/1080
  ctx=self.ctx=gl.create_standalone_context(require=430)
  print(ctx.info['GL_RENDERER'],W,H,flush=True)
  ctx.enable(gl.PROGRAM_POINT_SIZE)
  def make_texture(w,h,data=None,c=4,dtype='f1'):
   item=ctx.texture((w,h),c,data=data,dtype=dtype)
   item.repeat_x=item.repeat_y=False
   item.filter=gl.LINEAR,gl.LINEAR
   return item
  def fb(width,height,dtype='f2'):
   return ctx.framebuffer([make_texture(width,height,dtype=dtype)])
  self.light=fb(W,H)
  self.small=[(fb(W//n,H//n),fb(W//n,H//n)) for n in [2,8,32]]
  self.out=fb(W,H,'f1'); self.yuv=fb(W//4,H*3//2,'f1')
  def plane(fn):
   pr=ctx.program(vertex_shader=source('plane'),fragment_shader=source(fn))
   return pr,ctx.vertex_array(pr,[])
  self.blur,self.blur_vao=plane('blur')
  self.end,self.end_vao=plane('lens')
  self.pack,self.pack_vao=plane('pack')
  bind(self.end,field=0,blur1=1,blur2=2,blur3=3,randomMap=4,words=5,scene=6)
  bind(self.pack,base=0);bind(self.blur,base=0)
  self.pts=ctx.program(vertex_shader=source('base','equations','garden','night','points'),fragment_shader=Path('points.frag').read_text())
  rng=np.random.default_rng(61927)
  self.count=347000
  self.air=16900
  self.total=self.count+self.air+23400
  data=np.concatenate([rng.random((self.total,8),dtype=np.float32),rng.standard_normal((self.total,4),dtype=np.float32),drawing(rng,self.total)],axis=1)
  self.cloud=ctx.buffer(data)
  self.points=ctx.vertex_array(self.pts,[(self.cloud,'4f 4f 4f 4f','ra','rb','rn','portrait')])
  ctx.blend_func=gl.ONE,gl.ONE
  self.noise=make_texture(1024,1024,rng.integers(0,256,(1024,1024),dtype='u1'),c=1)
  self.noise.repeat_x=self.noise.repeat_y=True
  self.track=make_texture(97,2,c=3,dtype='f4')
  bind(self.pts,count=self.count,back=self.air,px=self.scale,path=7)
  def upload(path):
   raw=cv2.imread(str(path),cv2.IMREAD_UNCHANGED)
   a=cv2.cvtColor(raw,cv2.COLOR_BGRA2RGBA if raw.shape[2]==4 else cv2.COLOR_BGR2RGBA)
   im=make_texture(a.shape[1],a.shape[0],a)
   im.build_mipmaps()
   im.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
   return im
  self.title=upload('tmp/type/0.png')
  self.lyric=[self.title]+[upload('tmp/type/'+str(k)+'.png') for k in range(1,len(cues)+1)]
  self.art=[upload(p) for p in ['joy.png','../art/eye.png','release.png']]
  self.postbuf=[ctx.buffer(reserve=W*H*3//2) for j in range(3)]
 def draw(self,i,pack=True):
  t=i/FPS;b=beat(t)
  st=stars(i,b)
  def sw(x,y,e=1.):return window(x,y,b,e)
  bas,mid,hi=[float(amp[k][i]) for k in ['low','mid','hi']]
  punch=exp(-5.8*((b+.03)%1))
  shots,progress,m,strength,framing=geometry(b)
  red=s(279,315,b)*s(385.,380.,b)*(.88+.11*sw(318,379,2.))
  dark=sw(252,269,3.5)
  ends=s(-.59,.33,b)*s(455.65,447.,b)
  nightfall=(.81+.16*mid-.55*dark+.27*sw(31,64,3.))*(1.-.48*s(441,447,b))*s(-.67,3.8,b)
  warm=.14+.48*sw(123,198,2.)+.33*sw(380,444,4.)
  pool=max(sw(21,54,3.),sw(195,206,1.8),sw(249,272,3.),sw(430,459,2.))
  skyline=-.46+.13*sw(251,271,4.)+.19*sw(430,459,3.)
  flare=sum(pulse(b-e,3.6)*gain for e,gain in [(32,.42),(48,.095),(64,.127),(128,.37),(144,.55),(160,.13),(184,.136),(208,.11),(224,.17),(240,.092),(272,.068),(288,.29),(320,.22),(350,.046),(352,.16),(368,.27),(384,.42),(400,.175),(416,.65),(420,.72),(432,.23),(446,.21)])
  if 319.9<b<344.:flare+=.036*pulse((b+.1)%2-.1,4.)
  if 384.<b<416.:
   bump=sum(.12*pulse((t-x-j*.231)*2.16,6.) for x in [180.433,184.133,187.817,191.517] for j in range(3))
   flare+=bump; framing=(*framing[:2],framing[2]+bump*.56)
  n,speech=typecue(i,b)
  art=0;cel=(0.,1.,0.,0.)
  if 141<b<155:
   f=s(143.,152.,b);cel=(s(141.65,145.07,b)*s(153.05,150.78,b),1.136-.131*f,.0,.0)
  elif 365<b<379:
   art=1;f=s(367.,376.,b);cel=(s(366.72,369.5,b)*s(376.84,374.,b),1.02+.36*f,.0,.0)
  elif 417<b<435:
   art=2;f=s(419.,432.,b);cel=(s(416.95,421.84,b)*s(433.08,430.31,b),1.104-.098*f,.004*(1-f),-.019*(1.-f))
  if art!=1 and cel[0]>.0:
   x,y=[(-.015,-.33),None,(-1.137,.548)][art]
   st[1,0,0]=(x-cel[2]*3.55556)*cel[1]
   st[1,0,1]=(y+cel[3]*2.)*cel[1]
  self.track.write(st)
  self.track.use(7)
  shared=dict(t=t,b=b,bas=bas,hi=hi,punch=punch,red=red,ends=ends,nightfall=nightfall)
  bind(self.pts,**shared,mid=mid,shots=shots,progress=progress,xfade=m,strength=strength,framing=framing,sweep=s(288.,316.,b)*4.+s(348.,368.,b)*1.5,twins=(1.-.986*cel[0])*(1.-.87*sw(246,270,5.)))
  self.light.use();self.light.clear()
  self.ctx.enable(gl.BLEND)
  self.points.render(gl.POINTS,vertices=self.total)
  self.ctx.disable(gl.BLEND)
  prev=self.light
  for k,(a,z) in enumerate(self.small):
   for base,tgt,direction in [(prev,a,(1.06/a.width,.0)),(a,z,(.0,1.41/z.height))]:
    tgt.use();base.color_attachments[0].use(0)
    bind(self.blur,delta=direction)
    self.blur_vao.render(vertices=3)
   prev=z
  for j,buff in enumerate([self.light]+[b[1] for b in self.small]):buff.color_attachments[0].use(j)
  self.noise.use(4);self.lyric[n].use(5);self.art[art].use(6)
  self.out.use()
  bind(self.end,**shared,blue=tuple(st[0,0]),amber=tuple(st[1,0]),printCue=speech,cel=cel,masking=1.,warm=warm,pool=pool,flare=flare,sunrise=sw(200,208,.95),skyline=skyline)
  self.end_vao.render(vertices=3)
  if pack:
   self.yuv.use()
   self.out.color_attachments[0].use(0)
   self.pack_vao.render(vertices=3)
 def still(self,i):
  self.draw(i,False)
  a=np.frombuffer(self.out.read(components=3),np.uint8).reshape(self.h,self.w,3)
  return cv2.cvtColor(a,cv2.COLOR_RGB2BGR)
 def film(self,start,stop,file,cq=18):
  args=['ffmpeg','-v','error','-nostdin','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',str(self.w)+'x'+str(self.h),'-framerate','60','-i','pipe:0']
  if start>0:args+=['-ss',str(start/60)]
  args+=['-i','../music/local.m4a','-map','0:v:0','-map','1:a:0','-map_metadata','-1']+([] if start==0 and stop==N else ['-t',str((stop-start)/60)])+['-c:v','h264_nvenc','-preset','p5','-rc','vbr','-b:v','0','-cq',str(cq),'-spatial-aq','1','-aq-strength','5','-g','120','-bf','3','-profile:v','high','-color_range','tv','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:a','copy','-video_track_timescale','60000','-movflags','+faststart','-metadata','title=world.execute(me); | Binary Stars','-metadata','artist=Mili','-metadata','comment=An unofficial non-commercial fan music video with AI-generated visuals and unofficial translations. Music and recording by Mili.',file]
  tm=time.perf_counter()
  with sp.Popen(args,stdin=sp.PIPE,bufsize=0) as proc:
   try:
    for j in range(start,stop+2):
     if j<stop:
      self.draw(j)
      self.yuv.read_into(self.postbuf[j%3],components=4,alignment=1)
     if j>=start+2:
      raw=self.postbuf[(j-2)%3].read()
      if proc.stdin.write(raw)!=len(raw):raise RuntimeError('short pipe')
     if (j-start+1)%240==0 or j==stop+1 or j==start+59:
      dt=time.perf_counter()-tm
      print('frames',j-start+1,'of',stop-start,'time %.2fs   %.2f fps    remain %.2fs'%(dt,(j-start+1)/dt,dt*(stop-j-1)/(j-start+1)),flush=True)
   finally:
    proc.stdin.close()
   if proc.wait()!=0:raise RuntimeError('encode failed')
if __name__=='__main__':
 ap=argparse.ArgumentParser()
 ap.add_argument('--width',type=int,default=1920)
 ap.add_argument('--select',type=str)
 ap.add_argument('--file',default='out/master.mp4')
 ap.add_argument('--begin',type=int,default=0);ap.add_argument('--stop',type=int,default=N);ap.add_argument('--cq',type=int,default=18)
 opt=ap.parse_args()
 stage=Stage(opt.width,opt.width*9//16)
 if opt.select:
  for z in opt.select.split(','):
   frame=int(z[1:]) if z[0]=='f' else at(float(z))
   a=stage.still(frame)
   if not cv2.imwrite('tmp/probes/'+z+'.jpg',a,[1,96]): raise OSError('Cannot write preview '+z)
 else:stage.film(opt.begin,opt.stop,opt.file,opt.cq)
