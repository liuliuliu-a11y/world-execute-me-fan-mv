from engine import *
milk='fff2de';ivory='f5e1ca';white='ffffef';gold='efad53';pale='ffdb8f';brass='b57338'
ink='10132d';black='0c1023';dark='262344';slate='333651';red='ef264c';rose='ff5170';wine='801e48';peach='ff866e';mint='6fffe9';ice='cafff9';cyan='34cee0';sea='107886'
def local(M,pts):return np.asarray(pts)@M[:3,:3].T+M[:3,3]
def point(M,x=0,y=0,z=0):return M[:3,3]+M[:3,:3]@v3((x,y,z))
def segment(A,B,r):
 a=v3(A);b=v3(B);d=b-a;L=float(np.linalg.norm(d));y=d/L
 x=unit(np.cross(y,v3([0,0,1] if abs(y[2])<.97 else [1,0,0])));z=np.cross(x,y)
 m=T(*((a+b)*.5));m[:3,:3]=np.array([x*r,d*.5,z*r]).T;return m
def bolt(E,P,s=.035):
 E.obj('bead',P@S(s,s,s*.45),gold,.86)
 E.obj('box',P@T(0,0,s*.4)@rz(.64)@S(s*.7,s*.12,s*.12),brass,.4)
def glint(E,M,s,col='fff3ad',strength=1.72):
 E.obj('bead',M@S(s*.125,s,s*.12),col,0,strength)
 E.obj('bead',M@S(s*.81,s*.11,s*.11),col,0,strength)
def scarf(E,P,speed,side):
 b=E.beat;t=E.time
 E.obj('pillow',P@S(.46,.151,.418),red,0.,0,.71)
 E.obj('pillow',P@T(-.03,.06,.025)@rz(.093)@S(.446,.094,.40),rose,.05,0,.72)
 E.obj('ball',P@T(-side*.395,.02,-.191)@S(.191,.162,.18),red,.03)
 for k in (0,1):
  u=np.linspace(0,1,46);h=np.linspace(-1,1,6)
  a=u*6.6-3.4*t+k*.5
  p=-side*(.362+u*(1.03+.72*speed-.29*k))
  y=-u*(.86-.6*speed+.6*k)+(.12+.12*speed)*np.sin(a+1.8)*np.sin(u*2.36)+.33*speed*u*u
  z=-.16-u*.71+(.08+.11*u)*np.sin(a)-.13*k
  angle=.54*np.cos(a+.37)+.52*k
  w=(.12-.017*k)*(1+.26*u)
  vs=vstack(p,y,z)[:,None,:]+vstack(.24*side*np.sin(a),np.cos(angle),np.sin(angle))[:,None,:]*h[None,:,None]*w[:,None,None]
  vs[:,:,0]+=side*np.maximum(0,u[:,None]-.94)*1.74*(1.-np.abs(h[None,:]))
  vv=local(P,vs)
  E.dyn(surf(vv,cp=False),red if k==0 else 'ce1945',0,0,.7)
  for j in (36,39):
   E.dyn(surf(vv[j:j+2]+v3([0.,0.,.005]),cp=False),milk if j==39 else peach,0,.12,.6)
