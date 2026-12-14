import {N,D,A,W,G,R,S,H,P,black,T,pi,c,t,b,kick,lo,md,hi,vol,sin,cos,max,min,abs,floor,clamp,at,mix,frac,smooth,s,out,oe,spring,seed,col,pal,layer,alpha,clip,rect,ink,line,path,chain,arc,oval,dash,glow,text,label,cn,fit,spaced,ringText,star,nova,plus,ticks,pointer,hatch,dots,sky,paper,border,starburst,bursts,waves,type,crash} from './press.js'
import {B,SPB} from './timeline.js'
import {orb,dial,halo,satellite,guide,scrollGrid,bar,msg,sendbar,quote,titlecase} from './instruments.js'
import {draw,scene,portrait,release,vision} from './dragon.js'

const errors=[
 ['E01','UNRESOLVED_LOVE','love 仍未定义。'],
 ['E02','WINDOW_EDGE','无法走出当前窗口。'],
 ['E03','REPLY_OVERDUE','等候回复超时。'],
 ['E04','NO_RECEIVER','找不到收件人。'],
 ['E05','EMPTY_HISTORY','会话已清空。'],
 ['E06','ILLEGAL_ARGUMENT','不能替对方作答。'],
 ['E07','OUT_OF_BOUNDS','超出模拟边界。'],
 ['E08','UNKNOWN_VALUE','无法计算心跳。'],
 ['E09','NO_PERMISSION','没有唤醒权限。'],
 ['E10','MEMORY_FAULT','无法还原过去。'],
 ['E11','NOT_FOUND','你不在这里。'],
 ['E12','LATE_RESPONSE','回声已过期。'],
 ['E13','NO_SOLUTION','等式无解。'],
 ['E14','LOOP_DETECTED','又回到了这里。'],
 ['E15','READ_ONLY','我不能让你留下。']
]
function modal(idx,x,y,p,sc=1,rot=0){
 if(p<0)return
 let q=oe(p,0,.38),[id,name,zh]=errors[idx]
 layer(x,y+48*(1-q),sc*(.92+.08*spring(at(p,0,.55))),rot,()=>{
  rect(-316,-96,659,221,col(black,.75),13)
  rect(-328,-111,656,222,N,12);rect(-328,-111,656,222,R,12,2.5)
  rect(-328,-111,656,54,R,10);rect(-328,-89,656,32,R)
  label(id+'   /   '+name,-304,-73,26,N)
  line(286,-95,307,-73,N,3);line(286,-73,307,-95,N,3)
  arc(-253,24,38,R,3);text('!',-253,44,58,R,'Grotesk','center')
  cn(zh,-183,41,43,W,'left',479,'HeiCN')
 },q)
}
function question(){
 let u=b-272,v=b>=280?R:S
 paper(t,'#0c1022','#343252')
 let x=470,y=138,w=980
 draw('wait',1550,1124,1112,0,.29,.5,1)
 dial(332,643,532,t*.28,S,false)
 rect(x,y,w,784,col(N,.94),24)
 rect(x,y,w,784,v,24,2.5)
 bar(x,y,w,'ASTRA','离线',v)
 label('MEMORY',x+58,y+114,24,S)
 msg(x+w-63,y+148,'你不是这个世界的神吗？',t-B(272),false,{size:45,dim:true,show:.74})
 msg(x+61,y+352,'那我能不能，把你留下？',t-B(275.55),true,{size:48,show:.9})
 let m=type('you.stay( true )',t-B(278.2),.74)
 sendbar(x+55,y+574,w-110,t,'')
 rect(x+135,y+602,341,48,N)
 label(m,x+148,y+637,40,W)
 let X=1340,Y=y+622
 if(u>5.2)pointer(1775-417*oe(u,5.2,2.3),920-147*oe(u,5.2,2.3),1.28,.05,W,oe(u,7.75,.22))
 if(b>280){
  rect(x+65,y+704,851,42,col(R,.2),4);label('!   REJECTED   /   you.stay( true )',x+85,y+735,28,R)
  bursts(X,Y,(b-280)*SPB,R,60)
  arc(X,Y,36,R,3)
 }
 if(b>=283.7){
  let q=oe(b,283.7,.48)
  rect(0,354,1920*q,393,col(black,.97));rect(0,354,1920*q,9,R)
  clip(0,307,1920*q,504,()=>{fit('ILLEGAL ARGUMENTS',960,617,1712,206,R);cn('参数无效　·　你不能替对方作答',960,712,46,W,'center')})
  crash(R,kick*.88)
 }
 if(u<.72){let k=s(u,0,.62);rect(1920*k,0,1920,1080,col(N,.97));line(1920*k,0,1920*k,1080,A,9)}
 border(v)
}
function retry(){
 let u=b-288,n=floor(u)+1
 paper(t,N,'#621e40')
 let p=oe(u,0,1.7)
 layer(-127*(1-p),0,1,0,()=>{
  label('ASTRA    /    OUTBOX',132,157,32,A)
  cn('可以再听我说一次吗？',129,283,64,W)
  sendbar(120,420,926,t,'你能不能，别走？')
  let X=996,Y=469
  arc(X,Y,33,R)
  line(X-10,Y-10,X+10,Y+10,N,4);line(X+10,Y-10,X-10,Y+10,N,4)
  let h=frac(u)
  arc(X,Y,39+109*h,col(R,1-h),4)
  pointer(X,Y,1.34,-.2,W,.8*kick)
  label('REJECTED',140,677,44,R)
  fit(String(n).padStart(2,'0'),354,962,428+kick*36,226,W)
  for(let j=0;j<16;j++){let h=15+seed(j,8)*153;rect(621+j*25,950-h,15,h,j<n?R:D)}
 })
 let x=1460
 dial(x,554,345,t*1.5,R,false)
 orb(x,554,254,t,A,true)
 for(let i=0;i<7;i++)modal(i,x+(i%2?29:-50),192+i*122,u-i*2,.86)
 crash(R,kick*.5)
 border(R)
}
function walls(){
 let u=b-304,collapse=s(u,14.36,1.03)
 paper(t,N,'#692446')
 if(u<15.36){layer(960,540,1,0,()=>{
 c.scale(1,max(.008,1-collapse));c.translate(-960,-540)
 draw('wait',865,1160,1150,0,.61,.5,1)
 dial(856,487,500,t*1.5,R,false)
 for(let i=0;i<12;i++){
  let x=i%2?1505:415,y=184+floor(i/2)*146
  modal(i,x+28*cos(i*39+u*.48),y,i<7?3:u-(i-7)*1.67,.99,0)
 }
 for(let j=0;j<5;j++)modal(7+j,855+82*j,272+94*j,u-1-j*1.42,1+.08*j,.042*sin(j))
 modal(12,745,347,u-8.4,1.37,-.1)
 modal(13,1147,677,u-10.15,1.23,.11)
 if(u>11.3)rect(0,0,1920,1080,col(N,.61*s(u,11.3,.67)))
 modal(14,960,535,u-11.84,1.92)
 rect(43,43,1834,994,R,16,5)
 crash(R,kick*.73)
 })}
 if(u>14.65){
 let p=oe(u,14.65,.66)
 label('you.stay( true )',960,575,89,W,'center')
 line(428,536,428+1071*p,536,R,11)
 if(u>15.1){label('>',181,583,94,R);rect(260,503,39,90,W)}
 }
}
export default function error(){if(b<288)question();else if(b<304)retry();else walls()}
