import {sections,DUR} from './timeline.js'
import fs from 'node:fs'
import path from 'node:path'
import {execFileSync,spawn} from 'node:child_process'
import {once} from 'node:events'
import {createHash} from 'node:crypto'
import './manifest.mjs'
const spec=JSON.parse(fs.readFileSync('chapters.json')),W=+spec.size.split('x')[0],dir=path.resolve('.showreel-cache')
fs.mkdirSync(dir,{recursive:true})
async function run(p,a){
 const proc=spawn(p,a,{stdio:'inherit',windowsHide:true})
 const [code]=await once(proc,'close')
 if(code!==0)throw Error('Exit '+code+': '+p+' '+a.join(' '))
}
function digest(inputs){
 let h=createHash('sha256')
 function push(key){if(fs.statSync(key).isDirectory())for(let x of fs.readdirSync(key).sort())push(key+'/'+x);else h.update(key).update(fs.readFileSync(key))}
 inputs.forEach(push);return h.digest('hex')
}
const verify=(f,n)=>{
 const [w,h,fr,nf]=execFileSync('ffprobe',['-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate,nb_read_packets','-count_packets','-of','csv=p=0',f],{encoding:'utf8',windowsHide:true}).trim().split(',')
 if(+w!==W||+h!==W*9/16||fr!=='60/1'||+nf!==n)throw Error([f,w,h,fr,nf,n].join('/'))
}
fs.mkdirSync('out',{recursive:true})
const args=process.argv.slice(2).map(Number)
const tic=Date.now()
for(let i=0;i<spec.chapters.length;i++){
 if(args.length&&!args.includes(i))continue
 const ch=spec.chapters[i],file=dir+'/'+ch.id+'.mp4',hash=digest(ch.inputs),count=sections[i+1]-sections[i]
 if(fs.existsSync(file)&&fs.existsSync(file+'.json')&&JSON.parse(fs.readFileSync(file+'.json')).hash===hash){
   verify(file,count);console.log('verified cache',ch.id);continue
 }
 let ts=Date.now()
 console.log('BEGIN',ch.id,new Date().toISOString())
 await run(process.execPath,['workers.mjs','test',String(sections[i]),String(count),String(W)])
 await run(process.execPath,['workers.mjs','batch',String(sections[i]),String(count),String(W),file+'.new.mp4',String(spec.render.workers)])
 verify(file+'.new.mp4',count)
 if(hash!==digest(ch.inputs))throw Error('Input changed during render: '+ch.id)
 fs.renameSync(file+'.new.mp4',file)
 fs.writeFileSync(file+'.json',JSON.stringify({hash,count,seconds:(Date.now()-ts)/1000,size:fs.statSync(file).size}))
 console.log('OK',ch.id,(Date.now()-ts)/1000)
}
if(!args.length){
 const list=dir+'/join.txt'
 fs.writeFileSync(list,spec.chapters.map(ch=>'file '+ch.id+'.mp4\nduration '+ch.duration.toFixed(9)).join('\n'))
 await run('ffmpeg',['-loglevel','error','-y','-f','concat','-safe','1','-i',list,'-i',spec.audio,'-map','0:v:0','-c:v','copy','-bsf:v','setts=pts=round(PTS/1000)*1000:dts=round(DTS/1000)*1000:duration=1000','-video_track_timescale','60000','-map','1:a:0','-c:a','copy','-map_metadata','-1','-metadata','title=world.execute(me);  |  ASTRA  ·  English + 中文','-metadata','artist=Mili','-metadata','comment=AI-generated visuals. Unofficial non-commercial fan MV. English lyrics by ear. Fan translation.','-movflags','+faststart','out/master.new.mp4'])
 verify('out/master.new.mp4',Math.round(DUR*60))
 fs.renameSync('out/master.new.mp4','out/master.mp4')
}
console.log('time',(Date.now()-tic)/1000)
