import {N,D,A,W,G,R,S,H,P,black,T,pi,c,t,b,kick,lo,md,hi,vol,sin,cos,max,min,abs,floor,clamp,at,mix,frac,smooth,s,out,oe,spring,seed,col,pal,layer,alpha,clip,rect,ink,line,path,chain,arc,oval,dash,glow,text,label,cn,fit,spaced,ringText,star,nova,plus,ticks,pointer,hatch,dots,sky,paper,border,starburst,bursts,waves,type,crash} from './press.js'
import {B,SPB} from './timeline.js'
import {orb,dial,halo,satellite,guide,scrollGrid,bar,msg,sendbar,quote,titlecase} from './instruments.js'
import {draw,scene,portrait,release,vision} from './dragon.js'

function diagram(idx,u){
 const p=oe(u,0,1.5),q=s(u,3,3.2),breathe=1+.012*lo,tm=t
 layer(1245,515,breathe,0,()=>{
   scrollGrid(-540,-410,1080,820,t,A,65)
   arc(0,0,385,col(A,.25),2);ticks(0,0,401,120,16,col(A,.6),tm*.13)
   if(idx===0){
     let a=p*.7+tm*.47,f=.23+.45*q
     const dot=(i,j,k)=>{let x=(i-2)*108,y=(j-2)*108,z=(k-2)*108*q,X=x*cos(a)-z*sin(a),Z=x*sin(a)+z*cos(a),Y=y*cos(f)-Z*sin(f),scale=1260/(1260-Z*cos(f)-y*sin(f));return [X*scale,Y*scale,scale]}
     for(let i of [0,4])for(let j of [0,4]){for(let id=0;id<3;id++){let pt=l=>id===0?dot(i,j,l):id===1?dot(i,l,j):dot(l,i,j);let a=pt(0),z=pt(4);line(a[0],a[1],z[0],z[1],A,2)}}
     for(let i=0;i<5;i++)for(let j=0;j<5;j++)for(let k=0;k<5;k++){
      let [X,Y,z]=dot(i,j,k),r=oe(u,.038*(i*5+j),1.4)
      if(k===4||k===0||q>.1){X*=r;Y*=r;arc(X,Y,6*z*r,k===4?G:P);if((j+k+i)%6===0)star(X,Y,18*z*r,k===4?G:A,a)}}
     label('n = '+(25+Math.round(q*100)),280,-290,25,W)
     let [x,y]=dot(4,4,4);nova(x,y,46)
   }else if(idx===1){
     let r=348*(.74+.26*p),a=-1.571+T*s(u,.4,6.1)
     for(let j=0;j<8;j++){let v=s(u,j*.5,2),ang=j*pi/8+a*.3
       oval(0,0,r,r*(.14+.86*v),col(A,.18),1.7,ang)}
     arc(0,0,r,col(P,.7),2);arc(0,0,r,G,9,-1.571,a);arc(0,0,r-20,A,2,.1,a+2)
     let x=r*cos(a),y=r*sin(a)
     line(0,0,x,y,W,2.5);arc(0,0,12,W);nova(x,y,53);arc(x,y,71,G,1.5);label('r',x*.54+20,y*.5+27,42,G)
     arc(0,0,r*.18,col(W,.76),2,-1.571,a)
   }else if(idx===2){
    let F=x=>-204*sin(x/160+.68*u)
    for(let i=22;i>=0;i--){c.beginPath();for(let x=-530;x<535;x+=6){let y=F(x-7*i)+7.5*i-66;x===-530?c.moveTo(x,y):c.lineTo(x,y)}
    ink(i?col(A,.12+.017*(22-i)):W,i?1.7:7)}
    let x=-408+u*101,y=F(x)-66,m=-204/160*cos(x/160+.68*u)
    let d=470*p;line(x-d,y-d*m,x+d,y+d*m,G,5);nova(x,y,51);dash([6,11],()=>line(x,y,x,368,W,2));label('P(t)',x+50,y-69,30,G)
   }else{
    let a=t*.68,sz=400*p
    for(let j=18;j>=0;j--){let Z=j/18;c.beginPath()
     for(let i=0;i<=160;i++){let h=i*T/160,r=sz/(1+sin(h)**2),X=r*cos(h),Y=1.58*r*sin(h)*cos(h);let x=X*cos(Z*.82)-Y*sin(Z*.82),y=Y*cos(Z*.82)+X*sin(Z*.82)
      i?c.lineTo(x+Z*25,y+90*Z-25):c.moveTo(x+Z*25,y+90*Z-25)}
      ink(j?col(A,.1+.2*(1-Z)):W,j?2:5)
    }
    for(let i=0;i<80;i++){let h=a+u*.64-i*.025,r=sz/(1+sin(h)**2),X=r*cos(h),Y=1.58*r*sin(h)*cos(h)-25
     if(i===0)nova(X,Y,60);else arc(X,Y,10*(1-i/85),col(G,1-i/85))}
   }
 })
}
function math(){
 let j=max(0,floor((b-64)/8)),u=b-64-j*8,p=oe(u,0,1.3),v=oe(u,5.72,.67)
 paper();let ans=['维度','圆周','切线','极限'][j],key=['DIMENSION','CIRCUMFERENCE','TANGENTS','LIMITATIONS'][j]
 let f=[u<3?'( x, y )':'( x, y, z )','C = 2πr','y = sin x','x → ∞'][j]
 let line1=['只有平面吗？','要多大？','要往哪儿走？','那，要多久？'][j],line2=['多加一维。','绕你一圈。','沿着这条切线。','让我算到无穷。'][j]
 guide(122,179,550,'0'+(j+1)+' / 04','ASTRA')
 msg(670,270,line1,u,false,{size:44})
 msg(125,470,line2,(u-2.5)*.56,true,{size:48,show:.44})
 layer(116,756,1,0,()=>{text(f,0,0,81,P,'Slant','left',535);line(0,51,501,51,H,2);star(518,51,10,G)},s(u,.45,1.2))
 layer(65*(1-p),0,1,0,()=>diagram(j,u),.64+.36*p)
 if(v>0){let w=j===1?1180:905;rect(0,875,w*v,146,G);clip(0,864,w*v,172,()=>{fit(key,106,988,w-343,83,N,'Press',0,0);cn(ans,w-55,977,52,N,'right');star(w-201,945,15,N)})}
 border()
}
function current(){
 paper();let u=b-96,vision=b>104,z=vision?u-8:u
 let wave=vision?1:s(u,4.45,1.54)
 let active=vision?[107,108,109,109.5,110].filter(x=>x<=b).length%2:wave>.55
 label('ASTRA    /    CONTROL',156,130,26,A)
 cn(vision?'你看得见我吗？':'只要拨一下这里。',153,278,74,W)
 let togg=[['AC','DC'],['OFF','ON']][+vision]
 layer(157,440,1,0,()=>{
 rect(0,0,475,165,D,82);rect(0,0,475,165,A,82,3)
 rect(14+218*(vision?+active:wave),14,229,137,G,70)
 for(let j=0;j<2;j++)text(togg[j],128+218*j,109,68,(j===+active)?N:S,'Grotesk','center')
 },1)
 if(vision){
   layer(1250,506,1,.18*sin(z*3),()=>{
    for(let i=0;i<12;i++){
     let a=i*.14+.05*t;oval(0,0,444-i*6,180+30*sin(t+i*.4),col(A,.54),2,a)}
    arc(0,0,248,D);ticks(0,0,257,92,20,A,t*.4)
    for(let i=0;i<10;i++){let a=i*T/10+t*.83;let r=active?174:48;let X=cos(a)*r,Y=sin(a)*r;chain([[X,Y],[378*cos(a+.16),378*sin(a+.16)],[277*cos(a+.68),277*sin(a+.68)],[r*cos(a+.63),r*sin(a+.63)]],i%2?'#543e80':H,0)}
    arc(0,0,active?167:48,N);if(active){arc(0,0,166,A,3);star(0,0,128,W,t*.3);arc(0,0,52,G);star(0,0,42,N)}
   })
 }else{
   scrollGrid(762,177,1026,628,t,A,52);line(762,507,1788,507,A,2)
   for(let j=0;j<9;j++){c.beginPath()
    for(let x=0;x<=1026;x+=6){let y=507+190*sin((x+j*8)*.014-2*t)*(1-wave)-135*wave+j*8
    x===0?c.moveTo(762+x,y):c.lineTo(762+x,y)}ink(j?col(A,.4):W,j?1.8:6)}
   for(let i=0;i<6;i++){let x=frac(t*.46+i/6)*1026;nova(762+x,507+190*sin(x*.014-t*2)*(1-wave)-135*wave,32)}
 }
 pointer(317+208*oe(z,vision?1.24:3.8,1.65),604-72*oe(z,1.1,1.7),1.5,-.2,W,kick)
 fit(vision?'VISION':'CURRENT',147,940,620,158,vision?P:A,'Press',0,0)
 waves(1487,947,289,94,A,49);border()
}
export function skyline(x,y,j,v,stroke=0){
 layer(x,y,1,0,()=>{
 let d=['M-270 0 V-102 H-246 V-118 H-210 V-215 H-172 V-240 H-150 V-93 H-118 V-306 H-100 L-90 -365 L-80 -306 H-58 V-104 H-30 V-240 L10 -267 L50 -240 V-122 H80 V-176 H114 V-113 H131 V-204 H174 V-275 L192 -282 V-199 H209 V-58 H270 V0 Z','M-243 0 V-119 L-219 -136 L-200 -240 L-181 -136 L-146 -116 V-175 L-112 -187 L-98 -317 L-76 -190 L-54 -190 L0 -350 L54 -190 L76 -190 L98 -317 L112 -187 L146 -175 V-116 L181 -136 L200 -240 L219 -136 L243 -119 V0 Z','M-244 -233 L0 -326 L244 -233 V-211 H-244Z M-241 -32 H241 V0 H-241Z M-264 -10 H264 V12 H-264Z','M-282 0 L-138 -195 L10 0 Z M-131 0 L81 -307 L287 0Z'][j]
 path(d,v,stroke)
 if(j===2){for(let i=0;i<5;i++){let xx=i*92-210;rect(xx,-209,49,176,v,0,stroke);rect(xx-9,-214,67,22,v,0,stroke)}}
 if(!stroke){if(!j)for(let i=0;i<17;i++)for(let k=0;k<3;k++)if(seed(i,k)>.3)rect(i*25-218,-64+k*20,8,7,D)
 if(j===1){arc(0,-166,38,D);star(0,-166,30,W);for(let i=-2;i<3;i++){rect(64*i-10,-101,20,82,D,10)}}
 if(j===2)chain([[-159,-244],[0,-301],[159,-244]],D,0)
 if(j===3)chain([[81,-307],[287,0],[119,0]],H,0)}
 })}
