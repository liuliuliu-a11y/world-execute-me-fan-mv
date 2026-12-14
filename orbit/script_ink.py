from ions import *
import re
# A drawn live editor. The cursor and the active statement use exactly the same timeline as the graphics.
WHITE='eef4ff';FAINT='8fa2b7';CY='64eaff';RED='ff8169';GOLD='ffc05c';LAV='c2a3ff';MINT='76ffc3'
tokens=re.compile(r'//.*|"[^"]*"|[a-zA-Z_]+|[0-9]+\.?[0-9]*|\s+|.')
def tokenise(s,mono=None):
 parts=[]
 for m in tokens.finditer(s):
  u=m.group();c=WHITE
  if u.isspace():continue
  if mono:c=mono
  elif u in ('class','new','let','const','return','while','try','catch','if','else','for','of','await','throw','break','true','false','null','void','in','import','as','from','async','fn'):c=LAV
  elif u.startswith(('"',"'")) or u[0].isdigit():c=GOLD
  elif u.startswith('//'):c=FAINT
  elif u=='me':c=RED
  elif u=='you':c=CY
  elif s[m.end():m.end()+1]=='(' or u=='world':c=MINT
  elif u in '()=[]{},.;:?<>-/+*%':c='9bafcb'
  parts.append((m.start(),u,c))
 return parts
def typeon(e,s,x,y,p,size=34.,alpha=1.,cursor=True,color=None,split=0):
 if p<0 or alpha<=.01:return
 step=size*.6
 printed=min(len(s),int(p*(len(s)+.47)))
 for start,token,c in tokenise(s,color):
  if start>=printed:break
  e.label(token,x+step*start,y,size*1.42,'c',c,alpha,w=step*len(token),align=1,crop=clamp((printed-start)/len(token)),split=split)
 if cursor and (p<1. or e.t*2.22%1.<.62):
  left=x+printed*step+2.8
  e.line(left,y-size*.52,left,y+size*.52,CY,alpha,3.3)
def rect(e,x,y,w,h,c=CY,alpha=1):
 if alpha<=.005 or w<=0 or h<=0:return
 e.line(x,y+h*.5,x+w,y+h*.5,c,alpha,h)
def bent(e,P,c=WHITE,opacity=1.,w=2.,frac=1.):
 if opacity<.005 or frac<.001:return
 arr=np.asarray(P,dtype='f')
 n=len(arr)
 if frac<1.:
  ix=max(1,min(n-1,int(frac*(n-1))));arr=arr[:ix+1]
 if len(arr)<2:return
 dif=np.diff(arr,axis=0)
 dirs=np.concatenate([dif[:1],dif[:-1]+dif[1:],dif[-1:]],axis=0)
 norm=dirs[:,::-1]*np.array([-1.,1.])
 norm*=w*.5/np.maximum(.0001,np.linalg.norm(norm,axis=1,keepdims=True))
 b=np.empty((len(arr),2,6),dtype='f');b[:,0,:2]=arr-norm;b[:,1,:2]=arr+norm
 b[:,:,2:]=[*rgb(c),opacity]
 index=np.arange(len(arr)-1)[:,None]*2+np.array([[0,1,2,2,1,3]])
 e.geom.append(b.reshape(-1,6)[index].reshape(-1,6))
def disks(e,points,r,c=CY,opacity=1.,count=16):
 if opacity<=.005 or len(points)==0:return
 a=np.linspace(0.,2.*pi,count+1)
 pts=np.asarray(points,dtype='f')
 q=pts[:,None,:]+np.stack([np.cos(a),np.sin(a)],axis=-1)[None,:,:]*np.asarray(r).reshape(-1,1,1)
 b=np.empty((len(pts),count,3,6),dtype='f');b[:,:,0,:2]=q[:,:-1];b[:,:,1,:2]=q[:,1:];b[:,:,2,:2]=pts[:,None,:];b[:,:,:,2:]=[*rgb(c),opacity]
 e.geom.append(b.reshape(-1,6))
def dot(e,x,y,r,c=CY,o=1.):
 if r>.06:disks(e,[(x,y)],r,c,o,42)
def circle(e,x,y,r,c=CY,o=1.,w=2.,frac=1,offset=-pi*.5):
 if r>.06 and frac>.0001:e.ring(x,y,r,c,o,w,offset,offset+2*pi*frac,280)
def arrow(e,x,y,xx,yy,c=CY,o=1.,w=2,h=13):
 e.line(x,y,xx,yy,c,o,w)
 a=math.atan2(yy-y,xx-x)
 for d in (-.47,.47):e.line(xx,yy,xx-h*cos(a+d),yy-h*sin(a+d),c,o,w)
def loading(e,x,y,w,t,label='loading',col=CY,op=1.,code=None,fail=False):
 if op<.01:return
 p=clamp(t)
 if fail:col=RED
 e.line(x,y,x+w,y,'5a6983',op*.59,2.)
 for j in range(37):
  if p*37<j:break
  dx=w/37
  e.line(x+dx*j,y,x+dx*(j+.8),y,col,op,8.)
 e.label(label if t<1. else (code or 'ready'),x,y+39,27,'c',col,op*.93,align=1)
 e.label('%03d%%'%int(100*p),x+w,y+39,27,'c',col,op,align=-1)
def editor(e,file,rows,x=135,cy=411,size=34,spacing=None,w=680,alpha=1.,skips=0,load=None,title=True,dim=.68,first=1,mask=.405):
 if alpha<.01:return
 if spacing==None:spacing=1.56*size
 e.console=1.;e.maskzone=mask
 y=cy-(len(rows)-1)*spacing*.5
 if title:
  e.label(file,x,y-86,25,'c',FAINT,alpha,align=1)
  e.line(x,y-46,x+w,y-46,'6d91ba',.53*alpha,1.)
  for j in range(3):dot(e,x+w-27+13*j,y-84,3,[RED,GOLD,MINT][j],.75*alpha)
 j=max([-1]+[i for i,(start,end,txt) in enumerate(rows) if e.t>=start])
 for i,(a,b,s) in enumerate(rows):
  if i>j:break
  p=clamp((e.t-a)/max(.05,b-a))
  row_y=y+spacing*i;hi=i==j
  if hi:
   rect(e,x-13,row_y-spacing*.44,w+26,spacing*.96,'2a5372',.245*alpha)
   rect(e,x-13,row_y-spacing*.44,3,spacing*.96,CY,alpha*.84)
  e.label(f'{i+first:02}',x+8,row_y,27,'c',CY if hi else FAINT,alpha*(.89 if hi else .51),align=1)
  typeon(e,s,x+63,row_y,p,size,alpha*(1. if hi else dim),hi)
 if load:
  start,end,status=load
  if e.t>=start:
   y+=len(rows)*spacing+30
   loading(e,x,y,w,sm((e.t-start)/(end-start)),'compiling...',MINT,alpha,status)
def runline(e,s,prog,x=960,y=417,size=64,c=None,alpha=1.,cursor=True):
 typeon(e,s,x-len(s)*size*.30,y,prog,size,alpha,cursor,c)
def wall(e,pal='384b79',f=.14):
 e.graph=f;e.console=.5
def label_small(e,s,x,y,col=WHITE,sz=24,opacity=1.,a=0):
 e.label(s,x,y,sz*1.42,'c',col,opacity,align=a)
