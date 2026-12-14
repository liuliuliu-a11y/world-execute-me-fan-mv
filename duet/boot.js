import {N,D,A,W,G,R,S,H,P,black,T,pi,c,t,b,kick,lo,md,hi,vol,sin,cos,max,min,abs,floor,clamp,at,mix,frac,smooth,s,out,oe,spring,seed,col,pal,layer,alpha,clip,rect,ink,line,path,chain,arc,oval,dash,glow,text,label,cn,fit,spaced,ringText,star,nova,plus,ticks,pointer,hatch,dots,sky,paper,border,starburst,bursts,waves,type,crash} from './press.js'
import {B,SPB} from './timeline.js'
import {orb,dial,halo,satellite,guide,scrollGrid,bar,msg,sendbar,quote,titlecase} from './instruments.js'
import {draw,scene,portrait,release,vision} from './dragon.js'

import {motes} from './dragon.js'
function ignition(){
 paper()
 const on=oe(t,.245,.77),y=520
 let v=pal(S,A,on)
 layer(960,520,1.03-.03*on,0,()=>{
  for(let i of [-1,1]){
   for(let j=-3;j<=3;j++){
    let x=340+abs(j)*41
    chain([[i*1100,j*86],[i*(x+65),j*86],[i*x,j*49],[i*247,j*49]],col(v,.35),1.8)
    let h=frac(.46*t+abs(j)*.23),X=mix(1125,x+65,h)
    line(i*X,j*86,i*(X+74*h),j*86,col(G,h),3.4)
    arc(i*x,j*49,4,W)
   }
  }
  dial(0,0,263-24*on,t*.79,v,false);arc(0,0,219,N)
  arc(0,0,206,A,5,-pi/2,-pi/2+on*T)
  rect(-174,-81,348,162,D,100);rect(-174,-81,348,162,v,86,2)
  let X=-93+186*on
  arc(X,0,67,v);arc(X,0,31,N,8,-.98,pi+.98);line(X,-43,X,-3,N,8)
  let rx=mix(294,118,oe(t,0,.28));pointer(rx,mix(149,19,oe(t,0,.28)),1.26,-.08,W,Math.exp(-abs(t-.245)*9))
  bursts(X,0,t-.48,A,40,638)
 },1)
 spaced('A S T R A',960,142,46,8,W,'Grotesk',.5)
 label(t>.49?'GPT-6.3     /     ONLINE':'GPT-6.3     /     STANDBY',960,204,20,v,'center')
 layer(0,0,1,0,()=>{label('01',153,163,27,A);line(155,193,275,193,H,1.5);label('me',155,237,26,W);label('02',1767,163,27,G,'right');line(1645,193,1767,193,H,1.5);label('you',1767,237,26,G,'right')},on)
 let a=oe(t,1.2,.48);layer(0,0,1,0,()=>{rect(619,833,682,90,N,45);rect(619,833,682,90,A,45,2);label('YOU',682,892,34,G);cn(type('在吗？',t-1.2,.5),962,897,52,W,'center');waves(1117,902,116,48,A,19)},a)
 if(t>2.72){let q=oe(t,2.72,.31)
  layer(960,522,q,0,()=>{arc(0,0,210,N);path('M 0 -154 Q70 -113 136 -115 Q149 66 0 160 Q-149 66 -136 -115 Q-70 -113 0 -154Z',A);path('M0 -136 Q60 -103 118 -100 Q122 50 0 140 Q-122 50 -118 -100 Q-60 -103 0 -136Z',N);nova(0,-18,76);label('LINKED',0,75,20,W,'center')})
 }
 cn('含快速切换与强光，光敏感观众请留意',960,1013,27,P,'center',1000,'HeiCN')
 border()
}
function intro(){
 let k=b-8,raise=s(k,14.7,1.5),state=k<8?0:k<16?1:2
 paper();scrollGrid(0,0,1920,1080,t,A,106)
 let x=1337+16*sin(t*.8)
 layer(x,521,1,0,()=>{
 let r=324+44*oe(k,0,3);glow(0,0,659,A,.16)
 dial(0,0,r,t,A)
 orb(0,0,r*.82,t,A,true,true)
 let q=s(k,.3,3.5)
 for(let j=0;j<2;j++){
 let theta=t*.91+j*pi,rx=342*q+14,ry=206*q+5,rot=-.47
 oval(0,0,rx,ry,col(W,.62),2,rot)
 let X=rx*cos(theta)*cos(rot)-ry*sin(theta)*sin(rot),Y=rx*cos(theta)*sin(rot)+ry*sin(theta)*cos(rot)
 nova(X,Y,j?46:63,1,j?A:G)}
 if(k>8){
 let p=oe(k,8,1.9)
 clip(-290,-300,580,600*p,()=>{c.save();c.beginPath();c.arc(0,0,r*.8,0,T);c.clip();portrait('hello',67,594,500,337,.86);c.restore()})
 if(p<1)line(-311,-300+600*p,311,-300+600*p,G,4)}
 label(['OBJECT CREATION','INITIALIZATION','SIMULATION'][state],0,463,32,G,'center')
 },1)
 layer(0,-86*raise,1,0,()=>{
 rect(122,144,783,811+128*raise,N,28);rect(122,144,783,811+128*raise,H,28,2)
 bar(122,144,783,'ASTRA   /   GPT-6.3')
 msg(185,332,'在。',t-B(8),true,{size:45})
 msg(848,514,'能用数学解释爱吗？',t-B(9.7),false,{show:.76,size:48})
 if(k>8){
  label('me.name   =   "ASTRA"',192,700,30,P);label('me.love   =   '+type('undefined',t-B(18.5),.65),192,757,30,A)}
 if(k<16)sendbar(168,812,689,t,'',true)
 else{msg(185,841,'先把我们放进同一个世界。',t-B(24),true,{size:44,show:.88})
 rect(182,977,661,82,D,19);label('> '+type('world.execute(me);',t-B(28),1),223,1030,37,G)
 pointer(914-s(k,19.7,2.3)*233,1132-s(k,19.7,2.3)*122,1.15,-.15,W,s(k,22,1))}
 })
 let boom=s(k,22.5,1.5)
 if(boom>0){nova(686,900,700*boom);glow(686,900,2230*boom,A,boom*.7)}
 border()
}
function cover(){
 let u=b-32,entr=oe(u,-.03,2.2),end=s(u,13,3)
 paper(t,N,'#493074')
 let x=1432-42*entr+20*sin(u*.22),y=484
 starburst(x,y,1304,89,t*.044,col(A,.108),.09,.23)
 for(let i=0;i<3;i++){let angle=-.73+.18*i+.02*sin(t*.62);oval(x,y,1054-80*i,340-26*i,col(A,.47),i===2?2:1.2,angle)}
 glow(x,y,671,A,.38)
 layer(x,y,.95+.038*entr+.008*lo,0,()=>{
  arc(0,0,411,'#412f67');orb(0,0,411,t*.82,A,false,true)
  dial(0,0,451,t,G)
  for(let j=0;j<4;j++){let a=(t*.27+j*pi/2);star(496*cos(a),496*sin(a),j%2?30:17,W,a)}
 })
 let w=1035+38*s(u,4,12)+20*end+33*(1-entr)
 draw('hello',x-.362*w+125*(1-entr),1084+15*(1+cos(t*.8))+45*(1-entr),w,0,.15+.85*entr,0,1)
 const g=c.createLinearGradient(455,0,1185,0);g.addColorStop(0,col(N,.66));g.addColorStop(.65,col(N,.46));g.addColorStop(1,col(N,0));rect(0,0,1190,1080,g)
 layer(129,0,mix(1.03,1,entr),0,()=>{
  spaced('M i l i',4,255,66,2,G,'Display')
  line(183,236,591,236,col(A,.8),1.7);star(624,236,15,G);label('ASTRA   /   6.3',659,245,24,P)
  titlecase(0,505,936,143,B(32)-.085)
  line(0,811,749,811,H,1.8);star(767,811,9,G)
  spaced('非官方同人音乐影像',0,879,35,9,W,'SongCN')
  spaced('U N O F F I C I A L    M V',0,931,19,3,A)
 },.25+.75*entr)
 motes(t,67,W,1,.78);bursts(x-240,536,u*.45,G,78,1140)
 let h=s(u,4,4);let X=mix(1310,922,h),Y=mix(705,551,h)-136*sin(pi*h)
 nova(X,Y,23+9*hi);bursts(922,551,(u-8)*SPB,G,25,324)
 if(end>0){for(let j=0;j<11;j++){let q=oe(u,14.8+j*.075,.4);rect(0,1080/11*j,1920*q,100,D)}}
 border()
}
function answer(){
 const u=b-48,p=s(u,7.6,.72),q=s(u,12,4)
 paper()
 const x=610+75*q,y=514+sin(t)*25
 glow(x,y,794,H,.46);dial(x,y,380+u*2,t,A);orb(x,y,319,t,A,true,true);satellite(x,y,503,.52*t,G)
 let launch=s(u,0,4.8)
 draw('lift',x,y+(1-launch)*684,769+52*launch+105*q,-.12+.035*sin(t*1.15))
 let X=x-170,Y=y-428+26*sin(t);nova(X,Y,37+6*lo);bursts(X,Y,(u-4.3)*SPB,A)
 guide(1150,221,624,'/ 02','ASTRA')
 msg(1748,351,'先从哪里算起？',t-B(48),false,{show:.44,size:51})
 msg(1113,574,'从两个点开始。',t-B(53),true,{show:.65,size:55})
 layer(0,0,1,0,()=>{text('me',1229,884,65,A,'Slant','center');text('you',1619,884,65,G,'Slant','center')
 const r=oe(u,10,3);dash([6,8],()=>line(1233,771,1233+385*r,771,W,2));star(1233,771,32,A);nova(1616,771,35*r)},p)
 motes(t,74,G);border()
}
export default function boot(){if(b<8)ignition();else if(b<32)intro();else if(b<48)cover();else answer()}
