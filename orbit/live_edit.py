from live_core import *
import string
DARK='090e1c';LIGHT='f1f6ff';FOG='8494ad';DIM='49566f';VIO='cd9aff'
RUNXY=(1681.,89.)
def tokens(s):
 return tokenise(s)
def inputrow(e,s,x,y,size,count,alpha=1.,active=False,dim=0):
 step=size*.6
 for start,token,c in tokens(s):
  if start>=count:break
  if token in ('async','function','await','import','from','new','let','const','if','for','return'):c=VIO
  if token=='System' or token=='Memory' or token=='World':c='ffe2a6'
  if token=='love':c=pink
  if s=='world.execute(me);' and token=='execute':c='ff8369'
  c=tint(c,'18233a',dim)
  e.label(token,x+step*start,y,size*1.42,'c',c,alpha,w=step*len(token),align=1,crop=clamp((count-start)/len(token)))
def write_state(k,t):
 # Keystrokes in bursts on the eighths; a brief pause when the suggestion list opens.
 if k.slug=='end':
  a=t-k.start
  s='world.free(me);'
  if a<2.80:
   if a<1.36:n=round(len(s)*clamp((a+.02)/1.36))
   elif a<2.:n=len(s)
   else:n=15-round(9.*sm((a-2.)/.8))
   return 8,s,n,False,-1.,0.
  n=6+round(12*clamp((a-2.8)/1.30))
  return 8,k.body[8],n,False,-1.,0.
 idx=0
 for j,(_,start,finish) in enumerate(k.rows):
  if when(start)<=t:idx=j
 row,start,finish=k.rows[idx]
 s=k.body[row];t0=when(start);length=when(finish)-t0
 r=clamp((t-t0)/length)
 lead=len(s)-len(s.lstrip(' '))
 j=0.
 hint=k.hint is not None and k.hint[0]==row
 if hint:
  name=k.hint[1];loc=s.index(name)
  # Pause on the prefix, then commit the selected completion as a unit.
  if r<.41: n=int(lead+(loc+2-lead)*(r/.41)+.35)
  elif r<.82:n=loc+2
  else:n=loc+len(name)+round((len(s)-loc-len(name))*(r-.82)/.18)
  j=(r-.405)/.414
 else:
  val=clamp(r+.045*sin(4*pi*r)+.023*sin(6.*pi*r))
  n=lead+round((len(s)-lead)*val)
 return row,s,n,hint,j,r
def header(e,k,j,hover,pressed,active):
 # tab strip is anchored to the editor as the document scrolls beneath it
 t=e.t;ac=k.accent
 box(e,0,0,1920,166,'0a1020',1.)
 box(e,0,161,1920,2,'36445e',.8)
 for side in (-1,1):
  X=97+side*39.
  bent(e,[(X-18*side,69),(X,88),(X-18*side,107)],ac,1,5.)
 e.line(89,112,105,63,LIGHT,.97,4.)
 e.label('world',164,86,34,'b',LIGHT,.94,align=1)
 x=381.
 box(e,x,32,466,129,'111b30',.98,6.)
 box(e,x,157,466,4,ac)
 # a warm js mark
 box(e,x+37,74,41,41,'f5ce58',.98,3.)
 e.label('JS',x+58,97,16,'b','0b1622',1.)
 e.label(k.slug+'.js',x+105,94,50,'c',LIGHT,1.,align=1)
 if not active:dot(e,x+416,94,7,ac,.8+.18*cos(t*6.))
 else:
  bent(e,[(x+399,92),(x+408,102),(x+427,81)],ac,1.,3.8)
 ctext(e,'main.js' if k.slug!='world' else 'config.js',902,95,33,'73809c',.89)
 x,y=RUNXY;scale=1.+.046*hover-.119*pressed
 w=288*scale;h=94*scale
 cc=tint(ac,'ffffff',.17*hover+.46*pressed)
 if hover>.02:
  for ii in range(6):
   pad=4+4*ii;box(e,x-w/2-pad,y-h/2-pad,w+pad*2,h+2*pad,ac,.031*hover,17+pad)
 box(e,x-w*.5,y-h*.5,w,h,cc,.98,16)
 if active:
  box(e,x-81*scale,y-14*scale,28*scale,28*scale,'091523',1.,3.)
  e.label('STOP',x+27*scale,y,33*scale,'b','0a1526',1.,track=.045)
 else:
  play(e,x-68*scale,y,38*scale,'091624')
  e.label('RUN',x+32*scale,y-1,36*scale,'b','071221',1.,track=.065)
