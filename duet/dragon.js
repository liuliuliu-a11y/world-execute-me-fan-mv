import {N,D,A,W,G,R,S,H,P,black,T,pi,c,t,b,kick,lo,md,hi,vol,sin,cos,max,min,abs,floor,clamp,at,mix,frac,smooth,s,out,oe,spring,seed,col,pal,layer,alpha,clip,rect,ink,line,path,chain,arc,oval,dash,glow,text,label,cn,fit,spaced,ringText,star,nova,plus,ticks,pointer,hatch,dots,sky,paper,border,starburst,bursts,waves,type,crash} from './press.js'
import {B,SPB} from './timeline.js'

let assets
export function setArt(images){assets=images}
export function draw(key,x,y,w,angle=0,opacity=1,anchorX=.5,anchorY=.5){
 const im=assets[key];if(!im)throw Error('missing image '+key)
 const h=w/im.width*im.height
 layer(x,y,1,angle,()=>c.drawImage(im,-w*anchorX,-h*anchorY,w,h),opacity)
}
export function portrait(key,x,w,h,y=1080,a=1){
 const im=assets[key];if(!im)throw Error('missing portrait '+key)
 draw(key,x,y,Math.max(w,h*im.width/im.height),0,a,.5,1)
}
export function scene(key,x=960,y=540,scale=1,angle=0,op=1){
 let im=assets[key];draw(key,x,y,Math.max(1921,1082*im.width/im.height)*scale,angle,op)}
export function vision(tm,zoom=1,level=1){
 const x=1219,y=482
 layer(x,y,zoom,0,()=>{scene('eye',960-x,540-y);arc(0,0,108,col(G,level*.65),1.8)
 ticks(0,0,117,64,16,col(W,level*.7),tm*.68)
 oval(0,0,196,74,col(W,.66*level),2,-.3);star(0,0,46*level,G,-.03);star(0,0,24*level,W);glow(0,0,220,W,level*.17)})
}
export function release(w=1550,x=0,y=1080,opacity=1){
 draw('wish',x,y,w,0,opacity,0,1)
 return [x+.859*w,y-.345*w]}
export function motes(tm,n=64,v=G,dx=1,amount=1){
 alpha(amount,()=>{for(let i=0;i<n;i++){let z=seed(i,2),u=frac(seed(i)+tm*(.02+.035*z)),X=dx>0?u*2070-80:2000-u*2070,Y=1180*seed(i,32)-50+70*sin(u*6+i*3)
 let r=(2.3+8.2*z)*(.55+.45*cos(u*19+i));if(i%3)arc(X,Y,r*.38,col(v,.4+z*.45));else star(X,Y,r,v,u*3)}})}
