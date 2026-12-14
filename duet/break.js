import {N,D,A,W,G,R,S,H,P,black,T,pi,c,t,b,kick,lo,md,hi,vol,sin,cos,max,min,abs,floor,clamp,at,mix,frac,smooth,s,out,oe,spring,seed,col,pal,layer,alpha,clip,rect,ink,line,path,chain,arc,oval,dash,glow,text,label,cn,fit,spaced,ringText,star,nova,plus,ticks,pointer,hatch,dots,sky,paper,border,starburst,bursts,waves,type,crash} from './press.js'
import {B,SPB} from './timeline.js'
import {orb,dial,halo,satellite,guide,scrollGrid,bar,msg,sendbar,quote,titlecase} from './instruments.js'
import {draw,scene,portrait,release,vision} from './dragon.js'

import {heart,feedback} from './feedback.js'
import {motes} from './dragon.js'
function lineOfCode(x,y,scale,v){
 layer(x,y,scale,0,()=>{
  const code=['> user.away','> solve(me, you);','> send(love, you);','> ERR_NO_REPLY','> run++;','> user.offline','> go to 01']
  for(let i=0;i<13;i++){let n=(i+floor(t*4))%7;label(code[n],0,100*i-100*frac(t*4),31,col(n===3?R:v,.77))}
 })
}
function iris(){
 let u=b-352
 vision(t,1.11-.074*oe(u,0,1.2)+.068*s(u,2,3),.86)
 let X=1219,Y=482
 const p=oe(u,0,.78)
 if(p<1){
  for(let i=0;i<17;i++){
    let x=i*120-90,a=i%2===0?1:-1
    rect(x,540-p*807*a-552,105*(1-p),1104,N)
  }}
 alpha(.44,()=>orb(X,Y,108,t*2.8,G,false))
 starburst(X,Y,1030,62,t*.22,col(W,.17),.12,.15)
 bursts(X,Y,(u-.36)*.43,G,100,904)
 for(let i=0;i<5;i++){let a=frac(t*.9+i/5)
   arc(X,Y,135+231*a,col(W,(1-a)*.63),1.45)}
 glow(X,Y,341,G,.26+.17*lo)
 nova(X,Y,43+25*lo)
 rect(0,0,1920,1080,col('#281235',.14))
 crash(R,kick*.37)
 layer(120,773,1,0,()=>{
   const p=oe(u,.34,.5)
   rect(-24,-61,567,95,col(N,.87),12)
   label('>',0,0,43,R);label(type('terminate(others)',u-0.42,2.55),62,0,44,W)
   line(64,16,64+447*s(u,3.1,2.35),16,R,3)
 },s(u,.31,.65))
}
function lost(){
 let u=b-360
 paper(t,N,'#71314f')
 let x=942+53*sin(t*.71)
 lineOfCode(134,12,1.09,P);lineOfCode(1445,74,1.19,P)
 starburst(x,436,1015,111,t*.12,col(R,.29),.14,.27)
 orb(x,436,510,t*1.32,A,false,true);dial(x,436,531,t*1.4,G,false)
 let w=914+27*lo+61*s(u,0,5)
 for(let i=0;i<4;i++){
  let y=100+seed(i,floor(t*6))*809,h=45*seed(i,2)+7
  clip(0,y,1920,h,()=>draw('glass',x+cos(i*3)*78,1127,w,0,.7,.5,1))
 }
 draw('glass',x,1125,w,0,1,.5,1)
 for(let j of [-1,1]){let xp=x+j*w*.5;line(xp,0,xp,1080,col(A,.74),3);line(xp-j*9,0,xp-j*9,1080,col(W,.44),1.2);star(xp,540+j*336*cos(t*.97),29,W)}
 for(let j=0;j<5;j++){
  let z=frac(t*.48+j*.2)
  oval(x+184,574,394*z,333*z,col(P,.8*(1-z)),2.7,-.41)}
 for(let i=0;i<24;i++){let u=frac(t*.41+seed(i,5)),x=seed(i)*2030-70,y=1130*seed(i,19);line(x,y,x+67*u,y-39*u,col(W,u*.82),1+seed(i)*3)}
 motes(t,85,G);crash(R,kick*.58)
 quote('只剩下我了。','',917)
}
function palm(){
 let u=b-368,p=oe(u,0,1.6)
 paper(t,N,'#5b2857')
 let x=822+49*sin(t),y=621+21*sin(t*2),w=3299-196*p
 glow(x,y,629,A,.23)
 orb(x,y,511,t*1.75,A,false,true);dial(x,y,424,t*1.34,A,false)
 draw('wish',x,y,w,0,1,.866,.515)
 let X=x+27,Y=y-221
 heart(X,Y,104+11*lo,W,4);text('0',X,Y+49,116,N,'Display','center',97,6);text('0',X,Y+49,116,W,'Display','center')
 let edge=1761-54*s(u,2,3)
 for(let i=0;i<121;i++){
  let q=frac(seed(i,12)+u*(.22+.12*seed(i))),h=seed(i,19)-.5,d=Math.pow(q,.7)
  let cx=mix(X+112,edge,d),cy=Y+sin(d*4.3+1.23)*d*191+h*(110+320*d)
  if(d<.93)label(['1','0','{','+','/','*','>'][i%7],cx,cy,13+16*seed(i),col(i%2?G:A,(1-q)*.7+.3))
  else star(cx,cy,9*(1-q)*12,R)
 }
 line(edge,169,edge,785,R,3);label('OFFLINE',edge,137,26,R,'right')
 bursts(edge,367,frac(u)*1.22,R,42,310);crash(R,kick*.52)
 quote('再试一次。','',875)
}
function tunnel(){
 let u=b-376,q=at(u,0,8),speed=q*(2.53+q*4.32)+.055*s(u,2.5,2),x=960+101*cos(t*1.2),y=507+47*sin(t)
 paper(t,N,'#744369');glow(x,y,1157,A,.14+.6*q)
 for(let i=0;i<96;i++){
  let a=seed(i,8)*T,r=frac(seed(i)+speed*.19)*1455
  let k=1.06+q*.19
  line(x+cos(a)*r,y+sin(a)*r,x+cos(a)*r*k,y+sin(a)*r*k,col(i%4?W:G,.33*(r/1155)),2)}
 for(let i=-8;i<=3;i++){
  let sc=1.48**(i+frac(speed)),rot=.11*i+.066*speed+.05*sin(t)
  let fade=min(1,sc*2)*(.95-s(sc,2,1.94))
  if(fade<.02)continue
  layer(x,y,sc,rot,()=>{
    rect(-760,-426,1520,852,i%3?A:W,19,3);line(-760,-343,760,-343,P,2)
    for(let j=0;j<3;j++)arc(-713+j*32,-385,8,j?A:R)
    label('world.execute(me);',621,-376,31,col(W,.8),'right')
    rect(-713,307,1426,69,A,35,2);star(-669,342,21,G)
  },fade)
 }
 let w=1007-830*q+57*lo
 draw('fall',x,y+79*(1-q),w,-.44+q*1.55)
 motes(t*2,158,W);glow(x,y,479,G,q*.54)
 if(u<4.4)quote('没有出口。','',861)
 if(q>.69){starburst(x,y,1915,69,t*.24,col(W,(q-.69)*1.4),.03,.52);rect(0,0,1920,1080,col(W,s(q,.749,.251)*.82))}
}
export default function breaking(){
 if(b<358)iris();else if(b<360)feedback(0,b-358,true)
 else if(b<366)lost();else if(b<368)feedback(1,b-366,true)
 else if(b<374)palm();else if(b<376)feedback(2,b-374,true);else tunnel()
}
