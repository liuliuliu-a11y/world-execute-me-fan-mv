// Standalone SRT tracks use the identical frame clock as the burned-in lyrics.
import fs from 'node:fs'
import assert from 'node:assert/strict'
import {cues,active} from './lyrics.js'
import {FPS,TOTAL,love} from './timeline.js'
import {createCanvas,GlobalFonts} from '@napi-rs/canvas'
const folder='./out/lyrics'
fs.mkdirSync(folder,{recursive:true})
fs.mkdirSync('qa',{recursive:true})
for (let fam of ['SongCN','Display']) assert(GlobalFonts.registerFromPath('fonts/'+fam+'.ttf',fam))
const c=createCanvas(1920,1080).getContext('2d')
const stamp=f=>{
 const ms=Math.round(f*1000/FPS), part=(n,k=2)=>String(Math.floor(n)).padStart(k,'0')
 return part(ms/3600000)+':'+part(ms/60000%60)+':'+part(ms/1000%60)+','+part(ms%1000,3)
}
const sets={EN:row=>row.en,ZH:row=>row.zh,'EN-ZH':row=>row.en+'\n'+row.zh}
for(const [tag,words] of Object.entries(sets)){
 const rows=cues.map((q,i)=>[i+1,stamp(q.start)+' --> '+stamp(q.end),words(q)].join('\n'))
 const content='\uFEFF'+(rows.join('\n\n')+'\n\n').replaceAll('\n','\r\n')
 let dest=folder+'/ASTRA-'+tag+'.srt'
 fs.writeFileSync(dest,content)
 const fromDisk=fs.readFileSync(dest,'utf8').trim().replaceAll('\r','').split('\n\n')
 assert.deepEqual(rows,fromDisk)
}
const lens=[]
for(const q of cues){
 assert(q.end>q.start && q.end<=TOTAL && q.start>=0 && q.en.length && q.zh.length)
 assert(active(q.start)===q&&active(q.end-1)===q)
 assert(q.marks.every((k,i)=>k>=q.start&&k<q.end&&(!i||k>q.marks[i-1])))
 c.font=(['loop','lastloop'].includes(q.kind)?53:48)+'px Display'
 const ew=c.measureText(q.en).width
 c.font='51px SongCN'
 const cw=c.measureText(q.zh).width
 assert(ew<=1480 && cw<=1498, 'excess length at '+q.n)
 lens.push({no:q.n,enter:stamp(q.start),exit:stamp(q.end),enWidth:Math.round(ew),zhWidth:Math.round(cw),beats:q.marks.length})
}
const hooks=cues.filter(q=>q.kind==='love')
assert.equal(hooks.length,4)
assert.equal(cues.filter(q=>q.kind==='loop').length,12)
for(let i=0;i<4;i++)assert.equal(hooks[i].marks.at(-1),Math.round(love[i][0]*FPS))
const gaps=cues.flatMap((q,i)=>i&&q.start-cues[i-1].end>15?[[stamp(cues[i-1].end),stamp(q.start)]]:[])
let meta={tracks:Object.keys(sets),rows:cues.length,phrases:lens.reduce((a,r)=>a+r.beats,0),maxWidth:Math.round(Math.max(...lens.map(r=>Math.max(r.zhWidth,r.enWidth)))),gaps,hookOnsets:hooks.map(q=>stamp(q.marks.at(-1)))}
console.log(meta)
fs.writeFileSync('qa/text-check.json',JSON.stringify({...meta,lens},null,2))
fs.writeFileSync('out/lyrics/timing.json',JSON.stringify({fps:FPS,frames:TOTAL,cues},null,2))
