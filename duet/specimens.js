// Three original linocut plates. Everything is drawn in local coordinates.
// The little path alphabet keeps the same curves in browsers and node canvas.
const K='#100e26', S='#342857', A='#50e3d3', W='#fff4df', G='#ffcd72';
const PI=Math.PI, TAU=2*PI, {sin,cos}=Math;
const mix=(a,b,t)=>a+(b-a)*t;
const sat=x=>Math.max(0,Math.min(1,x));
const cache=new Map();
function trace(c,d){
  let p=cache.get(d);
  if(!p){
    p=d.match(/[MLQCZ]|-?(?:\d*\.)?\d+/g).map(a=>+a===+a?+a:a);
    cache.set(d,p);
  }
  c.beginPath();
  for(let i=0;i<p.length;){
    switch(p[i++]){
      case 'M': c.moveTo(p[i++],p[i++]); break;
      case 'L': c.lineTo(p[i++],p[i++]); break;
      case 'Q': c.quadraticCurveTo(p[i++],p[i++],p[i++],p[i++]); break;
      case 'C': c.bezierCurveTo(p[i++],p[i++],p[i++],p[i++],p[i++],p[i++]); break;
      case 'Z': c.closePath(); break;
    }
  }
}
function paint(c,f,s,w=2){
  if(f){c.fillStyle=f;c.fill()}
  if(s){c.strokeStyle=s;c.lineWidth=w;c.stroke()}
}
function path(c,d,f,s,w){trace(c,d);paint(c,f,s,w)}
function cut(c,d){trace(c,d);c.clip()}
function oval(c,x,y,r,h,angle,f,s,w){
  c.beginPath();c.ellipse(x,y,r,h,angle,0,TAU);paint(c,f,s,w)
}
function dot(c,x,y,r,f,s,w){c.beginPath();c.arc(x,y,r,0,TAU);paint(c,f,s,w)}
function star(c,x,y,r,f,s,w,h=r*1.28){
  const a=r*.16,b=h*.16;
  c.beginPath();c.moveTo(x,y-h);
  c.quadraticCurveTo(x+a,y-b,x+r,y);
  c.quadraticCurveTo(x+a,y+b,x,y+h);
  c.quadraticCurveTo(x-a,y+b,x-r,y);
  c.quadraticCurveTo(x-a,y-b,x,y-h);
  c.closePath();paint(c,f,s,w)
}
function line(c,x,y,u,v,s,w=1.7){
  c.beginPath();c.moveTo(x,y);c.lineTo(u,v);paint(c,null,s,w)
}
function turn(c,x,y,a=0,sx=1,sy=sx){
  c.save();c.translate(x,y);if(a)c.rotate(a);if(sx!==1||sy!==1)c.scale(sx,sy)
}
// Interpolated bundles of curved cuts mimic a multi-tooth gouge.
function hatch(c,a,b,n,s,w=1.6){
  c.beginPath();
  for(let i=0;i<n;i++){
    const t=i/(n-1);
    c.moveTo(mix(a[0],b[0],t),mix(a[1],b[1],t));
    c.bezierCurveTo(mix(a[2],b[2],t),mix(a[3],b[3],t),mix(a[4],b[4],t),
      mix(a[5],b[5],t),mix(a[6],b[6],t),mix(a[7],b[7],t))
  }
  paint(c,null,s,w)
}
function stipple(c,x,y,a,rx,ry,space,r,col){
  turn(c,x,y,a);c.beginPath();
  const m=Math.floor(rx/space),n=Math.floor(ry/space);
  for(let j=-n;j<=n;j++)for(let i=-m;i<=m;i++){
    const u=(i+(j&1)*.5)*space,v=j*space;
    const f=1-u*u/(rx*rx)-v*v/(ry*ry);
    if(f<.05)continue;
    const size=r*(.28+.72*f);
    c.moveTo(u+size,v);c.arc(u,v,size,0,TAU)
  }
  paint(c,col);c.restore()
}
function die(c,d,f,edge=W){
  trace(c,d);paint(c,null,K,12);paint(c,f,edge,4.4)
}
function spark(c,x,y,r,t,p=0){
  star(c,x,y,r*(.88+.12*sin(5*t+p)),G,K,2.8);
  dot(c,x,y,r*.16,W)
}

