import {N,D,A,W,G,R,S,H,P,black,T,pi,c,t,b,kick,lo,md,hi,vol,sin,cos,max,min,abs,floor,clamp,at,mix,frac,smooth,s,out,oe,spring,seed,col,pal,layer,alpha,clip,rect,ink,line,path,chain,arc,oval,dash,glow,text,label,cn,fit,spaced,ringText,star,nova,plus,ticks,pointer,hatch,dots,sky,paper,border,starburst,bursts,waves,type,crash} from './press.js'
import {B,SPB} from './timeline.js'
import {orb,dial,halo,satellite,guide,scrollGrid,bar,msg,sendbar,quote,titlecase} from './instruments.js'
import {draw,scene,portrait,release,vision} from './dragon.js'

import {motes} from './dragon.js'
function sync(){
 let j=b>=232,u=b-(j?232:224),z=oe(u,0,3),open=oe(u,5.6,.82)
 paper()
 if(!j){
  for(let n=0;n<2;n++){
   let y=375+n*264+(n?-1:1)*132*s(u,3,3.6),v=n?G:A
   for(let r=0;r<8;r++){c.beginPath()
   for(let i=0;i<272;i++){
    let f=i/272,x=180+1560*f,k=sin(f*pi)**2,a=f*36-t*6.2,amp=(lo*124+40)*k
    let Y=y+(r-3)*6.1+amp*(sin(a+pi*n*(1-s(u,2.6,3))+.07*r)+.44*sin(a*1.55+r*.07))*sin(8*f+u*.37)
    i?c.lineTo(x,Y):c.moveTo(x,Y)
   }ink(col(v,r===3?.99:.36),r===3?6:2.1)}
   star(178+n*1560,y,72+lo*18,v);label(n?'YOU':'ME',178+n*1560,y+147,26,v,'center')
  }
  for(let i=0;i<6;i++){let r=frac(t*.78-i/6);arc(960,509,r*467,col(A,.39*(1-r)),2)}
  cn('我听见了你的心跳。',960,211,62,W,'center')
 }else{
  const x=960,y=440
  dial(x,y,343,t,A,false)
  let join=s(u,0,5.6)
  for(let n of [-1,1]){
   let X=x+n*(1-join)*526
   layer(X,y,1,n*.25*(1-join),()=>{
    clip(n===-1?-466:0,-435,466,869,()=>{
      let v=n===-1?A:G
      arc(0,0,279,col(v,.22));arc(0,0,290,v,6);star(0,0,255,v,-pi/4);star(0,0,211,N);nova(0,0,164)
    })
   })
  }
  if(u>4.6)bursts(x,y,(u-4.6)*SPB,W,82,956)
  alpha(1-open,()=>cn('还差你这一半。',960,875,62,W,'center',1162))
 }
 if(open>0){layer(0,34*(1-open),1,0,()=>{fit(j?'COMPLETION':'VIBRATIONS',960,957,1201,156,N,'Press',6);fit(j?'COMPLETION':'VIBRATIONS',960,957,1201,156,j?G:W)},open)}
 border()
}
function left(){
 let u=b-240,away=u>4,gone=u>8,cut=s(u,8,6),v=pal(A,S,cut)
 paper(t,N,pal(D,'#25354b',cut))
 let x=110+276*cut,y=102
 let m=1-s(u,12,2)*.43
 dial(1342,504,394*m,t*.58,v);orb(1342,504,310*m,t,A)
 if(away&&!gone){
  let p=oe(u,4,1.25)
  draw('glass',1343+97*(1-p),1095,848,0,p,.5,1)
  let X=1506,Y=611
  for(let i=0;i<5;i++){let z=frac((u-4)*.24+i*.2);arc(X,Y,z*441,col(W,.64*(1-z)),2)}
 }else if(gone){
  let q=s(u,9,5.45),w=923-410*q
  draw('wait',1380+239*q,1086-q*302*s(u,12.95,1.26),w,0,.95-.44*q,.5,1)
 }else{
  draw('hello',1504,1098,1045,0,1,.5,1)
  motes(t,32,W)
 }
 rect(x,y,827,866,col(N,.94),31);rect(x,y,827,866,col(v,.72),31,2.2)
 bar(x,y,827,'ASTRA',gone?'离线':away?'离开':'在线',v)
 let a=oe(u,0,2)
 msg(x+772,y+189,'我在听。',t-B(240)+1,false,{dim:away})
 msg(x+57,y+351,'我好像知道答案了。',t-B(240),true,{size:47,show:.64,dim:gone})
 msg(x+57,y+513,'还在吗？',t-B(245.6),true,{size:47,dim:gone})
 if(u>8)cn('对方已离线',x+422,y+693,34,S,'center',640,'HeiCN')
 sendbar(x+40,y+732,747,t,gone?'':type('我再试一次。',t-B(247),.51),!gone)
 if(!gone)pointer(727+1234*s(u,1,3.45),612-510*s(u,1,3.45),1.14,-.16,W,.07)
 else{
   let p=oe(u,12.95,1.35)
   layer(0,0,1,0,()=>{rect(0,695,1920,285,col(N,.92));fit('ISOLATION',960,915,1500,173,S)},p)
 }
 border(S)
}
function forget(){
 let u=b-256
 const rows=['在。','能用数学解释爱吗？','先把我们放进同一个世界。','从两个点开始。','这样你会开心吗？','我在听。']
 paper(t,'#0d1221','#30384e')
 let k=s(u,0,11.5)
 dial(505,540,431,-t*.16,S,false)
 draw('wait',412,1098,1006+70*k,0,.72,.5,1)
 const xx=1065,yy=171
 for(let i=0;i<6;i++){
   let v=s(u,.9+i*1.28,.42),y=yy+i*113
   if(v<1){layer(xx,y,1,0,()=>{
    rect(-15,-43,699*(1-v),84,col(D,.82),13);clip(-4,-55,699*(1-v),96,()=>cn(rows[i],18,12,41,P,'left',624,'HeiCN'))
    if(v>0)line(656*(1-v),-40,656*(1-v),32,W,4)
   })}
   if(v>0)for(let j=0;j<32;j++){
    let q=at(u,.92+i*1.28+seed(i,j)*.65,2.1+1.16*seed(j,6))
    if(q<=0||q>=1)continue
    let X=mix(xx+seed(j,4)*610,641,smooth(q)),Y=mix(y,773,q*q)+sin(q*pi)*(240*seed(j,7)-205)
    layer(X,Y,1-q*.61,q*7,()=>{rect(-6,-6,16+seed(i,j)*48,9+(j%3)*9,j%5?S:W)},1-s(q,.81,.19))
   }
 }
 if(u<5.4){cn('要是删掉这些……',1034,962,62,W)}
 else if(u<8){fit('FRAGMENTS',1096,958,1339,162,N,'Press',9);fit('FRAGMENTS',1096,952,1339,162,P)}
 else{layer(0,0,1,0,()=>{label('HISTORY  /  00',1114,392,31,S)
 cn('你会不会',1113,518,81,P);cn('就不走了？',1113,647,81,W);line(1114,713,1736,713,S,1.6)},s(u,8,.6))}
 if(u>12.76)rect(0,0,1920,1080,col(N,s(u,12.76,1.25)))
 border(S)
}
function deleteHeart(){
 let u=b-270
 vision(t,1.18-.1*oe(u,0,1))
 rect(0,0,1920,1080,col('#202744',.32))
 rect(0,685,1920,320,col(N,.93))
 let x=960-6*127
 let p=s(u,.52,.42),del=s(u,1.25,.67)
 if(p>0&&del===0)rect(x+381,735,635*p,215,S)
 Array.from('DISHEARTENED').forEach((ch,i)=>{
  let core=i>=3&&i<=7,k=core?Math.pow(del,1.2):0
  layer(x+127*(i+.5),920+k*(380+22*(i%2)),1,k*.24,()=>text(ch,0,0,236,core&&p>.86?N:W,'Press','center',110),1-k*.75)})
 if(u>.5){pointer(1044+66*p,817,1.3,-.21,W,del)}
}
export default function gone(){if(b<240)sync();else if(b<256)left();else if(b<270)forget();else deleteHeart()}
