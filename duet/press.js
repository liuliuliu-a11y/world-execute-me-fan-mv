import {beat,SPB} from './timeline.js'
export const N='#100e26',D='#342857',A='#c3a6ff',W='#fff4df',G='#ffcd72',R='#fa5b67',S='#8f9eac',H='#735b98',P='#e6dcff',black='#09091b',pi=Math.PI,T=pi*2
export let c,t,b,kick,lo,md,hi,vol
let features,screen,grain,dotgrid
export const sin=Math.sin,cos=Math.cos,max=Math.max,min=Math.min,abs=Math.abs,floor=Math.floor
export const clamp=x=>min(1,max(0,x)),at=(v,a,d=1)=>clamp((v-a)/d),mix=(x,y,p)=>x+(y-x)*p,frac=x=>x-floor(x),smooth=x=>x*x*(3-2*x),s=(v,a,d=1)=>smooth(at(v,a,d)),out=x=>1-(1-x)**4,oe=(v,a,d=1)=>out(at(v,a,d)),spring=x=>1-Math.cos(x*8.2)*Math.exp(-6.5*x),seed=(i,j=0)=>frac(sin(i*27.1457+j*83.134+19.327)*48539.5423)
export const col=(h,f)=>h.slice(0,7)+Math.round(clamp(f)*255).toString(16).padStart(2,'0')
export const pal=(a,d,x)=>'#'+[1,3,5].map(i=>Math.round(mix(parseInt(a.slice(i,i+2),16),parseInt(d.slice(i,i+2),16),clamp(x))).toString(16).padStart(2,'0')).join('')
export function setup(f,create){
 features=f;screen=create
 grain=create(384,384);let g=grain.getContext('2d'),p=g.createImageData(384,384)
 for(let i=0;i<p.data.length;i+=4){const x=seed(i,64);p.data[i]=p.data[i+1]=p.data[i+2]=x>.5?255:0;p.data[i+3]=Math.round(Math.abs(x-.5)*21)}
 g.putImageData(p,0,0)
 dotgrid=create(96,96);g=dotgrid.getContext('2d');g.fillStyle='#020b22a0'
 for(let i=-4;i<=14;i++)for(let j=0;j<12;j++){g.beginPath();g.arc(i*8+4*(j%2),j*8+4,1.4,0,T);g.fill()}
}
export function begin(ctx,tm){c=ctx;t=tm;b=beat(t);let i=Math.min(features.low.length-1,Math.max(0,Math.round(t*60)));lo=features.low[i];md=features.mid[i];hi=features.hi[i];vol=features.rms[i];kick=Math.exp(-frac(b)*6)*(.34+lo*.8)}
export function layer(x,y,sc,ang,fn,alpha=1){if(alpha<=0||abs(sc)<.0001)return;c.save();c.translate(x,y);if(sc!==1)c.scale(sc,sc);if(ang)c.rotate(ang);if(alpha<1)c.globalAlpha*=clamp(alpha);fn();c.restore()}
export function alpha(a,fn){if(a<=0)return;c.save();c.globalAlpha*=clamp(a);fn();c.restore()}
export function clip(x,y,w,h,fn,r=0){c.save();c.beginPath();r?c.roundRect(x,y,w,h,r):c.rect(x,y,w,h);c.clip();fn();c.restore()}
export function rect(x,y,w,h,v,r=0,stroke=0){if(!r&&!stroke&&x===0&&w===1920){x=-251;w=2422}c.beginPath();if(r)c.roundRect(x,y,w,h,r);else c.rect(x,y,w,h);ink(v,stroke)}
export function ink(v,stroke=0){if(stroke){c.strokeStyle=v;c.lineWidth=stroke;c.stroke()}else{c.fillStyle=v;c.fill()}}
export function line(x,y,X,Y,v,w=1){c.beginPath();c.moveTo(x,y);c.lineTo(X,Y);ink(v,w)}
export function path(d,v,w=0){let p=new Path2D(d);if(w){c.lineWidth=w;c.strokeStyle=v;c.stroke(p)}else{c.fillStyle=v;c.fill(p)}}
export function chain(l,v,w=1,close=false){c.beginPath();for(let i=0;i<l.length;i++)i?c.lineTo(...l[i]):c.moveTo(...l[i]);if(close||!w)c.closePath();ink(v,w)}
export function arc(x,y,r,v,w=0,a=0,z=T){if(r<=0||z<=a)return;c.beginPath();c.arc(x,y,r,a,z);ink(v,w)}
export function oval(x,y,rx,ry,v,w=0,rot=0){if(rx<=0||ry<=0)return;c.beginPath();c.ellipse(x,y,rx,ry,rot,0,T);ink(v,w)}
export function dash(d,fn){c.setLineDash(d);fn();c.setLineDash([])}
export function glow(x,y,r,v,a=.5){if(a<=0||r<=0)return;let g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col(v,a));g.addColorStop(.38,col(v,a*.45));g.addColorStop(1,col(v,0));c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)}
export function text(str,x,y,px=32,color=W,font='Code',align='left',mw=1900,stroke=0){
 if(!str||px<=0||mw<=0)return
 c.font=px+'px '+font;c.textAlign=align;c.textBaseline='alphabetic'
 if(!stroke){c.fillStyle=color;c.fillText(str,x,y,mw)}else{c.strokeStyle=color;c.lineWidth=stroke;c.strokeText(str,x,y,mw)}
}
export function label(str,x,y,size=22,v=W,align='left',mw=1900){text(str,x,y,size,v,'Code',align,mw)}
export function cn(str,x,y,size=54,v=W,align='left',mw=1820,font='SongCN'){text(str,x,y,size,v,font,align,mw)}
export function fit(str,x,y,w,h,v=W,font='Press',stroke=0,align=.5){
 c.font='200px '+font;let m=c.measureText(str)
 layer(x-w*align,y,1,0,()=>{c.scale(w/Math.max(1,m.width),h/(font==='Press'?140:font==='Code'?140:136));text(str,0,0,200,v,font,'left',5000,stroke)})}
