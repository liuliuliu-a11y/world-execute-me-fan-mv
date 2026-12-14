from cue import *
from scipy.interpolate import CubicSpline
a32=np.float32
ink=(.046,.142,.219)
teal=(.0,.408,.459)
scarlet=(.919,.143,.083)
rose=(.991,.268,.226)
azure=(.196,.774,.912)
sand=(1.,.875,.604)
ivory=(1.,.966,.859)
def planeRot(x,y,z):
 A=np.array([[1,0,0],[0,cos(x),-sin(x)],[0,sin(x),cos(x)]])
 B=np.array([[cos(y),0,sin(y)],[0,1,0],[-sin(y),0,cos(y)]])
 C=np.array([[cos(z),-sin(z),0],[sin(z),cos(z),0],[0,0,1]])
 return C@B@A
def path(nodes,m):
 n=np.array(nodes,dtype=float)
 v=np.r_[0,np.linalg.norm(np.diff(n,axis=0),axis=1).cumsum()]
 return CubicSpline(v,n,bc_type='natural')(np.linspace(0,v[-1],m)).T
def curve(nodes):
 last=np.array(nodes[0],float)
 arr=[]
 u=np.linspace(0,1,31,endpoint=False)[:,None]
 for x in nodes[1:]:
  r=np.array(x).reshape(3,2)
  arr.append((1-u)**3*last+3*(1-u)**2*u*r[0]+3*(1-u)*u*u*r[1]+u**3*r[2])
  last=r[-1]
 return np.concatenate(arr).T
love=curve([(-2.,.189),(-.96,.18,-.95,.249,-.684,-.068),(-.241,-.651,-.606,-.902,-.753,-.235),
 (-.855,.277,-.762,.37,-.516,.16),(-.341,-.035,-.308,-.175,-.43,-.099),(-.71,.053,-.567,.411,-.366,.222),
 (-.149,.005,-.38,-.234,-.447,-.053),(-.52,.168,-.173,.059,-.107,-.041),(-.147,.318,-.061,.381,.089,.172),
 (.384,-.254,.135,-.161,.174,.01),(.236,.207,.465,.052,.554,-.037),(.761,-.282,.306,-.018,.355,.159),(.43,.437,.784,.089,.962,.084),(1.33,.079,1.61,.18,1.94,.116)])
