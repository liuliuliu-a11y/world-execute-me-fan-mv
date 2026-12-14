import {N,D,A,W,G,R,S,H,P,black,T,pi,c,t,b,kick,lo,md,hi,vol,sin,cos,max,min,abs,floor,clamp,at,mix,frac,smooth,s,out,oe,spring,seed,col,pal,layer,alpha,clip,rect,ink,line,path,chain,arc,oval,dash,glow,text,label,cn,fit,spaced,ringText,star,nova,plus,ticks,pointer,hatch,dots,sky,paper,border,starburst,bursts,waves,type,crash} from './press.js'
import {B,SPB} from './timeline.js'
import {orb,dial,halo,satellite,guide,scrollGrid,bar,msg,sendbar,quote,titlecase} from './instruments.js'
import {draw,scene,portrait,release,vision} from './dragon.js'

import {heart,wires,feedback} from './feedback.js'
import {motes} from './dragon.js'
export default function contact(){
 let j=b<135?0:b<143?1:b<151?2:3,a=[128,135,143,151][j],cut=[133.5,141,149.5,158][j],u=b-a
 if(b>=cut){feedback(j,b-cut);return}
 paper()
 if(j===0){
  let start=oe(u,0,1.5)
  star(960-585*start,454,133,A,-.3);star(960+585*start,454,133,G)
  clip(445,80,1065*oe(u,1.24,2.12),650,()=>wires(445,455,u))
  ticks(375,454,170,90,33,A,.34*u);ticks(1545,454,170,90,33,G,.27*u)
  msg(123,801,'接得到我的信号吗？',t-B(a),true,{show:.51,size:55})
  msg(1797,801,'收到了。',t-B(a+2.8),false,{size:55})
 }else if(j===1){
  let x=475
  dial(x,493,316,t,A)
  orb(x,493,264,t,A,true)
  for(let i=0;i<5;i++){let Rr=143+frac(u*.37+i*.20)*421;arc(x,493,Rr,col(A,.42*(1-(Rr-143)/421)),3)}
  heart(x,475,156*(.88+.14*lo),G)
  bar(1010,122,732,'ASTRA')
  msg(1730,329,'再多给我一点。',t-B(a),false,{size:52})
  msg(1030,548,'这样你会开心吗？',t-B(a+1.9),true,{size:52,show:.52})
  sendbar(1020,812,730,t,type('给我看看你吧。',t-B(a+3.5),.6))
  pointer(1711,899-34*oe(u,3,2),1.27)
 }else if(j===2){
  let p=oe(u,0,1.5),r=oe(t,68.05,.21)
  halo(659,440,370,t,A);glow(1090,425,620,G,.21)
  const w=1164-80*p+50*s(u,4,2),x=12
  draw('laugh',x,1090,w,0,p,0,1)
  let X=x+w*.858,Y=1090-w*.51
  let hit=s(u,.65,2.6)
  nova(X,Y,32+lo*12);heart(X,Y-11,56*r,G);bursts(X,Y,t-68.08,G,64,590)
  pointer(mix(1510,X,hit),mix(557,Y+3,hit),1.45,-.24,W,r)
  msg(1784,236,'给我看看你吧。',t-B(a)+.3,false,{size:49})
  msg(1194,736,'我只要你开心。',t-B(a+1),true,{size:53})
  if(r>0){heart(1280,922,31,G);label('1',1340,939,50,W)}
  motes(t,49,W)
 }else{
  let p=oe(u,0,1.2)
  for(let j=0;j<7;j++){let f=(j+frac(t*.36))/7,ww=1480*f,hh=845*f;rect(960-ww/2,483-hh/2,ww,hh,col(A,.21+.46*f),6,2.5)}
  starburst(960,477,1190,56,t*.023,col(H,.21),.26,.18)
  draw('lift',1013,459+85*(1-p)-32*sin(.56*u),665+22*oe(u,0,5),0,1)
  nova(857,130+16*sin(u),50);pointer(1460-42*u,686-37*u,1.7)
  quote('可我们的世界，只有这个窗口。', '',951)
 }
 border()
}
