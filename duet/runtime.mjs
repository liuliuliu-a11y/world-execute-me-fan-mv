import {createCanvas,GlobalFonts,loadImage,Path2D} from '@napi-rs/canvas'
import fs from 'node:fs'
import path from 'node:path'
import {fileURLToPath} from 'node:url'
import {setup,begin,texture} from './press.js'
import {setArt} from './dragon.js'
import {compose} from './duet.js'
import {sections} from './timeline.js'
import {names,groupFiles,artNames} from './config.js'
globalThis.Path2D=Path2D
const root=path.dirname(fileURLToPath(import.meta.url))
export async function init(width=1920,chapter=null,preload=false){
 for(const n of names) if(!GlobalFonts.registerFromPath(path.join(root,'fonts',n+'.ttf'),n))throw Error('Missing font '+n)
 setup(JSON.parse(fs.readFileSync(path.join(root,'music/features.json'),'utf8')),createCanvas)
 const canvas=createCanvas(width,Math.round(width*9/16)),ctx=canvas.getContext('2d'),fxns={},imgs={}
 const groups=chapter===null?Object.keys(groupFiles).map(Number):[chapter]
 for(const j of groups){const src=groupFiles[j];if(!fs.existsSync(path.join(root,src))&&!preload)continue;fxns[j]=(await import('./'+src)).default}
 const art=[...new Set(groups.flatMap(i=>artNames[i]))]
 await Promise.all(art.map(async n=>{let f=path.join(root,'art',n+'.png');if(fs.existsSync(f)||preload)imgs[n]=await loadImage(f)}))
 setArt(imgs)
 function frame(f){
   let i=sections.findIndex(s=>s>f)-1
   if(!fxns[i])throw Error('group '+i+' unready, frame '+f)
   ctx.save();ctx.scale(canvas.width/1920,canvas.height/1080);ctx.imageSmoothingQuality='low';begin(ctx,f/60)
   compose(f,()=>fxns[i](f/60));texture(.68);ctx.restore()
   return canvas
 }
 return {frame,canvas}
}
