from run_beats import onset,when,beat
from dataclasses import dataclass
from ion_score import ix
from script_ink import *
# Cue sheets. One grid step per quarter note. The edits use local energy peaks.
hot='ff695a';blue='65dfff';green='62f5bb';violet='c2a6ff';sun='ffb357';pink='ff8dbc'
@dataclass
class Shot:
 slug:str
 accent:str
 start:float
 click:int
 cut:int
 end:float
 body:list
 rows:list
 hint:tuple
 report:str
 grace:float=.19
 @property
 def tap(self):return hit(self.click)
 @property
 def drop(self):return hit(self.cut)
@lru_cache(None)
def hit(n):
 # Protect the edited cut frames when running with the synthetic pulse or a different master.
 if str(n) in edited_hits:
  return edited_hits[str(n)]
 return onset(n)[0]
edited_hits=json.loads(Path("hits.json").read_text(encoding="utf8"))
plan=[
 Shot('world',green,0.,11,15,ix[7],[
 'import { World, System } from "mili";',
 '',
 'const world = new World();',
 'const me = world.create();',
 'const you = world.create();',
 '',
 'function boot() {',
 '  System.power("on");',
 '  System.protect(me);',
 '  const parts = world.split(125);',
 '  me.assemble(parts);',
 '  world.start(me, you);',
 '}',
 'boot();'],
 [(7,-.24,1.78),(8,2.18,4.49),(9,4.76,6.89),(10,6.99,8.31),(11,8.39,9.29),(12,9.3,9.49),(13,9.53,9.94)],
 (8,'protect',['protect','power','process']),'Objects linked'),
 Shot('geometry',blue,ix[8],75,79,ix[14],[
 'import { sin, cos, PI } from "math";',
 '',
 'const canvas = world.screen;',
 'const you = world.get("you");',
 '',
 'function plot(me) {',
 '  let p = points(64);',
 '  p.dimensions = 3;',
 '  you.accept(p.axes);',
 '  const r = p.radius;',
 '  you.length = 2 * PI * r;',
 '  canvas.trace(sin, cos);',
 '}',
 'plot(me);'],
 [(6,62.96,64.91),(7,65.23,66.86),(8,66.98,68.63),(9,68.83,70.4),(10,70.6,72.22),(11,72.4,73.45),(12,73.5,73.66),(13,73.69,74.05)],
 (11,'trace',['translate','trace','transform']),'Geometry ready'),
 Shot('promise',sun,ix[26],144,147,ix[30],[
 'import { World } from "mili";',
 '',
 'const me = world.get("me");',
 'const you = world.get("you");',
 'const signal = you.pulse;',
 '',
 'function promise() {',
 '  if (me.canFeel(signal)) {',
 '    me.satisfy(you);',
 '    if (you.happy) {',
 '      world.execute(me);',
 '    }',
 '  }',
 '}',
 'promise();'],
 [(7,134.72,136.61),(8,136.75,138.43),(9,138.65,140.23),(10,140.34,141.93),(11,142.,142.22),(12,142.32,142.44),(13,142.49,142.61),(14,142.67,143.13)],
 (10,'execute',['emit','execute','exists']),'Promise resolved'),
 Shot('switch',violet,ix[40],202,206,ix[46],[
 'import { switchTo } from "world";',
 '',
 'const state = me.state;',
 'const clock = world.time;',
 'const role = me.role;',
 '',
 'async function change() {',
 '  state.from("F").to("M");',
 '  clock.from("AM").to("PM");',
 '  await me.follow(you);',
 '  role.from("S").to("M");',
 '  switchTo(role);',
 '}',
 'change();'],
 [(7,190.85,193.23),(8,193.47,195.97),(9,196.19,197.97),(10,198.1,199.49),(11,199.53,200.36),(12,200.37,200.55),(13,200.6,201.)],
 (9,'follow',['focus','follow','forget']),'State changed'),
 Shot('memory',hot,ix[58],264,267,ix[62],[
 'import { Memory } from "world";',
 '',
 'const memory = me.memory;',
 'const index = memory.find(you);',
 '',
 'function recover() {',
 '  const bits = memory.fragments;',
 '  if (bits.length > 0) {',
 '    memory.erase(bits);',
 '  }',
 '  return me.repair(me.heart);',
 '}',
 'recover();'],
 [(6,255.05,256.83),(7,257.07,258.39),(8,258.62,260.67),(9,260.82,261.),(10,261.07,262.43),(11,262.44,262.57),(12,262.62,263.06)],
 (8,'erase',['erase','export','extend']),'Memory cleared',.175),
 Shot('retry',hot,ix[-7],315,319,ix[71],[
 'import { Runtime } from "world";',
 '',
 'const runtime = new Runtime();',
 'const attempts = 12;',
 '',
 'async function retry() {',
 '  await runtime.restore(me);',
 '  const you = world.find("you");',
 '  if (you == null) {',
 '    for (let i = 0; i < 12; i++) {',
 '      world.execute(me);',
 '    }',
 '  }',
 '}',
 'retry();'],
 [(6,304.12,306.09),(7,306.29,308.07),(8,308.4,309.64),(9,309.96,311.97),(10,312.07,313.29),(11,313.36,313.51),(12,313.55,313.67),(13,313.69,313.8),(14,313.83,314.22)],
 (6,'restore',['render','reset','restore']),'12 calls queued'),
 Shot('love',pink,ix[83],395,399,ix[88],[
 'import { sin, cos } from "math";',
 '',
 'const t = world.time;',
 'const canvas = world.screen;',
 'const ask = you.question;',
 '',
 'function love(t) {',
 '  me.learn(ask);',
 '  let x = 16 * sin(t) ** 3;',
 '  let y = 13 * cos(t)',
 '        - 5 * cos(2*t)',
 '        - 2 * cos(3*t)',
 '        - cos(4*t);',
 '  return [x, y];',
 '}',
 'canvas.plot(love);'],
 [(7,382.96,384.42),(8,384.62,386.86),(9,387.05,388.58),(10,388.68,389.81),(11,389.91,391.),(12,391.12,392.43),(13,392.52,393.25),(14,393.29,393.41),(15,393.44,394.14)],
 (7,'learn',['leave','learn','length']),'Function ready'),
 Shot('end',green,ix[-11],442,445,ix[-13],[
 'import { World } from "mili";',
 '',
 'const me = world.get("me");',
 'const you = world.get("you");',
 '',
 'world.free(you);',
 'me.lock("love");',
 '',
 'world.execute(me);'],
 [(8,432.11,440.98)],
 None,'Exit 0',.18)]
def schedule():
 import json
 result=[]
 for s in plan:
  assert s.start<s.tap<s.drop<s.end
  ticks=[(i,round(when(a),3),round(when(b),3)) for i,a,b in s.rows]
  print(s.slug,round(s.start,3),round(s.tap,3),round(s.drop,3),round(s.end,3),round(s.tap-when(s.rows[-1][2]),3))
  result.append(dict(name=s.slug,start=s.start,click=s.tap,cut=s.drop,exit=s.end,clickFrame=round(s.tap*60),cutFrame=round(s.drop*60),transients=[round(onset(k)[1],3) for k in (s.click,s.cut)],keystrokes=ticks))
 Path('tmp/live-schedule.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':schedule()
