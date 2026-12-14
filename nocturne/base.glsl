#version 430
#define PI 3.14159265
#define TAU 6.28318531
uniform float t,b,bas,mid,hi,punch,px,red;
uniform float xfade, strength;
uniform ivec2 shots;
uniform vec2 progress;
uniform sampler2D path;
uniform float ends;
layout(location=0) in vec4 ra;
layout(location=1) in vec4 rb;
layout(location=2) in vec4 rn;
layout(location=3) in vec4 portrait;
out vec3 shine;
out float focus;
const vec3 sky=vec3(.026,.288,1.0), mint=vec3(.059,.92,1.), gold=vec3(1.,.32,.038), peach=vec3(1.,.56,.19),
 mauve=vec3(.39,.092,1.), pink=vec3(1.,.22,.39), ruby=vec3(1.,.022,.05), pearl=vec3(.64,.78,1.),lime=vec3(.44,1.,.32);
mat2 rot(float v){float c=cos(v),s=sin(v);return mat2(c,s,-s,c);}
float sat(float v){return clamp(v,0.,1.);}
float pow2(float x){return x*x;}
float smo(float x){x=sat(x);return x*x*(3.-2.*x);}
float sm(float x,float y,float z){return smo((z-x)/(y-x));}
vec2 cs(float a){return vec2(cos(a),sin(a));}
float hash(float p){return fract(sin(p*31.418)*17463.137);}
vec3 sea(float a){return mix(sky,mint,sat(a));}
vec3 dusk(float a){return mix(mauve,pink,sat(a));}
vec3 metal(float a){return mix(gold,peach,sat(a));}
vec3 iris(float a){return mix(mauve,sky,sat(a));}
struct S{vec3 p; vec3 color;};
S make(vec3 p,vec3 color){return S(p,color);}
vec3 spectrum(float z){return z<.55?mix(mauve,sky,sm(.0,.53,z)):mix(sky,mint,sm(.58,1.,z));}
vec3 node(float u,float v){float r=sqrt(max(0.,1.-v*v));return vec3(cs(u)*r,v);}
vec3 ring(float u,float radius,float tilt,float a){
 vec3 p=vec3(cs(u)*radius,0);p.yz=rot(tilt)*p.yz;p.xy=rot(a)*p.xy;return p;}
float filament(float q,float steps,float amount){
 return mix(q,round(q*steps)/steps,amount);}