export function spaced(str,x,y,size,space,color,font='Code',center=0){
 c.font=size+'px '+font;let a=Array.from(str),widths=a.map(l=>c.measureText(l).width),w=widths.reduce((v,u)=>v+u,0)+space*(a.length-1);x-=w*center
 for(let i=0;i<a.length;i++){text(a[i],x,y,size,color,font);x+=widths[i]+space}}
export function ringText(str,x,y,r,start,px,v,spacing=1.25){
 let da=px*spacing/r
 layer(x,y,1,start,()=>{for(const ch of str){if(ch!==' ')label(ch,0,-r,px,v,'center');c.rotate(da)}})}
export function star(x,y,r,v=G,a=0,ratio=1){
 if(r<=.001)return
 c.save();c.translate(x,y);if(a)c.rotate(a);c.scale(r*ratio,r);c.beginPath();c.moveTo(0,-1)
 for(let i=0;i<4;i++){c.quadraticCurveTo(.08,-.085,1,0);c.rotate(pi/2)}c.closePath();c.fillStyle=v;c.fill();c.restore()}
export function nova(x,y,r,amount=1,v=G){
 glow(x,y,3.1*r,v,.15+.1*amount)
 star(x,y,r*1.1,v,0,1.34);star(x,y,r*.6,W,.785);star(x,y,r*.62,W)
 arc(x,y,r*.116,W)}
export function plus(x,y,r,v,w=1.5){line(x-r,y,x+r,y,v,w);line(x,y-r,x,y+r,v,w)}
export function ticks(x,y,r,n,len,v,rot=0,every=6,w=1.6,progress=1){c.beginPath()
 for(let i=0;i<n*progress;i++){let a=rot+i*T/n,R=r+(i%every===0?len:len*.32);c.moveTo(x+r*cos(a),y+r*sin(a));c.lineTo(x+R*cos(a),y+R*sin(a))}
 ink(v,w)}
