import {sections,DUR} from './timeline.js'
import {groupFiles,artNames} from './config.js'
import fs from 'node:fs'
const chapters=groupFiles.map((f,i)=>({
 id:'c'+String(i+1).padStart(2,'0')+'-'+f.slice(0,-3),project:'.',start:sections[i]/60,duration:(sections[i+1]-sections[i])/60,
 inputs:['manifest.mjs','timeline.js','press.js','instruments.js','dragon.js','config.js','runtime.mjs','workers.mjs','duet.js','lyrics.js','phrasing.json','out/lyrics/timing.json','package-lock.json','fonts','music/features.json',f,...artNames[i].map(n=>'art/'+n+'.png'),...([2,7].includes(i)?['feedback.js']:[]),...(i===3?['specimens.js']:[]),...([8,9].includes(i)?['memory.js']:[])]
}))
fs.writeFileSync('chapters.json',JSON.stringify({version:1,duration:DUR,chapters,size:'3840x2160',fps:60,audio:'../music/local.m4a',render:{workers:5}},null,2))
