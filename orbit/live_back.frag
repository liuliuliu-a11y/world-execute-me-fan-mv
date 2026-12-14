#version 430
uniform int act,iteration;
uniform vec3 a,b;
uniform float beat,age,hit,t,loud,speed,ratio;
in vec2 uv;
out vec4 color;
const float PI=3.14159265;
mat2 R(float k){return mat2(cos(k),sin(k),-sin(k),cos(k));}
float seq(float x){return abs(fract(x+.5)-.5);}
float sq(float x){return x*x;}
float lobe(float x){return exp2(-abs(x));}
float ink(float x,float w){return 1.-smoothstep(.01,max(.012,w),abs(x));}
float grid(vec2 p,float w){
 vec2 q=abs(fract(p+.5)-.5);
 return 1.-smoothstep(w*.13,w*1.18,min(q.x,q.y));
}
void main(){
 vec2 p=(uv-vec2(.5,.604))*vec2(1.7778,1.);
 float r=length(p)+.0001, aa=atan(p.y,p.x),u=age,dd=length(p*vec2(1.12,.81));
 float progress=ratio;
 vec3 col=vec3(0.);
 if(act==0){
  // curved luminous ripples and horizontal streams, behind the wire globe
  vec2 q=p; q.y+=.039*sin(q.x*5.7-2.*t);
  float width=.09+.022*beat+.04*sin(.63*t);
  vec3 spectrum=mix(b,a,smoothstep(-.21,.43,p.x));
  float w=q.y+.047*sin(p.x*7.+t*3.)+.027*cos(p.x*13.-t*1.78);
  float fold=1.3+.61*sin(9.*p.x-1.4*t+.53);
  float stream=seq(w*81.+.93*cos(p.x*9.+2.*t)+4.*q.x);
  float g=1.-smoothstep(.015,.265,stream);
  col+=spectrum*(.064*exp(-sq(w/width))+.009*exp(-sq(w/.22)))*(.26+fold*g);
  col+=spectrum*(.019+.018*beat)*lobe(21.*abs(r-.28));
  vec2 d=R(.28)*p;float line=length(vec2(d.x*.67,d.y*1.54));
  float j=seq(line*32.-t*1.73);
  col+=a*.028*ink(j,.096)*lobe(22.*(line-.278));
  float spin=seq(aa*9.55+2.6*r-t*.6);
  col+=spectrum*.02*ink(spin,.065)*lobe(24.*(r-.29));
  col+=a*.0055*grid(q*vec2(21.,17.),.019);
 }else if(act==1){
  // A travelling wave through the graph paper
  vec2 v=p*vec2(13.8,14.75);
  v.y-=.65*sin(7.25*p.x+u*2.)*sin(3.*u);
  float energy=grid(v,.021)+.4*grid(v*2.,.029);
  col+=a*.024*energy;
  col+=b*(.047+.034*beat)*lobe(8.*(p.y-.168*sin(10.17*p.x-1.9*u)));
  col+=a*.029*lobe(r*3.);
  float wave=.207*sin(10.17*p.x-1.9*u);
  col+=a*.12*lobe(81.*(p.y-wave));
 }else if(act==2){
  // radial light, like a sun behind the knot
  float x=aa*11.+u*3.+r*13.;
  float e=pow(max(.0,cos(x)),12.)*.43+pow(max(.0,sin(x*3.+t)),8.)*.23;
  float rip=seq(r*24.-1.1*sin(aa*6.+3.*u)-u*1.06);
  col=b*.073*lobe(dd*4.)+a*(.062+.12*e+.08*ink(rip,.12))*lobe(6.*(r-.27));
  col+=a*.13*pow(max(0.,cos(aa*44.+u*4.)),14.)*lobe((r-.35)*17.);
 }else if(act==3){
  // the polarity of the whole screen follows the moving divider
  float dir=progress;
  float v=p.x+.32*p.y+.07*sin(4.7*p.y+u)+.57-dir*1.14;
  vec3 c=mix(b,a,smoothstep(-.004,.004,v));
  float near=.022+.29*lobe(v*8.);
  float j=seq(v*35.+u*1.1);
  col=c*(near+.051*ink(j,.102))*(.37+1.28*lobe(p.y*3.7));
  col+=vec3(.32)*lobe(v*188.);
 }else if(act==4){
  // fracture passes through a red substrate
  float v=p.x-.038*sin(p.y*26.+.59)-.022*sin(p.y*64.+2.);
  float gap=progress*.176*(1.-min(.9,1.7*abs(p.y)));
  float d=abs(v)-gap;
  vec3 c=v<0.?a:b;
  col+=c*(.13*lobe(d*9.)+.33*lobe(125.*d)+.019)*smoothstep(-.005,.002,d)*lobe(p.y*5.);
  float error=step(.969,fract(sin(floor(p.y*80.)*41.12+floor(t*14.))*986.9135));
  col+=a*error*.058*progress;
 }else if(act==5){
  float l=length(p*vec2(.86,1.));
  vec2 z=p*R(.14*t);
  float v=seq((r-.22)*14.-u*3.);
  float rays=pow(abs(sin(aa*float(iteration+8)+2.1*t+r*3.1)),15.);
  if(iteration%3==0)col+=a*.028*grid(z*11.,.013)*lobe(l*1.7);
  else if(iteration%3==1)col+=b*.023*rays*lobe(8.*(r-.35));
  else col+=b*.019*ink(v,.087)*lobe(4.*(l-.2));
  col+=a*(.022+.025*beat)*lobe(8.2*(r-.301));
 }else if(act==6){
  float phi=.29*u;
  vec2 q=p*17.;
  col+=mix(a,b,smoothstep(-.36,.35,p.x))*.019*(grid(q,.016)+.54*grid(q*.25,.006));
  col+=a*.034*lobe(5.*r)+b*.043*lobe(16.*(r-.32));
  float h=sin(p.x*18.+u*3.)*.081*exp(-abs(2.*p.x));
  col+=a*.064*lobe(56.*(p.y-h));
 }else{
  float d=r*1.5;
  col+=a*hit*(.127*lobe(7.*d)+.65*lobe(186.*(d-.08-u*1.15)));
 }
 color=vec4(col,1.);
}