def mini(e,k,row,y,amt):
 x=1696.;h=495.;t=e.t
 # mini-map of the actual code, with a moving viewport
 hline=17.8
 top=240.;ac=k.accent
 box(e,1654,203,1.6,572,'42506a',.66)
 box(e,x-11,top+max(0.,(row-7.3))*hline,168,158,ac,.075)
 box(e,1871,206,5,567,'253249',.7,2.)
 box(e,1870,209+(row-6)/10*275,7,252,ac,.59,2.)
 for r,s in enumerate(k.body):
  style=.65 if r<=row else .12
  for a,token,c in tokens(s):
   box(e,x+4.46*a,top+r*hline,4.46*len(token)-.91,5.8,c,style)
 box(e,x,top+row*hline+7,156,1.6,ac,.95)
 for a in range(16):
  v=.14+.86*abs(cos(4.3*a+4.*t)*sin(.35*a+t*6.4))
  k0=6.+58.*v*(e.hit*.48+e.low*.57)
  box(e,x+a*9.3,733-k0,4.9,k0,ac,.45+.48*v)
def popup(e,k,x,y,name,items,pos):
 # The highlighted row moves with the selection.
 ac=k.accent;sel=items.index(name)
 a=sm(pos/.117)*(1.-sm((pos-.84)/.16))
 if a<.01:return
 step=52
 w=394;h=187
 x=min(1210,x-21);y=y+45 if y<555 else y-239
 y+=7.*(1-a)
 box(e,x+8,y+9,w,h,'030912',a*.71,10)
 box(e,x,y,w,h,'53617e',a,10)
 box(e,x+1.7,y+1.7,w-3.4,h-3.4,'111d32',a,9)
 idx=round(sel*sm((pos-.23)/.34))
 for i,opt in enumerate(items):
  yy=y+41+step*i
  if idx==i:
   box(e,x+9,yy-24,w-18,48,'2e4561',a,4.)
   box(e,x+9,yy-24,4,48,ac,a)
  ctext(e,'fn',x+29,yy,26,VIO,a)
  ctext(e,opt+'()',x+88,yy,34,WHITE if idx==i else FOG,a)
  if idx==i:ctext(e,'Tab',x+w-29,yy,22,ac,a,-1)
def edit(e,k,j):
 t=e.t;ac=k.accent;dt=t-k.tap
 row,text,cnt,suggest,jump,phase=write_state(k,t)
 dim=sm((dt-.095)/.28)
 active=dt>.139
 sz=(53.5 if j!=7 else 63.)
 top=201.;step=77. if j!=7 else 88.
 # scroll follows the writing head, with damped frame-to-frame motion
 z=0 if j==7 else sum(sm((t-when(lo)+.119)/min(.245,max(.11,when(hi)-when(lo)))) for num,lo,hi in k.rows if num>k.rows[0][0])
 anchor=7 if j!=7 else 8
 if j!=7:
  first=k.rows[0][0]
  firstvisible=first-4.89
  base=max(firstvisible+max(0.,z-1.03),row-6.93)
 else:base=1.97
 X=218.;startY=top-base*step
 cy=startY+step*row
 cx=X+cnt*sz*.6
 e.wash=(.0017,.0033,.01);e.console=.57
 e.light(1470,246,ac,.028*e.low,.0)
 box(e,0,162,1920,730,'10192d',.44)
 box(e,167,188,2,593,'475471',.74)
 for idx in range(row+1):
  y=startY+idx*step
  if y<122 or y>818:continue
  current=idx==row;line=text if current else k.body[idx];n=cnt if current else len(line)
  a=sm((y-166)/67.)*(1.-sm((y-772)/67.))
  if current:
   box(e,36,y-step*.465,1579,step*.973,ac,.093*a)
   box(e,164,y-step*.46,5,step*.96,ac,.98*a)
   dot(e,55,y,5.4+1.48*pulse(t),ac,.88*a)
  ctext(e,str(idx+1).zfill(2),134,y,32,ac if current else '73809a',a,-1)
  ind=len(line)-len(line.lstrip())
  for g in range(0,ind,2):box(e,X+sz*.60*g-3,y-step/2,1.68,step+1,'46536c',.62*a)
  if line.rstrip().endswith('{') and idx<row:
   bent(e,[(181,y-5),(189,y+3),(197,y-5)],FOG,.61*a,1.8)
  opacity=(1. if current else .88 if row-idx<4 else .59)*a
  inputrow(e,line,X,y,sz,n,opacity,current)
  if current and not active:
   if n<len(text) or t*2.88%1.<.74 or dt>-.45:
    box(e,cx+2,cy-sz*.534,4.68,sz*1.11,LIGHT,1.)
   if k.slug=='end' and 1.61<t-k.start<2.08:
    box(e,X+sz*.6*6,y-sz*.52,sz*.6*9,sz*1.1,RED,.33)
 mini(e,k,row,cy,dim)
 box(e,38,800,1830,1.3,'435471',.55)
 ctext(e,'Ln %02d   Col %02d'%(row+1,cnt+1),78,833,26,FAINT)
 ctext(e,'JavaScript',1582,833,26,FAINT,.9,-1)
 ctext(e,'UTF-8',1844,833,26,FAINT,.9,-1)
 e.flush()
 if suggest and 0.<jump<1.:
  popup(e,k,cx,cy,k.hint[1],k.hint[2],jump)
  e.flush()
 # Mouse flight, click and release are a separate layer above all editor text.
 fly=clamp((dt+.57)/.51)
 leave=sm((dt-.105)/.19)
 hover=sm((dt+.17)/.113)*(1.-leave)
 pressed=sm((dt+.035)/.046)*(1.-sm((dt-.046)/.094))
 header(e,k,j,hover,pressed,active)
 e.flush()
 if dt>-.58 and dt<.325:
  f=sm(fly)
  u=1.-f
  bx,by=RUNXY
  x0=min(1092,492+95*(j%4));y0=561+82*sin(j)
  mx=u**3*x0+3*u*u*f*(x0+424)+3*u*f*f*(bx-295)+f**3*(bx+88)
  my=u**3*y0+3*u*u*f*(y0+93)+3*u*f*f*(by+34)+f**3*(by+17)
  if dt>-.05:
   q=clamp(dt/.297)
   for rr in (1.,.71):circle(e,mx,my,rr*(11+113*ease(q)),LIGHT if rr==1. else ac,(1.-q)*.97,4.-2.1*q)
   dot(e,mx,my,81*q,ac,.34*(1-q))
  pointer(e,mx,my,63.-10*pressed,.05*sin(f*pi),sm(fly*5.)*(1.-leave))
  e.flush()
 # a slight push on the hover
 e.fx.update(zoom=1.+.014*hover,pivot=(.893,.90))
