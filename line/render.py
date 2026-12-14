import sys,argparse,subprocess as sp,time,os
from pathlib import Path
import moderngl as gl
import cv2,numpy as np
from sequence import *
from flight import Draft
cv2.setNumThreads(2)
def source(*files):return '\n'.join(Path(f+'.glsl').read_text('utf-8') for f in files)
def bind(program,**props):
 for name,x in props.items():
  if name in program: program[name].value=x
class Stage:
 def __init__(self,W,H):
  self.w=W; self.h=H; self.scale=H/1080
  ctx=self.ctx=gl.create_standalone_context(require=430)
  print(ctx.info['GL_RENDERER'],W,H,flush=True)
  def texture(w,h,data=None,c=4):
   item=ctx.texture((w,h),c,data=data,dtype='f1')
   item.repeat_x=item.repeat_y=False
   item.filter=gl.LINEAR,gl.LINEAR
   return item
  def fb(width,height,depth=False):
   return ctx.framebuffer([texture(width,height)],depth_attachment=ctx.depth_renderbuffer((width,height)) if depth else None)
  self.scenes=[fb(W,H,True),fb(W,H,True)]
  self.out=fb(W,H);self.yuv=fb(W//4,H*3//2)
  def screen(*fn):
   pr=ctx.program(vertex_shader=source('plane'),fragment_shader=source(*fn))
   return pr,ctx.vertex_array(pr,[])
  self.paint,self.paint_vao=screen('film','mechanical','mail','direct')
  self.end,self.end_vao=screen('finish')
  self.pack,self.pack_vao=screen('pack')
  bind(self.paint,art=0,ink=1,letters=2,receiver=3,postmark=4,specimens=5,px=self.scale)
  bind(self.end,layerA=0,layerB=1,lyric=2,voice=3,px=self.scale)
  bind(self.pack,base=0)
  self.model=ctx.program(vertex_shader=Path('solid.vert').read_text(),fragment_shader=Path('solid.frag').read_text())
  self.models=ctx.buffer(reserve=88600*28,dynamic=True)
  self.mesh=ctx.vertex_array(self.model,[(self.models,'3f 3f 1f','xyz','tint','side')])
  ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
  def imagefile(file):
   a=cv2.imread(str(file),cv2.IMREAD_UNCHANGED)
   return cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA if a.shape[2]==4 else cv2.COLOR_BGR2RGBA)
  def upload(path):
   a=imagefile(path)
   im=texture(a.shape[1],a.shape[0],a)
   im.build_mipmaps()
   im.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
   return im
  bglist=['call','answer','reply','strait','coast','storm','lost','break','gold','hangup']
  bulk=np.stack([imagefile('art/'+art+'.png') for art in bglist])
  self.art=ctx.texture_array((bulk.shape[2],bulk.shape[1],len(bglist)),4,bulk,dtype='f1')
  self.art.repeat_x=self.art.repeat_y=False; self.art.build_mipmaps()
  self.art.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
  self.noise=texture(1024,1024,np.random.default_rng(20261214).integers(0,256,(1024,1024),dtype='u1'),c=1)
  self.noise.repeat_x=self.noise.repeat_y=True
  self.stuff=[self.art,self.noise,upload('layers/words.png'),upload('layers/receiver.png'),upload('layers/post.png'),upload('art/specimens.png')]
  self.voice=upload('layers/dialogue.png')
  self.lyric=[upload('tmp/type/'+str(k)+'.png') for k in range(60)]
  self.postbuf=[ctx.buffer(reserve=W*H*3//2) for j in range(3)]
 def shoot(self,target,shot,T,B,bas,md,hi,vol,tick):
  d,l,f,a=shot
  target.use();target.clear()
  for j,im in enumerate(self.stuff):im.use(j)
  bind(self.paint,t=T,b=B,f=f,lo=bas,mid=md,hi=hi,vol=vol,tick=tick,seq=d,lens=l,cam=camera(d,l,f,B))
  self.paint_vao.render(vertices=3)
  body=Draft().draw(d,l,f,a,B,T,bas,hi)
  if body is not None:
   self.models.write(body)
   self.ctx.enable(gl.BLEND|gl.DEPTH_TEST)
   self.mesh.render(gl.TRIANGLES,vertices=len(body))
   self.ctx.disable(gl.BLEND|gl.DEPTH_TEST)
 def draw(self,i,pack=True):
  T=i/FPS;B=beat(T)
  bas,md,hi,vol=[float(amp[k][i]) for k in ('low','mid','hi','rms')]
  tick=exp(-6.*((B+.018)%1))
  sa,sb,m,transition=closest(B)
  self.shoot(self.scenes[0],sa,T,B,bas,md,hi,vol,tick)
  if sb:self.shoot(self.scenes[1],sb,T,B,bas,md,hi,vol,tick)
  self.out.use()
  self.scenes[0].color_attachments[0].use(0);self.scenes[1].color_attachments[0].use(1)
  n,speech=typecue(i,B)
  if n==0:speech=(0.,s(32.02,33.55,B)*s(41.74,40.46,B),0.,.79+.047*s(32,42,B))
  self.lyric[n].use(2);self.voice.use(3)
  say,opacity=dialogue(B)
  end=s(-.541,.009,B)*s(456.87,449.14,B)
  k=sa[0] if m<.5 else sb[0]
  light=1. if k in [13,14,15,38] else 0.
  bind(self.end,t=T,b=B,blend=m,transition=transition,printCue=speech,say=say,opacity=opacity,fade=end,lightType=light,beat=tick)
  self.end_vao.render(vertices=3)
  if pack:
   self.yuv.use();self.out.color_attachments[0].use(0)
   self.pack_vao.render(vertices=3)
 def still(self,i):
  self.draw(i,False)
  a=np.frombuffer(self.out.read(components=3),np.uint8).reshape(self.h,self.w,3)
  return cv2.cvtColor(a,cv2.COLOR_RGB2BGR)
 def film(self,start,stop,file,cq=18):
  args=['ffmpeg','-v','error','-nostdin','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',str(self.w)+'x'+str(self.h),'-framerate','60','-i','pipe:0']
  if start>0:args+=['-ss',str(start/60)]
  args+=['-i','../music/local.m4a','-map','0:v:0','-map','1:a:0','-map_metadata','-1']+([] if start==0 and stop==N else ['-t',str((stop-start)/60)])+['-c:v','h264_nvenc','-preset','p5','-rc','vbr','-b:v','0','-cq',str(cq),'-spatial-aq','1','-aq-strength','5','-g','120','-bf','3','-profile:v','high','-color_range','tv','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:a','copy','-video_track_timescale','60000','-movflags','+faststart','-metadata','title=world.execute(me); | Across the Sea','-metadata','artist=Mili','-metadata','comment=An unofficial non-commercial fan music video with AI-generated visuals and unofficial translations. Music and recording by Mili.',file]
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
      print('frames',min(stop-start,j-start+1),'of',stop-start,'time %.2fs   %.2f fps    remain %.2fs'%(dt,(j-start+1)/dt,dt*(stop-j-1)/(j-start+1)),flush=True)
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