// I. Solanum melongena. The upper half slips beneath the longitudinal cut.
const violet='#6a5199', plum='#342750', lilac='#caa6e5';
const egg='M-14 -304 C88 -304 111 -212 126 -115 C136 -49 204 36 208 147 C212 287 132 385 9 396 C-139 414 -252 309 -244 171 C-239 76 -179 22 -143 -56 C-106 -140 -166 -282 -14 -304 Z';
const cap='M-7 -281 C-11 -324 -39 -364 -66 -385 Q-60 -400 -37 -405 C13 -369 25 -324 25 -286 C75 -278 132 -235 147 -147 C126 -179 102 -199 73 -199 Q99 -159 70 -91 Q61 -177 3 -189 C-21 -149 -59 -148 -82 -100 Q-88 -160 -66 -199 Q-120 -176 -150 -147 Q-137 -241 -74 -265 Q-47 -280 -7 -281 Z';
function eggCap(c,t,ghost){
  if(ghost){
    path(c,cap,K,A,3);
    path(c,'M-60 -395 Q-6 -352 7 -269 M-129 -179 Q-68 -247 3 -247 Q101 -244 133 -173 M-69 -137 Q-57 -205 -5 -228 Q66 -207 72 -132',null,S,3)
  }else{
    die(c,cap,S,A);
    path(c,'M-57 -385 Q-51 -394 -38 -399 Q8 -360 14 -291 Q-6 -350 -57 -385 M-139 -164 Q-90 -253 -4 -268 C-61 -266 -119 -242 -139 -164 M-73 -122 Q-83 -213 -9 -249 Q-52 -205 -73 -122 M22 -241 Q94 -217 74 -122 Q69 -201 22 -241 M43 -262 Q120 -237 137 -171 Q104 -229 43 -262',A);
    path(c,'M-56 -386 L-35 -395 M-100 -209 Q-41 -256 5 -254 Q87 -244 125 -183 M-61 -154 Q-39 -221 2 -228 Q48 -210 65 -169',null,W,2);
    path(c,'M-32 -376 Q4 -339 8 -280 M-122 -195 Q-79 -246 -41 -249 M-70 -152 Q-67 -204 -30 -227 M42 -222 Q65 -207 75 -169',null,K,2.8)
  }
  spark(c,3,-245,31,t)
}
function aubergine(c,t,ghost){
  if(ghost){
    path(c,egg,K,lilac,3.4);
    path(c,'M-101 -175 C-96 -7 -209 16 -213 168 Q-222 320 -73 362 M64 -190 C104 -19 174 20 177 155 Q181 259 114 323',null,S,3.6);
    eggCap(c,t,true);return
  }
  die(c,egg,plum,lilac);
  c.save();cut(c,egg);
  path(c,'M-46 -279 C61 -262 33 -146 86 -40 C159 103 156 281 14 347 C-108 404 -236 302 -220 147 C-211 56 -148 18 -129 -64 C-113 -131 -145 -279 -46 -279',violet);
  path(c,'M-50 -250 C-78 -141 -72 -72 -133 23 C-220 156 -204 296 -81 356 C-193 327 -248 218 -210 104 C-182 20 -128 -12 -123 -120 Q-118 -233 -50 -250',lilac);
  path(c,'M-72 -210 C-104 -111 -76 -75 -161 59 Q-101 0 -76 -98 Q-40 -210 -72 -210 M-181 91 Q-242 202 -158 297 Q-199 227 -181 91',W);
  path(c,'M-32 -181 Q-44 -45 -117 55 Q-63 20 -26 -95 M-157 119 Q-190 222 -117 293 Q-170 217 -137 104',lilac);
  path(c,'M81 -162 C101 -20 229 76 173 241 C210 69 94 0 81 -162 M145 115 Q195 292 2 372 Q157 326 163 166',lilac);
  path(c,'M25 -153 C39 -17 137 117 73 255 Q173 122 25 -153 M-206 276 Q-95 474 132 312 Q-36 462 -206 276',plum);
  hatch(c,[-35,-169,-38,0,-166,42,-160,165],[0,-64,-28,24,-109,90,-118,182],9,plum,1.7);
  hatch(c,[47,-198,72,-43,210,123,83,288],[86,-186,112,-29,269,104,145,307],11,K,2.35);
  hatch(c,[-181,289,-118,367,51,393,134,250],[-69,313,38,352,117,276,116,165],12,plum,2);
  hatch(c,[-205,93,-253,193,-207,297,-131,338],[-175,102,-216,243,-159,313,-94,342],7,violet,2);
  hatch(c,[-87,-201,-98,-116,-86,-67,-147,21],[-59,-200,-71,-126,-77,-78,-123,5],5,violet,1.4);
  stipple(c,-59,239,.47,109,49,10,2.6,lilac);
  stipple(c,23,34,1.24,104,34,10,2.1,lilac);
  path(c,'M-83 20 L-29 69 L75 101 L51 188 L-32 147 L-29 69',null,lilac,1.8);
  dot(c,-83,20,4,W);dot(c,75,101,4,W);dot(c,-32,147,6,W);
  spark(c,-29,69,20,t,1);star(c,51,188,11,W);
  c.restore();eggCap(c,t,false)
}
function eggSeed(c,x,y,a,size){
  turn(c,x,y,a,size);
  path(c,'M0 -13 C8 -6 11 6 5 11 Q0 14 -5 11 C-12 6 -7 -6 0 -13 Z',G,plum,2.1);
  path(c,'M-2 -6 Q-7 3 -3 8',null,W,2.1);
  c.restore()
}
function eggFlesh(c,t,ghost){
  if(ghost){
    path(c,egg,K,W,3.3);
    turn(c,0,4,0,.89,.92);path(c,egg,null,lilac,2.2);c.restore()
  }else{
    die(c,egg,violet,lilac);
    turn(c,0,4,0,.92,.94);path(c,egg,W,plum,4.5);c.restore();
    turn(c,0,5,0,.87,.9);path(c,egg,null,G,4.2);c.restore();
    turn(c,0,5,0,.83,.87);path(c,egg,null,plum,1.7);c.restore();
    path(c,'M-12 -241 Q10 -101 -16 -3 Q-76 142 -15 313 Q-99 221 -57 69 C-34 -10 -6 -37 -12 -241',G);
    hatch(c,[-48,-229,-102,-125,-44,-58,-135,58],[-11,-181,-38,-47,-8,-70,-107,90],10,'#c88252',1.5);
    hatch(c,[18,-222,13,-79,67,-38,101,16],[44,-208,67,-135,78,-70,144,58],8,'#c88252',1.6);
    hatch(c,[-182,202,-152,322,-64,347,4,340],[-142,240,-73,307,18,352,115,295],8,'#c88252',1.7);
    stipple(c,102,30,.96,107,32,10,2.1,G);
    stipple(c,-128,232,.94,88,37,10,2.2,G)
  }
  for(let j=0;j<2;j++){
    turn(c,j?-58:14,j?161:175,j?.05:.09,j?-.85:.94,j?.93:.96);
    const pod='M-22 92 C-44 13 -64 -172 49 -148 C158 -125 188 60 99 116 C37 157 -1 132 -22 92 Z';
    path(c,pod,ghost?null:'#ffd984',ghost?S:plum,3.2);
    path(c,'M-13 84 C-38 12 -58 -139 45 -132 C123 -125 165 15 93 94 Q35 143 -13 84 Z',ghost?null:W,ghost?A:'#bd6d45',2);
    path(c,'M20 -27 C22 -70 54 -71 64 -9 C74 46 37 55 33 16 C31 5 38 -4 45 7',null,ghost?S:'#cf804c',3.2);
    if(!ghost){
      for(let i=0;i<21;i++){
        const a=-PI*.92+i*.26;
        eggSeed(c,44+61*cos(a)+13*sin(a),-13+103*sin(a),a-1.43,.71+.16*sin(i*9))
      }
      for(let i=0;i<12;i++){
        const a=-2.62+i*.45;
        eggSeed(c,45+36*cos(a)+10*sin(a),-7+69*sin(a),a+1.54,.68)
      }
    }
    c.restore()
  }
  path(c,'M-34 -243 Q-10 -150 -36 -29 Q-13 -67 9 -105',null,ghost?A:plum,2.8);
  spark(c,-22,-137,19,t,3)
}
function eggPlate(c,t,o,ghost){
  turn(c,554-150*o,394+4*o,.74-.28*o+.016*sin(t*2),1.015-.11*o);
  aubergine(c,t,ghost);
  c.restore();
  if(o>.001){
    turn(c,554+98*o,395+10*o,.74+.04*o+.014*sin(t*2+.3),(.99-.01*o)*o,.94+.045*o);
    eggFlesh(c,t,ghost);c.restore()
  }
}

