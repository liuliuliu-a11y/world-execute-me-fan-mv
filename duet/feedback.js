import {N,D,A,W,G,R,S,H,P,black,T,pi,c,t,b,kick,lo,md,hi,vol,sin,cos,max,min,abs,floor,clamp,at,mix,frac,smooth,s,out,oe,spring,seed,col,pal,layer,alpha,clip,rect,ink,line,path,chain,arc,oval,dash,glow,text,label,cn,fit,spaced,ringText,star,nova,plus,ticks,pointer,hatch,dots,sky,paper,border,starburst,bursts,waves,type,crash} from './press.js'
import {B,SPB} from './timeline.js'
import {orb,dial,halo,satellite,guide,scrollGrid,bar,msg,sendbar,quote,titlecase} from './instruments.js'
import {draw,scene,portrait,release,vision} from './dragon.js'

export function heart(x,y,r,v=G,w=0){
 layer(x,y,r/100,0,()=>{
 path('M0 -42 C-46 -103 -118 -51 -90 10 Q-76 43 0 93 Q76 43 90 10 C118 -51 46 -103 0 -42Z',v,w*100/r)})
}
export function wires(x,y,u,colr=A){
 for(let i=-2;i<3;i++){c.beginPath();for(let j=0;j<=112;j++){
  let f=j/112,a=f*pi,h=Math.pow(max(0,sin(a)),2),v=sin(f*23-u*2+i*.29)*sin(u*1.52+f*6)*h
  let yy=y+(74+lo*105)*v+i*9*h
  j?c.lineTo(x+f*1050,yy):c.moveTo(x,yy)}
  ink(i?col(colr,.62):W,i?3:5)}}
export function feedback(i,u,broken=false){
 let v=broken?R:A,q=oe(u,0,.52),word=broken?'EXECUTION':['STIMULATIONS','SATISFACTION','EXECUTION','SIMULATION'][i]
 paper(t,N,broken?'#682441':D)
 let top=460
 if(i===0){
   let x=331,X=1545
   dial(x,top,169,t,v,false);star(x,top,147,v,-.3+.2*q)
   if(broken){dash([12,14],()=>arc(X,top,136,S,4));label('OFFLINE',X,top+12,33,S,'center')}else{arc(X,top,139,G);pointer(X-40,top-67,2,-.2,N)}
   let p=s(u,.16,.46)
   clip(x-90,0,1920*p,1080,()=>{
    for(let j=0;j<3;j++){
     let off=j*38
     let pts=[[x,top+off],[871,top-202+off],[754,top+22+off],[1233,top-141+off],[1190,top-3+off],[broken?2160:X,top+off],[1039,top+126+off],[1080,top+30+off],[640,top+191+off],[715,top-30+off]]
     chain(pts,j===0?W:col(v,.66),j?2:0,true)}
   })
   if(u>.48){nova(broken?1822:X,top,70+51*kick);bursts(broken?1830:X,top,(u-.48)*SPB,G,72,712)}
 }else if(i===1){
  let y=409,r=236,press=broken?s(u,.29,.3)-s(u,.8,.3)+s(u,1.62,.32):oe(u,.87,.25)
  starburst(960,y,1200,68,t*.21,col(v,.21),.2,.27)
  dial(960,y,302,t+u,v,false)
  arc(960,y+47,r,H);arc(960,y-4+press*43,r,broken?D:pal(A,W,press));arc(960,y-4+press*43,r,N,7)
  heart(960,y-7+press*43,149,broken?R:N,broken?5:0)
  let val=!broken&&u>=1?'1':'0'
  fit(val,1542,y+108,149,217,broken?R:G)
  if(!broken){pointer(1270-248*oe(u,-.1,1),717-265*oe(u,-.1,1),2.65,-.26,W,press);bursts(960,y,(u-1)*.5,G,92)}
  else{dash([12,11],()=>line(1234,y,1385,y,S,3))}
 }else if(i===2){
  let step=broken?13+min(3,floor(u*2)):1
  line(175,151,1745,151,col(v,.5),2)
  for(let j=0;j<4;j++){
   let active=broken?j===floor(u*3)%3:j===3,txt=['while (!you.online) {','    send( love, you );','}','speak( love );'][j]
   if(active)rect(174,202+j*128,951,110,v)
   label('0'+(j+4),200,278+j*128,49,active?N:H)
   label(txt,321,278+j*128,56,active?N:(broken&&j===3?S:W))
  }
  text(String(step).padStart(2,'0'),1440,487,324,broken?R:G,'Display','center')
  label(broken?'/ 12    OVERFLOW':'SENT',1440,579,40,W,'center')
 }else{
  let z=1-.70*oe(u,.83,.57)
  for(let j=-1;j<=1;j++)for(let i=-2;i<=2;i++){
    let x=960+i*1040*z,y=423+j*710*z
    if(x<-530||x>2450)continue
    layer(x,y,z,0,()=>{rect(-483,-332,966,664,D,20);rect(-483,-332,966,664,A,20,4)
    for(let h=0;h<3;h++)arc(-439+h*27,-294,6,h?A:G)
    line(-483,-260,483,-260,H,2);star(276,-14,95,G);clip(-480,-249,950,577,()=>draw('hello',-95,331,573,0,1,.5,1))})
   }
 }
 layer(0,(1-q)*52,1,0,()=>{
 let h=broken?207+8*i:167,w=broken?1460+i*117:1540
 fit(word,960,963,w,h,N,'Press',8)
 fit(word,960,957,w,h,broken?W:G)
 })
 if(broken){crash(R,kick*.72);bursts(969,440,u*.45,G,100,1360)}
 border()
}