class Draft:
 def __init__(self):self.batch=[]
 def airplane(self,x,y,z,size,roll,yaw,pitch,color=0,fold=1.):
  if size<.002:return
  # Origami keel and two dihedral folds are separate triangles.
  o=np.array([x,y,z])
  R=planeRot(roll,yaw,pitch)
  def v(v):return o+R@np.array(v)*size
  def triangle(a,b,c,c0,c1=None,c2=None):
   d=np.empty((3,7),'f');d[:,:3]=(a,b,c)
   d[:,3:6]=(c0,c1 if c1 is not None else c0,c2 if c2 is not None else c0)
   d[:,6]=0
   self.batch.append(d)
  sh=np.array([(.526,.551,.636),(.608,.069,.047),(.253,.412,.439)][color])
  sun=np.array([(1.,.943,.786),(1.,.351,.211),(.787,.941,.826)][color])
  n=v([.89,0.,0.]);keel=v([-.53,0.,-.286*fold])
  for side in [1,-1]:
   k=v([-.314,side*(.038+.166*(1-fold)),.016])
   w=v([-.672,side*(.452*fold+.126),.145*fold])
   back=v([-.591,side*.464*fold,.105*fold])
   face=R@np.array([.09,.26*side,1.])
   factor=.29+.71*sat(.63*abs(face[2])-.47*face[1]+.34*side+.38)
   front=lin(factor,sh,sun)
   bright=np.array(teal) if color==2 else np.array(scarlet)
   light=np.clip(front*(1.04 if side>0 else 1.12),0,1.11)
   triangle(n,k,w,light,front,light)
   triangle(n,keel,k,front*.9,sh*.73,front*.73)
   dz=np.array([0,0,.0019 if face[2]>0 else -.0019])
   a=.67*w+.33*n;c=.84*w+.16*n
   tip=.5*k+.5*n
   d=.55*tip+.45*c
   triangle(a+dz,c+dz,d+dz,bright*.87)
   for start in [.024,.122,.22,.318,.416,.514,.612,.71,.808,.906]:
    e=start+.046
    p0=lin(start,w,n);p1=lin(e,w,n)
    stepin=(k-w)*.031
    tick=bright*(.68 if start<.5 else .83)
    triangle(p0+dz,p1+dz,p1+dz+stepin,tick)
    triangle(p0+dz,p1+dz+stepin,p0+dz+stepin,tick)
   tone=.65*front+.35*sh
   triangle(k+dz,n+dz,.55*w+.45*k+dz,tone,light,front)
   triangle(.53*k+.47*w+dz,n+dz,.56*w+.44*k+dz,front*.76,light,front*.76)
   triangle(n+dz,w+dz,.972*w+.028*k+dz,light*.749)
   triangle(k+dz,n+dz,.969*k+.031*w+dz,front*.66)
 def cord(self,x,y,z,r,col,end=1,start=0,depth=0):
  stop=int(len(x)*end);first=int(len(x)*start)
  if (stop-first)<2:return
  x=np.asarray(x)[first:stop];y=np.asarray(y)[first:stop]
  z=np.broadcast_to(z,(max(len(x)+first,stop),))[first:stop] if np.isscalar(z) else np.asarray(z)[first:stop]
  dx=np.gradient(x);dy=np.gradient(y);d=np.maximum(1.e-6,np.hypot(dx,dy))
  w=np.broadcast_to(r,x.shape) if np.isscalar(r) else np.asarray(r)[first:stop]
  q=np.empty((len(x),2,7),dtype='f')
  for i,v in enumerate([-1,1]):
   q[:,i,0]=x-v*dy/d*w
   q[:,i,1]=y+v*dx/d*w
   q[:,i,2]=z+depth
   q[:,i,3:6]=col
   q[:,i,6]=v
  self.batch.append(np.concatenate([q[:-1],q[1:]],1)[:,[0,1,2,1,3,2]].reshape(-1,7))
 def heart(self,f,b,fade=0):
  a=np.linspace(0,2*pi,820)
  x=.0478*16*np.sin(a)**3
  y=-(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a)+2)*.043-.106
  z=.123*np.cos(3*a)+.035*np.cos(3*b+2*a)
  shape=1+.036*exp(-5.*(b%1))
  self.cord(x*shape,y*shape,z,.021,rose,min(1.,.12+f*1.7),fade)
 def draw(self,d,l,f,a,b,t,amp,treble):
  u=np.linspace(0,1,526);v=u*2.-1.;A=u*2*pi
  k=b-a
  if (d==3 and l==0) or d==11:
   if d==3:
    for j in range(4):
     g=(b-30.-.79*j)*.112
     x=-2.03+g*4.06
     y=-.535-.112*cos(g*5.6)+.068*j
     xw=np.linspace(-1,1,45)
     h=np.abs(xw)
     z=.061*(1.03-.104*j)
     yw=np.sin(h*pi*.97)*-.46+h*h*.43*cos(4.0*b+j)
     self.cord(x+xw*z,y+yw*z,.013*j,.0038*(1.-.78*h*h),ivory)
  if d==4 and l==0:
   u1=f
   self.airplane(-2.46+4.74*f,-.406+.41*sin(4.31*f-1.),.16, .49+.051*sin(k),-.54+.47*sin(4.4*f),.28,.24*cos(f*4.31),0)
  if d==16:
   a0=A+.2
   x=1.041*np.sin(a0)
   y=-.143+.407*np.sin(2*a0)
   z=.22*np.cos(a0)
   self.cord(x,y,z,.0179,ivory,min(1,.26+1.41*f))
   self.cord(x+.013,y-.012,z-.061,.028,rose,min(1,.24+1.41*f))
   point=round((f*.82+.01)*(len(u)-1))
   self.airplane(x[point],y[point],.43,.166,-.68-.33*cos(k),.0,math.atan2(y[point+1]-y[point],x[point+1]-x[point]))
  if d==20:
   for j in [-1,1]:
    x=v*2.25
    y=.416*j*np.sin(x*3.-b*.74)*(1-s(.21,.78,f))-.14
    self.cord(x,y,j*.013,.021,rose if j<0 else icecol)
   self.airplane(-.88+.29*sin(pi*f),-.14-.21*f,.34,.694*sm0(.25,.6,f),-.16-.64*f,.376,.284,0,.22+.78*f)
  if d==4 and l==1:
   self.airplane(-.88+f*1.62,-.22+.21*sin(f*5.6-.64),.34+.32*f,.57+.124*cos(PI2*f),-.80-.281*sin(f*5.),.376+.21*f,.292*cos(f*5.6-.64),0)
  if d==3 and l==1:
   q=2.53*f-.013
   self.airplane(-.87+1.834*f,-.07-.296*sin(q),.476,.59+.128*cos(4.21*f),-.64-.411*cos(f*4.),.21,-.462*cos(q),0)
   self.airplane(2.15-2.67*f,-.511+.74*f,.11,.384,-.712+.532*f,.226,pi-.24,2)
  if d==4 and l==2:
   for j in [-1,1]:
    x=-1.11+3.91*f-.425*j
    self.airplane(x,-.14+j*.211*cos(f*5.2-.5),.27+j*.171,.452+.122*j,-.649-.544*sin(.84*k+j),.423,-.384*j*sin(f*5.2-.5),2 if j>0 else 0)
  if d==25:
   for j in [-1,1]:
    x=v*1.042
    packet=np.exp(-((x-j*cos(3*pi*f))/.494)**2)
    y=-.13+.43*j*np.sin(x*9.+j*3.32*b)*packet*(.64+.536*amp)
    self.cord(x,y,j*.021,.0114+(packet*.007),rose if j<0 else icecol)
  if d==29:
   for j in [-1,1]:
    x=2.01*v
    y=-.33+j*.37*np.sin(x*2.43-j*f*4.)*sm0(.06,.7,f)+.34*j*f
    self.cord(x,y,j*.03,.016,rose if j<0 else ivory)
  if d in (35,37):
   count=5 if d==35 else 8
   for j in range(count):
    p=A*(2. if d==35 else 1.)
    h=TAU2*j/count
    R=.29+1.06*(1.-f) if d==37 else .72
    x=(1.65 if d==35 else 1.29*R)*np.sin(p+.024*j+.29*b)
    y=R*.582*np.sin(p*3.+h*.45+.22*b)-.13
    z=.22*np.cos(p*2.+h+.043*b)
    if d==37:
     x,y=(x*.74+y*.65,x*.56-y*.83)
     y+=.234*cos(h+.71*b)
    self.cord(x,y,z,.011 if j%3 else .021,rose if j%3 else sand,sm0(-.33,.33,f))
   if d==37:
    self.airplane(-.37+.42*f,-.12+.05*sin(b*1.92),.11,.619-.346*f,-.51+.42*sin(b),.31,.176*cos(b),0)
  if d==38:
   x,y=love
   self.cord(x,y-.093,.0,.018+.008*np.cos(x*9.),scarlet,s(-.04,.86,f))
  if d==39:
   self.airplane(2.16-4.425*f,-.03+.198*cos(4.41*f),.45,.43+.326*sin(4.*f),-.78+.44*cos(PI2*f),.56,pi+.2*sin(f*4.41),2)
  if d==40 or d==41:
   self.heart(f if d==40 else 1.,b,s(.23,.99,f) if d==41 else 0.)
   if d==41:
    g=s(.23,.97,f)
    self.airplane(-.212+.052*g,-.14-.124*g,.352-.22*g,.282+.359*g,-.632+.344*sin(k)*(1-g)+.344*g,.387+.163*g,-.17-.151*g,0)
  if d==8:
   g=sat((b-416.)/28.)
   h=1.-(1.-g)**1.62
   self.airplane(-.16+1.535*h,-.264-.192*h+.078*sin(g*6.28),.132-.88*g,.641*(1.-h)**1.4+.093*s(1.,.587,g),-.58+.292*cos(g*12.12),.55+.81*h,-.321-.142*sin(5.*g),0)
  return np.concatenate(self.batch) if self.batch else None
icecol=(.32,.829,.813)
PI2=TAU2=2*pi
sm0=s
