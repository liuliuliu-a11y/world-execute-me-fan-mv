// All times use the 60 fps picture clock. Only timing data ships with the project.
import fs from 'node:fs'
const read = name => JSON.parse(fs.readFileSync(new URL(name,import.meta.url),'utf8').replace(/^\uFEFF/,''))
const grid = read('./phrasing.json')
const custom = './words.local.json'
const hasLocal = fs.existsSync(new URL(custom,import.meta.url))
const rows = hasLocal ? read(custom) : null
if (hasLocal && (!Array.isArray(rows) || rows.length!==grid.length)) throw Error('Expected 59 entries in words.local.json')
export const cues = grid.map((row, i) => {
  const {n,start,end,marks} = row
  if (n!==i+1 || start<0 || end>12740 || start>=end || marks[0]!==start ||
      marks.some((m,j)=>!Number.isInteger(m)||m>=end||(j>0&&m<=marks[j-1])) ||
      (i>0 && grid[i-1].end>start)) throw Error('Invalid frame or phrase order at '+n)
  const demo = {spans:marks.map((m,j)=>j===0?'Cue '+String(n).padStart(2,'0'):String(j+1)), zh:'节拍示例　'+n}
  const {spans,zh} = hasLocal ? rows[i] : demo
  if (!Array.isArray(spans) || spans.length!==marks.length || !spans.every(s=>typeof s==='string'&&s.trim()&&!/[\r\n]/.test(s)) ||
      typeof zh!=='string'||!zh.trim()||/[\r\n]/.test(zh)) throw Error('Check cue '+n+' (expected '+marks.length+' groups and one Chinese line)')
  return {...row,spans,zh,en:spans.join(' ')}
})
export const active = frame => cues.find(q=>q.start<=frame && q.end>frame)
