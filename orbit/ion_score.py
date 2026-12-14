from ions import *
from script_ink import *
from ion_intro import console_boot
# The score is in seconds on the mastered file. Times not associated with a lyric are beat cues.
ix={l.i:l.start for l in lines}
ix.update({-1:14.943,-2:at(10),-3:at(12),-4:at(14),-5:133.399,-6:at(74),-7:at(76),-8:at(78),-9:192.36,-10:at(106),-11:at(108),-12:at(110),-13:206.695})
events=sorted((t,i) for i,t in ix.items())
marks=[k[0] for k in events]+[DURATION]
sapphire='79dfff';blush='ff785b';amber='ffc760';lily='e4edff';gray='a1aecc';mint='63f9b3';mauve='e7a1ff'
fc=palette('ff1a12 ff3424 ff8963')
bl=palette('0435ff 267bff 3adaff')
shadow=palette('4301f7 1177d8 11acff')
arctic=palette('123cb4 0987ee 00ffda')
cherry=palette('ab0027 ff1458 ff5851')
ultra=palette('3d06de 8834fe 00ecff')
def direct(e):
 t=e.t
 j=bisect.bisect_right(marks,t)-1
 st,i=events[j];end=marks[j+1]
 e.a=t-st;e.p=clamp(e.a/(end-st))
 e.i=i;e.cut=exp(-e.a*7.);e.enter=1.-ease(e.a/min(.42,(end-st)*.52));e.exit=1.-ramp(t,end,end-min(.29,(end-st)*.27))
 e.load=sm(e.p/.55)
 e.tick=exp(-abs(e.bp-.025)*6.)
 e.density=1.
 if t<ix[8]:boot(e)
 elif t<ix[24]:mathchapter(e)
 elif t<ix[32]:lift(e)
 elif t<ix[48]:change(e)
 elif t<ix[-5]:lost(e)
 elif t<ix[65]:outage(e)
 elif t<ix[75]:execute(e)
 elif t<ix[-9]:last(e)
 else:coda(e)
def dust(e,pal=pearl,n=3400,power=.22,loc=(960,480),size=354):
 e.flow(0,pal,n,loc,size,power=power,v=.43,z=1.2,d=1.61,trail=.0)
def cross(e,x,y,c,a=.7,h=8):
 e.line(x-h,y,x+h,y,c,a,1.35)
 e.line(x,y-h,x,y+h,c,a,1.35)
