from cast import *
# sky, horizon, nadir, source, direction/disc, nebula/clouds/stars/sea, bounce
pal={
'ink':('050720','181937','0d0921','ffc370',(.39,.19,-1,-.176),(.88,0,1.28,0),'acc4f9'),
'deep':('02061a','142f54','1a0d35','ffac81',(-.49,.22,-1,-.19),(1.27,0,1.47,0),'9ccffc'),
'lagoon':('034075','74d7ce','063951','ffdb97',(.54,.18,-1,.146),(.62,.42,.56,-2.25),'c8faff'),
'sea':('100d3a','497aaf','020d32','ffc68c',(-.52,.22,-1,.136),(1.,.14,1.,-2.12),'b9e4ff'),
'blue':('0f1248','26579c','4a155a','ffcc8e',(.44,.23,-1,.125),(1.3,.1,1.4,0),'cbd4ff'),
'dusk':('261352','e96684','681745','ffd08d',(.35,.19,-1,.201),(.94,.49,.86,-2.25),'ffd2eb'),
'aurora':('252275','ffb58b','992550','ffab5e',(-.22,.14,-1,.181),(.84,.61,.67,-2.21),'ffe6d5'),
'dawn':('3b60bd','ffd7a9','ee737b','ffe1a0',(.09,.125,-1,.225),(.32,.58,.54,-2.12),'fff9ea'),
'jade':('093650','158b99','062349','ffcc89',(-.38,.32,-1,.156),(1.12,.1,.84,0),'c6ffff'),
'plum':('150e32','793f82','251039','ffac90',(-.37,.16,-1,-.215),(.93,.08,1,0),'ffdbeb'),
'dark':('030412','0b1126','07081a','5db5cb',(.1,.1,-1,0.),(.25,0,.45,0),'848bdf'),
'void':('030213','11182a','070b20','8bd2ec',(.13,.11,-1,-.18),(.4,.0,.66,-2.25),'84b2ff'),
'fire':('2c0226','b81a43','3f0326','ff5c41',(.06,.076,-1,-.236),(.75,0,.53,0),'ffc0bc'),
'rose':('310e49','e45867','9c234f','ffdb93',(-.59,.2,-1,.155),(.74,.15,.82,0),'ffd0c0'),
'paper':('d35556','ffd288','f89159','ffcc93',(.32,.16,-1,.158),(.1,.18,.24,0),'ffffdf'),
'cream':('4ca3b6','fff3cf','efb9aa','ffe69f',(-.16,.27,-1,.21),(.12,.24,.31,0),'ffffed'),
}
def sky(E,k,other=None,u=0.):
 a=pal[k];E.skies=a[:4];E.sun=a[4];E.env=a[5];E.ambient=a[6]
 if other:
  b=pal[other];lerp=lambda x,y:tuple(mix(v3(x),v3(y),u).tolist())
  E.skies=[lerp(rgb(x),rgb(y)) for x,y in zip(a[:4],b[:4])];E.sun=lerp(a[4],b[4]);E.env=lerp(a[5],b[5]);E.ambient=lerp(rgb(a[6]),rgb(b[6]))
@lru_cache(None)
def seed(n=360,idx=0):
 return np.random.default_rng(727+idx).random((10,n)).astype('f')
def motes(E,n=310,tint=pale,span=10.,rate=.33,center=(0,0,-3),size=1.,drift=0.,warp=0.,seedid=0):
 a,b,c,d,g,h,j,f,k,l=seed(n,seedid)
 t=E.time
 x=((a+drift*t/span)%1.-.5)*span*2.;y=((b+t*rate/span)%1.-.5)*span*1.25
 z=((c+warp*t/span)%1.-.5)*span*1.31
 x=x+.21*np.sin(t+d*6)+center[0];y+=center[1];z+=center[2]
 r=(.004+.018*g**3)*(.65+.3*np.sin(t*3.+h*79))*size
 Q=arrayM(x,y,z,r,r*(1.+abs(warp)*.04),r*(1.+abs(warp)*3.6))
 E.batch('dot',Q,tint,.04,1.55)
 if n>64:
  g=n//12; v=r[:g]*5
  E.batch('dot',arrayM(x[:g],y[:g],z[:g],v*.104,v,v*.1),tint,0,1.7)
  E.batch('dot',arrayM(x[:g],y[:g],z[:g],v*.76,v*.095,v*.1),tint,0,1.7)