def eyeShape(E,M,s,emotion,blink,light,ec):
 o=E.obj
 col=ec if light>.12 else slate
 e=light*1.94
 if emotion=='off':e=0
 if blink>.8 or emotion in ('shut','off'):
  o('pillow',M@rz(-s*.035)@S(.086,.013,.013),col,.0,e)
 elif emotion in ('happy','sad','laugh'):
  a=np.linspace(-1,1,18)
  p=local(M,vstack(.087*a,(.052 if emotion!='sad' else -.033)*(.47-a*a*1.43),-.007*a*a))
  E.path(p,col,.0175*float(np.linalg.norm(M[:3,0])),e=e)
  for v in [p[0],p[-1]]:o('bead',T(*v)@S(.017*float(np.linalg.norm(M[:3,0]))),col,0,e)
 elif emotion=='void':
  o('ring',M@S(.085,.094,.086),ec,.0,e)
  o('bead',M@S(.027,.036,.012),col,.0,e)
 elif emotion=='dizzy':
  a=np.linspace(.05,3.9*pi,50)
  E.path(local(M,vstack(.009*a*np.cos(a),.009*a*np.sin(a),a*0)),ec,.012*float(np.linalg.norm(M[:3,0])),e=e)
 elif emotion=='love':
  o('heart',M@S(.102,.106,.022),rose,.0,1.56)
 elif emotion=='fail':
  for k in [-1,1]:o('brick',M@rz(.75*k)@S(.016,.11,.017),ec,.0,1.4)
 elif emotion=='star':
  o('star',M@S(.113,.118,.027),pale,0,1.6)
 else:
  sy=.115*(1-.89*blink)*(.7 if emotion=='fear' else 1.)
  o('pillow',M@S(.052 if emotion!='fear' else .035,sy,.023),col,.04,e)
  o('bead',M@T(-.012,.36*sy,.018)@S(.022,.025,.008),ice,0,e*1.14)
  if emotion=='cry':
   o('bead',M@T(0,-sy,.006)@S(.069,.032,.022),ice,0,e*.77)
   o('bead',M@T(0,-sy-.053,.006)@S(.023,.068,.018),cyan,0,e*.8)
def head(E,P,emotion='awake',gaze=(0,0),ears=0.,light=1.,cat=False,accent=red):
 o=E.obj;t=E.time;b=E.beat
 o('pillow',P@S(.798,.637,.612),milk,.06,0,.32)
 # lacquered display, lip and bezel
 o('pillow',P@T(0,-.036,.203)@S(.754,.558,.506),gold,.85,0,.23)
 o('pillow',P@T(0,-.039,.237)@S(.723,.522,.499),ink,.2,0,.18)
 o('pillow',P@T(0,-.043,.269)@S(.705,.504,.497),'0c1730',0,0,.35,4.)
 blink=max(0.,1.-abs(((t+.38)%3.47)-1.34)/.088,1.-abs((t%7.93)-6.84)/.087)
 ec=rose if emotion in ('fail','fear') else pale if emotion=='star' else mint
 for s in (-1,1):
  # Headphone with rotating index and engraved concentric brass bands
  H=P@T(.734*s,-.026,-.02)@ry(s*pi/2)
  for d,z,r,c,m in [(.064,0,.325,ink,.22),(.083,.046,.3,gold,.82),(.044,.117,.255,ivory,.1),(.029,.163,.206,accent,.21),(.023,.190,.136,dark,.32)]:
   o('cyl',H@T(0,0,z)@rx(pi/2)@S(r,d,r),c,m)
  o('ring',H@T(0,0,.209)@S(.116),pale,.55,.36)
  o('star',H@T(0,0,.216)@rz(.25*t*s)@S(.085,.088,.022),pale,.31,.61*light)
  for j in range(6):
   bolt(E,H@rz(j*pi/3)@T(.229,0,.153),.016)
  # Porcelain ears with a pivot and an enamel inner
  R=P@T(s*.36,.49,-.026)@rz(-s*(.18+ears*.87+.046*sin(2.96*t+s)+.043*E.pulse)+.048*sin(t*3.1))@rx(-.12-.51*ears+.05*cos(t*4.+s))
  o('ball',R@S(.184,.15,.177),dark,.3)
  o('cyl',R@T(0,.09,0)@S(.178,.066,.15),gold,.76)
  if not cat:
   o('ear',R@T(0,.654,0)@S(.204,.604,.149),milk,.04)
   o('ear',R@T(0,.675,.052)@S(.145,.515,.113),gold,.73)
   o('ear',R@T(0,.687,.079)@S(.123,.474,.097),accent,.17)
   o('ear',R@T(-.019,.764,.131)@S(.078,.35,.05),rose,.07,.14)
   for j in range(3):
    o('pillow',R@T(0,.36+j*.069,.167+j*.005)@S(.064-j*.008,.012,.01),pale,.45,.38*light)
  else:
   o('leaf',R@T(.06*s,.12,-.034)@rz(-.28*s)@S(.323,.446,.184),milk,.14)
   o('leaf',R@T(.07*s,.134,.041)@rz(-.28*s)@S(.231,.333,.166),rose,.12)
  x=s*.258+.088*gaze[0]; y=.012+gaze[1]*.071
  z=.269+.501*(max(.01,1-abs(x/.705)**2.41-abs((y+.043)/.504)**2.41))**.414
  M=P@T(x,y,z)@ry(x*.89)@rx(-.14)
  eyeShape(E,M,s,emotion,blink,light,ec)
  if light>.18:
   for j in range(3):
    x=s*(.362+j*.043);y=-.15+j*.005;z=.269+.501*(1-abs(x/.705)**2.41-abs((y+.043)/.504)**2.41)**.414
    o('bead',P@T(x,y,z)@ry(x*.89)@rz(-.32)@S(.011,.037,.011),rose,.0,1.21*light)
  if emotion in ['fear','cry']:
   o('pillow',P@T(x*.57,.197,.704)@rz(-.46*s)@S(.08,.012,.012),ec,0,1.32)
 # mouth
 if light>.09:
  Y=-.127
  if emotion in ['fear','void','dizzy','laugh']:
   o('bead',P@T(0,Y,.765)@S(.052,.068,.017),ec,0,1.22*light)
  elif emotion not in ('off','shut','fail'):
   a=np.linspace(-1,1,26)
   f=(1.-a*a) if not cat else np.sin(abs(a)*pi)**.9
   E.path(local(P,vstack(.065*a,Y+(.034 if emotion in ('sad','cry') else -.032)*f,.766-.004*a*a)),ec,.011*float(np.linalg.norm(P[:3,0])),e=1.5*light)
 # head screw, visible from behind
 for k in range(3):
  o('brick',P@T(0,.13-k*.083,-.602)@S(.168,.018,.015),brass,.53)
