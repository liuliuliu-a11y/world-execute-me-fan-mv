from live_core import *
from ion_score import output_symbol,retries,tech,axes,cardio,arctic,fc,sn,flash,fill,bl,rose
def bg(e,j,accent,other,ratio=0.,iter=0):
 # Linear-light substrate. Does not include the editorial interface.
 uniforms(e.bg,act=j,iteration=iter,a=rgb(accent),b=rgb(other),beat=e.pulse,age=e.a,hit=e.cut,t=e.t,loud=e.low,speed=e.hit,ratio=ratio)
 e.bgv.render(vertices=3)
def shock(e,el,accent,power=1.,fl=.139):
 u=clamp((el+.001)/.50)
 impulse=exp(-max(0.,el)*10.)
 e.fx.update(accent=rgb(accent),zoom=1.+.096*impulse*power,hit=(1.-sm(u))*.78*power,push=impulse*power,ripple=.99*ease(u),flare=fl*impulse*power,slash=-.46+.95*sm(u*2.41))
def release(e,k,j):
 t=e.t;age=max(.0,t-k.drop)
 e.a=age;e.p=clamp(e.a/(k.end-k.drop));e.enter=exp(-e.a*6.5);e.cut=exp(-e.a*10.)
 e.wash=(.0014,.002,.0054)
 shock(e,age,k.accent)
 [initialize,waves,promise,flip,breakdown,execute,lovecurve,shutdown][j](e,k,j)
def initialize(e,k,j):
 a=e.a;t=e.t;p=e.p;x=960;y=424.
 bg(e,j,'08b7eb','ff4c38')
 # thin data paths pour into the rotating vertex globe
 q=sm((a-.34)/2.11)
 v=sm((p-.48)*3.)
 r=242+94*ease(p*1.53)+21*e.pulse+69*e.enter
 for side,col in ((-1,'ff9971'),(1,'91fff1')):
  u=np.linspace(.0,1.,255)
  X=960+side*(r*.73+u*880.)
  for line in range(17):
   frac=line/16.
   phi=7.*u-2.8*t+frac*4.69
   Y=y+125*np.sin(phi)*u**.69+49*np.sin(3.*u+2.*t+frac*6.)+(frac-.5)*109
   alpha=.47-.18*v
   bent(e,np.stack([X,Y],axis=1),col,alpha,1.51)
   if line%4==0:
    h=(line*.187+t*.73)%1.;idx=int((1.-h)*253.)
    dot(e,X[idx],Y[idx],4.5+e.pulse*1.65,col,.95)
 # The same axes grow out of a 2D grid before the camera tips the sphere
 e.flow(2,arctic,89400,(x,y),r,(.64*a,.14+.33*a,.29),(.93,1.,.082+.081*v),power=.73+.14*e.low,d=1.38,sc=e.enter*.22,z=.37)
 for u in range(4):
  ang=a*.74+u*pi*.25
  circle(e,x,y,r+23+6*u,CY,.62-u*.11,1.84,.16+.67*q,ang+u)
 tech(e,x,y,r+59,CY,.81,.54,-.37*t,88)
 e.light(x,y,ice[1],.089+.119*e.pulse,.0)
 # Warm and cool emissive dots fly on a tilted orbit around the output.
 for side,col in ((-1,RED),(1,CY)):
  ang=t*2.55
  xx=x+side*cos(ang)*(r*1.26);yy=y+side*sin(ang)*r*.39
  dot(e,xx,yy,11+5*e.pulse,col)
  circle(e,xx,yy,21+3*e.pulse,col,.83,2.)
 if 2.14<a<3.79:
  al=sm((a-2.14)/.39)*sm((3.79-a)/.35)
  e.label('me',x,y,106+9*e.pulse,'i','fff3de',.98*al)
 if a>3.80:
  e.flow(31,ice,21900,(x,y),394,(t*.23,.17,.38),shape=(5.,),power=.61*sm((a-3.8)/.68),d=1.18)