def stars(E,M,count=48,radius=5,col=gold,scale=1.):
 a,b,c,d,g,h,j,f,k,l=seed(count,43)
 t=E.time;phi=a*tau+.18*t
 r=(.028+g**5*.22)*scale;rr=radius*(.8+.72*d)
 Q=arrayM(rr*np.cos(phi),rr*np.sin(phi),-b*8,r,r*1.02,r*.51,.4*np.sin(2*t+h*7.),1.2*np.cos(t+a*3.))
 E.batch('star',M@Q,col,.49,.33)
def planet(E,M,c='ed8563',rings=True,idx=0):
 o=E.obj;o('ball',M@rz(-.33)@S(1.),c,.07,0,.75,2)
 if rings:
  Q=M@rz(-.32+idx*.22)@rx(1.36+idx*.13)
  for shape,s,c0,e in [('wide',1.89,pale,.32),('thread',1.48,ivory,.52),('halo',2.06,brass,.14),('thread',2.21,pale,.75)]:
   o(shape,Q@S(s,s,.49),c0,.57,e)
  o('bead',Q@rz(E.time*.72+idx)@T(2.22,0)@S(.132),milk,.18)
def wheel(E,M,sp=6,detailed=True,c=gold,face=dark):
 o=E.obj
 o('gear' if sp>=6 else 'cog',M@S(1.,1.,.43),c,.78)
 o('ring',M@S(.759,.759,1.77),brass,.84)
 o('cyl',M@rx(pi/2)@S(.26,.066,.26),c,.77)
 o('cyl',M@rx(pi/2)@S(.144,.091,.144),face,.45)
 aa=np.arange(sp)*tau/sp
 E.batch('box',M@arrayM(np.cos(aa)*.46,np.sin(aa)*.46,0.,.302,.069,.046,aa),c,.75)
 if detailed:
  o('ring',M@S(.628,.628,.95),pale,.78)
  o('donut',M@T(0,0,.081)@S(.167),pale,.8)
  E.batch('bead',M@arrayM(np.cos(aa)*.826,np.sin(aa)*.826,.06,.027),ink,.52)
def divisions(E,P,r=1,n=60,w=.008,h=.05,col=pale,em=.4,maj=5,z=0.):
 a=np.arange(n)*tau/n
 h=np.where(np.arange(n)%maj==0,h*1.88,h)
 E.batch('tile',P@arrayM((r-h)*np.cos(a),(r-h)*np.sin(a),z,h,w,.01,a),col,.44,em)
def dial(E,P,hands=True,clock=1,ticks=True,c=gold,ec=pale):
 o=E.obj;t=E.time
 for name,r,clr,gl in [('ring',1.,c,.0),('thread',.949,ec,.84),('thread',.84,c,.52),('line',.768,ec,.72),('thread',.71,c,.37)]:
  o(name,P@S(r),clr,.81,gl)
 if ticks:divisions(E,P,.935,120,.0035,.017,c,.5)
 for j in range(12):
  M=P@rz(j*pi/6)@T(0,.785,0)
  o('shard' if j%3==0 else 'bead',M@S(.039 if j%3==0 else .017,.052 if j%3==0 else .017,.024),ec,.46,.66)
 if hands:
  for j,(a,L,wid,col) in enumerate([(clock*.21,.493,.032,c),(-clock,.799,.017,ec),(-clock*2.,.855,.006,red)]):
   Q=P@T(0,0,.043*j)@rz(a)
   o('box',Q@T(0,L*.43)@S(wid,L*.575,.012),col,.62,.23)
   o('shard',Q@T(0,L*.85)@S(wid*2.15,wid*3.1,.017),col,.58,.27)
  o('bead',P@T(0,0,.103)@S(.074),gold,.81);o('bead',P@T(0,0,.154)@S(.046),red,.13)
def clockwork(E,P,sgn=1,c=gold):
 t=E.time
 dial(E,P,hands=True,clock=sgn*(E.beat*.67+.23*E.pulse),c=c)
 for x,y,r,v in [(-.6,.36,.34,1),(.48,-.52,.37,-1),(-.12,-.54,.213,-2),(.572,.39,.224,1.8),(-.52,-.3,.258,1.65),(0,.45,.225,-1.6)]:
  wheel(E,P@T(x,y,-.12)@rz(v*sgn*t)@S(r),6,True,c)
def rings(E,P,r=3.,tilt=1.,rate=.48,col=gold,lit=pale,num=3):
 t=E.time;o=E.obj
 for j in range(num):
  A=P@rz(t*rate*(.54 if j%2 else -.46)+j*1.82)@ry(tilt*(.58+.41*sin(j*2.+t*.68)))@rx(.37*sin(t*.53+j))@rz(t*rate*(j+.88))@S(r*(1.+.121*j))
  o('thread',A,col,.61,.42)
  o('sweep',A@S(.96),lit,.14,1.03)
  o('bead',A@T(.96,0)@S(.027),lit,.24,1.7)
  o('star',A@T(-1,0)@S(.047,.05,.018),col,.51,.52)
  if j%2==0:divisions(E,A@rz(-E.beat*.13),1.,48,.0023,.0087,col,.61,4)