export function pointer(x,y,size=1,angle=-.24,v=W,press=0){layer(x,y,size*(1-.22*press),angle,()=>{
 let d='M0 0 L5 70 L22 54 L31 79 L44 73 L34 49 L58 48 Z';path(d,N,8);path(d,v)
 if(press>0)arc(0,0,40*(1-press)+15,col(G,press),4)})}
export function hatch(x,y,w,h,colr,step=9,th=2){clip(x,y,w,h,()=>{c.beginPath()
 for(let i=x-h;i<x+w;i+=step){c.moveTo(i,y+h);c.lineTo(i+h,y)}ink(colr,th)})}
export function dots(x,y,w,h,a=.7){alpha(a,()=>{c.fillStyle=c.createPattern(dotgrid,'repeat');c.fillRect(x,y,w,h)})}
export function texture(a=.72){c.save();c.globalAlpha=a;c.fillStyle=c.createPattern(grain,'repeat');c.fillRect(0,0,1920,1080);c.restore()}
export function sky(t0=t,strength=.8,count=198,speed=1){
 c.save();c.globalAlpha*=strength
 for(let i=0;i<count;i++){
 let z=seed(i,7),x=frac(seed(i)+.002*t0*(.5+z)*speed)*2280-180,y=1080*seed(i,43)+8*sin(i+t0*.44),r=(.9+1.6*z)*(.84+.14*sin(.94*t0+6*i))
 if(i%11===0)star(x,y,4*r,i%3?col(W,.68):G,.18*sin(i+t0*.4))
 else{c.fillStyle=i%3?P:S;c.fillRect(x,y,r,r)}}
 c.restore()}
export function paper(tm=t,v=N,target=D){c.fillStyle=v;c.fillRect(-241,-104,2402,1288);glow(1190+110*cos(tm*.26),465,1120,target,.66);sky(tm,.68)}
export function border(aa=W){for(let i=0;i<4;i++){let broad=b<32||b>=64&&b<288||b>=320&&b<416;let x=i%2?(broad?1988:1866):(broad?-68:54),y=i<2?(broad?78:53):(broad?1002:1027);plus(x,y,11,col(aa,.58),1.7)}}
export function starburst(x,y,r,n,rot,v,len=.2,width=.35){
 c.beginPath()
 for(let i=0;i<n;i++){const a=rot+i*T/n,k=T/n*width*.5,q=r*(.68+seed(i,37)*.36)
 c.moveTo(x+cos(a)*r*len,y+sin(a)*r*len);c.lineTo(x+cos(a-k)*q,y+sin(a-k)*q);c.lineTo(x+cos(a+k)*q,y+sin(a+k)*q);c.closePath()}ink(v)}
export function bursts(x,y,time,v=G,count=64,r=700){if(time<0||time>1.6)return
 for(let i=0;i<count;i++){let a=seed(i,2)*T,f=at(time,0,.56+seed(i,23)),z=1.2-(1-f)**3,l=(.25+.85*seed(i,48))*r,m=l*z;if(f>=1)continue;let X=x+m*cos(a),Y=y+m*sin(a);if(i%6===0)star(X,Y,16*(1-f),v,a+time);else line(X,Y,X-l*.18*(1-f)*cos(a),Y-l*.18*(1-f)*sin(a),col(v,(1-f)*.9),2+2*seed(i))}}
export function waves(x,y,w,h,v,n=36,center=false){
 for(let i=0;i<n;i++){const m=(.24+seed(i%7,6)*hi+lo*seed(i,3))*(.6+.35*sin(6*t+i*.9)),a=h*m
 rect(x+w*i/n,center?y-a/2:y-a,w/n*.61,a,v)}}
export function type(str,tm,span=.65){return str.slice(0,Math.min(str.length,Math.max(0,Math.ceil(tm/span*str.length))))}
export function crash(v=R,level=1,tm=t){let z=floor(tm*8)
 for(let i=0;i<12;i++){let x=seed(i,z)*1920,y=seed(i,z+9)*1080,h=seed(i,4)*14+1,w=90+seed(i,z+12)*620;rect(x,y,w,h,col(i%2?v:A,level*.34));if(i%3===0)rect(x-70,y-5,w*.7,2,col(W,level*.9))}}
