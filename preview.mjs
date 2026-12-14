// Deterministic sample frames. No video encoder or audio source required.
import {mkdirSync,writeFileSync} from 'node:fs'
import {init} from './runtime.mjs'
import {init as initDuet} from './duet/runtime.mjs'
import {sections} from './timeline.js'
for (const [dir,setup] of [['astra',init],['duet',initDuet]]) {
  const out = 'out/preview/'+dir
  mkdirSync(out,{recursive:true})
  const renderer = await setup(960,null,true)
  for (const [i,start] of sections.slice(0,-1).entries()) {
    const f = Math.floor((start+sections[i+1])/2)
    const image = renderer.frame(f)
    writeFileSync(out+'/'+String(i+1).padStart(2,'0')+'-'+f+'.png',image.toBuffer('image/png'))
  }
  console.log(dir,sections.length-1,'preview images')
}
