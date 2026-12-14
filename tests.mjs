import fs from 'node:fs'
import assert from 'node:assert/strict'
import {cues,active} from './duet/lyrics.js'
import {sections,TOTAL,FPS} from './timeline.js'
import {TOTAL as second} from './duet/timeline.js'
assert.equal(TOTAL,12740)
assert.equal(FPS,60)
assert.equal(TOTAL,second)
assert.equal(sections[0],0)
assert.equal(sections.at(-1),TOTAL)
assert.equal(cues.length,59)
assert.equal(cues.flatMap(c=>c.marks).length,322)
for (const cue of cues) {
  assert.equal(cue.marks.length,cue.spans.length)
  assert.equal(active(cue.start),cue)
  assert.equal(active(cue.end-1),cue)
  assert.notEqual(active(cue.end),cue)
}
const curves=JSON.parse(fs.readFileSync('music/features.json','utf8'))
for(const key of ['low','mid','hi','rms']){
  assert.equal(curves[key].length,TOTAL)
  assert(curves[key].every(a=>a>=0&&a<=1))
}
for(const n of [0,1,2,3,4,5,6,7,8,9]){
  assert(sections[n]<sections[n+1])
}
console.log('OK · 12,740 frames · 59 cues · 322 accents · 4 envelopes')