// II. A five-loculed tomato. A transverse slice swings down into view.
const ox='#6e2135', red='#ee4839', rose='#ff8760', wine='#ae2933', straw='#ffe09b';
const tomato='M-22 -224 C-99 -259 -213 -246 -256 -184 C-317 -158 -361 -51 -328 59 C-305 151 -242 223 -155 239 C-88 287 -17 266 32 276 C108 282 154 255 175 234 C262 217 322 134 326 63 C360 -47 309 -162 233 -191 C160 -257 45 -261 -22 -224 Z';
const calyx='M-42 -216 C-56 -258 -29 -346 49 -380 L63 -359 Q-12 -319 -15 -231 C57 -288 120 -247 245 -257 Q150 -239 88 -200 Q202 -207 226 -96 C197 -161 103 -131 22 -167 Q77 -103 27 -51 Q50 -109 -37 -142 C-105 -108 -160 -148 -239 -91 Q-223 -169 -111 -189 Q-193 -230 -272 -189 Q-221 -262 -117 -238 L-162 -286 Q-88 -278 -42 -216 Z';
function tomatoCap(c,t,ghost){
  if(ghost)path(c,calyx,K,A,3);
  else{
    die(c,calyx,S,A);
    path(c,'M-38 -244 Q-45 -322 45 -374 L50 -364 Q-18 -324 -38 -244 M-255 -204 Q-199 -238 -71 -205 Q-178 -262 -255 -204 M-215 -115 Q-143 -176 -54 -166 Q-186 -181 -215 -115 M6 -216 Q62 -256 200 -251 Q81 -227 6 -216 M8 -200 Q146 -220 205 -132 C146 -195 67 -168 8 -200 M-11 -173 Q56 -134 36 -83 Q40 -128 -11 -173 M-51 -221 L-139 -275 Q-72 -259 -51 -221',A);
    path(c,'M48 -376 L59 -361 M-28 -305 Q-43 -272 -27 -229 M-239 -213 Q-166 -250 -61 -206 M12 -187 Q155 -194 202 -139 M22 -215 Q67 -242 160 -244 M-206 -126 Q-161 -168 -74 -167',null,W,2.3)
  }
  path(c,'M-171 -146 Q-89 -173 -30 -190 L-103 -244 M169 -236 Q75 -220 -30 -190 Q152 -171 183 -155 M-29 -191 Q23 -150 31 -116',null,ghost?S:K,3.6);
  spark(c,-30,-192,33,t,1)
}
function wholeTomato(c,t,ghost){
  if(ghost){
    path(c,tomato,K,rose,3.4);
    path(c,'M-121 -206 C-317 -162 -311 121 -174 211 M-52 -129 C-157 3 -131 201 -36 244 M102 -167 Q336 -96 214 188',null,S,3);
    tomatoCap(c,t,true);return
  }
  die(c,tomato,ox,rose);
  c.save();cut(c,tomato);
  path(c,'M-321 52 C-393 -303 289 -384 326 -51 C354 115 204 214 83 229 C-116 262 -290 180 -321 52',red);
  path(c,'M-148 -213 C-301 -170 -358 115 -157 230 C-297 74 -211 -124 -72 -185 M-58 -161 C-141 -87 -191 128 -65 233 C-157 104 -92 -61 -15 -152 M74 -200 C254 -178 364 36 181 199 C291 41 221 -145 53 -160 M19 -158 C149 -68 149 132 66 216 Q194 11 57 -145',wine);
  path(c,'M-128 -175 Q-270 -95 -245 79 Q-225 -50 -128 -107 M-42 -125 C-138 -52 -161 148 -59 190 C-133 110 -93 -8 -42 -125 M5 -109 Q122 -37 73 164 Q153 -14 5 -109 M205 -159 Q324 -75 296 35 Q314 -91 205 -159 M-270 -135 Q-330 -88 -318 25 Q-295 -97 -270 -135',rose);
  path(c,'M-56 -93 Q-123 -23 -107 63 Q-96 -34 -52 -61 M-170 -90 Q-228 -50 -229 24 Q-216 -16 -168 -40 M-285 -117 Q-315 -84 -317 -26 Q-305 -79 -285 -117 M38 -72 Q96 -20 96 55 Q94 -41 38 -72',W);
  path(c,'M-312 83 Q-271 222 -159 229 C-133 246 -86 259 -53 253 Q-237 207 -312 83 M-23 263 Q145 283 174 204 Q295 166 313 58 C255 223 66 189 -23 263',rose);
  path(c,'M-225 -191 Q-348 -15 -210 169 M-78 -165 Q-254 -81 -189 116 M-49 -118 Q-171 71 -48 224 M31 -142 Q204 -36 112 163 M178 -152 Q338 -29 238 141',null,ox,3.4);
  hatch(c,[-284,5,-278,143,-202,209,-113,229],[-317,70,-269,213,-200,211,-92,246],9,ox,2.4);
  hatch(c,[-172,61,-163,169,-117,211,-66,228],[-207,16,-223,156,-158,203,-90,238],8,ox,2);
  hatch(c,[-85,152,-16,245,108,230,154,71],[-36,253,97,269,189,191,197,40],14,ox,2.3);
  hatch(c,[212,128,241,75,269,-37,196,-116],[158,204,247,174,338,-35,226,-142],10,ox,2.1);
  hatch(c,[213,199,282,144,325,49,307,-57],[247,188,303,165,342,62,319,-50],6,rose,1.9);
  stipple(c,183,-37,1.29,116,43,10,2.6,rose);
  stipple(c,3,145,.23,77,37,9,2.4,wine);
  stipple(c,-179,5,1.87,90,29,10,2.3,rose);
  path(c,'M-68 55 L-10 97 L62 45 L-5 7 L-10 97',null,rose,2.6);
  dot(c,-10,97,5,G);dot(c,62,45,4,W);dot(c,-68,55,4,W);spark(c,-5,7,18,t,.3);
  c.restore();tomatoCap(c,t,false)
}
const slice='M-6 -294 C111 -311 231 -252 270 -139 C327 -46 301 82 246 165 C191 257 93 294 -7 298 C-133 302 -226 234 -265 146 C-326 56 -308 -82 -255 -154 Q-176 -302 -6 -294 Z';
const chamber='M-7 -69 C-55 -91 -124 -153 -120 -202 C-114 -262 -20 -260 15 -258 C81 -254 137 -222 115 -180 C89 -131 35 -64 -7 -69 Z';
function tomatoSeed(c,x,y,a,size){
  turn(c,x,y,a,size);
  path(c,'M0 17 Q-17 -10 -2 -15 C11 -19 15 -3 0 17 Z',G,ox,2.4);
  path(c,'M-3 4 Q-8 -6 -2 -9',null,W,3.6);
  c.restore()
}
function tomatoFlesh(c,t,ghost){
  if(ghost)path(c,slice,K,W,3.4);
  else die(c,slice,wine,rose);
  turn(c,0,0,0,.953);
  path(c,slice,ghost?null:red,ghost?rose:straw,ghost?2:6.3);c.restore();
  if(!ghost){
    c.save();cut(c,slice);
    for(let i=0;i<155;i++){
      let a=i*TAU/155,r=264+5*sin(5*a+1.6);
      line(c,r*cos(a),r*sin(a),277*cos(a-.021),277*sin(a-.021),rose,1.7+(i%4)*.4)
    }
    c.restore();
    dot(c,0,0,81,rose)
    for(let j=0;j<5;j++){
      turn(c,0,0,j*TAU/5-.19);
      hatch(c,[9,-22,40,-65,87,-121,116,-165],[23,-22,65,-39,97,-100,149,-156],6,wine,2.1);
      stipple(c,127,-173,.62,19,69,7,2.4,straw);c.restore()
    }
  }
  for(let j=0;j<5;j++){
    turn(c,0,0,j*TAU/5-.19,1,.974+.024*sin(j*5));
    path(c,chamber,ghost?null:ox,ghost?S:rose,ghost?5:13);
    path(c,chamber,null,ghost?A:straw,ghost?1.7:2.6);
    if(!ghost){
      path(c,'M-4 -77 C-60 -108 -121 -174 -108 -206 C-92 -248 7 -259 63 -236 C-29 -245 -49 -217 -58 -200 Q-90 -145 -4 -77 M97 -222 Q140 -184 33 -100 Q93 -176 97 -222',wine);
      path(c,'M-110 -194 Q-108 -235 -32 -244 M-81 -141 Q-57 -103 -17 -88 M45 -239 Q107 -227 107 -195',null,red,4.3);
      for(let k=0;k<7;k++){
        const a=-1.33+k*.44+.03*sin(j*2.8+k);
        line(c,12*sin(a),-124-38*cos(a),84*sin(a),-145-77*cos(a),red,3.4);
      }
      path(c,'M-8 -55 Q-13 -129 -50 -156 C-67 -187 -32 -203 -7 -188 C27 -207 54 -196 51 -169 C47 -142 13 -156 8 -61 Z',rose);
      path(c,'M-19 -29 Q-4 -135 -41 -155 C-65 -176 -33 -197 -8 -167 C10 -191 49 -184 38 -161 Q9 -152 18 -28 Z',straw);
      path(c,'M-4 -84 Q-2 -164 -30 -169 M4 -111 Q7 -155 28 -168',null,'#cb6937',2.4);
      for(let k=0;k<7;k++){
        const a=-1.33+k*.44+.03*sin(j*2.8+k);
        tomatoSeed(c,84*sin(a),-145-77*cos(a),a*.88,1+.13*sin(k*11.4+j))
      }
      dot(c,-97,-205,4,rose);dot(c,87,-209,3.5,W);dot(c,53,-119,4,rose)
    }
    c.restore()
  }
  if(!ghost){
    for(let j=0;j<5;j++){
      turn(c,0,0,j*TAU/5-.19);
      path(c,'M-56 -4 Q-5 -42 -4 -112 Q11 -44 58 -6 L0 40 Z',straw);
      c.restore()
    }
  }
  dot(c,0,0,43,ghost?null:G,ghost?A:wine,2.4);
  star(c,0,0,27,ghost?G:W,ghost?null:ox,3)
}
function tomatoPlate(c,t,o,ghost){
  turn(c,503-108*o,451-14*o,-.12-.22*o+.018*sin(2.2*t),1.042-.15*o);
  wholeTomato(c,t,ghost);c.restore();
  if(o>.001){
    turn(c,500+83*o,372+86*o,-.13+.21*o+.026*sin(t*1.7),.895+.078*o,.945*o);
    tomatoFlesh(c,t,ghost);c.restore()
  }
}