def waves(e,k,j):
 a=e.a;t=e.t;p=e.p
 x,y=960,428
 bg(e,j,'0f94ff','1965ff')
 axes(e,x,y,894,355,c='67bded',a=.81)
 X=np.linspace(-1100.,1100.,795)
 freq=10.17/1080.
 phi=1.90*a
 # a travelling function, and then its derivative at the point under the playhead
 theta=freq*X-phi
 q=sm((a-1.29)/.49)
 for line in range(32):
  v=(line+1)/32.
  yy=y-(224.-107.*v)*np.sin(theta+.36*v+.46*v*np.sin(theta+t*1.5))
  yy+=75*v*np.cos(4.*X/1080.+a*2.5)
  bent(e,np.stack([x+X,yy],axis=1),tint('9ffbff','4885ff',v),(.68-.47*v)*(1.-.67*q),1.72)
 path=np.stack([x+X,y-224.*np.sin(theta)],axis=1)
 bent(e,path,'b8fbff',.99,4.8)
 dx=489*sin(a*1.36-2.48);th=freq*dx-phi
 xx=x+dx;yy=y-224*sin(th)
 tan=-224*freq*cos(th);co=1./sqrt(1+tan*tan)
 tx=333*co*q;ty=tx*tan
 e.line(xx-tx,yy-ty,xx+tx,yy+ty,GOLD,.98*q,4.45)
 e.line(xx,yy,xx,y,GOLD,.56*q,1.87)
 circle(e,xx,yy,23.+5*e.pulse,GOLD,.84,2.4)
 dot(e,xx,yy,11+e.pulse*4,GOLD)
 e.light(xx,yy,gold[1],.11+.16*e.pulse,.029)
 e.label('sin(x)',153,117,56,'i',WHITE,.96,align=1)
 ctext(e,'dy / dx = cos(x)',1753,120,36,GOLD,q,-1)
def promise(e,k,j):
 a=e.a;p=e.p;t=e.t
 bg(e,j,'ff5605','dc0e37')
 e.wash=(.0091,.001,.0004)
 # sunlight through a rotating set of lobes, two histories bind
 theta=np.linspace(0,2*pi,543)
 for n in range(28):
  v=n/28.
  rad=(236+140*v+69*np.cos(6*theta+t*3.7+v*3.))*(1+.06*e.pulse)
  P=np.stack([960+rad*np.cos(theta+v*.49),438+rad*np.sin(theta+v*.49)],axis=1)
  bent(e,P,tint(RED,GOLD,v),.44,1.66)
 e.flow(14,fire,52000,(960,430),271,(.67*a,.12,.6*a),(2.,3.,1.28),power=.7,d=1.43)
 e.light(960,429,gold[1],.133+.164*e.pulse,.025)
 e.label('me',960,428,108+e.pulse*11,'i','fff4c8',1.)
 tech(e,960,426,482,GOLD,.9,.47,t*.41,92)
def flip(e,k,j):
 t=e.t;a=e.a
 u=sm((a-1.73)/.78)
 bg(e,j,'7324cb','058bd6',u)
 # main state is swapped as the new program takes over the display
 for sign,col,ch in ((-1,'d6a0ff','S'),(1,'73fff6','M')):
  act=u if sign==1 else 1.-u
  xx=955+sign*(481-124*act)
  s=249+154*act+15*e.pulse
  for d in range(5):
   e.label(ch,xx-sign*(d+1)*31,437,s,'d',col,.17-.03*d)
  e.label(ch,xx,437,s,'d',tint(col,'ffffff',act*.77),.39+.61*act)
  for l in range(6):
   rad=242+19*l
   circle(e,xx,437,rad,col,.19+.58*act,1.4+.21*l,.39,t*(.53+l*.08)*sign+l*.89)
 # opposing arrowheads and a luminous transition
 for sign,col in ((-1,'eecfff'),(1,'9afff5')):
  yy=428+31*sign
  arrow(e,960-109*sign,yy,960+109*sign,yy,col,.78,4.9,23)
 e.light(299+u*1310,434,sn[2] if u>.5 else lilac[1],.18+.21*sin(pi*u),.022)
