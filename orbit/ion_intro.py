from script_ink import *
def plotcube(e,x,y,progress,parts=False):
 theta=.43+e.t*.48;pitch=.34+.10*sin(e.t*1.63)
 ret=[]
 for j in range(-2,3):
  for k in range(-2,3):
   for m in range(-2,3):
    index=(j+2)*25+(k+2)*5+m+2
    u=sm((progress-index/380)*1.68)
    X,Y,Z=np.array([[cos(theta),0,sin(theta)],[0,1,0],[-sin(theta),0,cos(theta)]])@np.array([j,k,m])
    Y,Z=Y*cos(pitch)-Z*sin(pitch),Z*cos(pitch)+Y*sin(pitch)
    X+=1.2*(1-u)*cos(4.*index);Y+=1.05*(1-u)*sin(9.*index)
    zf=86.*(1.+.067*Z)
    ret.append((Z,(x+X*zf,y+Y*zf),zf*(.156+.027*sin(e.t*5.+index)),u))
 for z,q,rad,u in sorted(ret):
  if not parts:
   rect(e,q[0]-rad*.5,q[1]-rad*.5,rad,rad,[CY,LAV,GOLD][int((z+3.5)%3)],(.68+.08*z)*sm((progress+.065)*1.83))
  else:
   verts=np.array([[a,b,d] for a in (-1,1) for b in (-1,1) for d in (-1,1)],dtype='f')
   V=verts@np.array([[cos(theta),sin(theta)*sin(pitch)],[0,cos(pitch)],[sin(theta),-cos(theta)*sin(pitch)]])
   for n in (1,2,4):
    pts=V.reshape(-1,2,n,2).transpose(0,2,1,3).reshape(-1,2,2)
    for z0,z1 in pts:
     a,b=z0*rad+q;A,B=z1*rad+q
     e.line(a,b,A,B,MINT if z<1. else CY,(.45+.107*z)*(.21+.79*u),1.37)
def console_boot(e,tech):
 t=e.t;a=e.a;p=e.p;i=e.i
 e.wash=(.001,.0028,.0065)
 x,y=1380,428;e.graph=.35
 if i<=3:
  rows=[(.01,.69,'power.on();'),(1.41,2.24,'protect(system);'),(3.55,4.36,'let parts = split(5,5,5);'),(5.075,5.94,'let me = new Object(parts);')]
  editor(e,'01  /  boot.sys',rows,cy=386,w=696,size=35,load=(5.94,6.95,'object created'))
  if i<=1:
   lock=sm((t-.43)/.61)
   r=176+21*lock
   e.flow(1,fire,21000,(x,y),r,sc=.97*e.enter if i==0 else .28*e.exit,d=1.68,power=(.26+lock*.78)*(.9 if i==0 else .32),age=t)
   e.ring(x,y,.86*r,GOLD,.85,4.,-.34*pi,-.34*pi+lock*1.69*pi)
   e.line(x,y-.45*r,x,y-(.45+.72*lock)*r,GOLD,.94,5.)
   if i==1:
    q=sm((a-.33)/.92)
    for j in range(3):
     circle(e,x,y,(240+24*j)*(.84+.16*q),CY,.81-.21*j,2.3,q)
    tech(e,x,y,302,CY,q,.74,-pi*.5,68)
    e.flow(2,frost,24000,(x,y),284,(a*.45,.47*a,.0),(.76,.7,.0),sc=.41*(1.-q),power=.55*q,d=1.45)
    label_small(e,'[ PROTECTED ]',x,y+374,CY,23,q)
   else:
    e.fade=.38+.62*ease(a*5)
    e.light(x,y,fire[1],.09*e.pulse,.12*e.pulse)
  else:
   if i==2:plotcube(e,x,y,sm(a*.83),False)
   else:plotcube(e,x,y,sm(a*.59+.07),True)
   e.fault=.16*e.cut
 elif i==4:
  rows=[(7.134,7.56,'me.setData({'),(7.56,8.02,'  pulse: 130,'),(8.02,8.51,'  mode: "live",'),(8.51,9.04,'  link: you'),(9.04,9.24,'});')]
  editor(e,'02  /  parameters.sys',rows,cy=405,w=683,size=39)
  for j,(s,c) in enumerate([('PULSE',GOLD),('MODE',MINT),('LINK',CY)]):
   yy=240+183*j
   v=sm((a-.36-.46*j)/.58)
   label_small(e,s,1050,yy-57,c,21,.4+.52*v,1)
   e.line(1050,yy,1710,yy,'6b85b1',.4,1.)
   u=np.linspace(0,1,350)
   h=np.sin(u*13.-t*4.)*(.52+.41*np.cos(u*8.+t*3.)) if j==2 else np.sin(u*21.-t*2.3)*.7 if j==1 else np.exp(-np.square((((u*3.+1-e.bp)%1)-.52)*7.))*np.sin(25.*(u*3.-e.bp))
   bent(e,np.stack((1050+660*u,yy-v*64*h),axis=-1),c,.91,2.6,v)
   dot(e,1050+660*v,yy-h[round(v*349)]*v*64,5.+e.pulse*2,c,v)
 elif i==5:
  editor(e,'02  /  parameters.sys',[(6,6.4,'me.setData({ ... });'),(9.49,10.03,'me.initialize();')],cy=373,size=37,load=(9.77,10.47,'ready'))
  q=sm((a-.25)/.52)
  e.words('me','i',575,fire,48000,form=(e.exit*1.2,q,.21),loc=(1370,420),power=1.22,d=1.47)
  e.light(x,y,fire[1],.138*sin(q*pi),0.)
