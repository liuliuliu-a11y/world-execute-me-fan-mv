from live_core import *
from live_show import bg
from ion_score import tech,cardio,arctic
target=Path('tmp/covers')
target.mkdir(exist_ok=True)
e=Engine(2400,1350)
sheet=Image.new('RGB',(1152,648))
def begin(t):
 e.start(t);e.geom=[];e.layers=[];e.a=2.;e.p=.5;e.quiet=.0;e.cut=.0;e.out=e.fbuf
def export(n):
 e.sub.draw=lambda t:None
 e.composite()
 im=Image.frombytes('RGB',e.wh,e.out.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 im.save(target/f'P{n}.jpg',quality=95,subsampling=0,optimize=True)
def covers():
 begin(10.17)
 c=green;x,y=1419,525
 e.wash=(.0018,.0037,.011)
 e.maskzone=.513
 bg(e,0,'05bcf5','062294')
 e.flow(2,arctic,180000,(x,y),410,(1.12,1.0,.29),(.93,1.,.18),power=.94,d=1.9,z=.37)
 e.flow(31,ice,41000,(x,y),476,rot=(.95,.14,.44),shape=(5.,),power=.7,d=1.97)
 tech(e,x,y,465,green,.92,.77,.77,80)
 e.light(x,y,ice[1],.14,.16)
 e.label('M I L I',137,179,64,'b',green,.96,align=1,track=.15)
 e.label('world.',118,366,176,'b',WHITE,1.,align=1)
 e.label('execute(me);',128,581,135,'b',WHITE,1.,align=1)
 box(e,135,753,451,163,green,1.,20)
 play(e,223,835,68,'001920')
 e.label('RUN',404,835,80,'b','041a27',1.,track=.06)
 e.label('AI ANIMATION    /    FAN MV',135,973,26,'m',WHITE,1.,align=1)
 e.flush()
 pointer(e,493,856,111)
 export(1)
 begin(124.9)
 bg(e,4,'ff1937','0b82ff',.95)
 e.wash=(.005,.001,.004)
 cardio(e,960,438,338,'ff6551',1.,.70,'60ecff',22)
 e.label('me',394,418,88,'i','ff967a',.98)
 e.label('you',1517,418,83,'i','85efff',.99)
 e.label('world.execute(me);',960,872,144,'i','fff9e3',1.)
 e.label('MILI    /    UNOFFICIAL   FAN   MV',960,1011,24,'m',WHITE,.93,track=.17)
 export(2)
def rabbit():
 from engine import Engine as Original
 from vocal_score import scene
 g=Original(2400,1350,1.5,2048);g.begin(108.55);scene(g);g.render(False)
 pic=Image.frombytes('RGB',(2400,1350),g.out.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 pic.save(target/'P3.jpg',quality=96,subsampling=0,optimize=True)
 from score import scene as music_box
 g.begin(18.36)
 music_box(g)
 # Keep the character and the full title within the center 4:3 crop.
 from mesh import look
 offset=-.62*look(g.eye,g.focus,g.roll)[0,:3]
 g.eye=g.eye+offset;g.focus=g.focus+offset
 g.texts=[((text, .69+(x-.721)*.75, y, width*.71, *args), kw)
          for (text,x,y,width,*args),kw in g.texts]
 g.render(False)
 pic=Image.frombytes('RGB',(2400,1350),g.out.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 pic.save(target/'P4.jpg',quality=96,subsampling=0,optimize=True)
if __name__=='__main__':
 covers()
 rabbit()
 for j in range(4):
  fn=target/f'P{j+1}.jpg';im=Image.open(fn);print(j+1,im.size,fn.stat().st_size)
  sheet.paste(im.resize((576,324),Image.Resampling.LANCZOS),((j%2)*576,(j//2)*324))
 sheet.save('tmp/bili-covers.jpg',quality=95)

