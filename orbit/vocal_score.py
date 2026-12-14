from world import *
B=60/130
T0=.218
DURATION=212.35047619
def at(bar):return T0+bar*4*B
def on(E,a,b):return clamp((E.bar-a)/(b-a))
def push(E,bar,level=.36,dur=.22,color='fff2cf'):
 v=E.bar-bar
 if v>=0 and v<dur:E.flash=max(E.flash,level*(1.-v/dur)**2);E.flashcol=color
def word(E,txt,x,y,w,u,clr=milk,align=.5,opacity=1.):
 E.text(txt,x,y+.03*(1.-ease(u*6)),w,'serif',clr,ramp(u,0,.15)*ramp(u,1.,.86)*opacity,weight=515,align=align,crop=ease(u*3.9),shadow=.27)
def mechanical(E,u,end=False):
 t=E.time;o=E.obj
 sky(E,'dark')
 # The winding switch. Shot at the opening and again at the end.
 tr=ramp(u,.046,.20) if not end else 1.-ramp(u,.36,.42)
 a=(.62-tr*1.24)
 E.orb((3.11-.52*sm(u)) if not end else (2.41+.93*u),.29-.49*u,.24-.34*sm(u),(0,0,.26),36.,-.18+.45*u)
 E.blur=7.5;E.bloom=.78
 o('box',T(0,0,-.542)@S(3.4,2.7,.31),ink,.38)
 for i in (-1,1):
  wheel(E,T(i*1.61,.29,-.095)@rz(i*t*.6)@S(.921),8)
  wheel(E,T(i*1.24,-.97,-.16)@rz(-i*t*1.21)@S(.477),6,True,brass)
 o('cyl',rx(pi/2)@S(.936,.127,.936),dark,.32)
 for r,c,w in [(.91,gold,'ring'),(.82,brass,'thread'),(.63,pale,'ring'),(.55,brass,'thread')]:
  o(w,T(0,0,.14)@S(r),c,.76)
 divisions(E,T(0,0,.141),.79,60,.006,.022,gold,.35)
 for j in range(6):bolt(E,rz(pi/3*j)@T(0,.716,.145),.038)
 for i in (-1,1):
  o('pillow',T(.41*i,0,.156)@S(.046,.129,.029),mint if tr>.5 else rose,.08,.41+tr*.98)
 o('brick',T(0,0,.161)@S(.289,.486,.035),black,.57)
 K=T(0,0,.22)@rx(a)
 o('brick',K@S(.249,.4,.123),red,.19)
 o('brick',K@T(0,0,.069)@S(.225,.374,.061),rose,.09)
 o('pillow',K@T(0,.222,.135)@S(.019,.083,.01),milk,.02,.42+tr)
 o('donut',K@T(0,-.218,.137)@S(.082,.082,.093),milk,.04,1.3-tr)
 if not end:E.fade=.38+.62*ramp(t,0.,.34);E.flash=.18*exp(-12*abs(u-.205))
 else:E.fade=1.-ramp(u,.45,.94)
def first(E):
 t=E.time;b=E.beat;k=E.bar;o=E.obj
 if k<.96:mechanical(E,clamp(t/at(.96)));return
 if k<2.:
  u=on(E,.96,2.)
  sky(E,'deep');E.orb(1.94+.65*ease(u),-.44+.48*u,.01,(0,.27,.362),31.,.13-.21*u)
  E.blur=4.4;E.bloom=.93
  x=ramp(u,.16,.34)
  bunny(E,I,'sleep','off' if u<.24 else 'awake',(sin(t*3.)*.56,.33),.81*(1-x),-.21+.25*x,.19-.22*x,.14-.26*x,light=.1+.93*x)
  push(E,1.22,.29,.13);return
 if k<4.:
  u=on(E,2.,4.);sky(E,'ink');v=sm(u)
  E.orb(5.1-1.39*u,.18+.86*sin(pi*v),.39-.72*v,(0,0,0),36.,-.13+.47*u)
  E.blur=4.3
  for j in range(7):
   pos=(j-3)*(.848-.752*ramp(u,.33,.98))
   A=T(0,0,pos)@rz(t*.83*(-1.)**j)@S(.841+.064*sin(j+t))
   if j in [0,6]:divisions(E,A,.83,60,.009,.041,mint,.8);o('thread',A@S(.86),pale,.64,.75)
   if j in [1,5]:o('gear',A,gold,.82);o('thread',A@S(.681),rose,.0,1.15)
   if j in [2,4]:o('wide',A,ivory,.22);o('thread',A@S(.79),mint,.0,1.13)
  o('heart',ry(t*2.2*(1-v))@rz(.13*sin(t))@S(.492,.48,.233)@S(1.+E.pulse*.107),red,.21,.55+u*.61)
  motes(E,270);push(E,2.,.21)
  return
 if k<6.:
  u=on(E,4.,6.);sky(E,'deep')
  E.orb(1.14+.72*sm(u),-.31+.69*u,-.16+.16*u,(0,-.637,.379),31.,.11-.24*u)
  E.blur=5.2
  bunny(E,I,'sleep','off',ears=.7,light=.23+.82*sm(u))
  for j in range(2):
   A=T(0,-.647,.535+j*.046)@rz(t*2.17*(-1)**j)@S(.246+j*.045)
   o('sweep',A,mint,.12,1.16)
   divisions(E,A,.963,32,.008,.032,ice,.93)
  motes(E,168,ice,3.,.71,(0,-.6,0),.54)
  push(E,4.,.43);return
 if k<8.:
  u=on(E,6.,8.);sky(E,'dark','deep',sm(u))
  E.orb(4.61+3.27*sm(u),.75-.76*u,.24-.28*u,(0,.026,0),36.,-.14+.16*u)
  plinth(E,T(0,-1.56),.926)
  clockwork(E,T(0,.08,-2.41)@rz(-.29*t)@S(2.95))
  bunny(E,T(0,-.101+.186*u)@ry(-.28+.36*u),'sleep' if u<.47 else 'reach','shut' if u<.51 else 'void',(.09,-.46),.89*(1.-sm(u)),nod=.34-.45*sm(u),light=.45+.55*u)
  r=.025+.326*ease((u-.41)*1.91)
  nova(E,T(0,-.65+.36*sm(u),.989)@rz(.19)@S(r),'shut',power=.6+u)
  burst(E,(0,-.4,1.02),(u-.43)*1.86,2.71)
  motes(E,375,ice);push(E,6.,.37)
  E.flash=max(E.flash,.58*ramp(u,.95,1.));return
 if k<12.:
  u=on(E,8.,12.);sky(E,'deep')
  E.sun=(-.55,.12,-1.,-.185);E.env=(1.2,0,1.12,0)
  target=sm(min(1.,u*2.51))
  E.orb(6.29+2.31*ease(u*1.27),.11-.26*sm(u),.01+.14*u,(-1.08+2.09*target,.23,0),36.,-.08+.093*target)
  A=T(-1.96,.02+.135*sin(3.*t),0.)
  bunny(E,A@rz(-.09+.074*sin(2.26*t))@ry(.47),'one','happy' if .18<u<.54 else 'awake',(.92,.39),.03,.112,-.13,.159,speed=.7)
  fn=lambda s:(-1.01+.62*ease((s-at(8))*.59)+.17*sin(s*3.),.222+.64*ease((s-at(8))*.72)+.201*sin(s*3.6),.69+.32*sin(2.*s))
  nova(E,T(*fn(t))@ry(-.21)@rz(-.25+.1*cos(t*2))@S(.47+.078*E.low),'happy' if u>.62 else 'normal')
  comet(E,fn,.52,pale,.019)
  plinth(E,T(-2.12,-1.69,-.27)@rz(-.11),.948)
  clockwork(E,T(-2.67,.04,-2.57)@rz(.1*t)@S(3.08))
  rings(E,T(-2.27,.17,-.2),2.61,.58,num=2)
  stars(E,T(-2.3,.1,-1.),28,3.8);motes(E,377,pale,12.,.4)
  # letter forms echo the shape of the golden winding key
  X=.721+.026*(1.-target)
  a=ramp(u,.115,.26)*ramp(u,.989,.861)
  E.text('M I L I',X,.339,.097,'sans',pale,a,.22,710,shadow=.31)
  E.text('world.execute(me);',X,.50+.048*(1-ease((u-.11)*4)),.457,'serif',white,a,weight=560,crop=ease((u-.116)*2.66),shadow=.52)
  E.text('UNOFFICIAL    /    FAN  MV',X,.661,.308,'mono',ivory,a,shadow=.5)
  for d in (-1,1):E.text('-',X+.104*d,.339,.064*a,'box',pale,a,height=.0016)
  push(E,8.,.81,.38);burst(E,(-1.22,.24,.97),u*3.81,4.5)
  return
 if k<14.:
  u=on(E,12.,14.);sky(E,'blue');E.sun=(0,0,-1,.092)
  E.camera((.16*cos(t),.17*sin(t),5.1+u*.81),(0,0,-1.),48.,.42*sin(t*1.55))
  gates(E,I,10,3.24,gold,1.37,8.667,mint)
  fn=lambda s:(1.48*cos(s*2.1),1.09*sin(s*2.1),-3.6)
  comet(E,fn,1.1,pale,.055,1.33);nova(E,T(*fn(t))@rz(t)@S(.71))
  bunny(E,T(.92*cos((t-.51)*2.1),.68*sin((t-.51)*2.1),-.18-.86*u)@ry(pi)@rx(1.01)@rz(.34*sin(t*3.1))@S(.926),'fly','awake',speed=1.)
  motes(E,484,ice,8.,0,(0,0,-3.),1.01,0.,8.667)
  E.flash=max(E.flash,.79*ramp(u,.87,1.));push(E,12.,.36);return
 u=on(E,14.,16.);sky(E,'lagoon');E.sun=(-.55,.15,-1.,.17)
 E.orb(8.+1.06*u,-.42+.74*u,.009+.053*u,(0,.06,0),35.,-.09+.14*u)
 planet(E,T(4.23-1.71*u,2.52,-7.)@S(1.44))
 x=-2.93+3.87*sm(u)
 bunny(E,T(x,.18+.44*sin(2.6*t),.03)@rz(-.84+.29*u)@ry(1.04-.51*u)@S(.817),'fly','happy',(.83,0.),.36,tilt=.17,speed=1.33)
 fn=lambda s:(-1.4+4.55*sm((s-at(14.))/(8*B)),.73+.66*sin(2.6*s+.99),-.71+.22*sin(s*2.1))
 nova(E,T(*fn(t))@rz(-.31)@S(.537));comet(E,fn,1.58,pale,.048,1.12)
 motes(E,388,ice,11.,.14,(0,0,-2),1.14,-4.29)
 push(E,14.,.76,.35)

