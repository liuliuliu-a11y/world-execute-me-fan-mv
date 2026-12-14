import {N,D,A,W,G,R,S,H,P,black,T,pi,c,t,b,kick,lo,md,hi,vol,sin,cos,max,min,abs,floor,clamp,at,mix,frac,smooth,s,out,oe,spring,seed,col,pal,layer,alpha,clip,rect,ink,line,path,chain,arc,oval,dash,glow,text,label,cn,fit,spaced,ringText,star,nova,plus,ticks,pointer,hatch,dots,sky,paper,border,starburst,bursts,waves,type,crash} from './press.js'
import {B,SPB} from './timeline.js'
import {orb,dial,halo,satellite,guide,scrollGrid,bar,msg,sendbar,quote,titlecase} from './instruments.js'
import {draw,scene,portrait,release,vision} from './dragon.js'

import {word,lastImage,algebra} from './memory.js'
import {motes} from './dragon.js'
import {love} from './timeline.js'
function lesson(){
 let u=b-384
 paper(t,N,'#5f3d78')
 let w=984+u*4
 dial(1373,501,439,t,G)
 draw('wait',1870,1084,w,0,1,1,1)
 guide(124,176,693,'I   /   IV','ASTRA')
 cn('你教我的每一步，',124,329,74,W)
 cn('我练了无数遍。',124,429,74,P)
 let lines=['只有平面吗？','你还可以变吗？','我在听。']
 for(let i=0;i<3;i++){
  let f=oe(u,.71+i*.92,1.2)
  layer(0,0,1,0,()=>{cn(lines[i],167,557+i*77,46,P);line(147,581+i*77,147+421*f,581+i*77,G,3)},f)
 }
 motes(t,55,A)
 word(0,t,113,978,727,175)
 rect(0,0,1920,1080,col(W,(1-s(u,0,1.61))*.82))
}
function test(){
 let u=b-392,rows=['从哪里开始？','要多大？','往哪儿走？','要等多久？','还能改变吗？','最后的答案呢？']
 paper(t,N,'#693551')
 guide(144,145,1538,'II   /   IV','ASTRA')
 let pp=oe(u,0,.61)
 for(let i=0;i<6;i++){
  let f=oe(u,.18+i*.53,.63)
  layer(-80*(1-f),0,1,0,()=>{
  let y=234+i*111
  label('0'+(i+1),152,y,32,G);cn(rows[i],274,y+8,55,W)
  let q=oe(u,2.72+.48*i,.46)
  line(688,y-10,1550,y-10,col(A,.32),1.8)
  if(q>0)layer(0,0,1,0,()=>{text('you',1736,y,73,G,'Slant','right');star(1574,y-12,21,A)},q)
  else arc(1684,y-11,21,A,4,t*7+i,t*7+i+4.2)
  },f)
 }
 layer(0,0,1,0,()=>{label('you',150,958,56,G);label('==',304,958,56,P);label('love',419,958,56,W)},s(u,2.6,1))
 word(1,t,1050,990,712,166)
}
function formula(){
 let u=b-400,p=s(u,.04,6.04),win=oe(t,187.43,.52)
 paper(t,N,'#3d2859')
 let x=1190+142*(1-p),y=541,r=430+26*p,h=351
 starburst(x,y,1182,55,t*.09,col(G,.08+win*.29),0,.13)
 scrollGrid(x-586,90,1153,819,t,A,73)
 dash([7,11],()=>{line(x,58,x,993,A,2);line(x-593,y,x+615,y,A,2)})
 for(let i=0;i<5;i++){let q=p-.023*i;if(q>0)algebra(x,y,r+i*13,h+i*11,q,i===0?W:col(A,.62-i*.1),i===0?7:2,i===0)}
 guide(116,164,554,'III   /   IV','ASTRA')
 cn('我算得出',121,342,78,W);cn('一颗心的形状。',121,449,78,P)
 layer(0,0,1,0,()=>{
 label('(x² + y² - 1)³',120,595,52,G)
 label('= x² y³',121,681,54,G)
 },oe(u,1.2,1.15))
 word(2,t,140,984,1013,220)
 if(win>0)bursts(x,y,t-187.42,W,94,931)
}
export default function proof(){
 if(b<392)lesson();else if(b<400)test();else if(b<408)formula();else lastImage(t)
}