def compilephase(e,k,j):
 t=e.t;elapsed=t-k.tap;dur=k.drop-k.tap;ac=k.accent
 t0=.122
 appear=sm((elapsed-t0)/.205)
 if appear<=0:return
 section=clamp((elapsed-.191)/max(.2,dur-.191-k.grace))
 w1=clamp(section+.026*sin(6.*pi*section)+.024*sin(4.*pi*section))
 prog=clamp(.58*w1+.42*sm(w1))
 rem=k.drop-t;finish=sm((k.grace-rem)/.073)
 cx=960.;cy=435.
 e.fx.update(zoom=1.+.009*appear+.024*finish,pivot=(.5,.59))
 # fade out the editor without concealing its silhouette
 box(e,0,0,1920,1080,'030914',.88*appear)
 e.flush()
 y=cy+33*(1.-appear)
 x0=383.;size=1154.
 pct=int(100.*prog+.0001)
 bright=tint(ac,'ffffff',.29*finish)
 case0=['WORLD','GEOMETRY','PROMISE','SWITCH','MEMORY','RETRY','LOVE','END'][j]
 s='Loading' if pct<100 else 'Complete'
 e.label(s,x0,y-52,87,'b',LIGHT,appear,align=1,track=.004)
 if pct<100:
  for u in range(3):
   dot(e,x0+381+23*u,y-21,6.,ac,appear*(.22+.78*(.5+.5*cos(elapsed*12.-1.5*u))))
 e.label(str(pct),1430,y-85,145+10*finish,'d',bright,appear,align=-1)
 e.label('%',1464,y-54,60,'b',bright,appear,align=1)
 ctext(e,'RUN  /  '+case0+'.JS',x0+7,y-188,27,bright,appear)
 box(e,x0,y+40,size,22,'35445d',.92*appear,3.)
 box(e,x0,y+40,size*prog,22,bright,.98*appear,3.)
 for a in range(1,40):
  box(e,x0+a*size/40.,y+40,2.,22,'07131c',appear*.76)
 if 0.<prog<1.:
  box(e,x0+size*prog-4,y+32,7,38,LIGHT,appear)
 for x in [x0,x0+size]:
  box(e,x,y+76,1.8,10,ac,.68*appear)
 status=('Compiling '+k.slug+'.js' if prog<.47 else 'Linking modules' if prog<.83 else 'Starting process') if pct<100 else k.report
 ctext(e,'> '+status,x0+5,y+128,32,bright if pct==100 else LIGHT,appear*.94)
 for i in range(3):
  u=x0+size-i*29
  box(e,u-16,y+122,15,15,ac,appear*(.98 if prog>=(3-i)/3.-.05 else .17))
 if finish>.01:
  q=sm(1.-rem/k.grace)
  for sign in (-1,1):box(e,960+sign*(595+374*q),y+38,5,26,ac,(1.-q)*.92)
  e.fx.update(amount=.34*q,line=1.-q,push=.03*finish)
 e.flush()
def compose(e,k,j):
 edit(e,k,j)
 compilephase(e,k,j)