def keys(E,P,n=64,rad=3.,w=.65,mode=0,body=True):
 # articulated ivory and ebony radial keys
 t=E.time;o=E.obj;b=E.beat
 a=np.arange(n)*tau/n
 amp=.42+E.mid*.4
 vel=(.5+.5*np.sin(11*a+pi*b))**5*amp
 r=rad+.05*vel
 thick=rad*pi/n
 if mode==1:
  Q=arrayM(r*np.cos(a),r*np.sin(a),.38*vel,w,thick*.82,.121,a)
 else:
  Q=arrayM(r*np.cos(a),r*np.sin(a),.116*vel,w,thick*.80,.085,a)
 E.batch('box',P@Q,ivory,.14)
 W=(np.arange(n)%7!=2)&(np.arange(n)%7!=6)
 m=a[W]+pi/n;r=rad-w*.42
 E.batch('box',P@arrayM(r*np.cos(m),r*np.sin(m),.156+.069*vel[W],w*.57,thick*.51,.092,m),ink,.32)
 if body:
  o('ring',P@T(0,0,-.136)@S(rad+w),brass,.78)
  o('ring',P@S(rad-w),gold,.74)
  o('thread',P@T(0,0,-.022)@S(rad+w+.128),pale,.27,1.08)
def plinth(E,P,size=1.,keyboard=True):
 o=E.obj;A=P@S(size)
 for c,r,y,d in [(dark,1.93,-.42,.195),(gold,2.,-.23,.036),(wine,1.99,-.15,.081),(pale,2.01,-.066,.024),(ink,1.86,-.033,.032),(gold,1.51,-.54,.23),(dark,1.10,-.726,.17),(brass,.76,-.878,.146)]:
  o('cyl',A@T(0,y,0)@S(r,d,r),c,.78 if c in (gold,pale,brass) else .24)
 o('bead',A@T(0,-.972,0)@S(.48,.306,.48),gold,.74)
 Q=A@rx(-pi/2)@rz(E.time*.47)
 for r in [1.08,1.19,1.73,1.83]:o('thread',Q@S(r),pale,.73,.4)
 divisions(E,Q,1.65,72,.008,.074,pale,.41,6,.0)
 if keyboard:keys(E,Q@T(0,0,-.12),56,2.38,.406,0)
def gates(E,P,n=10,radius=3.,color=gold,e=1.25,v=6.,gl=mint):
 o=E.obj;t=E.time
 for j in range(n):
  z=((t*v+j*4.)%(4*n))-n*4+5.62
  A=P@T(0,0,z)@rz(t*.32*(-1)**j+j*.87)@S(radius)
  o('halo',A@S(1,1,.67),color,.76)
  o('thread',A@S(.924),gl,.09,e)
  o('line',A@S(.88),gl,.16,.86)
  if z>-18:
   divisions(E,A,.93,48,.0034,.014,gl,.69,6)
   for i in range(4):o('bolt',A@rz(i*pi/2)@T(0,.962,.04)@S(.057,.07,.038),color,.84)
def archway(E,P,r,clr=ivory,g=gold):
 A=P@S(r)
 o=E.obj
 o('arch',A,clr,.18)
 for f in [.855,.977]:
  o('arc',A@T(0,0,.063)@S(f),g,.78)
 for j in (-1,1):
  Q=A@T(j*.92,0,0)
  o('cyl',Q@T(0,-.785,0)@S(.057,.80,.06),clr,.18)
  for y,h,w in [(0,.048,.098),(-.082,.02,.074),(-.19,.012,.066),(-1.12,.04,.077),(-1.265,.098,.105)]:
   o('cyl',Q@T(0,y,0)@S(w,h,w),g,.73)
 for j in range(9):
  Q=A@rz(j*pi/8)@T(.919,0,.066)
  o('shard',Q@S(.041,.064,.012),g,.66)
 o('star',A@T(0,.97,.081)@S(.15,.16,.054),g,.64)
def arcade(E,P,flow=0.,count=13,clr=ivory):
 for i in range(count):
  x=((i*5.+flow+count*2.5)%(count*5.))-count*2.5
  A=P@T(x,.46*sin(.3*x),0)
  archway(E,A,2.67,clr)