def mathverse(E):
 t=E.time;b=E.beat;k=E.bar;o=E.obj
 if k<18.:
  u=on(E,16.,18.);sky(E,'deep')
  E.orb(8.9-2.16*u,.74-.96*sm(u),.23-.26*u,(0,.24,0.),36.,-.11+.19*u)
  # The point field condenses into a wireframe globe
  a,d,c,f,g,h,j,l,v,z=seed(1152,2)
  q=np.arange(len(a))
  phi=(q%48)*tau/48+t*.7;lat=(q//48-11.5)*pi/24
  r=2.59+.097*E.low
  jn=sm(1-u*1.49)
  P=vstack(r*np.cos(phi)*np.cos(lat),r*np.sin(lat),r*np.sin(phi)*np.cos(lat))
  P=mix(P,vstack((a-.5)*10,(d-.5)*7,(c-.5)*8),jn)
  E.batch('dot',arrayM(*P.T,.008+.013*f),mint,.13,1.36)
  Q=ry(t*.41)
  for l in range(4):o('line',Q@ry(l*pi/4.)@S(2.62),mint,.21,.87)
  A=T(-.48,.12+.13*cos(t*3.6),0.)@ry(.42+.17*cos(2.*t))@rz(.18*sin(t*1.7))
  bunny(E,A,'reach','star' if u>.58 else 'awake',(.77,.13),.127,tilt=.14)
  nova(E,T(1.13,.54+.33*sin(t*3.6),.34)@ry(-.3)@rz(.29)@S(.53))
  burst(E,(.16,.46,0),u*1.61,4.67,193,mint)
  push(E,16.,.27)
  return
 if k<20.:
  u=on(E,18.,20.);sky(E,'plum')
  E.orb(9.81-2.13*sm(u),.05*sin(5.1*u),.13*sin(t),(0,0,0.),36.,-.06)
  Q=rz(.29+u*2.*pi)
  dial(E,rz(t*.33)@S(2.67),False)
  keys(E,T(0,0,-.56)@rz(-t*.48),72,3.45,.47)
  rings(E,T(0,0,-.13),2.,.44,.55,rose,pale,2)
  # The radius traces out the circumference between the friends.
  for j in range(3):
   o('thread',Q@S(1.53+.08*j),pale,.6,.69)
  a=2.*pi*u+.29
  p=vstack(1.63*np.cos(np.linspace(.29,a+.0002,141)),1.63*np.sin(np.linspace(.29,a+.0002,141)),.054)
  E.path(p,ice,.028,1.48)
  o('rod',segment((0,0,.05),p[-1],.013),pale,.17,1.03)
  glint(E,T(*p[-1]),.142,white,1.6)
  bunny(E,Q@T(-1.48,0,.1)@rz(-.59)@ry(.37)@S(.662),'jump','happy',(.98,.1),.16,speed=.79)
  nova(E,Q@T(1.63,0,.22)@rz(-u*3.)@S(.744))
  o('heart',Q@rz(-u*2.*pi)@S(.318,.321,.103)@S(1+.24*E.pulse),red,.23,.93)
  motes(E,208);push(E,18.,.31);return
 if k<22.:
  u=on(E,20.,22.);sky(E,'sea')
  E.orb(7.8+.83*cos(pi*u),-.36+.57*u,.04+.09*u,(0,.19,0.),36.,.076*cos(pi*u))
  # Music staves become a sine curve
  x=np.linspace(-12.,12.,239)
  for i in range(9):
   phase=2.96*t+i*.134
   y=.651*np.sin(x*1.48+phase)-.73-i*.089
   E.path(vstack(x,y,-.61-i*.127),[mint,ice,pale,rose,gold][i%5],.018 if i%3 else .039,e=1.22 if i%2 else .74,m=.17)
  p=2.96*t
  x=np.linspace(-9,9,48)
  E.batch('bead',arrayM(x,np.sin(x*1.48+p)*.651-.73,-.612,.056),pale,.67,.63)
  xb=-.94+.31*sin(1.4*t)
  yb=.651*sin(xb*1.48+p)+.36
  bunny(E,T(xb,yb,0.)@rz(-.19+.19*sin(t*3.))@ry(.64)@S(.727),'run','happy',(.31,.41),.17,tilt=.19,speed=1.)
  # The star lands on a tangent to the moving sinusoid.
  def tangent(sec):
   x=1.53+.44*cos(1.86*sec)
   angle=x*1.48+sec*2.96
   y=.651*sin(angle)-.73
   a=atan2(.651*1.48*cos(angle),1.)
   return x,y,a
  def fn(sec):
   x,y,a=tangent(sec);v=ramp(sec,37.98,38.93)
   return (x-.608*sin(a)*v,y+.61*cos(a)*v+1.54*(1-v),-.58)
  x,y,theta=tangent(t)
  v=ramp(t,37.97,38.86); span=1.81*max(.002,v)
  if v>.001:
   A=T(x,y,-.588)@rz(theta)
   o('rod',A@rz(pi/2)@S(.027,span,.027),pale,.42,1.54)
   for side in (-1,1):glint(E,A@T(span*side,0),.111,pale,1.4)
   o('bead',A@S(.079),white,.23,1.82)
  nova(E,T(*fn(t))@rz(mix(.38*sin(t*3.),theta,v))@S(.54),'happy' if v>.9 else 'normal')
  if t<38.79:comet(E,fn,max(.006,.63*ramp(t,38.79,38.21)))
  motes(E,305,ice,9.,.4,(0,0,-2),1.11,-2.32)
  push(E,20.,.28)
  return
 if k<24.:
  u=on(E,22.,24.);sky(E,'blue');E.sun=(0.,-.08,-1.,-.119)
  E.orb(8.64+1.51*sin(pi*u),-.33+.71*u,-.16+.34*u,(0,.07,0.),36.,.18*sin(u*5.65))
  x=np.linspace(0,tau,301)
  curve=lambda p:vstack(3.31*np.sin(p),1.36*np.sin(2.*p),.88*np.cos(p))
  for j in [-1,0,1]:
   E.path(curve(x)+v3([0,j*.137,.0]),pale if not j else gold,.034 if not j else .018,e=1.18 if not j else .34,m=.76)
  x=np.linspace(0,tau,96,endpoint=False)
  E.batch('bead',arrayM(*curve(x).T,.056),pale,.66,.78)
  angle=u*tau-.52
  Q=T(*curve(angle))@rz(-.51*cos(angle*2))@ry(.72*cos(angle))@S(.562)
  bunny(E,Q,'fly','awake',(.62*cos(angle),.5),.21,speed=1.19,side=1 if cos(angle)>0 else -1)
  fn=lambda s:curve(angle+(s-t)*tau/(8*B)+1.07)
  nova(E,T(*fn(t))@rz(.41*sin(t*3.))@S(.58));comet(E,fn,.89,mint,.049,.68)
  motes(E,481);stars(E,T(0,0,-.22),44,3.27);push(E,22.,.33);return
 if k<26.:
  u=on(E,24.,26.);sky(E,'jade','plum',ramp(u,.44,.55))
  E.orb(4.4+.91*sm(u),.37-.53*u,.032,(0,.31,0.),39.,.12-.29*sm(u));E.blur=4.
  # Both poles of the circuit synchronize on one beat.
  for sign in [-1,1]:
   col=mint if sign<0 else rose
   Q=T(sign*1.92,.15,0)@rz(-sign*.22)@ry(-sign*.63)
   for jj in range(4):o('donut',Q@T(0,(jj-1.5)*.25,0)@rx(pi/2)@S(.423),gold,.72)
   o('cyl',Q@S(.252,.66,.252),dark,.36);o('ball',Q@T(0,.69)@S(.251),col,.24,1.19)
   x=np.linspace(0,1,123)
   p=vstack(sign*(1.84-x*1.13),.73-.47*x+.162*np.sin(x*26.-15.*t)*np.sin(x*pi)*(1.-ramp(t,46.33,46.72)),-.09+0*x)
   E.path(p,col,.031,e=1.71)
   o('bead',T(*p[int(122*(b%1))])@S(.083),white,.0,1.72)
  bunny(E,T(0,.016*cos(7*t),0)@ry(.19*sin(t*3.3)),'jump','shut' if t>47.64 else 'void' if u<.55 else 'star',(cos(t*3.4),.41),.19+.21*E.pulse,tilt=.11*cos(t*4.))
  dial(E,T(0,.2,-1.61)@rz(t*.72)@S(1.951),False)
  motes(E,376,mint,7.,.69)
  push(E,24.,.35);push(E,25.,.42);return
 if k<28.:
  u=on(E,26.,28.);sky(E,'plum');E.orb(2.96+1.01*sm(u),-.14+.31*u,.06,(0,.314,0.),37.,-.17+.34*sin(t*3.0))
  Q=T(0,.329,0)@rz(-t*1.64);dial(E,T(0,.1,-2.)@rz(t*.62)@S(1.77),False)
  for j in range(5):nova(E,Q@rz(j*tau/5.)@T(1.46,0,.31*sin(t*2.+j))@S(.291),'happy',ring=False)
  bunny(E,rz(.23*sin(t*4)),'wave','dizzy',ears=.57+.179*sin(t*4.1),turn=.32*sin(t*3.4),tilt=-.19)
  motes(E,319);push(E,26.,.29);return
 if k<30.:
  u=on(E,28.,30.);sky(E,'ink');z=(u-.5)
  E.orb(8.89-1.2*ease(u),.71-.96*sm(u),-.32+.52*u,(0,.08,-.221),36.,.07+.39*z)
  # Reverse the hands at B.C., keeping angular position continuous.
  A=T(0,.12,-.58)@rz(-.44*t)@S(2.81)
  dt=t-53.96
  dial(E,A,hands=True,clock=2.181-3.33*abs(dt))
  for x,y,r,v in [(-.6,.36,.34,1),(.48,-.52,.37,-1),(-.12,-.54,.213,-2),(.572,.39,.224,1.8),(-.52,-.3,.258,1.65),(0,.45,.225,-1.6)]:wheel(E,A@T(x,y,-.12)@rz(-v*abs(dt)*2.)@S(r),6,True,gold)
  keys(E,T(0,.12,-.761)@rz(t*.67),64,3.55,.645)
  for j in range(4):
   h=t*.74+tau*j/4.;planet(E,T(4.36*cos(h),3.21*sin(h),-.69)@S(.55+.3*cos(j)),[rose,milk,sea,ice][j],j%2==0)
  bunny(E,T(-.71,.02+.25*sin(t*3),.41)@rz(.37*sin(3*t))@ry(.421)@S(.743),'jump','awake',(.76,.3),.13)
  nova(E,T(.91+.27*cos(t*3.),.65+.48*sin(t*3.),.98)@rz(-.18)@S(.514))
  motes(E);push(E,28.,.26);return
 u=on(E,30.,32.);sky(E,'plum','dusk',sm(u))
 E.orb(4.91-1.79*sm(u),-.48+.63*sm(u),.086,(0,.021,.51),38.,-.12+.2*u)
 A=T(-.22+.224*sm(u),.023+.064*cos(t*3.),0.)@ry(.28*(1.-u))
 bunny(E,A,'hug','happy' if u>.52 else 'awake',(.64*(1.-u),-.91),.39,tilt=-.124,nod=.126)
 p=(.983*(1.-sm(u*1.46)),-.44+.75*(1.-sm(u*1.46)),.814)
 nova(E,T(*p)@rz(.22-.36*u)@S(.412),'happy' if u>.54 else 'normal',ring=False)
 for j in range(8):
  Q=rz(t*.48+tau*j/8.)@T(1.7+.38*cos(t*2.+j),0,-.41)@ry(.48*sin(t*3.+j))
  o('heart',Q@S(.216,.21,.08),rose,.24,.31)
 motes(E,282,pale,6.,.62,size=1.21);E.flash=.47*ramp(u,.9,1.)
def narrative(E):
 if E.bar<16:first(E)
 elif E.bar<32:mathverse(E)
 else:story(E)

def chorus(E,final=False):
 t=E.time;k=E.bar-(88. if final else 32.);b=E.beat;o=E.obj
 st=88. if final else 32.
 c='fire' if final else 'dusk'
 sky(E,c);E.sun=(.39,.156,-1.,-.21 if final else .217)
 pace=5.525 if final else 3.315
 foot=abs(sin(pi*b-.54))
 if k<3.:
  u=clamp(k/3.)
  X=-1.16+.69*sm(u)+.048*sin(3.4*t)
  Y=-.089+.114*foot+.096*sin(2.06*t)
  A=T(X,Y,-.1)@ry(1.15-.62*sm(u))@rx(.177)
  if k<1.:
   E.orb(8.3-1.*sm(k),-.29+.34*k,.14-.106*k,(0,.18,-.25),37.,.063-.087*k)
  elif k<1.5:
   v=(k-1.)*2
   E.orb(2.1+.46*v,.215+.33*v,-.203+.19*v,(X,-.97,.096),38.,-.18+.14*v)
  elif k<2:
   v=(k-1.5)*2
   E.orb(2.37+.43*v,.932-.44*v,.05,(X,.4,.141),38.,.108-.15*v)
  else:
   v=k-2;E.orb(6.29+1.73*v,.56-.57*sm(v),.03+.12*v,(0,.21,0.),37.,-.133+.26*v)
  runway(E,-1.657,0,pace,broken=.68 if final else .0)
  if not final:arcade(E,T(0,.85,-7),-t*pace*.53,9)
  else:
   for j in range(8):
    x=((j*4.-pace*.7*t)%32.)-16.
    wheel(E,T(x,-.27+1.35*sin(j*3.71),-4)@rz(t*(1 if j%2==0 else -1))@S(1.82),6,False,dark)
  bunny(E,A,'run','awake' if final or k<1.5 else 'happy',(.7,.24),.3+.11*foot,turn=-.2,nod=-.21,tilt=.043*cos(2*pi*b),speed=1.51)
  fn=lambda s:(1.472+.45*sin(2.5*s),.57+.52*cos(s*3.3),-.23+.48*sin(2.2*s))
  comet(E,fn,1.28,pale,.04,1.);nova(E,T(*fn(t))@ry(-.23)@rz(-.25+.18*sin(3*t))@S(.576),'normal' if final else 'happy')
  motes(E,452,pale,9.5,.081,(0,0,-2.),1.19,-pace)
  if final:
   confetti(E,.86,False,5,(gold,rose,ink));E.tear=.13*E.pulse
  else:confetti(E,.56,True,7,(rose,peach,milk),(0,0,-4.9))
  push(E,st,.73,.316);push(E,st+2,.26)
  return
 if k<4.:
  u=k-3.
  sky(E,c,'plum' if final else 'aurora',sm(u))
  E.orb(8.34+.54*u,-.05-.26*sm(u),.07-.23*sm(u),(0,.38+u*.31,0.),39.,.03+.13*sm(u))
  runway(E,-1.59-u*3.,0,pace,broken=.22+u*1.56)
  E.sun=(.01,.061,-1.,-.19 if final else .26)
  pos=(-1.01+.41*u,.12+1.43*ease(u),0.)
  bunny(E,T(*pos)@ry(.42)@rz(-.32*sm(u)),'jump','awake' if final else 'laugh',(.77,.43),.2,tilt=.156,speed=1.35)
  fn=lambda s:((1.27 if final else .827)+.55*sin(2.81*s),.77+1.41*ease((s-at(st+3.))*.54),.1)
  nova(E,T(*fn(t))@rz(-.23)@S(.58));comet(E,fn,1.16,pale,.047,.78)
  burst(E,(-1.16,-.92,0),u,3.62,168,rose if final else pale)
  motes(E,422,pale,10.,-1.8)
  push(E,st+3.,.24);return
 if k<6:
  u=(k-4.)/2.
  sky(E,'plum' if final else 'blue','blue' if final else 'lagoon',u)
  E.orb(7.35-1.36*u,-.41+.71*u,.24-.43*u,(0,.26,0.),39.,.46*sin(pi*1.48*u))
  if final:
   E.orb(8.12-2.12*sm(u),.42-.71*u,.21-.37*u,(0,.23,0),39.,-.29*sin(u*pi))
   for j in range(9):
    z=((10.83*t+j*4.)%36.)-30.
    if z<3.7:
     A=T(0,0,z)@rz(j*.37+t*.61)@S(2.97)
     o('gear',A,brass if j%2 else dark,.69)
     o('sweep',A@T(0,0,.12)@S(.68),rose,.27,1.17)
   burst(E,(0,0,-1.),clamp(u*1.41),6.43,480,rose)
   confetti(E,.69,False,13,(gold,pale,rose),(0,0,-4))
  else:
   gates(E,rz(.2),9,3.09,gold,1.22,8.68,ice)
  angle=(t-at(st+4.))*1.85
  Q=T(-.817+.52*sin(angle),.28+.58*cos(angle),-.29)@rz(.27*sin(1.5*angle)-.4)@ry(.451)
  bunny(E,Q,'fly','awake' if final else 'happy',(.87,.55),.41,turn=-.039,tilt=.213,speed=1.4)
  fn=lambda s:(1.02+.63*sin((s-at(st+4.))*1.85+1.05),.62+.87*cos((s-at(st+4.))*1.85+1.05),.67+.36*sin(s*3.))
  nova(E,T(*fn(t))@ry(-.14)@rz(sin(angle)*.34)@S(.531),'normal',ring=True)
  comet(E,fn,1.19,pale,.038,.75)
  motes(E,483,pale,9.,0,(0,0,-3.),1.24,0.,9.)
  push(E,st+4.,.55);push(E,st+5.,.13)
  return
 u=(k-6.)/2.
 sky(E,'blue' if final else 'lagoon','dawn' if final else 'rose',sm(u))
 E.orb(8.41-3.61*sm(u),.51-.64*sm(u),.72-.78*sm(u),(0,.27,.08),38.,-.11+.22*u)
 # An orbital keyboard closes around them.
 Q=T(0,0,-.253)@rx(-1.29+1.*sm(u))@rz(t*.8)
 keys(E,Q,70,3.13,.519,1)
 rings(E,T(0,.23,-.19),2.42,.6,num=2)
 bunny(E,T(-.79+.24*u,.21*sin(3.*t),0.)@ry(.68-.33*u)@rz(.153*sin(t*2.4)),'one' if u<.58 else 'reach','awake' if u<.59 else 'love' if not final else 'cry',(.77,.13),.11,tilt=.103,speed=.73)
 nova(E,T(1.29-.62*u,.65+.26*sin(t*2.7),.52)@ry(-.18)@rz(-.141)@S(.571),'happy' if not final else 'normal')
 burst(E,(.06,.23,.34),(u-.5)*1.98,3.56,133,pale)
 motes(E,255,pale);push(E,st+6.,.48)
 if not final:E.iris=1.24-ramp(u,.81,1.)*1.251
def garden(E):
 k=E.bar;t=E.time;b=E.beat;o=E.obj
 if k<44.:
  tomato=k>=42.;i=1 if tomato else 0;u=on(E,40+2*i,42+2*i)
  sky(E,'paper' if tomato else 'jade')
  E.orb(6.45+.68*sm(u),(-.26+.62*u)*(-1 if tomato else 1),.177-.19*u,(0,.185,0),37.,.071*sin(pi*u))
  side=-1 if tomato else 1
  Y=.117+.169*abs(sin(b*pi))
  x=-1.21*side
  bunny(E,T(x,Y,0)@rz(-.08*side+.118*cos(b*pi))@ry(side*.457),'jump' if tomato else 'wave','laugh' if tomato else 'happy',(.96*side,.22),.22,turn=-.15*side,tilt=.15*side,side=side,speed=.73)
  P=T(1.37*side,.254+.28*abs(cos(b*pi)),0)@rz(.18*sin(t*5)-.27*side)@ry(.47*sin(t*2.2))
  produce(E,P@S(.968+.151*E.pulse),i)
  A=T(1.37*side,.34,-.77)@rz(t*.52)
  divisions(E,A,1.83,36,.021,.119,pale,.75,3);o('ring',A@S(1.91),gold,.8);o('thread',A@S(1.44),white,.37,.74)
  for j in range(7):
   Q=A@rz(j*tau/7)@T(2.22,0,-.49)@ry(.31*sin(t*3.+j))@S(.284)
   produce(E,Q,i,False)
  # small travelling star, watching from the wings
  nova(E,T(-.24*side,-.819+.124*sin(5.*t),.31)@rz(.3*sin(6.6*t))@S(.356),'happy',ring=False)
  confetti(E,.59,True,3,(pale,rose if tomato else mint,ivory))
  if not tomato:E.iris=-.01+1.32*ease(u*4.)
  push(E,42.,.31)
  return
 if k<46.:
  u=on(E,44.,46.);sky(E,'rose')
  E.orb(3.33+1.92*sm(u),.24-.37*u,.04,(0,.136,.1),38.,.102*sin(pi*b*.5))
  A=T(0,.053*cos(b*pi),0)@rz(.11*cos(b*pi*.5))
  headstart=ramp(u,.1,.19)
  bunny(E,A,'wave','happy',(.55*sin(3.3*t),.02),.26,turn=.236*sin(t*3.),tilt=-.093,cat=u>.103,arms=[(.66+.54*cos(pi*b),1.1,.62),(.66-.54*cos(pi*b),1.1,.62)])
  # whiskers on both cheeks
  if u>.103:
   H=A@T(0,.299+.016*sin(t*4.6),0)@ry(.236*sin(t*3.))@rz(-.093)
   # three short tabby stripes on the forehead and a luminous purr
   for j in (-1,0,1):
    Q=H@T(j*.121,.295-.027*abs(j),.658+.009*abs(j))@rx(-.53)@rz(j*.23)
    o('leaf',Q@S(.026,.084,.019),pale,.09,1.12)
   if t>82.76:
    for j in range(3):
     r=(j+2.17*(t-82.76))%3
     for side in (-1,1):
      Q=H@T(.8*side,-.143,.382)@rz((-pi/2 if side>0 else pi/2))@S(.197+.171*r)
      a=np.linspace(.891,2.25,22)
      E.path(local(Q,vstack(np.cos(a),np.sin(a),0.)),pale,.012*(1-r/3),e=1.27)
   for s in (-1,1):
    for j in (-1,0,1):
     o('bead',H@T(s*.744,-.176+j*.079,.523)@rz(.22*s*j)@S(.211,.009,.012),milk,0,1.13)
  for i in range(10):
   a=t*.58+i*tau/10.
   Q=T(2.55*cos(a),1.87*sin(a),-.671)@rz(a)
   o('heart',Q@S(.3,.306,.083),rose if i%2 else ivory,.16,.24)
  for s in (-1,1):nova(E,T(s*1.76,.42+.46*sin(t*3.+s),-.08)@rz(.33*s)@S(.411 if s==1 else .34),'happy',ring=False)
  burst(E,(0,.18,0),(u-.096)*2.1,3.41);push(E,44.21,.43);motes(E,241);return
 u=on(E,46.,48.);sky(E,'ink','blue',sm(u))
 E.orb(8.88-1.83*sm(u),-.5+.81*sm(u),-.31+.38*sm(u),(0,.45,0.),37.,.11-.11*u)
 E.sun=(0.,.17,-1.,-.26)
 A=T(0,.05+.14*sin(t*3.2),0)
 H=bunny(E,A,'float','star',(.38*sin(t*3.),.39),.76,.176*sin(t*2.),tilt=.089,speed=.54)
 crown(E,H@T(0,1.36-.72*ease(u*2.18),0)@ry(t*1.63)@S(.81))
 dial(E,T(0,.34,-1.34)@rz(t*.38)@S(2.39),False)
 rings(E,T(0,.35,-.6),2.66,.8,.6,num=2)
 for i in range(6):
  phi=i*pi/3+t*.56
  planet(E,T(3.49*cos(phi),2.69*sin(phi),-.93)@S(.27+(i%3)*.15),[red,cyan,pale][i%3],i%2==0,i%3)
 nova(E,T(1.48,.17+.41*sin(t*3.9),.38)@rz(-.18)@S(.546))
 motes(E,426);push(E,46.,.6)
def story(E):
 k=E.bar
 if k<40:chorus(E)
 elif k<48:garden(E)
 elif k<56:inversions(E)
 elif k<72:loss(E)
 elif E.time<147.534:interlude(E)
 elif E.time<at(88.):execute(E)
 elif k<96:chorus(E,True)
 else:ending(E)

def inversions(E):
 k=E.bar;t=E.time;b=E.beat;o=E.obj
 if k<50.:
  u=on(E,48.,50.);q=ramp(u,.27,.75)
  sky(E,'plum','jade',q);E.sun=(0.,.10,-1.,-.255)
  E.orb(7.02+.5*sin(pi*u),.19-.39*u,.11*sin(u*tau),(0,.21,0.),38.,-.053+.11*u)
  for s in (-1,1):
   a=pi*q
   x=1.51*cos(a)*s;z=1.14*sin(a)*s
   A=T(x,.087+.167*cos(t*3.5+s),z)@ry(-s*.45+.91*q*s+s*.18*sin(pi*u))@rz(.096*s*cos(t*3.))
   bunny(E,A,'wave' if s<0 else 'one','happy' if s<0 else 'awake',(-.61*s,.23),.17,turn=.21*s,tilt=-.14*s,side=-s,accent=red if s<0 else cyan)
   if s>0:
    # second self, sapphire flight cap
    o('halo',A@T(0,1.51,-.08)@rx(pi/2)@S(.876),mint,.3,.94)
   dial(E,T(1.54*s,.23,-2.25)@rz(t*.51*s)@S(2.04),False,c=gold if s<0 else cyan)
  nova(E,T(0,.24+.24*sin(t*3.9),1.03-2.02*sin(pi*q))@rz(t*1.2)@S(.396))
  motes(E,295);E.tear=.51*exp(-19*abs(u-.52));push(E,48.,.36)
  return
 if k<52.:
  u=on(E,50.,52.);q=ramp(t,93.959,94.895)
  sky(E,'dawn','sea',q);E.sun=(-.45+.86*q,.19,-1.,0.)
  E.orb(8.71-.86*u,.33-.57*u,.036+.105*sin(u*pi),(0,.12,0.),37.,.17-.34*u)
  P=rz(-pi*q)
  dial(E,T(0,.24,-2.34)@P@S(2.334),True,clock=E.beat*.89)
  for s in (-1,1):
   Q=P@T(s*2.9,0,-.51)@rz(pi*q)
   if s==1:
    o('ball',Q@S(.661),pale,.07,1.37)
    divisions(E,Q@rz(t*.48),1.26,16,.029,.173,pale,.92,4)
   else:
    o('moon',Q@rz(.51)@S(.91,.912,.245),milk,.26,.62)
    glint(E,Q@T(.56,.08),.21,white)
    glint(E,Q@T(.36,.47),.11,pale)
  bunny(E,T(-.32,.126*sin(3.3*t),.16)@ry(.29)@rz(.22*sin(t*3.2)),'sleep' if u>.57 else 'jump','shut' if u>.61 else 'happy',(.32,.52),.22+.72*q,nod=.19*q,tilt=-.13*q)
  nova(E,T(1.02,.49+.35*sin(2.1*t),.49)@rz(-.19)@S(.48),'shut' if u>.6 else 'normal')
  motes(E,274);push(E,50.,.33);return
 if k<54.:
  u=on(E,52.,54.);sky(E,'ink','fire',u*.6)
  E.orb(7.48-2.07*sm(u),.42-.62*u,-.28+.43*u,(0,.45,0),38.,.17*sin(t*1.5))
  E.sun=(0.,0.,-1.,-.27)
  plinth(E,T(0,-1.71,0),.774,False)
  if t<98.433:
   # The rabbit holds the crossbar first. The next downbeat reverses the roles.
   E.orb(5.81+.38*u,-.22+.44*u,.01,(0,.21,0.),38.,.051*sin(3.06*t))
   A=T(-.865,.03+.113*cos(t*3.),0)@ry(.226)@rz(-.081)
   ang=2.035+.29*sin(pi*b)
   bunny(E,A,'float','happy',(.81,-.52),.163,turn=.31,nod=.086,tilt=.13,arms=[(.66,.36,.52),(ang,.23,.29)])
   F=A@T(.356,-.48,0)@rz(ang)@rx(-.23)@T(0,-.297)@rx(-.29)@rz(-.13)@T(0,-.24)
   w=point(F)
   Q=T(*(w+v3([1.055,.27,.011])))@rz(.19*cos(pi*b))@ry(.28*sin(pi*b))
   o('rod',segment(w,point(Q,-.835,0,0),.038),brass,.68)
   for j in range(2):o('box',Q@ry(j*pi*.5)@S(.86 if j==0 else .51,.053,.061),gold,.73)
   N=T(*(point(Q)+v3([.23*sin(pi*b),-1.07+.09*cos(2*pi*b),.062])))@rz(.29*cos(pi*b))@S(.521)
   for d in [-1,1]:
    j=point(Q,d*.681,0,.013)
    o('rod',segment(j,point(N,.67*d,.0,.01),.008),pale,.43,1.037)
    o('bead',T(*j)@S(.058),pale,.37)
   nova(E,N,'normal',ring=False)
   rings(E,T(0,.18,-.87),2.363,.19,.66,num=2)
   motes(E,262);push(E,52.,.33)
   return
  E.flash=.39*exp(-max(.0,t-98.433)*8.5)
  E.orb(8.28-.7*u,.42-.62*u,-.17+.29*u,(0,.74,0),38.,.132*sin(t*1.5))
  # The two alternating winds pull the puppet's strings
  A=T(0,-.13+.33*abs(sin(pi*b)),0)@rz(.17*cos(pi*b))
  Q=T(0,2.43+.16*sin(pi*b),0)@rz(.21*cos(pi*b))@ry(t*.62)
  for j in range(2):o('box',Q@ry(j*pi*.5)@S(1.29,.081,.083),gold,.71)
  joints=[]
  for s in (-1,1):
   angle=1.112+.91*cos(pi*b)*s
   joints.append((angle,.16,.21))
   F=A@T(.356*s,-.48,.00)@rz(s*angle)@rx(-.16)@T(0,-.297)@rx(-.21)@rz(-s*.13)@T(0,-.175)
   a=point(Q,s*1.13,0,0);c=point(F)
   o('rod',segment(a,c,.008),pale,.3,.84)
   o('bead',T(*a)@S(.056),pale,.62)
   o('rod',segment(point(Q,0.,0,s*1.13),point(A,.382*s,.4,-.18),.008),pale,.23,.84)
  bunny(E,A,'run','void' if u>.54 else 'awake',(.28*cos(pi*b),.94),.34,tilt=.16*cos(pi*b),arms=joints)
  nova(E,T(*(point(Q)+v3([.093*sin(t*3.2),.348,.21])))@rz(-.196)@S(.46))
  rings(E,T(0,.18,-.87),3.11,.31,.66,num=2)
  motes(E,320);push(E,52.,.33);return
 u=on(E,54.,56.);sky(E,'plum','blue',sm(u))
 E.orb(9.79-3.56*sm(u),.03,.09,(0,0,0),39.,-.15+.29*u)
 # radial music-box kaleidoscope
 for j in range(8):
  a=j*pi/4+t*.76
  P=rz(a)@T(0,2.54+.28*sin(pi*b),-.21)@rz(pi)
  o('heart',P@S(.49,.73,.191),[rose,cyan][j%2],.14,.63)
  nova(E,rz(a+pi/8)@T(0,2.14,-.17)@rz(pi)@S(.461),'shut',ring=False)
 keys(E,rz(-t*.7),64,3.39,.432)
 for j in range(4):o('thread',T(0,0,-.79)@rz(.5*j)@S(1.13+.086*j),pale,.43,.91)
 A=T(0,-.24,0)@ry(tau*sm(u))@rz(.37*sin(2.*t))@S(.789)
 bunny(E,A,'float','shut',ears=.54)
 motes(E,330);E.flash=.34*ramp(u,.9,1.);push(E,54.,.35)

def shards(E,Q,u,n=598,heart=False,reverse=False,tint=pale):
 # Seeds distributed through the outline, then carried into separate orbits.
 a,b,c,d,e,f,g,h,j,l=seed(n,10 if heart else 9)
 ang=a*tau;r=np.sqrt(c)
 if heart:
  x=r*np.sin(ang)**3;y=r*(13*np.cos(ang)-5*np.cos(2*ang)-2*np.cos(3*ang)-np.cos(4*ang)+2)/16
 else:
  r=r*(.635+.24*np.cos(4*ang)+.082*np.cos(8*ang)+.035*np.cos(12*ang))
  x=r*np.cos(ang);y=r*np.sin(ang)*1.13
 z=(d-.5)*.278
 t=E.time;q=1-u if reverse else u
 w=np.clip((q-.36*j)*1.57,0,1)
 mag=w*(.63+.37*w)*(.51+g*1.03)
 a1=ang+w*(1.02+b*2.21)
 x+=np.cos(a1)*mag*6.;y+=np.sin(a1)*mag*4.-w*w*1.36;z+=(e-.57)*mag*7.
 rr=(.019+.039*h)*(1.-.67*w)
 m=Q@arrayM(x,y,z,rr,rr,rr,f*tau+w*t*1.63,b*tau+w*t*.8)
 E.batch('box',m[::2],tint,.37,.89);E.batch('box',m[1::2],rose if heart else gold,.62,.31)
def waves(E,y=-2.,r=2.,col=mint):
 o=E.obj
 for j in range(6):
  f=(j+E.beat*.54)%6.;p=(f+.061)*r*.58
  o('thread' if j%2 else 'line',T(0,y+.009*j,0)@rx(pi/2)@S(p),col,.26,1.14-.17*f)
def loss(E):
 k=E.bar;b=E.beat;t=E.time;o=E.obj
 if k<58.:
  u=on(E,56.,58.);sky(E,'sea')
  E.orb(8.37-1.29*sm(u),-.64+.79*u,.711-.672*u,(0,-.36,0.),39.,.1-.21*u)
  waves(E,-1.86,2.08,pale)
  A=T(-1.13+.24*u,-.04+.178*sin(t*3.46),-.06)@ry(.76)@rz(-.16)
  bunny(E,A,'one','awake',(.74,.12),.21,nod=.013,tilt=.22)
  nova(E,T(1.33-.29*u,.39+.39*sin(3.46*t),0.)@ry(-.36)@rz(.13)@S(.711),'happy')
  # repeated pulses crossing between the two companions
  for j in range(4):
   q=(b*.35+j)%4.;s=.12+.144*q
   o('ring',T(-.522+.38*q,.156+.164*sin(t*3.4),.08)@ry(1.39)@S(s),mint,.1,1.6-.26*q)
  motes(E,323);push(E,56.,.38);return
 if k<60.:
  u=on(E,58.,60.);sky(E,'dusk','sea',ramp(u,.58,1.))
  E.orb(4.98-1.18*sm(u),.32-.52*u,.036,(0,.254,.37),37.,-.17+.18*u)
  A=T(-.628,.01+.069*sin(3.4*t),0)@ry(.334)@rz(.074)
  bunny(E,A,'one','happy' if u<.72 else 'awake',(.91,.08),.09,tilt=.056,speed=.7)
  nova(E,T(.796,.33+.11*sin(3.4*t+.94),.41)@ry(-.26)@rz(.11)@S(.82),'happy' if u<.51 else 'shut')
  for j in range(11):
   a=j*tau/11+t*.5
   A=T(2.33*cos(a),1.69*sin(a),-.85)@rz(a)
   o('heart',A@S(.17,.17,.064),rose,.09,.54)
  motes(E,277);E.tear=.28*ramp(u,.8,1.);push(E,58.,.28);return
 if k<64.:
  u=on(E,60.,64.);sky(E,'sea','void',sm(u*1.53))
  E.sun=(-.38,.16,-1.,-.17)
  # Six echoes. Each repeat takes one more piece of the star.
  hits=(111.234,112.375,113.268,114.181,115.019,115.902)
  echo=sum(t>=p for p in hits)
  phase=clamp((t-hits[echo-1])/.86) if echo else 1.
  m=(max(0,echo-1)+ease(phase*1.9))/6. if echo else 0.
  if echo and phase<.88:
   Q=T(.942+1.38*m,.41+.36*m+.12*sin(t*4.),-.43*m)
   o('thread',Q@S(.59+ease(phase)*.73),ice,.24,1.36*(1-phase))

  E.orb(6.62+2.52*m+.71*u,.12-.31*u,.025+.181*u,(0,.22-.21*u,0.),37.,.019*sin(t*2.))
  E.tear=(.012+.56*exp(-9.*phase))*(0. if not echo else 1.)
  E.punch=E.pulse*.26+.41*E.tear
  bunny(E,T(-1.07+.26*u,.091+.142*sin(t*2.7),.066)@ry(.498+.39*m)@rz(-.099-.24*m),'one','fear' if m<.67 else 'sad',(.96,.21),.21+.48*m,nod=-.05,tilt=.19,speed=1.09)
  Q=T(.942+1.38*m,.41+.36*m+.12*sin(t*4.),-.43*m)@rz(.236+.29*m)@S(.705)
  if m<.93:nova(E,Q@S(.99-m*.86),'shut',1.-m*.86,ring=m<.29)
  if m>.016:shards(E,Q,min(.998,m*1.035),434)
  motes(E,285,pale,9.,.19,(0,0,-3.),.91)
  waves(E,-1.99,2.1,sea)
  if m>.986:
   E.text('you == null',.689,.395,.165,'mono',ice,ramp(m,.986,1.)*.97,spacing=.043,shadow=.83)
  return
 if k<66.:
  u=on(E,64.,66.);sky(E,'dark')
  E.orb(3.28+.95*sm(u),.09-.36*u,-.086+.14*u,(0,.194,.31),38.,-.06+.13*u)
  A=T(0,.033*sin(t*4.),0)@ry(.13)
  H=bunny(E,A,'hug','sad' if u<.58 else 'cry',(.3,-.85),.7+.25*u,turn=-.31*u,nod=.33*u,tilt=.102)
  P=T(.119,-.376,.887)@rz(.24)@S(.513)
  shards(E,P,u,340)
  motes(E,198,ice,6.,-.37,size=.88);push(E,64.,.28);return
 if k<68.:
  u=on(E,66.,68.);sky(E,'void','plum',u*.69)
  E.orb(6.81+3.07*sm(u),.64-.74*u,.1+.28*u,(0,-.01,0.),37.,.121-.26*u)
  A=T(-.061,-.25-.37*u,0.)@ry(-.23)@rz(.05*sin(2.*t))
  bunny(E,A,'huddle','cry',(.0,-.71),.922,turn=.06,nod=.37,tilt=.093)
  waves(E,-1.83,2.6,cyan)
  # Broken pieces of a red heart become a storm
  shards(E,T(0,.754,-1.91)@S(2.13),clamp(.09+.72*u),774,True,False,rose)
  motes(E,213,ice,8.,-1.4);push(E,66.,.23);return
 if k<70.:
  u=on(E,68.,70.);sky(E,'plum','fire',sm(u))
  E.orb(8.93-2.57*sm(u),-.36+.46*u,-.29+.19*u,(0,.015,0.),38.,-.13+.26*u)
  E.sun=(0.,.13,-1.,-.23)
  A=T(0,.02+.18*sin(t*3.51),0.)@ry(-.241+.46*u)
  H=bunny(E,A,'jump' if u<.56 else 'reach','fear',(.21,.89),.18+.39*u,nod=-.34+.17*u,tilt=-.13)
  crown(E,T(0,1.69+.66*u,-.74)@ry(t*2.2)@rz(.54*u)@S(.93+.46*u))
  clockwork(E,T(0,.28,-2.13)@rz(-t*.91)@S(3.03),-1,brass)
  for s in (-1,1):
   A=T(s*(3.77-1.37*u),0.,.0)@rz(-s*.19)@ry(-s*.28)
   o('box',A@S(.105,1.88,.076),red,.12,.82)
   for j in (-1,1):o('box',A@T(-s*.39,1.82*j)@S(.492,.094,.071),red,.14,.84)
  motes(E,384,rose,8.,1.21);push(E,68.,.28)
  E.tear=.19*E.pulse;return
 u=on(E,70.,72.)
 sky(E,'fire');E.sun=(0.,0.,-1.,-.226)
 E.orb(4.18+4.16*sm(u),.04-.23*u,.07-.14*u,(-.02,.21,0),36.,.26*u-.14)
 E.tear=.14+.49*E.pulse
 E.punch=.58*E.pulse
 x=-1.43*ease(u*2.)
 A=T(x,.1*sin(t*4.1),0)@ry(.4*sm(u))
 bunny(E,A,'reach','fail' if u<.36 or b%2<.43 else 'fear',(.4,-.36),.63+.14*sin(t*4.),nod=.22,tilt=.058*sin(t*9.))
 gates(E,T(-1.44,0,0),9,2.73,ink,1.12,-5.2,red)
 motes(E,431,rose,10.,1.13,(0,0,-2),1.19,0.,-3.2)
 E.text('ERROR',.712,.474,.245,'display',milk,ramp(u,.17,.42)*.96,crop=ease((u-.16)*3.33),shadow=.38)
 E.text('missing argument  /  you',.712,.627,.27,'mono',white,ramp(u,.39,.57),crop=ease((u-.35)*2.39),shadow=.4)
 E.fade=1.-.87*ramp(u,.9,1.)

def interlude(E):
 k=E.bar;t=E.time;o=E.obj
 if k<74:
  u=on(E,72.,74.);sky(E,'dark');E.env=(.2,0,.47,0)
  E.fade=.18+.82*ramp(u,0.,.24)
  # One bead of light wells up and rolls down the porcelain face.
  v=ramp(u,.42,1.)
  H=ry(-.135+.09*u)@rz(-.13)
  pos=point(H,.24,-.091-.32*v,.751-.134*v)
  E.orb(1.03+.34*u,.23-.29*u,.04,(.146,-.057-.28*v,.69),29.,.12)
  head(E,H,'sad',(.1,-.81),.72)
  o('bead',T(*pos)@S(.014+.054*u,.019+.076*u,.058),cyan,.61,.83)
  o('bead',T(*pos)@T(-.014,.021,.036)@S(.014),ice,0,1.71)
  glint(E,T(*pos)@T(.027,-.016,.041),.038+.022*cos(t*4.),ice,1.64)
  E.blur=4.71;E.bloom=.94;return
 if k<76:
  u=on(E,74.,76.);sky(E,'void')
  E.sun=(0.,.126,-1.,-.163)
  E.orb(4.96+3.36*sm(u),.047*cos(t),.035+.263*u,(0,-.143-1.62*sm(u),0),37.,.03)
  p=clamp(u/.493)
  if u<.528:
   A=T(0,1.31-3.43*p*p,.14)@S(.196)
   o('leaf',A@S(.77,1.51,.77),cyan,.38,1.06)
   o('ball',A@T(0,-.32)@S(.8),cyan,.39,.9)
   glint(E,A@T(-.28,-.36,.69),.53,white,1.92)
  if u>.46:
   v=clamp((u-.46)/.54)
   for j in range(6):
    r=5.46*ease(v*.85-j*.061)
    if r>.019:o('thread',T(0,-2.04+j*.009,.13)@rx(pi/2)@S(r),ice,.21,1.4-j*.1)
   burst(E,(0,-2.03,.14),v,2.43,125,mint)
   Q=T(0,-1.961+.47*ease(v),.13)@S(.24*ease(v*2.))
   if v>.01:o('heart',Q@ry(.42*sin(t*2.7))@S(1,1,.26),red,.23,1.055)
  motes(E,266,ice,9.,-.56,(0,.11,-1.3),1.21);return
 if k<78.:
  u=on(E,76.,78.);sky(E,'void','deep',sm(u))
  E.orb(6.7+2.78*u,.41-.79*u,.11-.2*u,(0,.163,0),36.,-.143+.43*u)
  Q=rz(.38*sin(t*1.8))@ry(-.52+.89*u)
  bunny(E,Q@S(.81),'huddle','shut',ears=.91,nod=.419)
  a,b,c,d,q,h,j,f,g,l=seed(995,55)
  r=.68+(1.-.76*sm(u))*a*6.22
  angle=4.34*a+2.*pi*b+t*.9
  # A rising spiral of old fragments
  P=arrayM(r*np.cos(angle),11.*((t*.16+d)%1.-.5),r*np.sin(angle),.018+.066*h,.023+.087*c,.015+.036*q,t*.81+f*7,g*12+t*.55)
  E.batch('box',P[::4],pale,.67,.82)
  E.batch('box',P[1::4],red,.13,.37)
  E.batch('box',P[2::4],cyan,.53,.28)
  E.batch('box',P[3::4],dark,.26)
  motes(E,352,ice,10.,2.27)
  return
 u=clamp((t-at(78.))/(147.534-at(78.)));sky(E,'deep','fire',sm(u))
 E.sun=(0.,.06,-1.,-.267)
 E.orb(8.9-5.98*sm(u),.41-.42*u,.031,(0,.18+.21*u,.13),36.,.19-.17*u)
 dial(E,T(0,.28,-1.89)@rz(1.16*t)@S(2.6),False)
 for i in range(4):
  Q=T(0,.27,-.66)@rz((1.41+.25*i)*t)@ry(.43*i)@S(2.09+.31*i)
  o('sweep',Q,rose,.16,1.27)
 bunny(E,T(0,.1*sin(t*3.1),0),'jump' if u>.63 else 'float','shut' if u<.64 else 'fear',(0.,0.),.89-.81*sm(u),nod=.41-.62*sm(u))
 motes(E,452,rose,8.,2.1,(0,0,-2.6),1.46,0,4.3)
 E.tear=.68*ramp(u,.66,1.)*E.attack;E.flash=.43*ramp(u,.92,1.)

def locks(E,M,tick,size):
 o=E.obj
 Q=M@S(size)
 for j in range(12):
  A=Q@rz(-j*tau/12)
  p=clamp(tick-j);r=1.13-.24*ease(p*3.4) if tick>=j else 1.13
  o('brick',A@T(0,r)@S(.158,.211,.083),ink if j>tick else wine,.41)
  o('brick',A@T(0,r,.087)@S(.133,.174,.026),slate if j>tick else red,.26,.13 if j>tick else .72)
  o('shard',A@T(0,r,.126)@S(.079,.104,.032),slate if j>tick else pale,.27,.12 if j>tick else 1.21)
  if j==int(tick):
   o('thread',A@T(0,r,.146)@S(.24+.19*p),pale,.47,1.24-.91*p)
 o('ring',Q@S(.647),gold,.82);o('thread',Q@S(.616),rose,.21,1.38)
 divisions(E,Q,1.43,96,.003,.031,rose,.94,8)
 o('thread',Q@S(1.468),rose,.19,1.1)
def execute(E):
 k=E.bar;t=E.time;o=E.obj
 num=[158.758,159.233,159.683,160.103,160.489,160.929,161.41]
 cues=[147.534,148.44,149.29,150.12,151.16,151.99,152.99,153.91,154.91,155.77,156.71,157.61,num[0]]
 tick=int(np.searchsorted(cues,t,side='right'))-1
 if t<num[0]:
  u=clamp((t-cues[tick])/(cues[tick+1]-cues[tick]));v=(tick%2+u)/2.
  hit=exp(-u*8.)
  sky(E,'fire');E.sun=(0.,.04,-1.,-.29)
  E.tear=.38*hit+.043*E.attack;E.punch=.76*hit
  E.flash=.185*hit;E.flashcol='ffb69b'
  if tick<2 or tick in (4,5,8,9):
   # radial lock skipping forward in twelve steps
   n=tick//4
   r=[8.23,6.3,7.31][n]-.75*v+.36*hit
   E.orb(r,[.42,-.56,.28][n]*(1.-v*1.61),.16*cos(2.74*v),(.0,.01,0.),38.,(-.12+.31*v)*(1 if n!=1 else -1))
   Q=rz(-.29*(tick+ease(u))+.22*t)
   wheel(E,Q@T(0,0,-.61)@S(2.86),12,True,brass,dark)
   o('cyl',Q@T(0,0,-.28)@rx(pi/2)@S(1.661,.159,1.661),ink,.21)
   locks(E,Q,tick+u,2.17)
   if n==0:
    o('heart',ry(.18+.61*sin(t*4))@S(.81,.82,.24)@S(1.+.14*hit),red,.16,.72)
   if n==1:
    Q=ry(.43*sin(t*4.6))@S(.92)
    shards(E,Q,.16+.23*v,490,False)
   if n==2:
    bunny(E,T(0,-.23,.41)@ry(.36*sin(t*4.))@S(.674),'float','shut' if tick==8 else 'fear',ears=.44,nod=.21-v*.36)
   for j in range(4):
    a=j*pi/2+.48
    wheel(E,T(3.68*cos(a),3.68*sin(a),-.92)@rz(-t*1.47)@S(1.28),5,False,brass)
   motes(E,390,rose,8.,1.44)
  elif tick in (2,3):
   E.orb(2.34+1.03*v+.23*hit,(-.58 if tick==2 else .58)*(.96-.59*u),.064,(0,.333,.31),37.,-.18+.36*v)
   bunny(E,I,'float','fail' if tick==2 else 'fear',(.43*sin(t*5),-.29),.44,turn=-.23+.62*v,nod=.1,tilt=-.19+.28*v)
   locks(E,T(0,.24,-1.11)@rz(t*.71),tick+u,1.67)
   motes(E,236,rose,5.,.43,size=.67)
  elif tick in (6,7):
   E.orb(7.97-1.98*v,.73-1.26*v,-.33+.39*v,(.0,.016,0.),37.,.17-.36*v)
   dial(E,T(0,.21,-2.7)@rz(t)@S(2.83),True,clock=t*3.9,c=brass,ec=rose)
   for i in range(8):
    R=ry(i*pi/8+t*1.13)@S(2.32-.39*v)
    o('thread',R,rose,.17,1.23)
   bunny(E,rz(-.29+.52*v),'huddle','cry',(.0,-.61),.93,nod=.36)
   Q=T(0,-.49,0)@rx(1.96)@rz(-1.44*t)
   locks(E,Q,tick+u,2.39)
   motes(E,423,rose,8,.93,(0,0,-3),1.,0,4.7)
  else:
   if tick==10:
    E.orb(1.58-.41*u,.43-.62*u,-.064,(0,-.658,.326),38.,.13-.18*u)
    bunny(E,I,'sleep','shut',ears=.67,light=.67+hit*.53)
    locks(E,T(0,-.658,.451)@rz(-t*.77),tick+u,.355)
   else:
    E.orb(1.93+.74*sm(u),-.081+.16*u,.02,(0,.298,.337),32.,-.06+.12*u)
    bunny(E,I,'float','shut' if u<.47 else 'star',ears=.17,nod=.14-.22*u)
    locks(E,T(0,.28,-.981)@rz(t*.76),tick+u,1.596)
    if u>.46:
     f=clamp((u-.46)*1.84)
     for j in range(12):
      q=j*tau/12.+.17*t
      R=T(0,.28,.82)@rz(q)@T(.529+ease(f)*.81,0,0)@rz(-q)
      glint(E,R,max(.002,(1.-f)*.071),pale,1.42)
  return
 idx=int(np.searchsorted(num,t,side='right'))-1
 if idx<6:
  u=clamp((t-num[idx])/(num[idx+1]-num[idx]))
  sky(E,'ink' if idx<3 else 'fire')
  E.sun=(.0,0.,-1.,-.26);E.bloom=.69
  E.orb(7.32-.62*ease(u),.0,.0,(0.,0.,0.),36.,.0)
  Q=rz((idx+.51*ease(u))*pi/3)
  o('cyl',T(0,0,-.14)@rx(pi/2)@S(1.5,.12,1.5),ink,.32)
  locks(E,Q,11.99,2.239)
  dial(E,Q@S(1.36),False,c=gold,ec=milk)
  for j in [-1,1]:
   wheel(E,T(j*3.87,0,-.63)@rz(t*2.1*j)@S(1.38),8,False)
   for l in range(3):
    o('shard',T(j*(2.64+l*.28),0,.28)@S(.135,.216,.058),pale if l<3-u*3. else red,.45,1.01)
  E.text(str(idx+1),.5,.5,.099 if idx==0 else .133,'display',white,1.,height=.36+.078*exp(-9*u),shadow=.4)
  E.tear=.25*exp(-u*7.);E.punch=.87*exp(-u*6.);E.flash=.124*exp(-u*7.);return
 u=clamp((t-num[-1])/(at(88.)-num[-1]))
 sky(E,'fire','dusk',sm(u))
 E.orb(5.12+2.88*u,.11-.29*u,0.,(0,.2,0),39.,.11-.18*u)
 rings(E,T(0,0,-.7),2.47,.78,2.34,brass,pale,4)
 o('heart',T(0,.11,0)@ry(.31*sin(t*5.6))@S(1.131,1.117,.223)@S(1+.19*E.pulse),red,.17,.46)
 burst(E,(0,0,-.01),u,5.19,453,pale)
 motes(E,434,pale,10.,.2,(0,0,-3),1.31,0.,7.33)
 E.tear=.071+.22*E.pulse;E.flash=.18*(1.-u)+.71*ramp(u,.83,1.)
 E.text('run();',.5,.514,.326,'serif',white,ramp(u,.0,.138)*ramp(u,.95,.78),weight=650,shadow=.72)

def lanterns(E,depth=-3.):
 o=E.obj;t=E.time
 for i in range(23):
  q=((i*5.562)%1.-.5)*22.;z=depth-(i*2.878)%6.
  y=(t*(.33+.12*(i%3))+i*2.51)%11.-3.44
  A=T(q,y,z)@rz(.14*cos(t*1.9+i))@S(.156+.12*(i%3))
  o('brick',A@S(.465,.666,.456),pale,.18,1.27)
  o('rod',A@T(0,-.65,0)@S(.49,.064,.48),gold,.71)
  o('rod',A@T(0,.68,0)@S(.479,.061,.476),rose,.34,.73)
def ending(E):
 k=E.bar;t=E.time;b=E.beat;o=E.obj
 if k<98.:
  u=on(E,96.,98.);sky(E,'dawn','dusk',sm(u)*.8)
  E.sun=(-.48,.14,-1.,.184)
  E.orb(5.36-1.95*sm(u),.239-.473*sm(u),.156-.19*u,(0.,.052,.38),38.,-.171+.186*u)
  A=T(-.4+.34*sm(u*1.6),.073*sin(3.*t),0)@ry(.283*(1.-u))
  bunny(E,A,'hug','cry' if u<.28 else 'shut' if u<.66 else 'happy',(.43,-.58),.29+.32*sm(u),nod=.204*sm(u),tilt=-.16*sm(u),speed=.51)
  Q=T(.87-.83*sm(u*1.58),.39-.729*sm(u*1.49)+.06*sin(3*t),.811)@rz(.28-.476*sm(u))@S(.492-.061*sm(u))
  nova(E,Q,'happy' if u>.52 else 'normal',ring=False)
  burst(E,(0.,-.37,.43),(u-.49)*1.94,2.25,166,pale)
  confetti(E,.61,True,9,(milk,pale,rose),(0,0,-4.2))
  lanterns(E);motes(E,247,pale)
  push(E,96.,.5)
  return
 if k<100.:
  u=on(E,98.,100.);sky(E,'dusk','sea',u*.91);E.sun=(.44,.13,-1.,.23)
  E.orb(8.49+.69*sin(u*pi),-.47+.79*sm(u),.11-.18*u,(0,.06,0),37.,.06-.14*u)
  # A swept crescent cradles the pair above the water.
  A=T(-.27,.23+.17*cos(t*2.12),0)@rz(.114*sin(t*2.))
  o('moon',A@T(-.27,.19,-.165)@rz(1.03)@S(2.63,2.84,.685),pale,.65,.37)
  for s in [-1,1]:
   R=A@T(s*1.91,-.294 if s>0 else .93,-.1)
   for j in range(3):
    l=.78+j*.31
    x=(j-1)*.36
    o('rod',R@T(x,-l/2,0)@S(.007,l/2,.007),gold,.43,.45)
    o('star',R@T(x,-l,0)@ry(t*1.7)@S(.133,.139,.047),pale,.57,.68)
  A=A@T(-.27,-.04,.516)
  bunny(E,A@ry(.34)@S(.76),'sit','happy',(.9,.79),.16,turn=.13,nod=-.206,tilt=.183,speed=.84)
  nova(E,A@T(1.12,.876+.13*cos(4.*t),.12)@ry(-.34)@rz(-.187)@S(.61),'happy')
  lanterns(E);motes(E,421,pale);push(E,98.,.28)
  return
 if k<102.:
  u=on(E,100.,102.);sky(E,'blue','plum',sm(u))
  E.sun=(-.468,.23,-1.,-.12)
  E.orb(9.87-1.08*u,-.19+.47*u,.08-.18*u,(0,-.031,0),38.,-.088+.176*u)
  # Heart curve, traced from the cusp by the two orbital lights.
  def cord(a,scale=1.):
   return vstack(scale*2.98*np.sin(a)**3,scale*.168*(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a)+2),-.58+.25*np.sin(a*2.))
  for sign in (-1,1):
   f=min(1.,u*1.32)
   v=np.linspace(.0,pi*.98*max(.0001,ease(f*.76)),121)*sign
   for j in range(3):
    P=cord(v,1.+.052*j)
    E.path(P,[rose,pale,white][j],[.048,.019,.009][j],e=1.27,m=.29)
   pts=cord(v[::3],1.112)
   E.batch('bead',arrayM(*pts.T,.037),pale,.46,.98)
   glint(E,T(*P[-1]),.237,pale)
  A=T(-.51,.027+.092*cos(3.1*t),.05)@ry(.386)@rz(.161)
  bunny(E,A@S(.689),'one','love',(.72,.32),.13,turn=.081,nod=-.06,tilt=.118)
  nova(E,T(.811,.37+.21*sin(t*2.67),.24)@ry(-.22)@rz(-.18)@S(.47),'happy')
  for j in (-1,1):
   # coordinate axes and calibrated ticks coincide with the growth of the curve
   amp=ease(u*2.41)
   if amp>.005:
    o('rod',T(j*1.832*amp,0,-.991)@rz(pi/2)@S(.005,1.832*amp,.005),pale,.24,.86)
    o('rod',T(0,j*1.355*amp,-.991)@S(.005,1.355*amp,.005),pale,.24,.86)
    for m in range(1,11):
     if m>amp*10:continue
     o('box',T(j*.341*m,0,-.99)@S(.007,.041 if m%2 else .061,.008),pale,.22,.84)
     o('box',T(0,j*.253*m,-.99)@S(.041 if m%2 else .061,.007,.008),pale,.22,.84)
  burst(E,(0,-2.3,-.51),(u-.76)*4.15,2.71,164,rose)
  motes(E,433);push(E,100.,.29);return
 if k<104.:
  u=on(E,102.,104.);sky(E,'dusk','sea',sm(u));E.sun=(-.49,.166,-1.,.147)
  E.orb(5.42+3.13*sm(u),-.11+.117*u,.011,(.35,.19,0),36.,.041-.08*u)
  Q=T(-.681-.41*u,.066*sin(t*3.),0.)@ry(.69+.41*u)@rz(-.216+.23*u)
  bunny(E,Q,'one','awake' if u<.41 else 'happy',(.96,.51),.14+.29*u,turn=-.126,nod=-.14-.331*u,tilt=.14,speed=.31)
  def fn(s):
   q=clamp((s-at(102.))/(8.*B));q=q*q
   return (.68+2.78*q,.39+1.738*q+.24*sin(3.92*s),.42-.77*q)
  nova(E,T(*fn(t))@ry(-.241)@rz(-.174+.15*cos(t*3.))@S(.538-.25*u),'happy')
  comet(E,fn,1.81,pale,.031,.58)
  motes(E,237,ice)
  E.text('free(you);',.719,.673,.221,'serif',white,ramp(u,.15,.36)*ramp(u,.982,.84),weight=653,crop=ease((u-.19)*2.76),shadow=.97)
  push(E,102.,.29)
  return
 if k<108.:
  u=on(E,104.,108.);sky(E,'sea','deep',sm(u));E.sun=(-.764,.128,-1.,.139-.129*u)
  E.env=(E.env[0],E.env[1],E.env[2],-2.22-6.1*u*u)
  # Pull away to reveal the music box.
  E.orb(5.7+6.83*sm(u),.29+.68*sm(u),-.036+.211*u,(0,.15,0.),36.,.087-.13*u)
  A=T(0,.026+.053*cos(t*2.1),0)@ry(.69)
  bunny(E,A,'float' if u<.46 else 'sleep','awake' if u<.66 else 'shut',(.84,.66),.233+.59*sm(u),turn=.23,nod=-.42+.744*sm(u),tilt=.143,speed=.31,light=1.-.52*sm(u))
  plinth(E,T(0,-1.595,0),1.04)
  # Golden meridians return, enclosing only one of the two.
  for j in range(9):
   q=ramp(u,.07+.041*j,.369+.041*j)
   if q<.01:continue
   Q=ry(j*pi/9.+t*.178)@T(0,-1.549,0)@S(2.286,4.23*q,.63)
   o('arc',Q,gold,.71,.27)
  Q=T(0,-1.553+4.23*sm(u*1.63),0)
  if u>.45:
   o('cyl',Q@S(.364,.126,.364),gold,.79)
   o('donut',Q@T(0,.359)@ry(t*.69)@S(.246),pale,.66,.3)
  def fn(s):
   q=clamp((s-at(104.))/(4*4*B));return (1.95+1.27*q,1.019+.81*q+.297*cos(2.3*s),.12-2.97*q*q)
  nova(E,T(*fn(t))@rz(-.26)@ry(.74*u)@S(.41-.12*sm(u)),'happy')
  comet(E,fn,1.87,pale,.026,.51)
  motes(E,436,pale,15.,.18,(0,0,-2.))
  push(E,104.,.38)
  return
 if t<204.84:
  u=clamp((t-at(108.))/(204.84-at(108.)));sky(E,'deep','dark',sm(u))
  E.sun=(-.41,.16,-1.,-.171)
  E.orb(12.96+6.48*sm(u),.37-.286*u,.181-.197*u,(1.21,.43,0.),36.,-.026)
  P=T(-1.42,0.,-.5)
  plinth(E,P@T(0,-1.592,0),1.04)
  for j in range(9):o('arc',P@ry(j*pi/9.+t*.178)@T(0,-1.549,0)@S(2.286,4.23,.63),gold,.71,.27)
  Q=P@T(0,2.68,0)
  o('cyl',Q@S(.364,.126,.364),gold,.79)
  o('donut',Q@T(0,.359)@ry(t*.69)@S(.246),pale,.66,.3)
  bunny(E,P@ry(.42),'sleep','shut',ears=.843,turn=.21,nod=.36,speed=.14,light=.64-.49*u)
  def fn(s):
   q=clamp((s-at(108.))/(204.84-at(108.)))
   return (4.21+6.15*q,1.76+2.26*q*q+.31*sin(4.14*q),-.41-q*2)
  nova(E,T(*fn(t))@rz(-.56*u)@S(.51-.315*u),'shut',ring=False)
  comet(E,fn,2.94,pale,.031,.6)
  motes(E,689,ice,22.,.19,(0.,.18,-1.),1.26)
  return
 if t<206.835:
  mechanical(E,clamp((t-204.84)/1.995),True)
  if t>206.42:E.fade*=ramp(t,206.82,206.44)
  return
 # coda
 u=clamp((t-206.835)/(DURATION-206.835));sky(E,'dark')
 a=ramp(u,0.,.149)*ramp(u,1.,.89)
 E.fade=a;E.env=(.379,0.,.541,0.)
 E.camera((0,0,7.27),(0,0,0.),38.)
 nova(E,T(0,1.343+.047*sin(t*4.),0)@rz(.18*sin(2*t))@S(.4),'happy' if u>.44 else 'shut',ring=False)
 motes(E,171,pale,10.,.17,(0.,0.,-3.),.83)
 E.text('world.execute(me);',.5,.412,.421,'serif',milk,a,weight=546)
 E.text('M U S I C    /    M I L I',.5,.555,.186,'sans',pale,a,.06,674)
 E.text('UNOFFICIAL  FAN  MV',.5,.702,.232,'mono',milk,a,.178)
 E.text('AI-GENERATED ANIMATION',.5,.773,.224,'mono',ice,a,.075)
 E.text('EN  /  ZH     LYRIC EDIT',.5,.842,.174,'mono',pale,a,.093)
 for j in [-1,1]:E.text('-',.5+.154*j,.551,.072,'box',pale,a,height=.00141)


