#version 430
in vec2 uv;
uniform sampler2D noiseTex;
uniform vec3 skyA,skyB,skyC,sunCol;
uniform vec4 sun;
uniform vec4 env; // nebula clouds stars sea
uniform float time,beat,high;
uniform vec3 eye;
uniform mat3 cam;
uniform vec2 lens;
out vec4 frag;
float hash(vec2 p){
 vec3 a=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));
 a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);
}
float noise(vec2 x){return texture(noiseTex,x*.00390625).r;}
float fbm(vec2 x){
 float x0=0.;
 for(int i=0;i<6;i++){
  float a=textureLod(noiseTex,x*.00390625,0.).r;
  x0+=a*pow(.52,float(i));x=mat2(1.66,1.21,-1.21,1.66)*x+vec2(5.7,19.35);
 }
 return x0*.5;
}
float spk(vec2 p,float sc,float lim){
 vec2 g=p*sc;
 vec2 id=floor(g);float a=hash(id);
 if(a<lim)return 0.;
 vec2 d=fract(g)-.5-(vec2(hash(id+36.),hash(id-11.))-.5)*.8;
 float b=hash(id-13.);
 float size=.006+.031*b*b;
 float r=dot(d,d);
 float v=(.69+.31*sin(2.1*time+78.*b))*smoothstep(lim,1.,a);
 float k=exp2(-r/(size*size))+.06*exp2(-r*83.);
 if(a>.984)k+=.77*exp2(-min(d.x*d.x,d.y*d.y)*7900.-r*90.);
 return v*k;
}
void main(){
 vec2 p=(uv-.5)*2.*lens;
 vec3 d=normalize(cam*vec3(p,-1.));
 vec2 xy=vec2(atan(d.x,-d.z),asin(d.y));
 vec2 st=vec2(xy.x*.8+.23*xy.y,xy.y-.38*xy.x);
 float h=d.y;
 vec3 col=mix(skyB,skyA,smoothstep(-.035,.61,h));
 col=mix(col,skyC,smoothstep(.03,-.5,h));
 float n=fbm(st*vec2(3.6,6.)+vec2(.016*time,3.7));
 float g=fbm(st*vec2(1.5,2.9)+n*.9);
 float neb=env.x*(pow(clamp(n+.32*g-.11,0.,1.),3.3)*exp(-abs(st.y-.035+g*.24)*3.8));
 col+=neb*(.3+.7*g)*mix(vec3(.57,.23,.45),vec3(.15,.61,.87),smoothstep(.29,.70,g))*1.74;
 col+=vec3(.96,.94,1.12)*env.z*(spk(xy,44.,.67)*1.02+spk(xy+12.,87.,.57)*.85+spk(xy-7.,16.,.87)*2.2)*(1.+neb);
 vec3 sd=normalize(sun.xyz);
 float r=length(d-sd),size=abs(sun.w),rr=r-size;
 if(size>.0001){
  col+=sunCol*exp(-max(rr,0.)*5.)*.33;
  col+=sunCol*(exp(-abs(rr)*57.)*.28+exp(-abs(rr)*360.)*.72);
  float v=smoothstep(.002,-.002,rr);
  vec3 day=mix(sunCol*1.26,vec3(1.42,1.30,1.12),.57+.27*d.y+.1*n);
  if(sun.w<0.)day=skyA*.61+pow(clamp(r/size,0.,1.),4.)*sunCol*.175;
  col=mix(col,day,v);
  if(sun.w<0.)col+=smoothstep(.0013,0.,abs(rr-.037))*sunCol*.52+smoothstep(.0009,0.,abs(rr-.076))*sunCol*.31;
 }
 if(env.y>.001){
  vec2 q=vec2(xy.x*4.2-time*.035,h*8.4+1.56);
  float clouds=fbm(q+vec2(1.2*n,.9*g));
  float dens=smoothstep(.39,.628,clouds+(.125-h)*.44);
  vec3 cv=mix(skyC*.87+skyA*.24,vec3(1.,.92,.79),smoothstep(.62,.412,clouds));
  cv+=sunCol*.23*exp(-2.7*r);
  col=mix(col,cv,env.y*dens);
 }
 float dist=110.;
 if(env.w< -0.01 && d.y<-.0001){
  float len=(env.w-eye.y)/d.y;
  if(len>0.){
   vec3 wp=eye+len*d;
   vec2 q=wp.xz*vec2(1.35,8.);
   float x=fbm(q*.2+time*.5);float wv=fbm(q*.9+vec2(x*2.,time*.7));
   float shimmer=smoothstep(.59,.75,wv+.085*x);
   float ref=abs(d.x-sd.x+(x-.5)*.19);
   float sheen=exp(-ref*10.)*.78;
   vec3 water=mix(skyB*.97,skyC*.27+skyA*.72,smoothstep(0.,.39,-h+.19*(x-.45)));
   water+=sunCol*sheen*(.32+.63*wv)+shimmer*(.1+.92*sheen)*sunCol;
   water+=.23*smoothstep(.76,.78,wv)*vec3(1.);
   col=mix(col,water,smoothstep(.0,.021,-h));dist=min(len,100.);
  }
 }
 frag=vec4(col,dist);
}