// III. The navigator. Each ear has its own pivot, the lids uncover fixed irises.
const ear='M59 -136 C108 -230 216 -331 254 -329 C283 -326 278 -152 244 -35 Z';
const face='M0 -194 Q53 -203 114 -166 Q105 -182 111 -189 Q208 -156 250 -70 L260 -92 Q285 -35 276 22 L301 11 L282 62 L309 59 Q291 107 242 137 L274 137 Q213 184 156 182 L176 197 Q112 214 76 212 Q0 244 -76 212 Q-112 214 -176 197 L-156 182 Q-213 184 -274 137 L-242 137 Q-291 107 -309 59 L-282 62 L-301 11 L-276 22 Q-285 -35 -260 -92 L-250 -70 Q-208 -156 -111 -189 Q-105 -182 -114 -166 Q-53 -203 0 -194 Z';
const bib='M-166 113 Q-166 204 -226 267 L-170 252 L-184 285 Q-92 281 -27 332 L0 359 L27 332 Q92 281 184 285 L170 252 L226 267 Q166 204 166 113 Z';
function ruff(c,t,ghost){
  if(ghost)path(c,bib,K,A,3);
  else{
    die(c,bib,S,A);
    for(let side of [-1,1]){
      turn(c,0,0,0,side,1);
      path(c,'M0 343 Q45 292 116 274 L91 271 Q151 251 175 255 Q137 219 130 153 L0 168 Z',A);
      path(c,'M0 337 Q10 303 80 281 L57 274 Q93 241 135 232 L120 175 L0 170 Z',W);
      hatch(c,[46,293,84,264,127,252,146,224],[4,328,59,273,132,263,177,257],6,S,2.1);
      c.restore()
    }
  }
  path(c,'M-151 172 Q0 259 151 172 L160 211 Q0 315 -160 211 Z',K,G,ghost?2.1:4);
  path(c,'M-155 193 Q0 287 155 193',null,ghost?S:G,2);
  turn(c,0,236,.09*sin(3.6*t+.2));
  dot(c,0,41,41,K,G,4);dot(c,0,41,32,ghost?K:G,G,2);
  star(c,0,41,24,ghost?G:K,null,0,28);dot(c,0,41,4,W);
  c.restore()
}
function catEar(c,t,o,side,ghost){
  const a=.026*sin(t*3.1+side)+.115*o*Math.pow(.5+.5*cos(t*4.7+side*1.8),10);
  turn(c,side*183,-111,a*side,side,1);c.translate(-183,111);
  if(ghost)path(c,ear,K,A,3.4);
  else{
    die(c,ear,A,W);
    path(c,'M75 -149 C141 -230 239 -328 251 -311 Q272 -252 239 -90 Z',K);
    path(c,'M119 -170 C173 -226 228 -295 244 -291 Q249 -198 222 -123 Z',S);
    path(c,'M141 -180 Q220 -272 239 -280 Q243 -228 216 -119 Z',G);
    path(c,'M135 -184 Q184 -229 230 -270 Q198 -211 192 -147 L227 -224 Q212 -137 246 -140 L229 -99 Z',S);
    hatch(c,[145,-173,144,-196,203,-250,245,-289],[183,-145,208,-204,228,-235,242,-280],8,K,2.4);
    hatch(c,[234,-110,222,-152,222,-205,243,-243],[248,-154,248,-163,252,-234,249,-270],6,K,1.8);
    path(c,'M102 -159 Q171 -184 181 -235 L184 -186 L211 -222 L201 -174 Q224 -184 231 -202 Q225 -151 242 -135 L256 -169 Q257 -109 243 -91 Z',W);
    path(c,'M142 -137 Q171 -170 178 -194 L179 -152 L197 -176 L194 -149 L218 -164 Q215 -132 233 -110 Z',A)
  }
  if(side>0){
    oval(c,259,-186,27,15,-.35,null,K,12);
    oval(c,259,-186,27,15,-.35,null,G,6);
    turn(c,284,-191,.10*sin(4*t)-a);
    line(c,0,0,0,84,K,9);line(c,0,0,0,84,G,3.4);
    dot(c,0,12,7,G,K,2.6);dot(c,0,32,6,W,K,2.6);
    star(c,0,86,24,G,K,4,36);line(c,0,40,0,63,G,2.8);star(c,0,86,10,W);c.restore()
  }else{
    dot(c,257,-199,11,G,K,3.4);dot(c,253,-165,8,W,K,3.4)
  }
  c.restore()
}
function tabby(c,ghost){
  if(ghost){
    path(c,'M17 -165 Q34 -74 12 -36 M58 -101 Q115 -157 157 -121 M203 -54 Q240 -48 254 -69 M208 75 Q235 101 261 85',null,S,3);
    return
  }
  path(c,'M19 -196 Q52 -187 92 -168 C77 -132 55 -96 12 -28 Q32 -109 19 -196 M105 -181 Q134 -143 180 -135 Q114 -139 49 -60 Q76 -134 105 -181 M168 -143 Q206 -130 229 -93 Q162 -101 114 -79 Q163 -124 168 -143 M235 -107 Q270 -69 270 -27 Q243 -43 194 -40 Q212 -54 233 -59 L179 -61 Q228 -72 235 -107 M260 -18 Q277 -12 288 -26 L275 10 Q231 39 184 36 Q230 14 260 -18 M298 29 Q250 87 184 79 Q244 62 250 36 Z',S);
  path(c,'M34 -189 Q60 -175 68 -175 L31 -85 Q46 -159 34 -189 M98 -152 Q130 -143 149 -137 Q102 -132 70 -93 M219 -99 Q182 -107 149 -98 L179 -126 M255 -73 L262 -42 L227 -48 L248 -56 L222 -64 M277 -1 Q231 30 216 29 L264 -8 M275 41 Q247 68 219 70 L256 52',K);
  path(c,'M30 -53 Q91 -131 177 -86 Q126 -103 69 -61 L110 -69 Q62 -49 41 -11 M19 13 Q38 34 28 65 L10 84 Z',W);
  hatch(c,[60,-79,71,-122,93,-136,124,-158],[75,-96,114,-135,132,-127,166,-135],6,S,1.7);
  hatch(c,[213,-75,244,-76,244,-82,242,-101],[192,-43,242,-39,271,-50,257,-76],6,K,1.4);
  hatch(c,[222,29,247,8,266,4,277,-18],[194,56,225,51,274,34,278,15],7,K,1.7);
  stipple(c,120,-52,-.21,72,26,8,2.1,S);
  path(c,'M188 -92 Q145 -137 98 -101 M160 -111 L191 -110',null,A,2.2);
  dot(c,180,-72,4,W);dot(c,200,-59,3.2,W);
  path(c,'M0 38 Q39 94 114 95 L91 77 Q184 105 232 84 L195 109 Q237 105 284 78 Q261 122 204 132 L221 136 Q188 152 126 159 L144 174 Q102 176 53 208 L0 222 Z',W);
  path(c,'M72 69 Q104 81 156 73 L132 90 L182 84 Q154 110 107 110 L143 98 Q101 95 72 69 M265 98 Q244 119 176 129 L223 129 Q200 148 153 155 L193 159 Q172 178 90 182 L110 170 L74 178 L129 141 Z',S);
  hatch(c,[83,182,126,162,173,156,214,155],[119,145,173,124,222,116,260,102],7,K,1.8);
  hatch(c,[17,220,62,200,112,184,152,189],[22,195,45,179,85,159,130,154],6,S,1.55);
  stipple(c,210,58,-.32,54,27,8,2.4,S)
}
function catEye(c,t,o,side,ghost){
  // The two curves coincide at rest, then separate around the globe.
  const eye=()=>{
    c.beginPath();c.moveTo(44,27);
    c.bezierCurveTo(65,-11-67*o,141,-38-36*o,201,-7-16*o);
    c.bezierCurveTo(141,-38+131*o,65,-11+83*o,44,27);
    c.closePath();
  };
  if(o>.003){
    c.save();eye();c.clip();
    if(!ghost){
      c.fillStyle=S;c.fillRect(34,-87,185,167);
      dot(c,119,4,66,W,K,3.8);dot(c,119,4,57,G,K,3);
      for(let j=0;j<36;j++){
        const a=j*TAU/36,r=j%3?43:39;
        line(c,119+r*cos(a),4+r*sin(a),119+54*cos(a+.06),4+54*sin(a+.06),j%3?W:K,j%3?2.8:2)
      }
      dot(c,119,4,38,null,K,2.4);
      star(c,119,4,40,K,K,3.5,61);
      star(c,119+side*17,-15,11,W,null,0,13);
      dot(c,119+side*28,11,4.5,W)
    }else{
      dot(c,119,4,55,null,S,3);
      star(c,119,4,33,G,null,0,47)
    }
    c.restore()
  }
  eye();paint(c,null,ghost?A:K,ghost?3.3:8.7);
  c.beginPath();c.moveTo(36,37);c.bezierCurveTo(55,-14-60*o,133,-54-41*o,213,-18-19*o);
  c.lineTo(203,-10-18*o);c.lineTo(228,-13-18*o);
  c.quadraticCurveTo(216,1-17*o,198,-4-15*o);
  c.bezierCurveTo(151,-31-44*o,68,-2-58*o,36,37);
  paint(c,ghost?A:K);
  c.beginPath();c.moveTo(70,32+19*o);
  c.quadraticCurveTo(123,4+94*o,179,14+17*o);paint(c,null,S,3.2);
}
function muzzle(c,ghost){
  const fork='M0 50 C-61 50 -88 90 -86 122 C-84 150 -51 173 0 146 C51 173 84 150 86 122 C88 90 61 50 0 50 Z';
  path(c,fork,ghost?K:W);
  path(c,'M-29 74 Q-9 63 0 68 Q9 63 29 74 C18 88 16 98 0 100 C-16 98 -18 88 -29 74 Z',G,K,6);
  path(c,'M-22 76 Q-5 78 0 90 Q5 78 22 76 Q11 99 0 98 Q-11 99 -22 76',K);
  path(c,'M0 98 L0 115 M-73 124 C-55 153 -21 146 0 115 C21 146 55 153 73 124',null,ghost?A:K,ghost?3:6);
  path(c,'M-28 151 Q0 171 28 151 Q5 189 -28 151',ghost?S:K);
  for(let s of [-1,1]){
    dot(c,52*s,95,4.8,ghost?S:K);dot(c,76*s,111,4,ghost?S:K);
    dot(c,91*s,92,4,ghost?S:K);dot(c,65*s,78,3.5,ghost?S:K)
  }
}
function whiskers(c,t,o,side,ghost){
  for(let j=0;j<3;j++){
    const f=(.57+.43*o)*sin(6.7*t+.69*j+.4*side),x=393-12*j;
    const y=-26+108*j+11*f;
    c.beginPath();c.moveTo(103-5*j,106+15*j);
    c.bezierCurveTo(190,54+33*j,303,2+67*j+9*f,x,y);
    paint(c,null,K,ghost?4:7);paint(c,null,ghost?A:W,ghost?2:3.4);
    dot(c,103-5*j,106+15*j,ghost?2:4,ghost?A:K)
  }
}
function purr(c,t,o){
  if(o<=.01)return;
  for(let side of [-1,1]){
    turn(c,side*319,29,0,side,1);
    for(let j=0;j<3;j++){
      let f=(j/3+t*.85)%1;
      c.save();c.globalAlpha*=o*sin(PI*f);
      c.beginPath();c.arc(0,0,72+61*f,-.7,.78);paint(c,null,j===1?G:A,3.3-1.4*f);
      c.restore()
    }
    c.restore()
  }
}
function catPlate(c,t,o,ghost){
  turn(c,500,389+4*sin(3.4*t),.027*sin(1.8*t)-.037*(1-o),.99);
  purr(c,t,o);
  ruff(c,t,ghost);
  for(let s of [-1,1])catEar(c,t,o,s,ghost);
  if(ghost)path(c,face,K,A,3.8);
  else die(c,face,A,W);
  c.save();cut(c,face);
  for(let s of [-1,1]){
    turn(c,0,0,0,s,1);
    tabby(c,ghost);catEye(c,t,o,s,ghost);
    c.restore()
  }
  c.restore();
  if(!ghost){
    line(c,0,133,0,218,W,3);
    path(c,'M-17 -188 L0 -156 L17 -188 L0 -114 Z',S);
    path(c,'M-17 -43 L0 -20 L17 -43 Q0 -12 0 33 Q0 -12 -17 -43',W)
  }
  spark(c,0,-91,19,t,2);
  muzzle(c,ghost);
  for(let s of [-1,1]){
    turn(c,0,0,0,s,1);whiskers(c,t,o,s,ghost);c.restore()
  }
  c.restore()
}

