import {N,D,A,W,G,R,S,H,P,black,T,pi,c,t,b,kick,lo,md,hi,vol,sin,cos,max,min,abs,floor,clamp,at,mix,frac,smooth,s,out,oe,spring,seed,col,pal,layer,alpha,clip,rect,ink,line,path,chain,arc,oval,dash,glow,text,label,cn,fit,spaced,ringText,star,nova,plus,ticks,pointer,hatch,dots,sky,paper,border,starburst,bursts,waves,type,crash} from './press.js'
import {B,SPB} from './timeline.js'
import {orb,dial,halo,satellite,guide,scrollGrid,bar,msg,sendbar,quote,titlecase} from './instruments.js'
import {draw,scene,portrait,release,vision} from './dragon.js'

import {motes} from './dragon.js'
import {love} from './timeline.js'
function heartPoint(angle){
  let C=cos(angle),S=sin(angle),m=Math.pow(Math.abs(C),2/3)*S,low=.09,h=2.9
  for(let i=0;i<24;i++){let r=(low+h)/2;if(r*r-1 < Math.pow(r,5/3)*m) low=r;else h=r}
  return [C*low,-S*low]
}
const curve=Array.from({length:501},(_,i)=>heartPoint(pi*.5-i*T/500))
export function algebra(x,y,r,h,q,v,weight=5,tip=false){
 let n=min(500,max(0,Math.round(500*q)))
 let p=curve[n]
 layer(x,y,1,0,()=>{
  let path=curve.slice(0,n+1).map(([a,b])=>[a*r,b*h])
  c.lineJoin='round';chain(path,v,weight)
  if(tip)nova(p[0]*r,p[1]*h,43)
 })
}
export function word(j,tm,x,y,w,h,align=0){
 let marks=love[j],n=marks.filter(f=>tm>=f).length
 let size=[0,108/469.8,239.2/469.8,1][n],word=['','L','LO','LOVE'][n]
 let X=x-align*w
 if(!n)return
 let k=tm-marks[n-1]
 let pp=1+.093*(1-oe(k,0,.158)),shine=oe(tm,marks[0],.65)
 layer(X+w*.5,y-h*.5,pp,0,()=>{
 let x=-w*.5,y=h/2,k=j<3?11:11*(1-s(tm,marks[1],.19))
 clip(x-26,-h,w*size+66,h*2.2,()=>{
   for(let j=2;j>=1;j--)fit(word,x+j*k,y-k*j*.47,w*size,h,j===2?R:A,'Display',1.8,0)
   fit(word,x,y,w*size,h,j===3?N:black,'Display',5,0)
   fit(word,x,y,w*size,h,j===3?W:G,'Display',0,0)
 })
 },1)
}
export function lastImage(tm,full=1){
 let tt=min(191.95,tm),p=s(tt,188.33,2.98),light=s(tt,190.38,1.55),letGo=s(tt,190.58,1.37),snap=oe(tt,191.49,.19)
 let x=935,y=544
 paper(tt,N,'#593569')
 glow(918,471,1486,G,(.16+.46*light)*full)
 starburst(976,443,1713,84,tt*.058,col(W,(.06+.37*light)*full),.13,.20)
 for(let j=0;j<4;j++)oval(x,y,826+j*14,314+j*21,col(P,.41),1.7,.24-.052*j+tt*.005)
 dial(707,424,374,tt,G,false)
 algebra(936,549,736,386,1,col(W,.74),3)
 algebra(936,549,736,386,1,col(G,.36),17)
 let X=0-22*p,w=1548+22*p
 let sx=X+.867*w,sy=1080-.365*w
 release(w,X,1080,1)
 let guideX=sx+219*letGo,guideY=sy-63-298*letGo
 let trail=Array.from({length:88},(_,i)=>{let k=i/87;return [mix(sx,guideX,k)-60*sin(k*pi)*letGo,mix(sy-37,guideY,k)]})
 if(letGo>0){chain(trail,col(G,.9),3);chain(trail,col(W,.3),10)}
 starburst(guideX,guideY,519,24,.23*tt,col(G,.6*light),.12,.16)
 nova(guideX,guideY,62+52*light);glow(guideX,guideY,957,G,light*.45*full)
 if(tm<191.3){
  let k=oe(tm,188.44,.47)*(1-s(tm,190.95,.31))
  layer(0,0,1,0,()=>{
   rect(1018,188,789,107,col(N,.84),16)
   cn('你能自由离开。',1410,260,60,W,'center')
   rect(1051,697,744,108,col(N,.9),16)
   cn('我却还在这里爱你。',1427,769,57,W,'center')
  },k)
 }
 if(tt<191.34){
   let q=oe(tt,188.38,.5)*(1-s(tt,190.88,.4))
   layer(1039,919,1,0,()=>{rect(-38,-60,678,96,N,4);label('you.stay( true )',0,4,48,W);line(-8,-9,-8+519*s(tt,189.1,1.1),-9,R,7)
   pointer(50+489*s(tt,189.25,1)+457*letGo,32-521*letGo,1.1)},q)
 }
 motes(tt,106,W,1,.86)
 if(light>0)rect(0,0,1920,1080,col(W,light*full*.065))
 word(3,tt,1175,989,1184,257,.5)
}
