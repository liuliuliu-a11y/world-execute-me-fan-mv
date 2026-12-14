import {N,D,A,W,G,R,S,H,P,black,T,pi,c,t,b,kick,lo,md,hi,vol,sin,cos,max,min,abs,floor,clamp,at,mix,frac,smooth,s,out,oe,spring,seed,col,pal,layer,alpha,clip,rect,ink,line,path,chain,arc,oval,dash,glow,text,label,cn,fit,spaced,ringText,star,nova,plus,ticks,pointer,hatch,dots,sky,paper,border,starburst,bursts,waves,type,crash} from './press.js'
import {B,SPB} from './timeline.js'


export const ash={ink:'#101829',shadow:'#27384a',aqua:'#779099',white:'#bccbce',gold:'#95abb0'}
export const scar={ink:'#110f21',shadow:'#472338',aqua:'#ff606b',white:'#ffbea3',gold:'#fcf2d9'}
export function orb(x,y,r,tm=t,v=A,solid=false,nums=false){
 layer(x,y,r/400,-.29+.07*cos(tm*.49),()=>{
 if(solid){arc(0,0,400,N);glow(-140,-150,540,v,.18)}
 const a=.38*sin(tm*.43),ca=cos(a),sa=sin(a),l=tm*.54
 const point=(u,h)=>{let Y=sin(h),Z=cos(h)*sin(u);return [400*cos(h)*cos(u),400*(Y*ca+Z*sa),Y*sa-Z*ca]}
 for(let front=0;front<2;front++){c.beginPath()
 function trace(fn,m){let last=false
 for(let i=0;i<=m;i++){let [x,y,z]=fn(i/m);if((z>0)==!!front){if(last)c.lineTo(x,y);else c.moveTo(x,y);last=true}else last=false}}
 for(let j=1;j<12;j++)trace(k=>point(T*k,j*pi/12-pi/2),60)
 for(let j=0;j<18;j++)trace(k=>point(j*T/18+l,k*pi-pi/2),30)
 ink(col(v,front?.55:.18),front?1.8:1.1)}
 arc(0,0,400,col(v,.87),2)
 for(let i=0;i<(nums?410:130);i++){let u=l+seed(i,34)*T,h=Math.asin(seed(i,53)*2-1),[a,b,z]=point(u,h)
 if(z<0)continue
 if(i%23===0)star(a,b,7+7*z,W,.33)
 else if(nums)label(i%9===0?'+':i%4?'1':'0',a,b,10+7*z,col(v,.46+.43*z),'center')
 else arc(a,b,1.5+2*z,W)}
 })
}
export function dial(x,y,r,tm=t,v=A,withLetters=true){
 const a=tm*.088
 arc(x,y,r,v,1.7);arc(x,y,r*.968,col(v,.54),1.5)
 ticks(x,y,r*1.016,144,r*.053,v,a,6,1.7)
 arc(x,y,r*1.096,col(v,.62),2,a-1.94,a+.24)
 arc(x,y,r*1.096,col(v,.84),4,a+1.8,a+3.2)
 dash([4,10],()=>arc(x,y,r*.852,col(v,.65),1.3))
 for(let j=0;j<8;j++){let angle=j*pi/4+a,X=x+r*1.096*cos(angle),Y=y+r*1.096*sin(angle)
 if(j%2)star(X,Y,r*.027,W,angle)
 else {arc(X,Y,5,N);arc(X,Y,5,v,2)}}
 if(withLetters)ringText('A S T R A     /     M A P   O F   T H E   S K Y     +     0 6 . 3',x,y,r*1.113,-.84-a*.52,Math.max(14,r*.041),W,1.01)}
export function halo(x,y,r,tm=t,v=A){glow(x,y,r*1.7,v,.2);starburst(x,y,r*1.49,61,-tm*.033,col(v,.18),.6,.4);arc(x,y,r*.94,N);arc(x,y,r*.84,v);c.save();c.beginPath();c.arc(x,y,r*.84,0,T);c.clip();dots(x-r,y-r,r*2,r*2,.56);c.restore();dial(x,y,r,tm,v)}
export function satellite(x,y,r,angle=0,v=G,withTrail=true){
 let co=cos(angle),si=sin(angle),rx=r*1.22,ry=r*.346,rot=-.37
 if(withTrail){oval(x,y,rx,ry,col(v,.8),2,rot);oval(x,y,rx+12,ry+10,col(v,.35),1,rot)}
 let X=x+co*rx*cos(rot)-si*ry*sin(rot),Y=y+si*ry*cos(rot)+co*rx*sin(rot)
 nova(X,Y,r*.085*(1+lo*.36),1,v);return [X,Y]}