// Ink coming loose in three streams. Positions depend only on absolute phase.
// Seed whole clouds here so that cuts, seeking and out-of-order renders agree.
function cloud(kind){
  let seed=81037+kind*331;
  function rand(){
    seed=(Math.imul(seed,1664525)+1013904223)>>>0;
    return seed/4294967296
  }
  const marks=[],pigment=[lilac,rose,A][kind];
  const inks=[G,W,A,pigment,A,G,W,pigment];
  while(marks.length<193){
    const x=117+763*rand(),y=93+615*rand();
    const inside=(u,v,a,b)=>((x-u)/a)**2+((y-v)/b)**2<1;
    if(kind===0&&!inside(380,449,260,251)&&!inside(563,516,225,208)&&!inside(704,327,165,149))continue;
    if(kind===1&&!inside(400,435,283,219)&&!inside(572,457,279,267))continue;
    if(kind===2&&!inside(500,393,285,210)&&!inside(500,594,123,90)&&!inside(691,216,59,97)&&!inside(309,216,59,97))continue;
    const lane=Math.floor(rand()*3)-1;
    const bend=lane*117+rand()*112-56;
    marks.push({
      x,y,lane,bend:bend*sat((bend>0?739-y:y-61)/168),offset:rand()*55-27,
      at:(962-x+39*sin(y*.016)+26*sin(y*.041)+rand()*46-23)/1580,
      span:.34+rand()*.104,size:3.6+5.5*rand(),phase:rand()*TAU,
      shape:Math.floor(rand()*10),ink:inks[Math.floor(rand()*8)]
    })
  }
  return marks
}
const swarms=[cloud(0),cloud(1),cloud(2)];
function glyph(c,x,y,r,k,f){
  if(k>6){dot(c,x,y,r*(k===9?.56:.31),f);return}
  if(k===6){star(c,x,y,r*1.33,f,K,1.35);return}
  if(k===5){
    c.beginPath();c.moveTo(x-r*.64,y);c.lineTo(x,y-r);c.lineTo(x+r*.64,y);c.lineTo(x,y+r);c.closePath();
    paint(c,f,K,1.2);return
  }
  c.beginPath();
  if(k===0||k===3)c.ellipse(x,y,r*.57,r,.04,0,TAU);
  else if(k===1||k===4){
    c.moveTo(x-.5*r,y-.6*r);c.lineTo(x,y-r);c.lineTo(x,y+r);
    c.moveTo(x-r*.55,y+r);c.lineTo(x+r*.55,y+r)
  }else{
    c.moveTo(x-r,y);c.lineTo(x+r,y);c.moveTo(x,y-r);c.lineTo(x,y+r)
  }
  paint(c,null,K,2.1+.28*r);paint(c,null,f,.5+.245*r)
}
function flow(c,t,g,kind){
  const base=c.globalAlpha;
  for(const p of swarms[kind]){
    const u=(g-p.at)/p.span;
    if(u<=0||u>=1)continue;
    const lane=p.lane;
    const end=389+lane*84+p.offset+23*sin(3*t+p.phase);
    const x=mix(p.x,1438,u*(.64+.36*u));
    const y=mix(p.y,end,u)+p.bend*sin(PI*u)+26*sin(5.8*u+p.phase)*sin(PI*u);
    const a=base*sat(u*11)*sat((1-u)*5.2);
    const r=p.size*(.58+.45*sin(PI*u)+.115*sin(t*9+p.phase));
    if(p.shape%3===0){
      const v=Math.max(0,u-.04-.035*sin(PI*u));
      const tailX=mix(p.x,1438,v*(.64+.36*v));
      const tailY=mix(p.y,end,v)+p.bend*sin(PI*v)+26*sin(5.8*v+p.phase)*sin(PI*v);
      c.globalAlpha=a*.52;
      line(c,tailX,tailY,x,y,p.ink,p.shape===6?2.5:1.2)
    }
    c.globalAlpha=a;
    glyph(c,x,y,r,p.shape,p.ink)
  }
  c.globalAlpha=base
}
function retreat(c,g){
  c.beginPath();c.moveTo(-40,-40);
  for(let y=-40;y<=840;y+=8){
    const x=962-1580*g+39*sin(y*.016)+26*sin(y*.041)+12*sin(y*1.82);
    c.lineTo(x,y);c.lineTo(x,y+8)
  }
  c.lineTo(-40,848);c.closePath();c.clip()
}
export function specimen(c,kind,t,open,give){
  const draw=kind===0?eggPlate:kind===1?tomatoPlate:catPlate;
  c.save();c.lineJoin='round';c.lineCap='round';
  if(give<=0)draw(c,t,open,false);
  else{
    draw(c,t,open,true);
    if(give<.65){
      c.save();retreat(c,give);draw(c,t,open,false);c.restore()
    }
    if(give<1)flow(c,t,give,kind)
  }
  c.restore()
}