def bunny(E,M=I,pose='float',emotion='awake',gaze=(0,0),ears=0,turn=0.,nod=0.,tilt=0.,speed=.3,side=1,light=1.,cat=False,key=True,arms=None,accent=red):
 t=E.time;b=E.beat;o=E.obj
 # torso
 o('coat',M@T(0,-.638,0)@S(.413,.411,.336),ivory,.07)
 o('pillow',M@T(0,-.914,0)@S(.429,.128,.35),dark,.27)
 o('pillow',M@T(0,-.892,0)@S(.432,.084,.352),gold,.7)
 o('pillow',M@T(0,-.876,0)@S(.434,.046,.354),accent,.11)
 D=M@T(0,-.657,.305)@rx(.13)
 for z,r,c,met in [(0,.19,gold,.84),(.026,.15,ink,.33)]:
  o('cyl',D@T(0,0,z)@rx(pi/2)@S(r,.038,r),c,met)
 o('heart',D@T(0,-.004,.074)@S(.105,.103,.037)@S(1+.112*E.pulse),rose,.14,1.23*light)
 for j in range(4):
  bolt(E,D@T((1 if j<2 else -1)*.248,((j%2)-.5)*.155,-.062),.024)
 o('brick',M@T(0,-.552,-.345)@S(.274,.275,.12),dark,.28)
 if key:
  K=M@T(0,-.575,-.435)@rz(.67*t)
  o('rod',K@T(0,0,-.165)@rx(pi/2)@S(.057,.17,.057),gold,.85)
  for k in [-1,1]:o('donut',K@T(.14*k,0,-.33)@S(.154,.156,.36),gold,.81)
  o('bead',K@T(0,0,-.33)@S(.069),pale,.64)
 for s in (-1,1):
  swing=sin(pi*b+.21)*s
  if pose=='run':leg=.13+.96*swing;knee=.16+.73*max(0,swing)
  elif pose=='fly':leg=.64+s*.33+.15*swing;knee=.38+.14*sin(t*4.+s)
  elif pose in ('sit','huddle'):leg=-1.29+.16*swing;knee=.5 if pose=='sit' else 1.
  elif pose=='jump':leg=.02+s*.98;knee=.4
  elif pose=='sleep':leg=-.45+s*.07;knee=.38
  else:leg=.06+.36*s*sin(3.42*t)+s*.15;knee=.17+.14*sin(3.2*t+s)
  hip=M@T(s*.212,-.942,0)@rz(s*(.18+.09*cos(t*3.+s)))@rx(leg)
  o('bead',hip@T(0,-.122,0)@S(.112,.206,.106),slate,.36)
  shoe=hip@T(0,-.239,0)@rx(knee)
  o('cyl',shoe@S(.149,.047,.149),gold,.72)
  o('pillow',shoe@T(0,-.157,.071)@S(.173,.18,.23),milk,.06)
  o('pillow',shoe@T(0,-.263,.077)@S(.17,.073,.232),accent,.12)
  for k in range(3):
   o('bead',shoe@T((k-1)*.062,-.332,.133+.03*(k%2))@S(.024,.012,.031),peach,.05)
  a=.54+.23*sin(4*t+s);fwd=.18+.25*cos(t*3.+s);el=.29
  if pose=='run': a=.28;fwd=.72*swing;el=.64
  if pose=='reach': a=.64+.11*sin(t*3.3+s);fwd=1.17+.08*cos(t*3.+s);el=.54
  if pose in ('hug','huddle'):a=.026;fwd=1.20;el=.26
  if pose=='wave' and s==1:a=2.32+.32*cos(t*7.);fwd=.32;el=.33
  if pose=='fly':a=1.3+.16*sin(4*t+s);fwd=.56*s;el=.36
  if pose=='jump':a=2.19+.13*sin(t*6+s);fwd=.32;el=.26
  if pose=='sit':a=.34;fwd=.48;el=.6
  if pose=='sleep':a=.27;fwd=.1;el=.37
  if pose=='one':
   if s==side:a=1.28+.12*cos(t*4);fwd=.75;el=.73
   else:a=.81;fwd=-.6;el=.17
  if arms is not None:a,fwd,el=arms[0 if s<0 else 1]
  A=M@T(.356*s,-.48,.00)@rz(s*a)@rx(-fwd)
  o('bead',A@S(.135,.135,.135),gold,.8)
  o('pillow',A@T(0,-.164,0)@S(.153,.173,.156),milk,.14)
  F=A@T(0,-.297,0)@rx(-el)@rz(-s*(1.31 if pose in ('hug','huddle') else .13))
  o('bead',F@S(.108),dark,.3)
  o('cyl',F@T(0,-.095,0)@S(.139,.051,.144),gold,.79)
  o('pillow',F@T(0,-.24,0)@S(.15,.183,.14),milk,.05)
  o('bead',F@T(-.105*s,-.207,.071)@S(.082,.11,.081),ivory,.04)
  o('bead',F@T(0,-.251,.116)@S(.082,.085,.032),peach,.14)
 scarf(E,M@T(0,-.326,0),speed,side)
 H=M@T(0,.299+.016*sin(t*4.6),0)@ry(turn)@rz(tilt)@rx(nod)
 head(E,H,emotion,gaze,ears,light,cat,accent)
 return H