export function guide(x,y,w,title,who='ASTRA',v=A){
 line(x,y,x+w,y,col(v,.7),1.6);star(x+12,y-38,15,v);label(who,x+40,y-29,25,v)
 label(title,x+w,y-29,22,col(W,.8),'right',w-220)}
export function scrollGrid(x,y,w,h,tm=t,v=A,grid=70){
 clip(x,y,w,h,()=>{c.beginPath()
 for(let i=-1;i<w/grid+2;i++){let X=x+i*grid+frac(tm*.15)*grid;c.moveTo(X,y);c.lineTo(X,y+h)}
 for(let i=0;i<=h/grid;i++){let Y=y+i*grid;c.moveTo(x,Y);c.lineTo(x+w,Y)}ink(col(v,.14),1.3)})}
export function bar(x,y,w,id='ASTRA',status='在线',v=A){
 let off=status!=='在线'
 line(x,y+84,x+w,y+84,col(v,.44),1.6);star(x+39,y+41,24,v);text(id,x+80,y+53,33,W,'Grotesk')
 arc(x+w-126,y+43,7,off?S:G,off?2:0);cn(status,x+w-100,y+52,24,off?S:W,'left',92,'HeiCN')}
export function msg(x,y,str,u=0,me=false,opts={}){
 let {size=45,dim=false,delay=0,show=0,wait=.46,colr=me?A:G,fade=1}=opts
 let q=u-delay;if(q<0)return
 let pr=oe(q,0,.25);let v=dim?S:colr,stage=show>0?type(str,q,show):str
 let f=me?'SongCN':'HeiCN'
 c.font=size+'px '+f;let width=c.measureText(str).width+80,height=size+62
 layer(x+(me?-1:1)*(1-pr)*48,y+(1-pr)*14,1,0,()=>{
 let X=me?0:-width
 label(me?'ASTRA':'YOU',0,-18,22,v,me?'left':'right')
 if(me){star(101,-26,11,v);rect(8,7,width,height,col(N,.5),18);rect(0,0,width,height,dim?'#263342':'#382951',18);rect(0,0,width,height,col(v,.78),18,1.7)}
 else{rect(X,0,width,height,v,18)}
 cn(stage,X+38,size+21,size,me?(dim?'#c1cbd1':W):N,'left',width-60,f)
 if(stage.length<str.length){c.font=size+'px '+f;rect(X+42+c.measureText(stage).width,22,3,size+7,me?A:N)}
 },fade*pr)}
export function sendbar(x,y,w,tm,words='',active=true){
 let v=active?A:S;rect(x,y,w,95,N,42);rect(x,y,w,95,col(v,.55),42,1.8);plus(x+49,y+48,14,v,3)
 cn(words||'发送消息',x+95,y+61,34,words?W:S,'left',w-197,'HeiCN')
 arc(x+w-50,y+48,33,words?G:D);let a=x+w-50;line(a,y+64,a,y+31,words?N:W,4);chain([[a-14,y+46],[a,y+31],[a+14,y+46]],words?N:W,4)}
export function quote(line1,line2='',Y=941,v=A){
 let total=(line1.length*47+(line2.length?52+line2.length*47:0));let w=max(480,total+138)
 layer(960,Y,1,0,()=>{rect(-w/2,-56,w,98,col(N,.94),11);star(-w/2+45,-6,18,v);cn(line1,-w/2+86,9,45,W,'left',total);if(line2)cn(line2,w/2-44,9,45,v,'right')})}
export function titlecase(x,y,width,h,t0=0,style=W,me=G){
 let p=oe(t,t0,.72)
 layer(x,y+(1-p)*70,1,0,()=>{
 let parts=[['world.',style,'Display'],['execute',style,'Display'],['(',style,'Display'],['me',me,'Slant'],[');',style,'Display']]
 let sizes=parts.map(([str,_,font])=>{c.font='200px '+font;return c.measureText(str).width})
 let total=sizes.slice(1).reduce((a,b)=>a+b,0)
 let offset=0;for(let i=0;i<5;i++){let [word,v,font]=parts[i];let w=i?width*sizes[i]/total:width*.71
 fit(word,offset,i?h*1.34:0,w,i?h:h*1.25,v,font,0,0);if(i)offset+=w}
 },p)}
