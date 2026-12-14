const {createCanvas,GlobalFonts, Path2D}=require('@napi-rs/canvas')
const fs=require('fs')
for(let [a,n] of [['Display','DMS'],['Slant','DMI'],['SongCN','NSC'],['Grotesk','GRO'],['Press','Press']])GlobalFonts.registerFromPath('../fonts/'+a+'.ttf',n)
function print(c,f){fs.writeFileSync('layers/'+f+'.png',c.toBuffer('image/png'))}
function makePlate(name,w,h,fun){const c=createCanvas(w,h);const g=c.getContext('2d');fun(g,w,h);print(c,name)}
makePlate('words',2048,2048,(g,w,h)=>{
  g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle'
  for(let [i,str] of [...'0123456789FSM', '愛','∅','∞'].entries()){
   g.font=i===13?'bold 383px NSC':'425px DMS'
   g.fillText(str,(i%4+.5)*512,((i>>2)+.50)*512+13)
  }
})
const lines=['喂，听得见吗？','听得见。还有海浪。','那我把海寄给你。','喂？','你还在吗？','我还听得见海。','收到','love']
makePlate('dialogue',2304,2048,(g,w,h)=>{
 for(let [n,str] of lines.entries()){
  g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle'
  g.font=n===7?'222px DMI':'600 158px NSC'
  g.letterSpacing=n===7?'1px':'18px'
  g.fillText(str,w*.5,n*256+119)
 }
})
makePlate('receiver',2048,1024,(g,w,h)=>{
 g.scale(2,2)
 g.fillStyle='#fff';g.lineJoin='round';g.lineCap='round'
 let d='M 76 298 Q 45 264 74 214 C 188 2 832 5 949 213 Q 981 263 950 298 L 790 271 Q 724 186 650 189 C 585 186 433 186 374 189 Q 279 195 235 271 Z'
 g.fill(new Path2D(d))
 function mouth(){
   g.fill(new Path2D('M 28 343 L 70 250 Q 120 212 213 228 Q 259 243 269 296 L 275 377 Q 248 438 129 427 Q 29 416 28 343 Z'))
   g.globalCompositeOperation='destination-out'
   g.fill(new Path2D('M 31 355 C 66 299 239 305 273 390 Q 242 430 153 417 Q 59 405 31 355 Z'))
   g.lineWidth=5;g.strokeStyle='#fff'
   g.stroke(new Path2D('M 54 277 Q 125 212 256 279'))
   g.globalCompositeOperation='source-over'
   g.beginPath();g.ellipse(151,372,95,26,.171,0,Math.PI*2);g.fill()
   for(let i=-3;i<=3;i++){
    g.globalCompositeOperation='destination-out'
    for(let j=-1;j<=1;j++){
      g.beginPath();g.ellipse(151+i*17,372+j*11+i*2.9,5,2.4,.32,0,Math.PI*2);g.fill()
    }
   }
   g.globalCompositeOperation='source-over'
 }
 mouth();g.save();g.translate(1024,0);g.scale(-1,1);mouth();g.restore()
 g.globalCompositeOperation='destination-out';g.lineWidth=6;g.strokeStyle='#fff'
 g.stroke(new Path2D('M 131 183 C 274 54 774 49 885 183'))
})
makePlate('post',1024,1024,(g,w,h)=>{
 g.translate(512,512);g.strokeStyle=g.fillStyle='#fff'
 function circle(r,l){g.lineWidth=l;g.beginPath();g.arc(0,0,r,0,Math.PI*2);g.stroke()}
 circle(461,18);circle(433,5);circle(309,7);g.textAlign='center';g.textBaseline='middle'
 g.font='bold 240px NSC';g.fillText('收到',0,-22)
 g.lineWidth=8
 for(let j=0;j<2;j++){g.beginPath();g.moveTo(-226,-155+j*298);g.lineTo(226,-155+j*298);g.stroke()}
 for(let side of [-1,1]){
   let str=side<0?'海的另一端':'OCEAN  MAIL'
   g.font=side<0?'bold 74px NSC':'86px GRO'
   let a=side<0?.414:.225
   for(let [j,l] of Array.from(str).entries()){
     g.save();g.rotate(-side*(j-(str.length-1)*.5)*a);g.fillText(l,0,side*371);g.restore()
   }
 }
 for(let side of [-1,1]){g.beginPath();g.arc(373*side,0,18,0,Math.PI*2);g.fill()}
})