def nova(E,P,expression='normal',power=1.,ring=True,face=True):
 o=E.obj;t=E.time
 o('star',P@S(1.,1.,.40),'ffad29',.19,.46*power,.38)
 o('star',P@T(0,0,.077)@S(.82,.82,.354),'ffd655',.13,.57*power,.38)
 if face:
  for s in (-1,1):
   R=P@T(.158*s,.033,.409)@ry(.215*s)
   if expression=='happy':o('arc',R@S(.063,.045,.3),wine,.03)
   elif expression=='shut':o('bead',R@S(.057,.017,.021),wine,.08)
   else:o('pillow',R@S(.037,.075,.028),'602437',.04)
   o('bead',P@T(.231*s,-.064,.393)@ry(.29*s)@S(.062,.036,.018),peach,0,.36)
  o('bead',P@T(0,-.045,.431)@S(.028,.031,.014),wine,.12)
 if ring:
  R=P@T(0,-.17,0)@rz(-.28+.17*sin(t*2.3))@rx(1.20+.09*sin(t*3.4))@rz(t*2.4)
  o('ring',R@S(.907,.89,.76),pale,.49,.91*power)
  o('bead',R@T(.907,0)@S(.084),white,0,1.72*power)
  glint(E,P@T(.548,.498,0.),.141+.052*sin(t*7.),pale,1.5*power)
  glint(E,P@T(-.56,-.396,.141),.118+.055*cos(t*5.),pale,1.5*power)
