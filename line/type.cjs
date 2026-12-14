const { createCanvas,GlobalFonts }=require('@napi-rs/canvas')
const fs=require('fs')
for(const [name,alias] of [['Display','DMS'],['Slant','DMI'],['SongCN','NSC'],['Grotesk','GRO']]) {
 if(!GlobalFonts.registerFromPath('../fonts/'+name+'.ttf',alias)) throw new Error(name)
}
const motion=JSON.parse(fs.readFileSync('../duet/out/lyrics/timing.json','utf8'))
fs.mkdirSync('tmp/type',{recursive:true})
let info={}
const W=3840,H=320
function exportmask(canvas,name){
 let png=canvas.toBuffer('image/png')
 fs.writeFileSync('tmp/type/'+name+'.png',png)
}
function textline(g,{text,family,size,y,tracking,max=3410,color='#fff',bold=0,weight='normal'}){
 g.textAlign='left'
 g.textBaseline='alphabetic'
 g.fillStyle=g.strokeStyle=color
 g.letterSpacing=tracking+'px'
 g.lineJoin='round'
 let w
 do {
 g.font=weight+' '+size+'px '+family
 w=g.measureText(text).width
 if(w<=max)break
 size-=1
 } while(size>40)
 let x=.5*(W-w)
 if(bold){g.lineWidth=bold;g.strokeText(text,x,y)}
 g.fillText(text,x,y)
 return {x,w,size}
}
let index=0
for(let cue of motion.cues){
 const can=createCanvas(W,H),g=can.getContext('2d')
 let chant=cue.kind==='count',ex=cue.en.toLowerCase()==='execution'
 let text=cue.en
 if(chant)text=cue.spans.join('    ')
 const opt={text, family:'DMS',size:ex?108:91,y:122,tracking:ex?4.5:0.6}
 let en=textline(g,opt)
 let edges=[en.x],k=0
 for(let s of cue.spans){
   let a=text.indexOf(s,k)
   if(a<0){throw Error(cue.en+' '+s)}
   let end=a+s.length
   edges.push(en.x+g.measureText(text.slice(0,end)).width)
   k=end
 }
 let zh=textline(g,{text:cue.zh,family:'NSC',size:79,y:237,tracking:ex?15:4.5,weight:'600',bold:1.4})
 info[cue.n]={en,zh,edges:edges.map(x=>Math.round(x)/W)}
 exportmask(can,cue.n)
}
const card=createCanvas(W,850),t=card.getContext('2d')
let parts=[['world.execute(', 'DMS'],['me','DMI'],[');','DMS']]
let w=0
for(let p of parts){t.font='262px '+p[1];t.letterSpacing='-6px';p[2]=t.measureText(p[0]).width;w+=p[2]}
let x=(W-w)/2
for(let p of parts){
  t.fillStyle=p[1]=='DMI'?'#ffcea1':'#fff'
  t.font='262px '+p[1]
  t.fillText(p[0],x,p[1]=='DMI'?421:420)
  x+=p[2]
}
textline(t,{text:'Mili',family:'DMS',size:98,y:610,tracking:25})
exportmask(card,0)
fs.writeFileSync('tmp/type/measure.json',JSON.stringify(info))
console.log('English set in DMS at',Math.min(...Object.values(info).map(el=>el.en.size)),'px minimum.',Object.keys(info).length,'cues')