def runway(E,y,z=0.,speed=4.,flow=0.,broken=0.,col=ivory):
 i=np.arange(-35,35);x=((i*.51-speed*E.time+flow+17.85)%35.7)-17.85
 h=.07*np.sin(x*1.29+E.beat*1.57)+.086*E.pulse*np.exp(-x*x*.52)
 drop=broken*np.maximum(0,abs(x)-1.41)**1.45*(.44+.38*np.sin(i*16.))
 yz=y+h-drop
 E.batch('box',arrayM(x,yz,z,.245,.127,1.43,.16*drop),col,.12)
 E.batch('box',arrayM(x,yz-.15,z,.252,.036,1.45,.16*drop),gold,.81)
 k=(i%7!=2)&(i%7!=6)
 E.batch('box',arrayM(x[k]+.25,yz[k]+.154,z-.78,.141,.179,.66,.16*drop[k]),ink,.22)
def comet(E,fn,trail=.94,col=pale,thick=.031,twist=.0):
 v=np.linspace(0,1,66);D=np.asarray([fn(E.time-p*trail) for p in v])
 E.path(D,col,thick*(1-v*.99)**.75,e=1.3)
 if twist>.0:
  s,c=np.sin(v*17.),np.cos(v*17.)
  for sign in (-1,1):
   p=D+vstack(s*.12,c*.26,c*.12)*v[:,None]*sign*twist
   E.path(p,col,thick*.35*(1.-v*.96),e=1.13)
 x,y,z=D[1::2].T
 a,b,c,d,g,h,j,f,k,l=seed(len(x),23);ii=v[1::2]
 E.batch('dot',arrayM(x+.34*(a-.5)*ii,y+.69*(b-.5)*ii,z+.58*(c-.5)*ii,.041*(1.-ii)*d),col,.12,1.68)
def burst(E,origin,t,rad=3.,n=188,col=pale,m=0.,em=1.39):
 if t<0 or t>1.:return
 a,b,c,d,g,h,j,f,k,l=seed(n,8)
 r=rad*ease(t)*(.44+.83*d)
 R=(.009+.036*c)*(1.-sm(t))
 E.batch('dot',arrayM(origin[0]+r*np.cos(a*tau),origin[1]+r*np.sin(a*tau),origin[2]+(b-.5)*r,R*(1.+(1.-t)*7.),R,R,a*tau),col,m,em)
def confetti(E,amt=1.,skyfall=False,idx=0,cols=(rose,pale,ivory,mint),center=(0,0,-1)):
 t=E.time
 for i,col in enumerate(cols):
  a,b,c,d,g,h,j,f,k,l=seed(81,idx+i)
  x=(a-.5)*16+np.sin(d*6.+t*2)*.49+center[0]
  y=((b-t*(.11+.12*j))%1.-.5)*11+center[1]
  z=(c-.5)*9+center[2]
  r=(.016+d*d*.059)*amt
  E.batch('leaf' if skyfall else 'box',arrayM(x,y,z,r,r*1.92,r*.18,f*tau+t*2.7,g*12.+t*4.),col,.27,.14)
def produce(E,P,kind=0,character=True):
 o=E.obj
 if kind==0:
  P=P@rz(.34)
  o('aubergine',P@rx(.09)@S(.652,1.,.652),'752da3',.13,0,.34)
  A=P@T(0,.732,-.048)
 else:
  for j in range(7):
   o('ball',P@ry(j*tau/7)@T(.17,0,0)@S(.724,.763,.755),'f83435',.05,0,.22)
  A=P@T(0,.694,0)
 for j in range(6):o('leaf',A@ry(j*tau/6)@T(.224,0,0)@rz(1.13)@S(.159,.37,.123),'5fb054',.1)
 o('rod',A@rz(-.364)@T(0,.122,0)@S(.072,.233,.076),'318c4b',.18)
 if character:
  for s in (-1,1):
   R=P@T(s*.19,-.22 if kind==0 else .04,.642 if kind==0 else .891)
   o('bead',R@S(.039,.079,.038),ink,.0)
   o('bead',R@T(s*.118,-.127,-.009)@S(.078,.033,.04),peach,.08,.36)
def crown(E,P):
 o=E.obj
 for y,r in [(0,.56),(.091,.588)]:o('donut',P@T(0,y)@rx(pi/2)@S(r),gold,.87)
 for j in range(9):
  Q=P@ry(tau*j/9)@T(0,.18,.56)@rx(.24)
  o('shard',Q@S(.309,.351,.061),gold,.71)
  o('bead',Q@T(0,.337,0)@S(.066),pale,.67,.65)
  o('bead',Q@T(0,0,.054)@S(.064,.102,.032),rose if j%3==0 else mint,.41,.38)
