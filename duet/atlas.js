import {N,D,A,W,G,R,S,H,P,black,T,pi,c,t,b,kick,lo,md,hi,vol,sin,cos,max,min,abs,floor,clamp,at,mix,frac,smooth,s,out,oe,spring,seed,col,pal,layer,alpha,clip,rect,ink,line,path,chain,arc,oval,dash,glow,text,label,cn,fit,spaced,ringText,star,nova,plus,ticks,pointer,hatch,dots,sky,paper,border,starburst,bursts,waves,type,crash} from './press.js'
import {B,SPB} from './timeline.js'
import {orb,dial,halo,satellite,guide,scrollGrid,bar,msg,sendbar,quote,titlecase} from './instruments.js'
import {draw,scene,portrait,release,vision} from './dragon.js'

import {specimen} from './specimens.js'
import {motes} from './dragon.js'
function things(){
 const i=max(0,floor((b-160)/8)),u=max(0,b-160-8*i),secs=u*SPB,k=oe(u,1,1.3),q=s(u,4,1.25),give=s(u,5.82,2.13)
 const they=['那，变成茄子呢？','番茄呢？','小猫也行吗？'][i],she=['一粒也不留。','连籽都给你。','听见了吗？'][i]
 paper()
 let x=599-64*(1-k)
 dial(x,523,398,t,A,false)
 line(80,525,1088,525,col(A,.38),2);arc(x,523,353,col(H,.25));ticks(x,523,353,72,26,col(H,.85),-t*.18)
 layer(x,515+12*sin(3*t),.88+.14*k,0,()=>{c.translate(-500,-400);specimen(c,i,secs,q,give)})
 guide(1142,185,651,'0'+(i+1)+'   /   04','ASTRA')
 msg(1793,327,they,secs,false,{size:49})
 msg(1120,544,she,secs-1.28,true,{size:47,show:.44})
 let p=oe(u,5.9,.56),word=['NUTRIENTS','ANTIOXIDANTS','ENJOYMENT'][i]
 layer(0,68*(1-p),1,0,()=>{
 fit(word,1414,866,i===1?890:774,121,W)
 for(let j=0;j<4;j++)star(1155+178*j,930,12*(j===i?2:1),j===i?G:A)
 },p)
 if(p<1)alpha(1-p,()=>{waves(1150,846,380,76,A,50);nova(1747,809,43+8*lo)})
 border()
}
function alive(){
 let u=b-184,bright=s(u,1,1.5),fill=oe(u,5.72,1.2),x=966
 paper()
 glow(x,446,930,A,.2+.4*bright)
 starburst(x,453,1510,42,-.024*t,col(G,.065+.22*bright),.15,.42)
 dial(x,474,419,t,G)
 arc(x,474,348,col(G,.3*bright))
 portrait('hello',1070,1010,985,1091,.63+.37*fill)
 let v=oe(u,1.8,1.6)
 text('if',134,253,137,P,'Slant')
 layer(0,(1-v)*120,1,0,()=>{fit('GOD',133,493,428,174,W,'Display',0,0);cn('若我是唯一的神',148,615,47,W)},v)
 layer(0,0,1,0,()=>{label('YOU',1785,201,33,G,'right');cn('谁来证明',1775,308,61,W,'right');cn('我的存在？',1783,407,61,G,'right')},s(u,3,.67))
 let pos=1-s(u,5,1.1)
 nova(1007+690*pos,676-136*pos,67)
 if(fill>0){
 layer(0,76*(1-fill),1,0,()=>{rect(319,814,1282,210,col(N,.82));fit('EXISTENCE',960,986,1108,146,G)},fill)
 bursts(1007,667,(u-6)*SPB,G,100,1120)}
 border()
}
function control(){
 paper()
 let u=b-192,p=oe(u,0,1),ch=u>=6
 if(u<8){
  let open=oe(u,0,1),r=oe(u,4,.34),k=oe(u,6,.32)
  if(u<4){
   dial(540,497,399,t,A);portrait('hello',618,945,900)
   layer(65*(1-open),0,1,0,()=>{guide(1155,246,622,'EDIT','ASTRA');msg(1780,366,'你还可以变吗？',t-B(192),false,{size:51});msg(1131,594,'你来选。',t-B(193.7),true,{size:48});pointer(1415+235*p,812,1.45);label('EDIT  PROFILE',1158,846,38,A)},open)
  }else{
   let left=ch?H:W,right=ch?G:H
   for(let i of [-1,1]){
    let X=960+i*482,v=i===-1?left:right
    rect(X-435,88,870,900,col(v,.07),41)
    rect(X-435,88,870,900,col(v,.62),41,3)
    fit(i<0?'F':'M',X,829,i===-1?497:661,591,v,'Display',i===1&&!ch?2:0)
   }
   let q=s(u,4.45,1.33)
   rect(698,480,524,133,N,70);rect(698,480,524,133,A,70,3)
   arc(772+k*374,546,54,ch?G:A);star(772+k*374,546,33,N)
   pointer(772+368*q,564,1.5,-.19,W,s(u,4.5,.5)*(1-k))
   bursts(1145,540,(u-6)*SPB,A)
  }
 }else if(u<16){
  let v=u-8,ang=pi*(1-s(v,1.9,4.8)),X=960+721*cos(ang),Y=793-583*sin(ang)
  let shade=Math.pow(sin(ang),2)
  glow(X,Y,939,G,.23+shade*.49);starburst(X,Y,760,50,t*.14,col(G,.34),.2,.26)
  oval(960,790,721,583,col(W,.6),3);rect(0,795,1920,285,N)
  arc(X,Y,98,G);ticks(X,Y,109,48,29,G,t*.6)
  star(X,Y,73,W);pointer(X+18,Y+2,1.46,-.19,N)
  fit('AM',390,677,475,222,v>3.3?W:A,'Display',v>3.3?0:1.8)
  fit('PM',1521,677,475,222,v>5.2?G:A,'Display',v>5.2?0:1.8)
  draw('lift',962,613,405+45*shade,-.08)
  line(99,793,1821,793,H,2)
  cn('从早到晚，我都在。',960,948,62,W,'center')
 }else if(u<24){
  let v=u-16,top=s(v,3.2,.75)-s(v,4.95,.98),h=s(v,6,.55),bend=h+sin((v-6.55)*11)*Math.exp(-4*max(0,v-6.55))*at(v,6.52,.14)*.2
  fit('S',512,735-141*top,433,465,v>=4?W:A,'Display',v<4?1.4:0)
  fit('M',1415,751+113*bend,604+62*bend,432-201*bend,v>=6?G:A,'Display',v<6?1.4:0)
  rect(892,231,136,555,D,68);rect(892,231,136,555,A,68,3)
  arc(960,713-top*411,57,G);pointer(962,865-148*oe(v,1,1.39)-top*411,1.63,-.2,W,at(v,2,1)*(1-s(v,6,.45)))
  chain([[111,805],[924,805],[1080,805],[1335,823+56*bend],[1503,823+56*bend],[1765,805]],P,3)
  label('ROLE',960,141,32,W,'center')
 }else{
  let v=u-24,p=s(v,0,7.5)
  for(let i=0;i<6;i++){oval(960,532,410+i*60,195-i*8,col(A,.45),2,t*.23+i*pi/6)}
  dial(960,532,331,t,G,false)
  orb(960,532,263,t,A,true,true)
  let f=1-s(v,4.2,2.9)
  for(let i of [0,1,2]){let a=i*T/3+v*.43;star(960+f*278*cos(a),532+f*278*sin(a),89,[A,G,W][i],a)}
  nova(960,532,129*p);fit('LOOP',960,1014,386,77,G)
  label('ON',1752,157,42,A,'right');star(1651,144,25,G)
  for(let i of [-1,1]){let alpha=oe(v,i===-1?2:4,.76)
   layer(960+i*676,505,alpha,0,()=>{text('trance',0,0,132,i===1?G:W,'Slant','center')})}
 }
 border()
}
export default function atlas(){b<184?things():b<192?alive():control()}
