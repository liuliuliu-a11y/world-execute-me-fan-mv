import {init} from './runtime.mjs'
import {sections} from './timeline.js'
import {createHash} from 'node:crypto'
import {once} from 'node:events'
import {spawn,execFileSync} from 'node:child_process'
import fs from 'node:fs'
import path from 'node:path'
import {fileURLToPath} from 'node:url'
const home=fileURLToPath(import.meta.url)
export async function renderOne(first,count,width,out,encoder='nvenc'){
 let {frame}=await init(width,sections.findLastIndex(y=>y<=first),true)
 let proc=spawn('ffmpeg',['-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgba','-video_size',width+'x'+width*9/16,'-framerate','60','-i','pipe:0','-an','-filter_threads','2','-vf','scale=out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-g','120',...(encoder==='nvenc'?['-c:v','h264_nvenc','-preset','p5','-rc','vbr','-cq',width===3840?'18':'15','-b:v','0','-spatial-aq','1','-aq-strength','5','-bf','3']:['-c:v','libx264','-threads','4','-preset','veryfast','-crf',width===3840?'15':'14']),out],{stdio:['pipe','ignore','inherit'],windowsHide:true})
 let closed=once(proc,'close');let tic=Date.now()
 for(let i=0;i<count;i++){
   let canvas=frame(first+i)
   if(!proc.stdin.write(canvas.data()))await once(proc.stdin,'drain')
 }
 proc.stdin.end();let [code]=await closed
 if(code!==0)throw Error('encode '+code)
 console.log(first+'..'+(first+count-1)+'   '+((Date.now()-tic)/1000).toFixed(2)+'s   '+(count*1000/(Date.now()-tic)).toFixed(1)+' fps')
}
export async function test(first,count,width){
 let j=sections.findLastIndex(y=>y<=first)
 let {frame}=await init(width,j,true)
 let checks=[0,.23,.47,.61,.81,.9999].map(q=>first+Math.floor(count*q))
 let hash=f=>createHash('sha256').update(frame(f).data()).digest('hex')
 let before=checks.map(hash),after=checks.slice().reverse().map(hash).reverse()
 if(before.join(',')!==after.join(','))throw Error('nondeterministic: '+j)
 fs.mkdirSync('qa/hash',{recursive:true})
 fs.writeFileSync('qa/hash/'+j+'.json',JSON.stringify({first,count,width,checks,before,after}))
 console.log('deterministic',j,checks.length)
}
export async function parallel(first,count,width,file,workers=5){
 let dir=path.resolve('tmp','parts-'+first+'-'+process.pid)
 fs.mkdirSync(dir,{recursive:true})
 let cuts=Array.from({length:workers+1},(_,i)=>first+Math.round(count*i/workers))
 let files=cuts.slice(1).map((_,i)=>dir+'/'+i+'.mp4')
 let promises=files.map(async (file,i)=>{
 let proc=spawn(process.execPath,[home,'single',String(cuts[i]),String(cuts[i+1]-cuts[i]),String(width),file,process.env.ENC||'nvenc'],{stdio:'inherit',windowsHide:true})
 let [code]=await once(proc,'close')
 if(code)throw Error('worker '+code)
 })
 await Promise.all(promises)
 fs.writeFileSync(dir+'/list.txt',files.map((_,i)=>'file '+i+'.mp4').join('\n'))
 execFileSync('ffmpeg',['-loglevel','error','-y','-f','concat','-safe','1','-i',dir+'/list.txt','-c','copy','-video_track_timescale','60000',file],{windowsHide:true})
}
const [,,mode,start,n,width,out,enc]=process.argv
if(process.argv[1]===home){
 if(mode==='test')await test(+start,+n,+width)
 if(mode==='single')await renderOne(+start,+n,+width,out,enc)
 if(mode==='batch')await parallel(+start,+n,+width,out,+(enc||5))
}
