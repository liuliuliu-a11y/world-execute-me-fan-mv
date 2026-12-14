import {N,D,A,W,G,R,S,H,P,black,T,pi,c,t,b,kick,lo,md,hi,vol,sin,cos,max,min,abs,floor,clamp,at,mix,frac,smooth,s,out,oe,spring,seed,col,pal,layer,alpha,clip,rect,ink,line,path,chain,arc,oval,dash,glow,text,label,cn,fit,spaced,ringText,star,nova,plus,ticks,pointer,hatch,dots,sky,paper,border,starburst,bursts,waves,type,crash} from './press.js'
import {B,SPB} from './timeline.js'
import {orb,dial,halo,satellite,guide,scrollGrid,bar,msg,sendbar,quote,titlecase} from './instruments.js'
import {draw,scene,portrait,release,vision} from './dragon.js'

import {lastImage} from './memory.js'
import {motes} from './dragon.js'

function message(){
 const shrink=s(t,193.16,1.38), x=shrink*943,y=shrink*206,z=mix(1,784/1920,shrink)
 const soft=1-.72*s(t,192.35,1.97)
 if(shrink===0){lastImage(192.21,soft);return}
 paper(t,N,'#2c2652')
 layer(0,0,1,0,()=>{
  dial(417,498,421,t*.4,A,false)
  glow(465,522,650,A,.22)
  draw('wait',-111,1101,969+37*s(t,193,7),0,1,0,1)
  motes(t,64,P)
  rect(885,78,901,926,'#0e0e23',32);rect(885,78,901,926,H,32,2.3)
  bar(885,78,901,'YOU','离线',S)
  rect(942,690,789,204,D,21);rect(942,690,789,204,col(A,.7),21,1.8)
  let one=type('我算得出心的形状，',t-194.16,1.34)
  let two=type('算不出你会不会回来。',t-195.95,1.62)
  cn(one,1001,770,57,W)
  cn(two,1001,853,57,P)
  let r=oe(t,197.54,.75)
  layer(0,0,1,0,()=>{
   arc(1593,946,11,S,2.5)
   cn('未读',1632,960,40,S,'left',105,'HeiCN')
   label('ASTRA',957,956,27,A)
   star(1069,944,12,A,.1*t)
  },r)
 },shrink)
 layer(x,y,z,0,()=>{
  clip(0,0,1920,1080,()=>lastImage(192.21,soft),42*shrink)
  rect(0,0,1920,1080,col(P,.74*shrink),42*shrink,3.4*shrink)
 })
}
function afterglow(){
 rect(0,0,1920,1080,black)
 let expand=oe(t,201.30,1.63)
 // A little of the display's violet phosphor lingers after the line collapses.
 glow(960,540,676+200*expand,'#6c499e',.32-.10*expand)
 let ring=at(t,201.17,2.18)
 if(ring>0&&ring<1){
   oval(960,540,478*expand,133*expand,col(A,.4*sin(ring*pi)*(1-ring)),2)
   oval(960,540,503*expand,146*expand,col(P,.28*sin(ring*pi)*(1-ring)),1)
 }
}
function silence(){
 let q=s(t,199.51,1.4),collapse=s(t,201.26,.75)
 if(t<201.03){
   afterglow()
   let w=1922*(1-.22*q),h=1082*(1-.997*q)
   clip(960-w/2,540-h/2,w,h,message)
   if(q>0){rect(960-w/2,540-h/2,w,h,col(A,q**5*.36))
   glow(960,540-h/2,90,A,q);glow(960,540+h/2,90,A,q)}
 }
 if(t>200.87){
  let u=oe(t,200.87,.156)
  layer(0,0,1,0,()=>{
   afterglow()
   let len=750*(1-collapse)
   line(960-len,540,960+len,540,col(A,.78),3)
   nova(960,540,19+42*sin(collapse*pi),1,A)
   if(t>201.36){
    label('me.love  =  '+type('undefined',t-202.01,.73),960,736,39,P,'center')
    line(791,765,1129,765,col(A,.62),1.6)
   }
  },u)
 }
}
function dusk(){
 const blue=s(t,202.97,2.54),out=s(t,211.71,.62)
 afterglow()
 let m=at(t,202.9,8.83)
 scene('city',960,540,1.035-.035*m,0,blue)
 if(blue<1)alpha(1-blue,()=>{
 label('me.love  =  undefined',960,736,39,P,'center');line(791,765,1129,765,col(A,.62),1.6)})
 let fly=s(t,207.29,3.76)
 let center=[960+32*blue,540-245*blue]
 const point=k=>[center[0]+k*705+132*sin(pi*k),center[1]+585*k-184*sin(pi*k)]
 let [x,y]=point(fly)
 for(let j=0;j<94;j++){
  let x=seed(j,998)*1938,y=seed(j,1)*553,st=seed(j,144),r=(j%13?1.1:3.8)*(.61+.45*cos(t*(2+st)+6*j))
  if(r>1.4)star(x,y,r*1.47,col(W,blue*.88))
  else arc(x,y,r+1,col(P,.73*blue*st))
 }
 let event=oe(t,206.055,.27)*(1-s(t,207.05,.48))
 for(let i=58;i>0;i--){
  let h=1-i/59,a=point(max(0,fly-i*.0038)),b=point(max(0,fly-(i-1)*.0038))
  if(fly>0&&fly<1)line(...a,...b,col(G,h*(1-s(fly,.84,.16))),7*h)
 }
 let land=s(fly,.88,.12)
 glow(x,y,112+162*land,G,.2*blue+.24*land)
 nova(x,y,(19+12*blue+42*event+5*blue*sin(t*4.7))*(1-land),1,pal(A,G,blue))
 if(land>0)glow(1697,880,92,W,.31*land)
 if(event>0){
  let words=['EX','E','CU','TION'],sum=0
  let ls=words.map(w=>{c.font='160px Display';return c.measureText(w).width})
  let all=ls.reduce((a,b)=>a+b,0)
  layer(0,0,1,0,()=>{
   rect(0,0,1920,1080,col(N,.44))
   for(let i=0;i<4;i++){
    let up=oe(t,206.055+i*.23,.21),w=ls[i]*1500/all
    if(up>0)layer(210+sum,610+(1-up)*56,1,0,()=>{
     fit(words[i],0,0,w,166,N,'Display',7,0)
     fit(words[i],0,0,w,166,i===3?G:W,'Display',0,0)
    },up)
    sum+=w
   }
  },event)
 }
 if(t>=206.055&&t<207.52){
  let q=oe(t,206.055,.20)*(1-s(t,207.1,.37))
  alpha(q,()=>{line(682,717,848,717,col(G,.74),2);line(1072,717,1238,717,col(G,.74),2)
   cn('执',919,741,65,W,'center');cn('行',1001,741,65,t>206.57?G:W,'center')})
 }
 let credits=oe(t,207.62,.83)
 layer(131,130-16*credits,1,0,()=>{
  star(14,23,16,G);spaced('MILI',56,39,46,8,G,'Display')
  line(251,22,532,22,col(A,.78),1.6)
  text('world.execute(me);',0,158,113,W,'Display','left',1093)
  cn('非官方同人 MV   ·   AI 生成影像   ·   双语听译',8,252,38,P,'left',877,'HeiCN')
  label('ASTRA    /    GPT-6.3',10,322,29,P)
  cn('提示词参考     Nyankomint',9,384,31,P,'left',800,'HeiCN')
 },credits)
 if(out>0)rect(0,0,1920,1080,col(black,out))
}
export default function end(){if(t<202.97)silence();else dusk()}
