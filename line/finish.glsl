#version 430
in vec2 uv;
layout(location=0) out vec4 frame;
uniform sampler2D layerA,layerB,lyric,voice;
uniform vec4 printCue,say;
uniform vec2 opacity;
uniform float b,t,fade,blend,px,beat,lightType,snap;
uniform int transition;
const vec2 dim=vec2(3.5555556,2.);
float sat(float x){return clamp(x,0.,1.);}
float sq(float x){return x*x;}
float sm(float a,float d,float x){float f=sat((x-a)/(d-a));return f*f*(3.-2.*f);}
float grain(vec2 q){return fract(52.982*.99999*fract(dot(q,vec2(.06711056,.00583715))));}
vec3 assemble(vec2 at){
 vec3 a=texture(layerA,at).rgb;
 if(blend<.0001)return a;
 vec3 c=texture(layerB,at).rgb;
 float g=blend,line=0.;
 vec2 p=(at-.5)*dim;
 float raw=grain(floor(at*vec2(1920.,1080.)));
 if(transition==1){
   float d=length(p+vec2(0.,.11))-blend*2.34+.014*raw;
   g=sm(.023,-.023,d);
   line=sm(.029,.0,abs(d));
 }else if(transition==2){
   float q=1.31*blend-uv.x-.17*(.5-uv.y)-.061-.008*raw;
   g=sm(-.026,.026,q);
   line=sm(.032,.003,abs(q));
 }else if(transition==3){
   float k=sin(3.14159*g);
   vec3 outCol=mix(a,c,g);
   return mix(outCol,vec3(1.,.956,.84),k*.53);
 }
 return mix(mix(a,c,g),vec3(1.,.915,.781),.63*line);
}
void main(){
 vec2 st=uv;
 vec2 p=(st-.5)*dim;
 vec3 c=assemble(st);
 float vignette=1.-.223*sm(.85,2.11,length(p*vec2(.91,1.13)));
 c*=vignette;
 c+=.014*(grain(gl_FragCoord.xy+vec2(24.1,93.61)*floor(t*24.))-.5);
 if(printCue.y>.00001){
   float title=printCue.y;
   vec2 pt=(st-vec2(.413,.399))/vec2(printCue.w,printCue.w*850./2160.)+.5;
   c=mix(c,vec3(.025,.113,.249),.31*title*exp(-dot(p+vec2(.27,.15),p+vec2(.27,.15))*.73));
   if(pt.y>.0&&pt.y<1.&&pt.x>=.0&&pt.x<1.){
     vec4 color=texture(lyric,pt);
     float sh=texture(lyric,pt-vec2(.00071,.005)).a;
     c=mix(c,vec3(.05,.134,.24),sh*.62*title);
     c=mix(c,color.rgb,color.a*title);
   }
 }
 if(say.w>.1){
   vec2 q=st-say.xy;
   float hold=opacity.x;
   float w=say.z;
   vec2 base=q/vec2(w,w/9.*1.77778)+.5;
   float shade=exp(-sq(q.x/(.302*w))-.65*sq(q.y/.184));
   c*=1.-(say.w<=3.?.42:.235)*shade*hold;
   if(base.x>.0&&base.x<1.&&base.y>.0&&base.y<1.){
     vec2 tex=vec2(base.x,(say.w-1.+base.y)/8.);
     float alpha=texture(voice,tex).a;
     float sh=texture(voice,tex-vec2(.0011,.00164)).a;
     float advance=sm(.115,-.12,base.x-(opacity.y*1.24-.12));
     c=mix(c,vec3(.027,.126,.182),sh*hold*advance*.76);
     c=mix(c,vec3(1.,.979,.887),hold*alpha*advance);
   }
 }
 if(printCue.x>.0001){
   float live=printCue.x;
   float q=sm(.681,.906,uv.y);
   vec3 dark=vec3(.011,.039,.075);
   vec3 paper=vec3(.969,.916,.795);
   vec3 typeBase=mix(dark,paper,lightType);
   float shadow=mix(.821,.98,lightType)*(1.-.24*sm(1.14,1.82,abs(p.x)));
   c=mix(c,typeBase,q*shadow);
   vec2 tex=vec2(uv.x,(uv.y-.81)*6.75);
   if(tex.y>.0&&tex.y<1.){
    float written=texture(lyric,tex).a;
    float wShadow=texture(lyric,tex-vec2(.00062,.014)).a;
    float accent=sm(-.005,.006,printCue.z-uv.x);
    vec3 en=mix(vec3(.938,.946,.996),vec3(1.,.804,.521),accent);
    vec3 zh=vec3(1.,.982,.953);
    vec3 darken=mix(vec3(.044,.142,.202),vec3(.677,.118,.046),accent);
    vec3 target=mix(tex.y>.51?zh:en,tex.y>.51?vec3(.018,.123,.171):darken,lightType);
    c=mix(c,typeBase,wShadow*live*.721);
    c=mix(c,target,written*live);
   }
 }
 frame=vec4(clamp(c*fade,.0,1.),1.);
}