def breakdown(e,k,j):
 a=e.a;t=e.t;p=e.p
 q=sm((a-.19)/.78)
 bg(e,j,'ff1632','126ccc',q)
 e.graph=.21
 e.fault=.6*e.cut+.54*sin(q*pi)+.19*e.pulse
 cardio(e,960,407,329,'ff6b61',1.,q,'5eebff',27)
 if a<1.54:
  e.flow(25,sn,26200,(960,407),336,shape=(q,),power=.91*sm(a/.25)*(1.-sm((a-.83)/.61)),sc=.92*q,kind=2,d=2.11)
 e.light(960,426,red[0],.35*sin(q*pi),.0)
 if q>.45:
  e.label('REPAIR FAILED',960,420,43,'b','ffe0dd',sm((q-.45)*3),track=.134,split=.47*e.pulse)
def execute(e,k,j):
 t=e.t
 idx=max(0,min(11,bisect.bisect_right(retries,t)-1))
 a=max(0.,t-retries[idx]);p=clamp(a/(retries[idx+1]-retries[idx]))
 colors=[RED,LAV,CY,'8abdff',MINT,LAV,GOLD,GOLD,LAV,RED,RED,'ff6048']
 c=colors[idx]
 bg(e,j,c,'006bde' if idx<9 else 'f01127',p,idx)
 head=exp(-a*11.)
 if idx>0:shock(e,a,c,.69,.082)
 e.light(960,420,rgb(c),.089+.164*head,.0)
 e.fault=.31*head
 keep=.9+.1*ease(p*3.)
 output_symbol(e,idx,960,424,keep*(335+33*head+19*e.pulse),a,.32+.68*ease(p*2.7),c)
 # stage counter at the edges; the picture is the return value
 x0=229;y0=435.
 e.label('%02d'%(idx+1),x0,y0,147+19*head,'d',c,.98,split=head*.46)
 e.label('/ 12',x0,y0+130,32,'m',WHITE,.81)
 for n in range(12):
  col=c if n<=idx else FAINT
  h=44+62*(1.-min(1.,abs(n-idx)/3.3))
  box(e,1672-h/2.,179+44*n,h,16,col,.9 if n<=idx else .26,1.4)
def lovecurve(e,k,j):
 a=e.a;p=e.p;t=e.t
 bg(e,j,'ff2473','167beb')
 x=960;y=400;z=20.8
 axes(e,x,y,866,358,c='abbbeb',a=.51)
 def coords(b):
  X=z*16*np.sin(b)**3
  Y=-z*(13*np.cos(b)-5*np.cos(2*b)-2*np.cos(3*b)-np.cos(4*b))
  return X,Y
 b=np.linspace(.0,2.*pi,656)
 X,Y=coords(b)
 progress=.08+.92*sm(p/.78)
 for line in range(21):
  f=line/21.;scale=1.-f*.57+.057*e.pulse
  arc=clamp(progress*1.2-.22*f)
  glow=np.stack([x+X*scale,y+Y*scale],axis=1)
  bent(e,glow,tint('ffabd2',RED,f),.22+.32*(1.-f),1.72,1.)
  bent(e,glow,tint('fff3fd','ff325b',f),.86-.29*f,3.37 if line==0 else 1.83,arc)
 v,w=coords(2*pi*progress)
 e.light(x+v,y+w,rose[1],.27+.074*e.pulse,.17)
 dot(e,x+v,y+w,10,WHITE)
 circle(e,x+v,y+w,21+e.pulse*6,pink,.9,2.)
 for side,label in ((-1,'x'),(1,'y')):
  xx=x+side*643
  e.label(label,xx,318,100,'i',pink if side<0 else CY,.94)
  ctext(e,('%+06.2f'%(v/z if side<0 else -w/z)),xx,498,46,WHITE,.94,0)
def shutdown(e,k,j):
 a=e.a;p=e.p
 bg(e,j,'ff6740','248cd6')
 f=1.-sm((p-.57)/.4)
 e.flow(1,fire,46000,(960,417),227+65*ease(p*2.),power=.94*f,d=1.56,sc=.46*e.enter+.8*(1-f),age=.86+a)
 e.light(960,421,fire[1],.28*e.cut+.16*(1-f),.09*(1-f))
 e.fault=.26*e.cut
