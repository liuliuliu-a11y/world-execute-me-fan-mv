import {active} from './lyrics.js'
import {N,G,P,A,D,W,R,H,S,black,pi,T,b,t,c,lo,hi,md,s,clamp,mix,at,col,pal,alpha,layer,clip,rect,line,arc,star,glow,sin,cos,cn,text,oe,smooth} from './press.js'
import {B} from './timeline.js'

// Frame in a 16:9 delivery raster. Reframe the composition, never stretch the drawing.
function strip(f) {
 const z=f/60
 if(z<15.01)return 1
 if(z<29.73)return 0
 if(z<134.11)return 1-s(z,133.61,.5)
 if(z<147.88)return 0
 return 1-s(z,192.42,.72)
}
function zoom(){
 if(b>=270&&b<272||b>=352&&b<358||b>=376&&b<384)return 1
 if(b>=366&&b<368||b>=374&&b<376)return .90
 if(b>=358&&b<360||b>=368&&b<374)return .92
 if(b>=408)return .88
 if(b>=360&&b<366)return .891
 if(b>=160&&b<192||b>=240&&b<270)return .86
 return .887
}
function wings(x,w,v,j){
 const end=Math.min(246,Math.max(48,x-w*.5-133)),cx=end-1
 layer(x,0,1,0,()=>{
  c.scale(j,1)
  const a=-x+49,y=985
  let L=c.createLinearGradient(a,y,a+end,y)
  L.addColorStop(0,col(v,.01));L.addColorStop(.62,col(v,.45));L.addColorStop(1,col(v,.8))
  rect(a,y-.85,end-33,1.65,L)
  let R=21+2.4*lo
  star(a+cx,y,R+2,v,0,1.16);star(a+cx,y,R*.51,W,0,1)
  glow(a+cx,y,47,v,.1+.085*md)
  for(let i=0;i<3;i++)arc(a+end+33+11*i,y,2.4-i*.4,col(v,.77-i*.21))
 },1)
}
function sizes(str,font,size,space) {
 c.font=size+'px '+font
 let w=c.measureText(str).width
 return [w>space?size*space/w:size,Math.min(w,space)]
}
function width(str,font,size){c.font=size+'px '+font;return c.measureText(str).width}
function caption(row,f,amount){
 const isExec=row.kind==='loop'||row.kind==='lastloop',count=row.kind==='count'
 let red=s(t,122,6)*(1-s(t,174,4))
 let v=pal(G,'#ff909a',red)
 const textColor=pal('#ddd3ff','#f4e6f4',red)
 let [sz,tw]=sizes(row.en,'Display',isExec?53:48,1480)
 let [cs,cw]=sizes(row.zh,'SongCN',count?50:51,1498)
 let h=row.marks.findLastIndex(k=>k<=f)
 if(h<0)return
 let word=row.spans[h],lead=row.spans.slice(0,h).join(' '),x=960-tw/2
 let a=h===0?0:width(lead+' ','Display',sz)
 let z=h===row.spans.length-1?tw:width(lead+(h?' ':'')+word,'Display',sz)
 let delta=f-row.marks[h],len=(row.marks[h+1]??row.end)-row.marks[h]
 let karaoke=at(delta+.6,0,len*.88)
 let edge=x+a+(z-a)*(.11+.89*karaoke)
 let tone=isExec?pal(v,W,.12):v
 let y=958
 let length=Math.max(cw,tw)
 wings(960,length,A,1);wings(960,length,v,-1)
 text(row.en,960,y,sz,textColor,'Display','center')
 clip(x-14,y-sz*1.22,Math.max(0,edge-x)+15,sz*1.8,()=>text(row.en,960,y,sz,tone,'Display','center'))
 if(row.kind==='love'&&h===row.marks.length-1)glow(x+(z+a)*.5,942,107,G,.18+.085*lo)
 if(count){
   for(let i=0;i<6;i++)
    cn('一二三四五六'[i],960+(i-2.5)*88,1029,cs,i<=h?G:P,'center')
 }else if(isExec){
   for(let i=0;i<2;i++){
    cn('执行'[i],960+(i-.5)*72,1029,54,i>karaoke*2?P:W,'center')
    let phase=delta/len
    for(let k=0;k<4;k++){
     let x=960+(i===0?-1:1)*(152+30*k)
     let r=1.5+5*(1-at(Math.abs(phase-k/4),0,.24))
     rect(x-7,1013-r,14,2*r,k<=phase*4?v:H,2)
    }
   }
 }else cn(row.zh,960,1029,cs,W,'center')
}
function lip(h,q){
 const night='#0a091b'
 let red=s(t,122,6)*(1-s(t,174,4)),edge=pal(A,'#f58c9a',red)
 let g=c.createLinearGradient(0,h-49,0,h+187)
 g.addColorStop(0,col(night,0));g.addColorStop(49/236,col(night,.53))
 g.addColorStop(50/236,'#14112d');g.addColorStop(.49,'#100e26');g.addColorStop(1,night)
 rect(0,h-49,1920,241,g)
 let l=c.createLinearGradient(0,0,1920,0)
 for(const [r,m] of [[0,.07],[.16,.47],[.35,.14],[.5,.04],[.65,.14],[.84,.47],[1,.07]])l.addColorStop(r,col(edge,m))
 rect(0,h,1920,1.75,l)
}
export function compose(f,scene){
 let a=strip(f),h=1080-180*a,sc=mix(1,zoom(),a),row=active(f)
 let left=960*(1-sc),top=h/2-540*sc
 if(b>=408)top+=6*a
 if(b>=270&&b<272)top-=8*a
 if(a===0){scene();return}
 rect(0,0,1920,1080,N)
 clip(0,0,1920,h+1,()=>layer(left,top,sc,0,scene))
 lip(h,a)
 if(row&&row.kind!=='coda')caption(row,f,a)
}