function years(){
 paper();let u=b-112,f=clamp(.1*u+.025*floor(u)+.023*oe(frac(u),0,.7)),p=mix(1.12,.88,f)
 let year=Math.round(2026-4052*s(u,3.18,4.49))
 let x=1550-1140*f
 layer(0,0,1,0,()=>{
   text(String(abs(year)).padStart(4,'0'),960,825,899,col(A,.07),'Press','center',1780)
   arc(x,515,290,col(G,.13));ticks(x,515,308,120,16,col(G,.4),.4*u)
   line(0,697,1920,697,A,2)
   for(let i=0;i<4;i++){let X=1515-i*760+1130*f
    skyline(X,696,i,X>x+62?S:W,X>x+62?3:0)}
   for(let j=-4;j<40;j++){let X=j*59+frac(1130*f/59)*59;line(X,711,X,724+(j%4?0:22),S,2)}
   nova(x,699,55);pointer(x+7,718,1.3,-.2,W,kick)
 })
 text(String(abs(year)).padStart(4,'0'),138,280,220,G,'Display')
 text(year>0?'A.D.':'B.C.',720,273,107,W,'Slant')
 cn('要是把时间倒过来呢？',1780,943,58,W,'right');border()
}
function combine(){
 paper();let u=b-120,q=s(u,0,6.6),r=335*(1-.17*q)
 for(let j of [-1,1]){let x=960+j*480*(1-q),y=530+j*124*sin(q*T),v=j===1?G:A
 dial(x,y,r,t*j,v,false);arc(x,y,r*.89,col(v,.1));orb(x,y,r*.74,j*t,v);star(x,y,r*(.42+q*.29),v,(-1+q)*j*pi)}
 star(960,530,270*oe(u,6,1.4),A,pi/4);nova(960,530,200*oe(u,6,1.4));bursts(960,530,(u-6.1)*.56,G,84,1110)
 quote('那我们就能在同一秒相遇。');border()
}
export function constellation(){
 if(b<96)math();else if(b<112)current();else if(b<120)years();else combine()
}
export default constellation
