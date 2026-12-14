import {N,D,A,W,G,R,S,H,P,black,T,pi,c,t,b,kick,lo,md,hi,vol,sin,cos,max,min,abs,floor,clamp,at,mix,frac,smooth,s,out,oe,spring,seed,col,pal,layer,alpha,clip,rect,ink,line,path,chain,arc,oval,dash,glow,text,label,cn,fit,spaced,ringText,star,nova,plus,ticks,pointer,hatch,dots,sky,paper,border,starburst,bursts,waves,type,crash} from './press.js'
import {B,SPB} from './timeline.js'
import {orb,dial,halo,satellite,guide,scrollGrid,bar,msg,sendbar,quote,titlecase} from './instruments.js'
import {draw,scene,portrait,release,vision} from './dragon.js'

function loop(){
 let u=max(0,b-320),i=min(11,floor(u/2)),phase=u-2*i,syll=min(3,floor(phase*2))
 let last=i===11,level=i<4?0:i<8?1:2,compression=1+.04*level+.023*oe(phase,0,1.85)
 rect(0,0,1920,1080,black)
 scrollGrid(0,0,1920,1080,t,R,93)
 glow(1512,750,964,'#672140',.34+.09*level)
 layer(960,540,compression,0,()=>{
 c.translate(-960,-540)
 label('> world.execute(me);',149,154,42,P)
 line(148,199,1773,199,H,2)
 label('[ STOP ]',1775,151,35,W,'right')
 const script=['while (!you.online) {','  love = solve(me, you);','  send(love, you);','  wait(you.reply);','  run++;','}','speak(love);']
 let step=1+syll
 for(let j=0;j<7;j++){
   let y=295+j*83,on=j===step
   if(on){rect(146,y-58,807,79,col(R,.18));rect(146,y-58,8,79,R)}
   label('0'+(1+j),183,y,31,on?W:H)
   label(script[j],277,y,41,on?W:j===6?H:'#a49abf')
 }
 dash([6,10],()=>chain([[231,691],[109,691],[109,272],[179,272]],R,2))
 chain([[157,258],[177,272],[157,286]],R,4)
 line(268,780,571,780,R,3)
 label(['E01    UNDEFINED','E02    OUT OF BOUNDS','E03    TIMEOUT','RETRY'][syll],172,915,35,R)
 let rise=oe(phase,0,.39)
 for(let j=1;j<=min(4,i);j++){
   let y=807-j*70-56*rise
   label('0x'+(i-j+1).toString(16).toUpperCase().padStart(2,'0'),1198-j*9,y,24,col(R,.84-.09*j))
   fit('EXECUTION',1761-j*11,y,397,46,col(P,.54-j*.064),'Code',0,1)
 }
 label('RUN',1091,329,29,R);text(String(i+1).padStart(2,'0'),1314,361,155,G,'Press','center')
 for(let j=0;j<12;j++){let h=31+((i%4)===(j%4)?56:0)*lo;rect(1454+j*25,351-h,13,h,j<=i?R:D)}
 },1)
 const word='EXECUTION',bw=last?1718:883+level*65,Hh=last?287:125+level*13,right=last?1821:1780,yy=last?683:963,L=right-bw
 const z=[2,3,5,9][syll]
 function print(dy,dx){
  fit(word,right+dx,yy+dy,bw,Hh,N,'Code',6,1)
  fit(word,right+dx,yy+dy,bw,Hh,'#945165','Code',1.2,1)
  clip(L-6+dx,yy-Hh-49+dy,bw*z/9+11,Hh+97,()=>{fit(word,right+dx,yy+dy,bw,Hh,syll===3?W:R,'Code',0,1)})
 }
 if(last){
  rect(0,202,1920,624,col(black,.97))
  let dx=phase>1.1?44:0
  clip(0,0,1920,526,()=>print(0,dx))
  clip(0,526,1920,556,()=>print(0,-dx))
  label('ERR_LOVE_OVERFLOW',960,878,50,R,'center')
 }else print(0,0)
 for(let j=0;j<4;j++){rect(1070+j*182,1008,163,6,j<=syll?R:H)}
 if(level===2)crash(R,.5*kick+.13)
 border(R)
}
function numbers(){
 let d=b-344,i=min(5,max(0,floor(d))),u=frac(d),q=oe(u,0,.31)
 const names=['DEUTSCH','ESPAÑOL','FRANÇAIS','HANGUGEO','SVENSKA','中文'],spoken=['EIN','DOS','TROIS','NE','FEM','LIU']
 rect(0,0,1920,1080,black);glow(960,540,1001,'#7e2548',.34)
 label('^C',121,124,33,R);label('> say(love, lang)',207,124,33,P)
 for(let j=0;j<6;j++){let x=1074+j*122;let m=['de','es','fr','ko','sv','zh'][j];label(m,x,124,38,i===j?G:H);if(j<i)line(x-12,109,x+59,109,R,4)}
 dial(960,501,316,t*1.55,G,false);arc(960,501,283,N)
 for(let j=0;j<6;j++){let a=j*T/6-pi/2;arc(960+342*cos(a),501+342*sin(a),12,j<=i?G:D)}
 fit(String(i+1),960,689+(1-q)*(-1)**i*121,251,385,G,'Display')
 line(137,560,498,560,R,3);line(1422,560,1783,560,R,3)
 text(spoken[i],137,517,122,W,'Press','left',394)
 text(names[i],1786,516,81,W,i===5?'SongCN':'Press','right',393)
 label('replies',720,984,52,P);label('0',1026,984,52,R);label('/ '+(i+1),1113,984,52,W)
}
function windowEye(){
 let u=b-350
 c.clearRect(-251,0,2422,1080)
 fit('EXECU',960,503,1768,443,W,'Press');fit('TION',960,1010,1745,446,W,'Press')
 c.save();c.globalCompositeOperation='source-in';scene('eye',960,540,1.11);c.restore()
 c.save();c.globalCompositeOperation='destination-over';rect(0,0,1920,1080,black);c.restore()
 let z=floor(u*2)
 if(z<3){rect(0,515,1920,570,col(N,.86));rect([722,1058,1836][z],0,1920,515,col(N,.88))}
 border(A)
}
export default function execute(){b<344?loop():b<350?numbers():windowEye()}
