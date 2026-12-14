import fs from 'node:fs'
import {createHash} from 'node:crypto'
import assert from 'node:assert/strict'
import {init} from './runtime.mjs'
import {sections,SHOTS,DUR,TOTAL} from './timeline.js'
import {artNames,groupFiles} from './config.js'
const {frame}=await init(3840)
assert.equal(groupFiles.length,sections.length-1)
assert.equal(SHOTS[0].t0,0)
assert.equal(SHOTS.at(-1).t1,DUR)
assert.equal(TOTAL,sections.at(-1))
for (let i=0;i<groupFiles.length;i++){
 for(const name of artNames[i])assert.ok(fs.existsSync('art/'+name+'.png'))
 const meta=JSON.parse(fs.readFileSync('qa/hash/'+i+'.json'))
 assert.equal(meta.first,sections[i])
 assert.equal(meta.count,sections[i+1]-sections[i])
 assert.deepEqual(meta.before,meta.after)
 for(let j=0;j<meta.checks.length;j++){
    let f=meta.checks[j]
    let got=createHash('sha256').update(frame(f).data()).digest('hex')
    assert.equal(got,meta.before[j],groupFiles[i]+': image mismatch at '+f)
 }
 console.log(groupFiles[i],meta.checks.length,'frame hashes match')
}
console.log('OK',SHOTS.length,'shots',TOTAL,'frames',DUR,'seconds')