def scene(E):
 narrative(E)
 k=E.bar;t=E.time
 # Preserve the full frames during instrumental sections. For vocal shots,
 # move both the lens and aim down in camera space to make room for the lines.
 shift=0.;widen=1.
 if k<.96:shift=.048;widen=1.038
 elif k<2:shift=.069;widen=1.06
 elif k<4:shift=.059;widen=1.066
 elif k<6:shift=.071;widen=1.08
 elif k<8:shift=.049;widen=1.15
 elif k<16:pass
 elif k<18:shift=.049;widen=1.093
 elif k<20:shift=.061;widen=1.153
 elif k<22:shift=.071;widen=1.078
 elif k<24:shift=.063;widen=1.102
 elif k<26:shift=.071;widen=1.081
 elif k<28:shift=.068;widen=1.095
 elif k<30:shift=.072;widen=1.105
 elif k<32:shift=.085;widen=1.093
 elif 32<=k<40 or 88<=k<96:
  b=k-32 if k<40 else k-88
  shift=.075;widen=1.127
  if 1<=b<1.5:shift=.114;widen=1.07
  if 1.5<=b<2:shift=.067;widen=1.056
  if 3<=b<4:shift=.032;widen=1.048
 elif k<44:shift=.053;widen=1.14
 elif k<46:shift=.063;widen=1.097
 elif k<52:shift=.074;widen=1.13
 elif k<54:shift=.066;widen=1.23
 elif k<60:shift=.062;widen=1.104
 elif k<64:shift=.076;widen=1.065
 elif k<66:shift=.066;widen=1.083
 elif k<68:shift=.117;widen=1.13
 elif k<72:shift=.064;widen=1.119
 elif t<147.534:pass
 elif t<158.758:shift=.061;widen=1.101
 elif t<at(88.):shift=.033;widen=1.084
 elif k<98:shift=.079;widen=1.105
 elif k<100:shift=.059;widen=1.093
 elif k<102:shift=.069;widen=1.191
 elif k<104:shift=.078;widen=1.082
 elif 204.84<t<206.835:shift=.075;widen=1.096
 if shift>0.:
  rad=np.linalg.norm(v3(E.eye)-v3(E.focus)); up=look(E.eye,E.focus,E.roll)[1,:3]
  delta=up*(-float(rad)*2.*np.tan(np.radians(E.fov)/2)*widen*shift)
  E.focus=v3(E.focus)+delta;E.eye=v3(E.eye)+delta
  E.fov=float(np.degrees(2*np.arctan(np.tan(np.radians(E.fov)/2.)*widen)))