def tech(e,x,y,r,c,amt=1.,alpha=.62,deg=0,n=48):
 for j in range(n):
  a=j/n*2*pi+deg
  l=21. if j%(n//4)==0 else 13. if j%4==0 else 6.
  u,v=cos(a),sin(a)
  e.line(x+r*u,y+r*v,x+(r+l)*u,y+(r+l)*v,c,(1. if j/n<amt else .22)*alpha,1.55 if j%4==0 else 1.0)
def code(e,cmd,arg,ret=None,col=sapphire,x=145,y=398,w=522,op=None,speed=1.,h=42):
 # live left-aligned command; all the measurements use the same monospace
 p=e.p if op is None else op
 b=ramp(p,.001,.49/speed);s=e.t
 c=cmd+'('+arg+');'
 length=dims(c,'m',196)*h
 width=min(w,length)
 reveal=clamp((p+.04)*3.5*speed)
 alpha=1.-.88*sm((p-.897)/.103)
 a=width/len(c)
 e.label(c,x,y,min(h,h*w/length),'m',lily,alpha,crop=reveal,align=1,w=width,split=.55*e.fault)
 if reveal<.997:
  X=x+width*reveal
  e.line(X+3,y-23,X+3,y+21,col,alpha,5)
 # progress is tied to the shader, not the machine's actual GPU time
 for k in range(30):
  ww=(w-90)/30;u=x+k*ww
  e.line(u,y+69,u+ww*.76,y+69,col,alpha*(.87 if k/30<b else .19),9)
 e.label('%03d%%'%round(100*b),x+w,y+69,17,'m',col,.93*alpha,align=-1)
 if ret:
  e.label(ret,x,y+139,19,'m',col,alpha*.94,crop=ramp(p,.31,.59),align=1,track=.078)
def note(e,s,x=960,y=116,h=23,c=lily,opacity=.95,p=None,style='m',track=.13):
 if p is None:p=e.p
 cp=clamp((p+.01)*3.2)
 e.label(s,x,y,h,style,c,opacity*(1.-.87*sm((p-.89)/.11)),crop=cp,track=track)
def fill(e,s,f,w,pal,xy=(960,441),n=96000,alpha=1.,tr=0,arrival=None,decay=None,tilt=0,z=.45,sc=0.,kind=0,d=1.44):
 p=e.p
 a=clamp(.012+3.4*p) if arrival is None else arrival
 b=1.34*sm((p-.758)/.242) if decay is None else decay
 e.words(s,f,w,pal,n,(b,a,.37),tr,loc=xy,rot=(.06*sin(e.a*1.74),.07*cos(e.a*1.74),tilt),power=alpha,trail=.011,z=z,sc=sc,kind=kind,d=d)
def sparks(e,pal,amount=1.,loc=(960,428),sz=395,n=14000,speed=.45):
 e.flow(16,pal,n,loc,sz,rot=(.17*e.t,.05*e.t,.1*e.a),shape=(speed,.57,.15),power=amount*.36,kind=0,trail=.038,d=1.7,z=.97)
def flash(e,x,y,col,f=.44,s=.18):
 e.light(x,y,col,e.cut*f,s*(.69+.31*e.pulse))
def boot(e):
 i=e.i;t=e.t;a=e.a;p=e.p;H=e.hit;B=e.pulse
 loc=1293,425
 if i in range(6):console_boot(e,tech);return
 dust(e,n=640 if i>=0 else 1650,power=.12)
 if i==6:
  e.flow(2,nova,162000,(960,419),303+28*p,(.44+a*.66,.47,.29),(1.,1.,.17),sc=1.26*e.enter,power=.98)
  e.flow(31,ice,26200,(960,419),401,(.38*t,.4,.83),(5,),v=1.35,power=.68)
  note(e,'new World( );',x=285,y=421,h=32,c=lily)
  e.label('{',1495+42*e.enter,419,134,'i',sapphire,.82)
  e.label('}',1648-42*e.enter,419,134,'i',sapphire,.82)
  flash(e,960,420,ice[0],.28,.03)
 elif i==7:
  m=sm(p*1.3);loc=(960,420+110*m)
  e.flow(2,nova,114000,loc,329+1080*m,(1.5+.57*a,.47,.29),(1.,1.,.17),sc=m*1.86,power=1.-m)
  e.flow(6,arctic,118000,loc,564-232*m,(.12*sin(t),0.,a*.63),(.21+.48*m,.41*(1.-m),.55),power=(.41+.72*p)*m,trail=.064,d=1.65,z=.37)
  note(e,'world.start( );',x=960,y=420+110*m,h=49,c='ffffff')
  e.light(*loc,ice[1],.27*e.exit+.082*B,.03)
 elif i in [-1,-2]:
  q=(t-ix[-1])/(ix[-3]-ix[-1])
  a=t-ix[-1]
  e.wash=(.0012,.0024,.010)
  # camera dives into the title
  e.flow(6,sn,87000,(960,533),604+578*sm(q*1.8),(0.,.0,.32*a),(.24,.23,.36),power=.64*(1.-sm(q*2.5))+.16,trail=.05,z=.32)
  e.flow(5,ultra,126000,(960,546),708+221*q,rot=(0.,.0,.094*t),shape=(.60,.67,-.27,5.),power=.46,sc=.36+.09*H,d=1.01,trail=.008)
  sparks(e,song,.4,(960,520),427)
  # particle imprint with a high contrast italic key plate
  prog=sm(q/.22);lost=sm((q-.78)/.22)
  w=1535+128*q
  fill(e,'world.execute(me);','i',w,song,(960,544),123000,alpha=.58,arrival=prog,decay=lost*1.33,d=1.53,sc=lost*.36)
  al=sm((q-.113)/.12)*(1.-sm((q-.761)/.101))
  e.label('world.execute(me);',960,544,160,'i','fff5de',al,crop=ease((q-.14)/.154),w=w)
  e.label('M I L I',960,291,27,'b',lily,.95*al,track=.26)
  e.label('U N O F F I C I A L     /     F A N    M V',960,804,16,'m',sapphire,al,track=.062)
  e.light(960,541,ice[0],.54*exp(-a*5)+.12*lost,.0)
 elif i==-3:
  loc=(960,514)
  q=e.load
  # two names come out of the rotating title on opposite helices
  e.flow(23,sn,135000,loc,344+31*sin(pi*p),(.25*sin(a),.15,.0),(1.14+.26*q,.3*sin(4.*p)),v=.82,sc=.96*e.enter+.36*e.exit,power=.72)
  e.label('me',960-(344+31*sin(pi*p))*(1.14+.26*q),514+(344+31*sin(pi*p))*.3*sin(4.*p),108,'i','ffbaa0',q*(1.-e.exit))
  e.label('you',960+(344+31*sin(pi*p))*(1.14+.26*q),514-(344+31*sin(pi*p))*.3*sin(4.*p),108,'i','87eeff',q*(1.-e.exit))
  note(e,'world.add(me, you);',y=946,h=24,c=lily)
  e.light(960,510,lilac[0],.12+.08*B,0.)
 elif i==-4:
  e.flow(7,song,129000,(960,519),409+87*sm(p),(.37*sin(t),.18,.27*sin(t*1.26)),(4.4,.91+.075*B,0.,.38),sc=.85*e.enter+.94*e.exit,power=.77,d=1.58)
  e.flow(11,ultra,56000,(960,514),435,(.03,.24,.27*sin(t*1.26)),power=.38)
  sparks(e,sn,.42,sz=555)
  e.light(960,514,song[2],.09+.068*B,.048)

def axes(e,x,y,rx,ry,c='87adc6',a=.74):
 arrow(e,x-rx,y,x+rx,y,c,a,1.42,12);arrow(e,x,y+ry,x,y-ry,c,a,1.42,12)
 for j in range(1,int(rx/54.)):
  for side in (-1,1):e.line(x+side*j*54,y-6,x+side*j*54,y+6,c,a,1.46)
 for j in range(1,int(ry/54.)):
  for side in (-1,1):e.line(x-6,y+side*j*54,x+6,y+side*j*54,c,a,1.46)
def mathchapter(e):
 t=e.t;a=e.a;i=e.i;p=e.p
 x=1380;y=428
 e.graph=.71
 if 8<=i<=11:
  rows=[(ix[8],ix[8]+.77,'let me = points(64);'),(ix[9],ix[9]+.67,'me.dimensions = 3;'),(ix[9]+.86,ix[9]+1.57,'you.add(me.axes);'),(ix[10],ix[10]+.68,'me = circle(r);'),(ix[11],ix[11]+.94,'you.length = 2*PI*r;')]
  editor(e,'03  /  geometry.math',rows,size=40,cy=411,w=666)
  if i<10:
   q=sm((t-ix[9]-.23)*1.04)
   reveal=sm((t-ix[8]-.19)*1.03)
   uv=np.array([[r,j,k] for k in range(4) for j in range(4) for r in range(4)])-1.5
   ang=.29*q+(t-ix[9])*q*.47
   M=np.array([[cos(ang),sin(ang)*.45*q], [0,1.-.19*q],[-sin(ang)*q,.55*q*cos(ang)]])
   flat=np.stack([np.arange(64)%8-3.5,np.arange(64)//8-3.5],axis=-1)*72.
   coords=((uv@M)*125.)*q+flat*(1.-q)+[x,y]
   for num,(u,c,name) in enumerate(zip(M,[RED,CY,MINT],'xyz')):
    b=np.array([x,y])+u*338
    if q>.01:
     arrow(e,x,y,*b,c,q,2.6)
     label_small(e,name,*(b+u*25),c,28,q)
   for j in sorted(range(4),reverse=True):
    idx=np.arange(64)
    block=coords[(idx//16==j)&(idx<round(64*reveal))]
    disks(e,block,8.7-j*1.31+e.pulse*1.37,[CY,MINT,GOLD,LAV][j],.92)
   if i==8:
    for j in range(8):
     bent(e,coords[8*j:8*j+8],CY,.41,1.3,reveal)
   else:
    for m in range(16):
     bent(e,coords[m::16],LAV,.42*q,1.8)
    if p>.55:
     label_small(e,'[ x, y, z ]',x,764,WHITE,27,sm((p-.55)*4))
   e.light(x,y,ice[1],.025,.0)
  else:
   q=sm((t-ix[10]-.26)/.96)
   v=sm((t-ix[11]-.19)/1.47)
   r=241+4*e.low
   axes(e,x,y,407,342,a=.46)
   b=np.arange(64)*2.*pi/64.+t*.21
   orig=np.stack([np.arange(64)%8-3.5,np.arange(64)//8-3.5],axis=-1)*64.
   coords=(1.-q)*orig+q*r*np.stack([np.cos(b),np.sin(b)],axis=-1)+np.array([x,y])
   disks(e,coords,5.-q*1.7,CY,.86)
   circle(e,x,y,r,CY,.86,2.25,q,0.)
   theta=-.53+v*pi*2.
   pos=x+r*cos(theta),y+r*sin(theta)
   e.line(x,y,*pos,GOLD,.89*q,3.)
   dot(e,*pos,9,GOLD,q)
   label_small(e,'r',x+.53*r*cos(theta),y+.53*r*sin(theta)-18,GOLD,32,q)
   circle(e,x,y,r+16,GOLD,.98,5.,v,-.53)
   if i==11:
    e.line(x-280,y+315,x+v*560-280,y+315,GOLD,.84,3.)
    label_small(e,'C = 2'+'π'+'r',x,y+361,GOLD,33,v)
 elif i<14:
  rows=[(ix[12],ix[12]+.66,'f(x) = sin(x);'),(ix[12]+.71,ix[13]-.04,'draw(f);'),(ix[13],ix[13]+.69,'slope = cos(x);'),(ix[13]+.8,ix[13]+1.52,'tangent(f, x, slope);')]
  editor(e,'04  /  calculus.math',rows,cy=395,w=667,size=39)
  axes(e,x,y,425,310)
  q=sm((t-ix[12]-.52)/1.22)
  z=sm((t-ix[13]-.38)/.54)
  u=np.linspace(-2.3*pi,2.3*pi,440)
  path=np.stack([x+u*54,y-163*np.sin(u)],axis=1)
  bent(e,path,CY,.97,4.,q)
  j=(t-ix[13])*2.57-2.54
  xx=x+j*54;yy=y-163*sin(j)
  ll=205;angle=math.atan(-163/54*cos(j));dx=ll*cos(angle);dy=ll*sin(angle)
  e.line(xx-dx*z,yy-dy*z,xx+dx*z,yy+dy*z,GOLD,z,3.6)
  circle(e,xx,yy,20,GOLD,z*.43,1.6)
  dot(e,xx,yy,9,GOLD,z)
  label_small(e,'sin(x)',x+209,y+233,CY,30,q)
  if z>.37:label_small(e,'dy / dx',xx+37,yy-37,GOLD,28,z,1)
  if i==12:dot(e,*path[round(q*(len(path)-1))],8,CY,.83)
 elif i<16:
  e.graph=.36
  # single curve grows into a moving ribbon in negative space
  g=(t-ix[14])/(ix[16]-ix[14]);rot=.21-.42*g
  b=np.linspace(0,2*pi,405)
  for j in range(24):
   y0=j/23.
   rad=1.-y0*.35
   X=627*np.cos(b)*rad
   Y=255*np.sin(2*b+.18*y0*sin(3.*t))*rad+98*(y0-.5)*np.sin(b+t*2.)
   u=X*cos(rot)+Y*sin(rot)
   v=Y*cos(rot)-X*sin(rot)
   path=np.stack([960+u,414+v],axis=1)
   bent(e,path,CY if j<12 else LAV,.79-.42*y0,2.4 if j==0 else 1.42,sm(g*4.72-y0*.53))
  z=(t-ix[14])*2.44
  rr=1.-.55*sm((g-.55)/.4)
  X=627*cos(z)*rr;Y=255*sin(2*z)*rr
  dot(e,960+X*cos(rot)+Y*sin(rot),414+Y*cos(rot)-X*sin(rot),11,RED,.98)
  if i==14:runline(e,'while (true) { }',p*2.76,y=787,size=40)
  else:runline(e,'limit(me) = you;',p*2.58,y=787,size=42)
 elif i<18:
  rows=[(ix[16],ix[16]+.71,'me.current = "AC";'),(ix[17],ix[17]+.72,'me.current = "DC";'),(ix[17]+.75,ix[17]+1.26,'switchOn();')]
  editor(e,'05  /  current.sys',rows,cy=382,w=635,size=43)
  axes(e,x,y,402,295,a=.6)
  q=sm((t-ix[17]-.44)*1.62)
  X=np.linspace(-378,378,450)
  for j in range(16):
   Y=139*np.sin(X*.029-t*5.+j*.11)*(1.-q)-q*95
   bent(e,np.stack([x+X,y+Y],axis=-1),CY if j>0 or q<.45 else GOLD,.14 if j else 1.,1.5 if j else 5.,ease((t-ix[16])*.98))
  label_small(e,'AC',x-310,y-252,CY,56,.98-.77*q)
  arrow(e,x-240,y-249,x-164,y-249,WHITE,.6,2.)
  label_small(e,'DC',x-96,y-252,GOLD,56,.21+.77*q)
  for j in range(14):
   r=((j/14.+t*.37)%1.-.5)*756
   dot(e,x+r,y+139*sin(r*.029-t*5.)*(1-q)-q*95,7,GOLD,.85)
 elif i==18:
  e.graph=.58
  q=sm((p-.21)/.58)
  hh=346*(1.-q)+8
  e.flow(10,arctic,47000,(960,423),320,(0.,.12,.0),(1.2,.54,0.),power=.89,d=1.69)
  rect(e,0,0,1920,426-hh,'060a15')
  rect(e,0,426+hh,1920,654-hh,'060a15')
  e.line(0,426-hh,1920,426-hh,CY,.8,1.5)
  e.line(0,426+hh,1920,426+hh,CY,.8,1.5)
  runline(e,'view.enabled = false;',p*2.46,y=173,size=42)
 elif i==19:
  e.graph=.0
  c=960+112*sin(a*4.2);y=427+54*cos(a*4.2)
  b=np.linspace(0.,pi*2,194)
  for j in range(40):
   v=(j/40.+t*.65)%1.
   r=44+927*v*v
   shift=t*4.7+v*13.
   rr=r*(1.+.088*np.cos(b*3.+shift))
   co=51*v*cos(shift);si=51*v*sin(shift)
   bent(e,np.stack([c+co+rr*np.cos(b),y+si+rr*np.sin(b)],axis=-1),[CY,LAV,WHITE,CY][j%4],.27+.61*v,1.8+v*7)
  e.fault=.39*e.pulse
  e.light(c,y,ice[0],.16,.29)
 elif i<=21:
  editor(e,'06  /  time.sys',[(ix[20],ix[20]+.79,'clock.seek("AD");'),(ix[21],ix[21]+.65,'clock.reverse();'),(ix[21]+.77,ix[21]+1.48,'clock.seek("BC");')],size=43,cy=374,w=642)
  q=sm((t-ix[21]-.36)/1.13)
  shift=(t-ix[20])*1.66-q*pi*5.4
  for j in range(3):
   circle(e,x,y,272+16*j,GOLD,.56-j*.1,1.2,sm((t-ix[20])*1.425-j*.07))
  for j in range(60):
   aa=j/60*2.*pi
   co,si=cos(aa),sin(aa)
   r=242 if j%5 else 218
   e.line(x+r*co,y+r*si,x+257*co,y+257*si,GOLD,.88,1.55 if j%5 else 4.6)
   if j%5==0:label_small(e,'%02d'%(((j//5+2)%12)+1),x+189*co,y+189*si,lily,26)
  for r,aa,c,w in [(162,shift,RED,3.),(109,.30*shift-2,CY,6.)]:
   arrow(e,x,y,x+r*cos(aa),y+r*sin(aa),c,.959,w,19.)
  dot(e,x,y,9,WHITE);label_small(e,'A.D.' if q<.5 else 'B.C.',x,y+363,GOLD,34)
 elif i<=23:
  e.graph=.18
  q=(t-ix[22])/(ix[24]-ix[22]);m=sm(q*1.57)
  for sign,c,name in [(-1,RED,'me'),(1,CY,'you')]:
   xx=960+sign*437*(1.-m)
   for j in range(15):
    r=212+j*6.+98*m*sin(j*.34+t*2.36+sign)
    b=np.linspace(0,pi*2,222)
    u=r*np.cos(b);v=r*np.sin(b)*(.92-.32*m*np.cos(b*2.+t+j*.26))
    ang=sign*(1.-j/15.)*t*.25
    bent(e,np.stack([xx+cos(ang)*u-sin(ang)*v,426+sin(ang)*u+cos(ang)*v],axis=-1),c,.57,1.76)
   e.label(name,xx,420,94,'i',c,1.-m)
  if m>.77:
   e.label('one',960,423,106,'i','fff6e2',sm((m-.77)/.23))
   e.light(960,426,sn[1],.12*e.pulse,.0)
  runline(e,'merge(me, you);',q*3.,y=798,size=32,alpha=1.-e.exit*.54)
def wavefield(e,q,cols,top=425,sz=1.,count=37,style=0):
 u=np.linspace(-1.,1.,505)
 for j in range(count):
  v=j/(count-1.)
  phase=q*2.+v*2.6
  env=.54+.3*np.cos(5.*u+phase)+.27*np.sin(8.*u-phase)
  if style==0:
   x=960+1100*u
   y=top+sz*(161*(v-.5)+244*np.sin(u*4.7+phase)*env+55*np.sin(u*8.-q+v))
  elif style==1:
   angle=u*pi;rad=sz*(226+46*np.cos(angle*5.+q*2.)+62*np.cos(angle*3.+v*4.-q)+v*103.)
   x=960+rad*np.cos(angle);y=top+rad*np.sin(angle)
  else:
   x=960+1100*u;y=top+sz*(v-.5)*434*env+sz*125*np.sin(4.*u+v*2.+q)
  bent(e,np.stack([x,y],axis=1),cols[int(v*(len(cols)-.01))],.27+.47*v,1.66 if j%7 else 3.)
def lift(e):
 t=e.t;i=e.i;p=e.p;B=e.pulse
 if i in (24,26):
  e.graph=.18
  wavefield(e,t,[CY,LAV,RED] if i==24 else [MINT,CY,LAV],sz=1.54,count=32,style=0 if i==24 else 2)
  # Store the two refrains on their own staves
  runline(e,'if (me.can()) {' if i==24 else '  return true;',p*2.14,y=144,size=68)
  e.light(960,438,sn[1 if i==24 else 2],.095*B,.0)
 elif i==25:
  sparks(e,sn,.67,sz=465,n=22000)
  e.flow(14,sn,122000,(960,425),305+64*sm(p),(.18+t*.22,.19+.42*p,.26*t),(2.,3.,1.6),power=.83+.31*B,sc=.49*e.enter+.28*e.exit,v=1.47)
  e.light(960,424,sn[2],.12*B,.03)
 elif i==27:
  wavefield(e,t,[GOLD,RED,LAV],sz=.99+.065*B,count=29,style=1)
  e.label('only',960,423,124+8*B,'i',WHITE,ease(p*5))
  runline(e,'satisfy(you);',p*2.46,y=814,size=32)
 elif i in (28,29):
  e.graph=.62
  e.wash=(.0053,.001,.005)
  rows=[(ix[28],ix[28]+.7,'if (you.happy) {'),(ix[28]+.8,ix[29]+.22,'  world.execute(me);'),(ix[29]+.26,ix[29]+.47,'}')]
  q=sm((t-ix[29]-.16)/1.18)
  editor(e,'07  /  promise.sys',rows,cy=369,w=665,size=41,load=(ix[29]+.06,ix[29]+1.37,'running'))
  for j in range(7):
   v=j/7.;frac=sm((t-ix[28])*.91-v*.35)
   circle(e,1380,419,194+j*17,GOLD if j%2 else RED,.82-v*.54,1.87,frac*(.6+.28*v),(-1)**j*t+j*.89)
  tech(e,1380,419,329,RED,q,.64,-pi*.5,64)
  e.label('me',1380,415,99,'i','ffe4bc',.95)
  if i==29:
   e.flow(16,fc,37000,(1380,419),279,shape=(.54,.72,0.),power=q*.51,trail=.045)
   e.light(1380,419,fire[0],.14*q,0.)
 else:
  e.graph=.07;e.console=.27
  k=(t-ix[30])/(ix[32]-ix[30]);zoom=sm(k)
  for j in range(27):
   v=(j/27.+t*.27)%1.
   r=162+(1340+200*zoom)*v**3
   u=np.array([[-1,-1],[1,-1],[1,1],[-1,1],[-1,-1]])*r
   ang=(v**1.4)*(1.14+2.2*zoom)+.48*t
   path=u@np.array([[cos(ang),sin(ang)],[-sin(ang),cos(ang)]])+[960,416]
   bent(e,path,[LAV,CY,LAV,RED][j%4],.66*sm(v*5.5),1.35+4.*v)
  runline(e,'while (true)',k*3.6,y=418,size=36)
  e.fault=.18*e.pulse+.19*e.exit

def garden(e,stage,m):
 # two colour plates generated from the same program, with different data
 x,y=1360,422;t=e.t
 c=('#b975ff' if stage==0 else '#ff503b');sec=('#6833b9' if stage==0 else '#af1a2c')
 e.graph=.0;e.console=.84
 q=sm(m*4.)
 rows=[(ix[32+stage*2],ix[32+stage*2]+.79,'me.load("'+['eggplant','tomato'][stage]+'");'),
       (ix[32+stage*2]+.86,ix[32+stage*2]+1.42,'me.grow();'),
       (ix[33+stage*2],ix[33+stage*2]+.79,'let gift = '+['nutrients','antioxidants'][stage]+';'),
       (ix[33+stage*2]+.81,ix[33+stage*2]+1.58,'you.receive(gift);')]
 editor(e,'08  /  garden.sys',rows,size=38,cy=367,w=661)
 label_small(e,'/  0'+str(stage+1),140,598,c,31,.91,1)
 loading(e,271,524,526,sm((m-.19)*2.45),'growing...',c,.88,'harvested')
 if stage==0:
  # polished aubergine drop, wire contours and star-shaped calyx
  b=np.linspace(0,pi*2,254)
  X=203*np.cos(b)*(1.+.37*np.sin(b))-54*np.sin(2*b)
  Y=286*np.sin(b)
  a=.42+.08*sin(t*2.)
  for j in range(39):
   s=(1.-j/40.)*q
   path=np.stack([x+(X*cos(a)-Y*sin(a))*s-39.*(1.-s),y+(X*sin(a)+Y*cos(a))*s+39.*(1.-s)],axis=1)
   bent(e,path,c if j%3 else sec,.93-.54*j/39.,1.88 if j%5 else 4.3)
  for j in range(5):
   k=2.18+j*.64
   u=np.linspace(0.,1.,43)
   X=117*cos(k)*u+u*.5*49;Y=112*sin(k)*u+24*np.sin(u*pi)
   bent(e,np.stack([x+118*q+X*q,y-216*q-Y*q],axis=1),MINT,.91,6.8,sm(m*4.-.11))
  e.light(x-29,y+69,lilac[1],.028+.302*e.pulse,.0)
 else:
  rr=289*q
  for j in range(9):circle(e,x,y,rr*(.87+j*.018),c,.91-.046*j,2.67)
  b=np.linspace(.02,pi*2-.02,147)
  for j in range(6):
   theta=pi*j/3.+.31*t
   for jj in range(13):
    frac=1.-jj/17.
    X=(.514+.32*np.cos(b)*frac)*rr;Y=rr*.245*np.sin(b)*frac
    path=np.stack([x+X*cos(theta)-Y*sin(theta),y+Y*cos(theta)+X*sin(theta)],axis=1)
    bent(e,path,c if jj<9 else GOLD,.72,2.34)
   for a in range(5):
    ang=theta+.19*cos(a)+.05;dd=rr*(.59+.143*sin(a))
    dot(e,x+dd*cos(ang),y+dd*sin(ang),6.6*q,GOLD,.94)
  e.light(x,y,fire[0],.076+.19*e.pulse,.0)
 if m>.45:
  for j in range(7):
   g=clamp((m-.45)*3.09-j*.091)
   xx=x-(.25+g*.78)*320;yy=y+(j-3)*34+79*sin(g*pi)
   dot(e,xx,yy,(8+2*e.pulse)*sin(g*pi),GOLD,.92)
   circle(e,xx,yy,13*sin(g*pi),c,.73,1.4)
def change(e):
 t=e.t;i=e.i;a=e.a;p=e.p;B=e.pulse
 if i<36:
  group=int(i>=34);m=(t-ix[32+2*group])/(ix[34+2*group]-ix[32+2*group])
  garden(e,group,m)
 elif i<38:
  q=(t-ix[36])/(ix[38]-ix[36])
  e.graph=.55
  runline(e,'me.load("tabby");' if i==36 else 'me.purr(you);',p*2.16,y=161,size=52)
  n=129;j=np.arange(n)
  rr=np.abs(np.sin(7.*j*.099-t*4.2))*np.abs(np.cos(j*.045+t*1.9))*(.52+.48*np.sin(.99*j+t*1.57))
  height=10+(.42+.29*e.low+.3*e.hit)*rr*287*sm(q*5)
  for ix0,h0 in enumerate(height):
   x=170+ix0*12.36;col=GOLD if (ix0//9)%3 else RED
   e.line(x,478-h0,x,478+h0,col,.87,6.8)
  e.label('p u r r',960,753,65+5*B,'i',GOLD,sm((q-.42)/.17))
  e.light(395+q*1080,477,fire[1],.132,.09)
 elif i<40:
  e.wash=(.006,.003,.0004)
  q=(t-ix[38])/(ix[40]-ix[38])
  for j in range(6):
   circle(e,960,416,226+j*21,GOLD,.61-j*.045,1.4,.72+.24*cos(j*2.),(1-2*(j%2))*t*.58)
  for j in range(112):
   ang=2*pi*j/112.+.14*t
   rr=381-17*sin(7*ang+2.7*t)+B*18*cos(14*ang+3.*t)
   e.line(960+344*cos(ang),416+344*sin(ang),960+rr*cos(ang),416+rr*sin(ang),GOLD,.7,1.57)
  e.label('1' if i==38 else 'you',960,419,137+14*e.cut,'i','ffda8a' if i==38 else CY,ease(p*6))
  if i==38:runline(e,'const GOD = 1;',p*2.38,y=801,size=36)
  else:runline(e,'assert(you.exists());',p*2.58,y=801,size=38)
  e.light(960,414,gold[1],.058+B*.141,.01)
 elif i<46:
  group=(i-40)//2;q=(t-ix[40+group*2])/(ix[42+group*2]-ix[40+group*2])
  lhs,rhs=[('F','M'),('AM','PM'),('S','M')][group]
  code1,code2=['me.gender','world.time','me.role'][group],['gender','time','role'][group]
  e.graph=.27;e.console=1.
  # switch state and repaint the same interface
  ph=sm((q-.4)/.299)
  left,right=[(LAV,MINT),(GOLD,CY),(RED,CY)][group]
  x=960;y=432
  runline(e,code1+'.switch();',min(1.,q*2.89),y=129,size=49)
  L=348
  for j in range(9):
   r=158+j*7
   c=left if j/8>ph else right
   z=np.linspace(-pi/2,pi/2,88)
   X=np.concatenate([L+r*np.cos(z),-L-r*np.cos(z)])
   Y=np.concatenate([r*np.sin(z),-r*np.sin(z)])
   arr=np.stack([x+X,y+Y],axis=1)
   bent(e,np.vstack([arr,arr[0]]),c,.27+.69*(1.-j/9),2.26,sm(q*5.3-j*.04))
  for j,(s,cc) in enumerate([(lhs,left),(rhs,right)]):
   xx=x+(j*2-1)*L
   h=126 if group!=1 else 86
   e.label(s,xx,y,h,'d',cc,(.18+.8*(ph if j else 1-ph))*sm(q*6.3))
  xp=x+L*(2*ph-1)
  circle(e,xp,y,132,left,.99*(1-ph),6.1)
  circle(e,xp,y,132,right,.99*ph,6.1)
  dot(e,xp,y,118,left,.13*(1-ph));dot(e,xp,y,118,right,.13*ph)
  e.light(xp,y,[lilac,gold,fire][group][1] if ph<.5 else ice[1],.08+sin(ph*pi)*.35,.0)
  runline(e,'> '+code2+' = "'+(lhs if ph<.5 else rhs)+'"',q*3.,y=763,size=40)
 else:
  e.graph=.0
  q=(t-ix[46])/(ix[48]-ix[46])
  e.flow(15,ultra,105000,(960,420),343+119*q,(t*.61,.54*t,.4*e.a),(.58+.64*q,.9),v=.87,power=.85+.33*B,d=1.5,sc=.22*e.exit)
  e.flow(31,sn,29000,(960,420),309+59*q,(.63*t,.57,.3*t),(8.,),power=.54,d=1.38)
  e.light(960,418,lilac[0],.132+.14*B,.0)
  if i==47:
   e.label('trance',960,412,128+26*B,'i',WHITE,ease(a*4.)*(1.-e.exit))
   e.fault=.31*B

def cardio(e,x,y,r,col,frac=1.,crack=0.,color2=None,loops=15,opacity=1.,pulse=.04):
 # the knot is split down the mathematical y-axis
 b=np.linspace(0.,pi,302)
 for j in range(loops):
  v=j/loops;rad=r*(1.-.74*v**1.51)*(1.+pulse*e.pulse)
  X=rad*np.sin(b)**3;Y=-rad*(13*np.cos(b)-5*np.cos(2*b)-2*np.cos(3*b)-np.cos(4*b)+2.)/16
  for sign in (-1,1):
   dx=sign*crack*(r*.42+v*r*.23);dy=crack*(v**2*r*.26-sign*36)
   points=np.stack([x+sign*X+dx+crack*Y*.21*sign,y+Y+dy],axis=-1)
   bent(e,points,col if sign<0 or color2==None else color2,opacity*(.94-v*.65),3.68 if j==0 else 1.74,clamp(frac*1.43-.43*v))
def lost(e):
 t=e.t;i=e.i;p=e.p;a=e.a
 x=1375;y=424
 if i<=51:
  q=(t-ix[48])/(ix[52]-ix[48])
  e.graph=.27
  if i<50:
   wavefield(e,t*1.56,[CY,MINT,LAV],sz=.69+.53*e.hit,count=35,style=0)
   runline(e,'if (me.canFeel(you)) {',q*3.28,y=149,size=54)
   if i==49:
    u=np.linspace(-1,1,810)
    hh=np.sin(u*33.+t*6.2)*np.cos(13.*u+t*6.)*207*e.vol*np.exp(-u*u*5.)
    bent(e,np.stack([960+942*u,484+hh],axis=1),WHITE,.92,3.48)
    e.light(960,473,ice[0],.112+.34*e.hit,.034)
  else:
   finish=sm((q-.46)/.42)
   e.wash=(.002,.004,.009)
   for j in range(28):
    leg=1 if j%2 else -1
    dx=leg*369*(1.-finish);v=j/28.
    circle(e,960+dx,y,214+115*v,RED if leg<0 else CY,.33+.27*finish,1.55,1.-.44*(1.-finish),-pi/2+leg*t*(.86+v))
   e.label('me',960-369*(1.-finish),y,94,'i',RED,1.-finish)
   e.label('you',960+369*(1.-finish),y,94,'i',CY,1.-finish)
   cardio(e,960,y,148,GOLD,sm((finish-.56)/.44),loops=9)
   runline(e,'me.complete();',clamp((q-.46)*3.43),y=795,size=40)
   e.light(960,y,song[1],.13*finish,.0)
 elif i<=57:
  hits=[111.234,112.375,113.268,114.181,115.019,115.902]
  m=bisect.bisect_right(hits,t);a=t-hits[m-1] if m>0 else t-ix[52]
  e.console=1.;e.graph=.25 if m<6 else .12*(1.-sm(a/.58))
  e.fault=exp(-a*8.4)*(.52 if m>0 else .07)
  silence=sm((t-hits[-1]-.28)*1.54)
  e.wash=(.0021,.0023,.0054)
  if m<6:
   runline(e,'world.remove(you);',clamp((t-ix[52])/.83),y=105,size=48,cursor=True)
  else:runline(e,'> null',sm(a/.42),y=108,size=46,c=RED,alpha=1.-silence)
  # On each "left" the corresponding copy of you breaks up, leaving a vacant slot.
  for j,hit in enumerate(hits):
   b=t-hit;f=sm(b/.67);x=355+242*j
   if b<.67:
    e.label('you',x+79*f,294-25*f,72,'i',CY,(1-sm(b/.203))*.91,split=.89*f)
    if b>=0:
     fill(e,'you','i',199,ice,(x,294),6200,alpha=1.46*(1.-f),arrival=1.,decay=f*1.53,sc=f*1.49,d=1.88,kind=2)
   e.line(x-93,384,x+93,384,CY,(.8-.61*f)*(1.-silence),2.)
  n=round(6-m)
  label_small(e,'connections = '+str(n),960,449,CY if n else RED,27,(1.-silence)*.94)
  e.label('me',960,625-153*silence,130-51*silence,'i',RED,.94)
  if m<6:
   e.light(355+m*242,313,ice[0],.115,.022)
  else:
   e.light(960,621-148*silence,fire[0],.029*(1-silence),.0)
 elif i<=61:
  rows=[(ix[58],ix[58]+.80,'if (me.canForget()) {'),(ix[59],ix[59]+.84,'  erase(fragments);'),(ix[60],ix[60]+.85,'  repair(me.heart);'),(ix[61],ix[61]+.24,'}'),(ix[61]+.51,ix[61]+1.36,'// repair failed')]
  e.graph=.48
  editor(e,'09  /  memory.sys',rows,size=39,cy=363,w=653)
  if i<60:
   u=sm((t-ix[59]-.37)/1.38)
   for j in range(160):
    c=j%16;r=j//16
    dx=x+(c-7.5)*42;dy=y+(r-4.5)*42
    ran=(j*.77531)%1.
    rr=sm((u-j/260.-.14*ran)*4.)
    h=(13.+sin(t*3.+j)*4.)*(1.-rr)
    rect(e,dx-h+rr*123,dy-h-rr*143,h*2,h*2,[LAV,CY,RED,GOLD][j%4],(.45+.45*ran)*(1.-rr))
   loading(e,x-318,714,636,u,'deleting...',RED,.95,'empty')
  else:
   crack=sm((t-ix[61]-.32)*1.61)
   cardio(e,x,y,299,RED,sm((t-ix[60])*.886),crack,CY,20)
   loading(e,133,610,646,sm((t-ix[60])*.52),'repairing...',MINT,.91,'failed',crack>.48)
   if crack>.01:
    e.fault=sin(crack*pi)*.48
    e.flow(25,cherry,42000,(x,y),290,shape=(crack,),sc=crack*.58,power=.62*sin(crack*pi),kind=2,d=2.36)
    e.light(x,y,fire[0],sin(crack*pi)*.36,.0)
 elif i==62:
  e.wash=(.009,.0004,.001);e.graph=.14
  gap=69+98*sm(p)
  for j in range(15):
   v=j/15.
   R=243+v*91+13*cos(t*3.+v*6.)
   circle(e,960-gap,411,R,RED,.74-v*.49,2.7,.49,.51*pi)
   circle(e,960+gap,411,R,CY,.74-v*.49,2.7,.49,-.49*pi)
  runline(e,'you.challenge(GOD);',p*2.43,y=420,size=53)
  e.fault=.2*e.pulse
 elif i<=64:
  e.console=1.;e.graph=.34;e.wash=(.013,.0002,.0004)
  rows=[(ix[63],ix[63]+.47,'try {'),(ix[63]+.54,ix[63]+1.38,'  world.run(args);'),(ix[63]+1.43,ix[64]+.01,'} catch (error) {'),(ix[64]+.08,ix[64]+.87,'  throw error;'),(ix[64]+.87,ix[64]+1.,'}')]
  editor(e,'10  /  exception.sys',rows,size=39,cy=374,w=665,dim=.72)
  err=sm((t-ix[64]+.025)/.53)
  for d in (-1,1):
   for j in range(11):
    v=j/10.;dx=154*(1.-v*.18)
    cp=1.-.84*err
    xx=x-dx;yy=y-d*dx+41*v
    e.line(xx,yy,xx+2*dx*err,yy+2*d*dx*err,RED,err*(1.-v*.64),3.)
  tech(e,x,y,308,RED if i==64 else GOLD,clamp((t-ix[63])/2.45),.74,t*.42,80)
  if i==63:
   e.label('args',x,y,80,'i',GOLD,ease(a*4))
   circle(e,x,y,259,GOLD,.75,3.,.77*p,-pi*.5)
  else:
   e.fault=.62*e.cut+.24*e.pulse
   e.light(x,y,red[1],.164+.11*e.pulse,0.)
   runline(e,'IllegalArgumentException',p*2.33,x=x,y=780,size=35,c=RED)
   loading(e,135,640,655,1.,'error',RED,1.,'runtime error',True)
def outage(e):
 i=e.i;p=e.p;a=e.a;t=e.t
 if i==-5:
  e.wash=(.008,.0003,.001)
  e.graph=.26;e.console=1.
  # the error message grows into a crash
  full=sm((p-.18)/.67)
  for j in range(9):
   y=125+97*j
   xx=135+36*((j*7)%6)
   if j==4:continue
   typeon(e,'error  /  IllegalArgumentException',xx,y,clamp(p*4.-abs(j-4)*.58),40,.6*sm(p*4.-abs(j-4)*.51)*(1.-e.exit),False,RED)
  e.label('ERROR',960,519,145+115*full,'d',RED,.98*(1.-.84*e.exit),split=.56*e.pulse)
  e.fault=.16+.78*e.pulse+.62*e.exit
  e.light(960,512,red[0],.14+.2*e.pulse,0.)
 elif i==-6:
  e.wash=(.006,.0001,.0004)
  e.flow(27,cherry,74500,(960,523),347,rot=(0.,0.,.23*sm(p)),shape=(sm((p-.39)/.56),),power=1.21*(1.-.88*e.exit),sc=.31*e.enter,d=1.57,kind=2)
  e.light(960,516,red[1],.045+.54*e.exit,.14*e.exit)
  e.fault=.29*e.pulse+.12
  runline(e,'system.halt();',p*3.,y=513,size=71,alpha=1.-sm((p-.49)/.25))
 elif i==-7:
  e.graph=.27;e.console=1.;e.wash=(.0004,.002,.0032)
  rows=[(.04,.71,'> last exit: 1'),(.87,1.54,'> world.restore(me);'),(1.72,2.22,'> find(you);'),(2.36,2.77,'> null')]
  for j,(lo,hi,s) in enumerate(rows):
   if a>=lo:typeon(e,s,394,289+j*105,clamp((a-lo)/(hi-lo)),52,(1.-e.exit)*(.96 if j==3 or j==1 else .68),j==3 or a<hi,RED if j==3 else None)
  if a>.91:loading(e,397,758,1117,sm((a-1.)/2.42),'restoring...',MINT,1.-e.exit,'restored')
 elif i==-8:
  e.graph=.18
  # preview the loop as code before the downbeat
  elapsed=t-ix[-8]
  rows=[(0.,.89,'for (let i = 0; i < 12; i++) {'),(.98,2.04,'  world.execute(me);'),(2.07,2.23,'}')]
  for j,(lo,hi,s) in enumerate(rows):
   if a>=lo:typeon(e,s,330,339+j*112,clamp((a-lo)/(hi-lo)),63,(1.-e.exit)*.97,a<hi)
  if a>1.94:loading(e,331,745,1258,sm((a-1.94)/(ix[65]-ix[-8]-2.07)),'compiling...',RED,1.-.41*e.exit,'running')
  e.light(960,534,red[0],e.exit*.33,.0)
  e.fault=.54*e.exit

retries=[147.534,148.44,149.29,150.12,151.16,151.99,152.99,153.91,154.91,155.77,156.71,157.61,158.758]
counting=[158.758,159.233,159.683,160.103,160.489,160.929,161.41]
def output_symbol(e,idx,x,y,r,a,p,c):
 # individual plots at successive loop iterations
 t=e.t
 if idx==0:
  for j in range(9):
   v=j/9.;rr=(.68+.32*v)*r
   e.ring(x,y,rr,c,1.-v*.57,2.8,-pi*.34,-pi*.34+5.27*p)
  e.line(x,y-.28*r,x,y-r*p,WHITE,p,11)
 elif idx==1:
  for j in range(17):
   s=(1.-j*.049)*r*.79;v=j*.102+p*.9
   q=np.array([[-s,-s],[s,-s],[s,s],[-s,s],[-s,-s]])
   bent(e,q@np.array([[cos(v),sin(v)],[-sin(v),cos(v)]])+[x,y],c,.9-j*.028,2.36,p)
 elif idx==2:
  for j in range(21):
   b=np.linspace(0,2*pi,158);theta=j/21.*pi+a*1.3
   X=np.cos(b)*r;Y=np.sin(b)*r*.31
   bent(e,np.stack([x+X*cos(theta)+Y*sin(theta),y+Y*cos(theta)-X*sin(theta)],axis=-1),c,.71,1.89,p)
 elif idx==3:
  b=np.linspace(0,2*pi,262)
  for j in range(28):
   d=j/28.;X=r*1.21*np.cos(b)*(1.-d*.39);Y=r*.57*np.sin(2.*b+d*.56*sin(t*3.))*(1.-d*.52)
   bent(e,np.stack([x+X,y+Y],axis=1),c,.77-d*.51,1.96,p)
 elif idx==4:
  for j in range(41):
   b=np.linspace(-1.,1.,204);v=j/41.
   X=x+b*r*1.25;Y=y+(v-.5)*r*1.09+r*.59*np.sin(b*4.+v*3.5+t*5.)
   bent(e,np.stack([X,Y],axis=1),c,.79-v*.47,2.13,p)
 elif idx==5:
  for j in range(21):
   n=j/21.;a0=2*pi*n+a*.68
   cos0,sin0=cos(a0),sin(a0)
   e.ring(x+cos0*r*.45,y+sin0*r*.45,r*.51,c,.84,2.35,a0,a0+p*2*pi)
 elif idx==6:
  tech(e,x,y,.91*r,c,p,.83,t,80)
  for j in range(10):
   circle(e,x,y,(.51+j*.036)*r,c,.79,3.,.83*p,t*(1.+j*.6))
  arrow(e,x,y,x+r*.64*cos(6.*t),y+r*.64*sin(6.*t),GOLD,1.,7.,27.)
  dot(e,x,y,11,WHITE)
 elif idx==7:
  b=np.linspace(0,2*pi,356)
  for j in range(24):
   v=j/24.;rad=r*(.73+.25*np.sin(b*6.+3.*t+v*2.))
   ang=b+.32*v
   bent(e,np.stack([x+rad*np.cos(ang),y+rad*np.sin(ang)],axis=1),c,.72,2.,p)
 elif idx==8:
  for j in range(17):
   v=j/17.;rot=a*1.3+v*.74
   b=np.linspace(0.,2.*pi,375)
   X=r*(.59*np.cos(2.*b)+.37*np.sin(3.*b+v*1.57))
   Y=r*(.59*np.sin(2.*b)+.37*np.cos(3.*b+v*1.57))
   bent(e,np.stack([x+X*cos(rot)+Y*sin(rot),y+Y*cos(rot)-X*sin(rot)],axis=1),c,.74,1.97,p)
 elif idx==9:cardio(e,x,y,r*.92,c,p,0.,CY,17)
 elif idx==10:cardio(e,x,y,r*.81,c,p,sm(a*1.5),CY,17)
 elif idx==11:
  for j in range(35):
   v=j/35.;s=r*(.41+.35*v)
   for j2 in (-1,1):
    dx=(v-.5)*r*.46
    e.line(x-s+dx,y-s*j2,x+s+dx,y+s*j2,c,p*.69,4.)
  tech(e,x,y,.99*r,c,p,.83,t,44)
def execute(e):
 i=e.i;t=e.t
 if i<71:
  j=max(0,min(11,bisect.bisect_right(retries,t)-1))
  a=t-retries[j];p=clamp(a/(retries[j+1]-retries[j]))
  head=exp(-max(0.,a)*9.)
  color=[RED,LAV,CY,CY,MINT,LAV,GOLD,GOLD,LAV,RED,RED,RED][j]
  e.wash=(.005,.0015,.003) if j>8 else (.001,.002,.005)
  e.console=1.;e.graph=.32
  e.fault=head*.74+.12*e.pulse
  # fixed cell counter on the left, changing return value on the right
  label_small(e,'for (let i = 0; i < 12; i++)',146,151,FAINT,29,.92,1)
  e.label('%02d'%(j+1),134+39*head,416,313+22*head,'d',color,.94,align=1,split=head*.64)
  e.label('/ 12',601,541,58,'m',WHITE,.59,align=1)
  for k in range(12):
   left=153+k*56
   rect(e,left,658,42,12,color if k<=j else FAINT,1. if k<=j else .22)
  typeon(e,'world.execute(me);',144,762,.65+1.48*p,51,1.,True)
  output_symbol(e,j,1369,433,330+23*e.pulse+26*head,a,.29+.71*ease(p*2.1),color)
  e.light(1369,431,rgb(color),.09+head*.21,.0)
 elif i==71:
  j=max(0,min(5,bisect.bisect_right(counting,t)-1))
  a=t-counting[j];p=clamp(a/(counting[j+1]-counting[j]))
  c=[GOLD,RED,LAV,CY,MINT,RED][j]
  e.console=.8;e.graph=.22
  head=exp(-max(0.,a)*13.)
  size=422+86*head
  e.label(str(j+1),960,408,size,'d',c,1.,split=.44*head)
  for k in range(6):
   r=25 if k==j else 11;col=c if k==j else FAINT
   dot(e,690+k*108,753,r,col,.27 if k>j else .87)
  for sign in (-1,1):
   for n in range(12):
    b=sign*(412+n*28+81*head);height=97+136*(.54+.46*cos(3.*p+n*.48))
    e.line(960+b,408-height,960+b,408+height,c,.18+.57*(1.-n/12),4.)
  e.fault=.23*head
  e.light(960,413,rgb(c),.031+.13*head,.0)
 else:
  e.wash=(.012,.0008,.001)
  fill(e,'EXECUTE','d',1464,fire,alpha=1.49,n=136000,arrival=ease(e.p*3.7),decay=sm((e.p-.64)*3.1)*1.22,d=1.86)
  sparks(e,fc,1.12,n=22000)
  e.fault=e.cut*.7+.26*e.exit
  e.light(960,428,red[1],e.cut*.63,.0)
def last(e):
 i=e.i;t=e.t;a=e.a;p=e.p;B=e.pulse;x=1372;y=419
 if i<79:
  rows=[(ix[75],ix[75]+.88,'if (me.canRun()) {'),(ix[76],ix[76]+.91,'  for (key of keys) {'),(ix[76]+.95,ix[77]-.09,'    execute(key);'),(ix[77],ix[77]+.19,'  }'),(ix[78],ix[78]+.7,'  you.run(me);'),(ix[78]+.8,ix[78]+.97,'}')]
  e.graph=.32
  editor(e,'11  /  runtime.sys',rows,size=39,cy=414,w=681)
  q=sm((t-ix[76]-.3)/(ix[77]-ix[76]+.33))
  q2=sm((t-ix[77]-.34)/1.27)
  n=12
  for j in range(n):
   phase=t*.71+pi*2.*j/n
   xx=x+cos(phase)*(259+13*sin(t*2.))*(1.-q2)
   yy=y+sin(phase)*(259+13*sin(t*2.))*(1.-q2)
   active=j/n<q
   circle(e,xx,yy,51 if active else 44,MINT if active else CY,.78*(1-q2),2.6)
   label_small(e,'01'[int(active)],xx,yy,MINT if active else CY,35,.95*(1.-q2))
  for j in range(14):circle(e,x,y,117+6*j+67*q2,MINT,.22+.41*q2,1.56,.92-.6*(1.-q2),j*t*.21)
  e.label('run' if q2<.56 else 'me',x,y,68+q2*48,'i',GOLD if q2<.56 else RED,.92)
  e.light(x,y,ice[1],.13*B,.0)
 elif i in (79,80):
  q=(t-ix[79])/(ix[81]-ix[79])
  e.wash=(.007,.001,.004)
  e.graph=.21
  runline(e,'if (you.return()) {' if i==79 else '  execute(me); }',min(1.,p*2.27),y=140,size=53)
  f=sm(q*2.05)
  wavefield(e,t*.79,[RED,'fe6275',LAV,CY],top=485,sz=.78,count=30,style=2)
  e.label('you',1450-420*f,475,134,'i',CY,.9*(1.-sm((q-.49)/.21)))
  if q>.51:
   fall=sm((q-.64)/.33)
   fill(e,'me','i',599,fire,(925,480),62000,.88,arrival=sm((q-.51)/.16),decay=1.29*fall,d=1.48)
  e.light(960,472,red[1],.13*B,.04)
 elif i<=82:
  q=(t-ix[81])/(ix[83]-ix[81])
  e.graph=.07
  for j in range(33):
   v=(j/33.+t*.19)%1.;r=173+1049*v**2
   b=np.linspace(0,pi*2,175)
   phi=.141*t+v*2.
   X=r*np.sign(np.cos(b))*np.abs(np.cos(b))**.33
   Y=r*np.sign(np.sin(b))*np.abs(np.sin(b))**.33
   bent(e,np.stack([960+X*cos(phi)-Y*sin(phi),422+Y*cos(phi)+X*sin(phi)],axis=1),RED if j%3 else GOLD,v*.84,1.44+v*2.4)
  e.label('( me )',960,426,68+5*B,'i','ffb697',1.)
  e.fault=.26*B
  e.light(960,426,red[1],.095*(1.+B),.0)

 elif i<=86:
  e.graph=.49
  rows=[(ix[83],ix[83]+.8,'while (me.learning) {'),(ix[83]+.89,ix[84]-.08,'  me.study("love");'),(ix[84],ix[84]+.84,'  me.practice();'),(ix[84]+.97,ix[84]+1.13,'}'),(ix[85],ix[85]+1.34,'let q = you.ask("love");'),(ix[86],ix[86]+1.09,'return me.answer(q);')]
  editor(e,'12  /  learning.sys',rows,size=37,cy=387,w=674)
  q=sm((t-ix[83])/(ix[85]-ix[83]))
  if i<=84:
   # signals redraw as the lesson converges
   b=np.linspace(-1.,1.,428);angle=b*pi
   for j in range(18):
    v=j/18.;rad=(1.-v*.57)*273
    X=rad*np.sin(angle)**3;Y=-rad*(13*np.cos(angle)-5*np.cos(2*angle)-2*np.cos(3*angle)-np.cos(4*angle)+2.)/16
    line0=np.sin(2.*angle+t*4.+j*.13)*98+(v-.5)*277
    bent(e,np.stack([x+362*b*(1-q)+q*X,y+line0*(1-q)+q*Y],axis=1),RED if j%3 else GOLD,.76,1.97)
   loading(e,140,634,655,q,'learning...',MINT,1.,'learned')
  else:
   q1=sm((t-ix[86]-.13)/.91)
   tech(e,x,y,321,CY if i==85 else RED,q1 if i>85 else .68,.93,t*.38,64)
   for j in range(6):
    circle(e,x,y,244+j*11,CY if i==85 else RED,.71,1.9,.78-.04*j,t*(.46+j*.19))
   e.label('?',x,y,244*(1.-.7*q1),'i',CY,1.-q1)
   e.label('love',x,y,84+q1*28,'i',RED,q1)
   e.light(x,y,ice[1] if i==85 else fire[1],.064+.14*B,0.)
 elif i==87:
  e.graph=.91;e.console=1.
  # exact parametric curve used for the dots on the oscilloscope
  rows=[(ix[87],ix[87]+.55,'x = 16*sin(t)^3;'),(ix[87]+.57,ix[87]+1.17,'y = 13*cos(t)'),(ix[87]+1.21,ix[87]+1.69,'  - 5*cos(2*t)'),(ix[87]+1.71,ix[87]+2.09,'  - 2*cos(3*t)'),(ix[87]+2.12,ix[87]+2.48,'  - cos(4*t);'),(ix[87]+2.54,ix[87]+3.08,'plot(x, y);')]
  editor(e,'13  /  love.math',rows,size=40,cy=415,w=664)
  axes(e,x,y-36,382,337)
  q=sm((a-.23)/2.77)
  def point(v):
   return x+288*np.sin(v)**3,y-36.-18*(13*np.cos(v)-5*np.cos(2*v)-2*np.cos(3*v)-np.cos(4*v))
  b=np.linspace(0,2.*pi,526)
  X,Y=point(b)
  bent(e,np.stack([X,Y],axis=1),RED,.97,4.8,q)
  xx,yy=point(2.*pi*q)
  e.line(xx,yy,x,yy,CY,.6,1.67);e.line(xx,yy,xx,y-36,CY,.6,1.67)
  dot(e,xx,yy,8,GOLD);circle(e,xx,yy,17,GOLD,.54,1.6)
  for j in range(6):
   v=sm((a-2.41)/.82)
   bent(e,np.stack([x+(X-x)*(1-(j+1)*.041),y+(Y-y)*(1-(j+1)*.041)],axis=1),RED,v*.52,1.55,v)
  e.light(xx,yy,fire[0],.071,.054)
 elif i<=90:
  q=(t-ix[88])/(ix[-9]-ix[88])
  e.wash=(.006,.001,.0035)
  out=sm((t-ix[88]-.087)/1.37)
  close=sm((t-ix[89])/.86)
  xx=881+79*close
  # the cyan name can cross the unclosed brackets, the other name remains
  for sign in [-1,1]:
   for j in range(12):
    z=j/12.;R=279+71*z+12*sin(t*2.6+j*.32)
    arc=1.14+.36*close+.078*z
    off=0. if sign>0 else pi
    if sign>0:off-=.94*(1.-close)
    gap=156*(1.-close)*sign
    e.ring(xx+gap,y,R,RED if close>.2 or sign<0 else CY,.83-.52*z,1.96,off-arc,off+arc)
  e.label('me',xx-121*(1.-close),419,108-23*close,'i',RED,.99)
  cy=1067+880*out;yy=431-248*out
  if out<.999:
   e.label('you',cy,yy,101,'i',CY,1.-sm((out-.62)/.36))
   fill(e,'you','i',267,ice,(cy,yy),9700,alpha=.81*4*out*(1-out),arrival=1.,decay=.82*out,sc=.73*out)
   e.light(cy,yy,ice[1],.21*sin(out*pi),.097)
  if i==88:runline(e,'free(you);',p*2.8,y=785,size=41)
  elif i==89:runline(e,'lock(me);',p*2.9,y=785,size=41)
  else:
   e.light(960,418,fire[0],.21*B,.01)
   cardio(e,960,427,203,RED,sm(p*1.48),loops=3,opacity=.78)
   runline(e,'while (me.inLove) { }',p*1.96,y=804,size=38)

def coda(e):
 t=e.t;i=e.i;p=e.p;a=e.a
 e.wash=(.004,.0007,.002)
 if i==-9:
  # Enclosure unfolds into a single warm ribbon, with the cool voice gone.
  v=sm(p*1.42)
  yy=423+106*v
  for j in range(15):
   z=j/15.
   rad=277+69*z+241*v
   theta=np.linspace(.0,pi*2,386)
   X=rad*np.cos(theta)
   Y=(1.-v)*rad*np.sin(theta)+v*(rad*.51*np.sin(theta*2.+.217*z*sin(t*2.)))
   X+=v*148*np.cos(theta+z)
   bent(e,np.stack([960+X,yy+Y],axis=1),RED,.78-.34*z,1.8,1.-sm((p-.68)/.35)*.88)
  e.label('me',960,yy,94-42*v,'i',RED,.96*(1.-sm((p-.26)/.58)))
  if p<.63:cardio(e,960,yy,202-84*v,RED,1.,loops=3,opacity=.8*(1.-sm(p/.53)))
  e.light(960,yy,red[1],.147*v,.057)
  if p>.36:
   e.flow(35,fire,34000,(960,yy),346,rot=(.21*sin(a),.23,.4*a),shape=(3.66,.0),power=.62*sm((p-.36)/.32),sc=.42*e.exit,d=1.56)
 elif i==-10:
  # the simulation still runs, but with a single thread
  e.flow(5,fc,89000,(960,528),561-268*sm(p),rot=(.047*t,.09*t,.48*t),shape=(.82,.72,-.5,6.3),power=.91*(1.-e.exit),d=1.31,sc=.63*e.enter+.96*e.exit,trail=.019)
  e.flow(35,fire,36000,(960,526),351-293*sm(p),rot=(.21*sin(a),.23,.4*a),shape=(3.37,0.),power=.56*(1.-e.exit),sc=.67*e.exit,d=1.47)
  e.light(960,528,red[1],.13+.08*e.pulse,.26+.11*e.exit)
  e.label('1 thread remaining',960,944,21,'m','ffa889',.8*sm(p*4)*(1.-e.exit),track=.145)
 elif i in [-11,-12]:
  q=t-ix[-11]
  e.graph=.12;e.console=.68
  # The last keystrokes erase a different ending.
  proposed='world.free(me);'
  final='world.execute(me);'
  xx=960-.5*len(final)*75*.6
  radius=sm(q/.27)
  if q<2.87:
   prog=clamp(q/1.27)
   if q>2.05:prog=(15.-9.*sm((q-2.05)/.82))/len(proposed)
   typeon(e,proposed,xx,524,prog,75,.96)
  else:
   prog=(6.+12.*sm((q-2.87)/1.58))/len(final)
   typeon(e,final,xx,524,prog,75,1.)
  if q>4.38:
   loading(e,xx,651,810,sm((q-4.38)/1.36),'waiting...',RED,sm((q-4.38)*4.),'ready')
  label_small(e,'> 01',xx-162,527,FAINT,32,radius*.63)
  e.light(960,525,red[1],.016,.0)
 elif i==91:
  q=sm((t-205.576)/.88)
  e.wash=(.008,.0003,.0009)
  e.graph=.14*(1.-q)
  e.fault=.15*e.cut+.42*sin(q*pi)
  runline(e,'world.execute(me);',1.,y=521,size=75,alpha=1.-sm((q-.013)*2.18),cursor=False)
  fill(e,'world.execute(me);','m',813,fc,(960,526),39300,.89*(1.-q),arrival=1.,decay=1.47*q,sc=q*.94,kind=2,d=1.53)
  e.light(960,525,fire[0],.4*sin(pi*q),.094*sin(pi*q))
  e.fade=1.-.25*e.exit
 elif i==-13:
  e.wash=(.001,.001,.002)
  # credits are present over the silent tail on the release
  p1=sm(a/.46)*(1.-.36*sm((p-.96)/.04))
  e.label('M I L I',960,257,31,'b','ffd8bc',p1,track=.3)
  e.label('world.execute(me);',960,443,108,'i','fff1e1',p1,crop=ease(a/.63))
  e.label('MUSIC   /   MILI      +      MIRACLE MILK',960,641,20,'m',FAINT,p1,track=.079)
  e.label('UNOFFICIAL  FAN  MV',960,749,26,'m',WHITE,p1,track=.21)
  e.label('AI-GENERATED ANIMATION',960,813,22,'m',RED,p1,track=.18)
  e.line(844,560,1076,560,RED,.73*p1,2.)
  dot(e,960-116+232*sm(p),560,5,RED,p1)
  e.light(960,551,fire[0],.015*p1,.0)