float silk(float val,float f){return val<f?floor(val/f*16.)/15.:(val-f)/(1.-f);}
float sine(float x){return sin(3.7*x-.53*b);}
float sinex(){return mix(-1.58,1.58,smo((b-79.6)/8.85));}
float heartbeat(float x){return exp(-6.*fract(x));}
S surface(int id,float f){
 float u=ra.x, v=ra.y, w=ra.z, r=ra.w, X=u*2.-1., Y=v*2.-1., a=u*TAU, g=v*TAU, sg=w<.5?-1.:1.;
 vec3 p=vec3(0), c=vec3(0);
 float power=1., lit=.68+.4*mid, clock=.54*b;
 float tw=filament(Y,23.,rb.x<.5?1.:0.);
 if(id==0){ // spark and wire
  float iz=smo(b*.37+.15), q=X*2.2;
  float bell=exp(-pow2((q+1.85-3.6*iz)*2.4));
  float amp=.035+.37*bell+.095*sm(1.,4.,b);
  float l=tw*3.+q*3.-b*1.5;
  p=vec3(q,amp*(sin(l)+tw*.32),amp*cos(l)) + rn.xyz*(.002+pow(rb.y,5.)*.052);
  c=(tw<.57?sea(.2+.6*Y):metal(rb.x))*(.016+.25*bell+.06*hi)*sm(-.57,1.,2.2*(2.*iz-1.)-q+.3)*sm(-.48,.53,b);
 } else if(id==1){ // transparent membrane
  float r0=.53+.048*tw+.02*sin(a*4.-b+tw*3.);
  p=ring(a+b*.16,r0,sg*(.72+f*1.2)+tw*.37,sg*.65+.3*b);
  if(r<.29)p=node(a,Y)*.54;
  c=(sg<0.?mix(sky,mint,v):mix(mauve,pearl,v))*(r<.29?.2:.32);
 } else if(id==2){ // scattered cut crystals
  float n=floor(r*45.), size=.05+.10*hash(n+4.), h=hash(n+1.);
  float o=fract(a*4./TAU), A=floor(u*4.)*PI*.5;
  vec2 xy=mix(cs(A),cs(A+PI*.5),o);
  if(w<.45)xy=cs(A);
  p=vec3(xy*(1.-abs(Y)),Y*1.46)*size;
  p.xz=rot(t*(.8+h)+n)*p.xz;p.yz=rot(1.27+.16*sin(b+n))*p.yz;p.xy=rot(.5*hash(n)-.2)*p.xy;
  p+=vec3((h-.5)*3.,.5*(2.*hash(n+6.)-1.)+.08*sin(n+b),hash(n)*1.6-.65)*(1.04-.56*f*f);
  c=(h>.77?peach:spectrum(h))*(.1+.47*step(.3,w)+.16*sin(n+b));
 } else if(id==3){ // phyllotaxis
  float n=floor(r*610.),phi=n*2.39996323+b*.22;
  float rad=sqrt(n/610.)*(.83-.34*f);
  p=vec3(rad*cs(phi),.5*cos(rad*4.));
  p+=.024*vec3(cos(a),sin(a),Y)*(.3+rad);
  p.yz=rot(.48+.62*f)*p.yz;
  c=mix(peach,sea(w),sm(.07,.62,rad))*.283;
 } else if(id==4||id==35){ // double helix
  float length=2.44;
  float q=X*length, ang=2.86*q-b*.56, side=sg;
  if(r<.28){ q=round(q*12.)/12.;ang=2.86*q-b*.56;side=Y; }
  float radius=.36*side+.046*tw*sin(6.*q+b+tw*3.);
  p=vec3(q,radius*cs(ang+.21*tw));p.xy=rot(.22+.24*sin(b*.25))*p.xy;
  p.xz=rot(.35*sin(b*.3))*p.xz;
  c=side<0.?sea(rb.x):metal(rb.x);
  c*=r<.28?.30:1.17;
  if(id==35){float d=sm(.1,1.,f);p.xy=rot(.87*d*p.x)*p.xy;p.xz=rot(f*1.8)*p.xz;}
 } else if(id==5||id==42){ // gravity rings
  float n=floor(w*9.);
  float radius=.18+.074*n+.006*tw;
  p=ring(a+.05*b,radius,.26*sin(.87*b+n*1.43),b*.09+n);
  if(r<.145){p=ring(a,.9+.05*(.5+r)*mod(n,2.),1.28,.24);}
  c=(mod(n,3.)<1.?gold:spectrum(n*.11))*(.06+.67*pow(max(0.,cos(a+n+b*1.3)),4.))*(.72+.5*mid);
  if(id==42){p.y*=1.-sm(.1,.64,f);p.x*=1.-sm(.45,.85,f);c*=1.-sm(.18,.7,f);}
 } else if(id==6||id==15){ // planetary surface
  float h=filament(Y,45.,w<.46?1.:0.);
  float az=a+.54*b;
  p=node(az,h)*(.60+.023*sin(az*9.+h*15.)*sin(14.*h-b));
  p.yz=rot(1.29+.22*sin(.2*b))*p.yz;p.xy=rot(.43)*p.xy;
  float val=.5+.5*sin(h*21.+sin(az*6.+b*.1)+cos(h*12.-az*3.));
  c=mix(iris(val),mint,val*val)*(.99-.73*sat(abs(p.z)*1.7));
  if(r<.34){float d=filament(Y,18.,w<.74?1.:0.);p=ring(a+.54*b,.99+.179*d,1.32+.028*sin(t),.31);
    c=metal(w)*(.37+.4*cos(a*3.+b*.76))*sm(-.93,-.28,p.z);
  }
  if(id==6)p*=.4+1.15*smo(f);
  if(id==15){p.xz=rot(.27*b)*p.xz;p*=1.27;}
 } else if(id==7||id==40||id==43){ // galactic spirals
  float j=floor(rb.y*5.),dist=pow(u,.73);
  float dir=j*TAU*.2+(1.-dist)*6.4+.27*b+.058*rn.x+.092*sin(dist*24.+j);
  float d=dist*(1.84+rn.z*.127);
  p=vec3(cs(dir)*d,.047*rn.y*(1.+dist)+.085*sin(dir*2.+t)*dist);
  p.xz=rot(.21)*p.xz;p.yz=rot(.92+.35*sin(b*.29))*p.yz;p.xy=rot(.15+.25*sin(b*.17))*p.xy;
  c=mix(metal(v),spectrum(.55+.44*sin(5.*dist+.21*g+j)),sm(.063,.53,dist))*(.35+.23*sm(.95,.34,dist));
  if(id==7)p*=.34+1.02*smo(f);
  if(id==40){p*=.7+f*1.37;c*=1.4;}
  if(id==43){p*=1.7-.9*f;p.y-=.28;c*=.6;}
 } else if(id==8||id==37){ // crown of moonlight spread around a title
  float z=tw, phi=a+.32*b+.17*z;
  float d=1.06+.057*sin(7.*phi+z*3.)+.18*z;
  p=vec3(d*cs(phi),.13*sin(phi*4.-b*.26+tw*4.)); p.yz=rot(.97+.25*sin(.24*b))*p.yz;p.x*=1.55;
  p.xy=rot(.09+.11*sin(b*.3))*p.xy;
  c=mix(spectrum(v),metal(v),smo(.5+.62*cos(2.*phi-b*.13)))*(.5+.45*sm(0.,.54,abs(p.y)));
  if(id==37){p.xz=rot(.14*b)*p.xz;p.xy=rot(.176*b)*p.xy;}
