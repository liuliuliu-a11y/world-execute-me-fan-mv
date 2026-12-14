#version 430
// Every seed is evaluated twice along its world line for analytical shutter trails.
uniform vec3 A,B,C,rot;
uniform vec2 origin,view;
uniform vec4 shape,audio;
uniform float tick,age,phase,scale,diam,power,scatter,spin,shutter,seed,zfocus;
uniform int mode,kind,total;
uniform sampler2D cloud;
out vec2 uv;
out vec3 col;
flat out vec3 info;
const float PI=3.14159265, T=6.2831853;
float sat(float x){return clamp(x,0.,1.);}
mat2 R(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec2 cs(float a){return vec2(cos(a),sin(a));}
uint hashU(uint x){x^=x>>16;x*=0x7feb352du;x^=x>>15;x*=0x846ca68bu;x^=x>>16;return x;}
float rnd(uint x){return float(hashU(x))*(1./4294967296.);}
vec3 unit(float u,float v){float z=2.*v-1.;return vec3(cs(u*T)*sqrt(1.-z*z),z);}
float sgn(float x){return x<.5?-1.:1.;}
float sq(float x){return x*x;}
vec3 heart(float a){
 float s=sin(a);
 return vec3(s*s*s,(13.*cos(a)-5.*cos(2.*a)-2.*cos(3.*a)-cos(4.*a))/16.+.13,0.);
}
vec3 tor(float a,float b,float r,float d){return vec3(cs(a)*(r+d*cos(b)),d*sin(b));}
vec3 curve(float a,float b){return vec3((2.+cos(b))*cos(a),(2.+cos(b))*sin(a),sin(b));}
vec3 axis(float j,vec3 p){return j<.3333?p:(j<.6666?p.yzx:p.zxy);}
vec3 filament(float a,float s,float v){return vec3((a-.5)*5.4,sin(7.*a+s)+.38*cos(15.*a+s*1.5+v),.7*cos(11.*a-s+v));}
vec3 A1,A2,U,N;
float u,v,w,r,h,g,f,l,id,pid,hh,jit,part,duo,d,branch,bright,fog,fade,hue;
int ix;
vec3 world(float t,float delta){
 float a=T*u,b=T*v,k=phase+delta*.24,n=shape.x,m=shape.y,o=shape.z,q=shape.w;
 float x=u*2.-1., y=v*2.-1., z=w*2.-1., layer=floor(12.*h);
 float time=age+delta, sigma=pow(f,3.),tube=.006+sigma*.092;
 float pace=.46+.3*r;
 float clock=t*.5;
 vec3 p=vec3(0.);
 bright=1.;hue=.15*u+.53*h+.3*r;fade=1.;
 if(mode==0){ // unbound dust, parallax
  p=vec3(4.9*x,3.*y,4.6*z);
  p.xy+=vec2(.25*sin(.7*t+3.*y),.22*sin(.39*t+x*4.))+.045*t*vec2(1.,1.);
  p.xy=mod(p.xy+vec2(4.9,3.),vec2(9.8,6.))-vec2(4.9,3.);
  bright=.18+.8*sq(sin(t*(.3+r)+12.*h));hue=r;
 }else if(mode==1){ // power arc + radial starting charge
  a=(u-.5)*5.48*min(1.,.06+time*2.15)-PI*.5;
  p=vec3(cs(a)*(.86+N.x*tube),tube*N.y);
  if(h<.193)p=vec3(tube*N.x,.45+v*.72,.03*N.z);
  if(h>.86)p*=1.+1.6*pow(g,4.)*(.25+.75*audio.x);
  hue=.4*sin(4.*u+t*3.)+.52;
 }else if(mode==2){ // latitude loom
  vec3 j=U;
  if(w<n){
   float rn=floor(g*23.)/23.;
   j=unit(u+t*.025,rn);j.yz=R(PI*.5)*j.yz;
   if(l<.37)j.xz=R(.5*PI+t*.21)*j.xz;
  }
  p=j*(1.+tube*N.x*.45+.032*sin(11.*j.x+t*3.)*sin(12.*j.y+2.*t)*m);
  float wave=smoothstep(.86,1.,cos(a*3.+b*2.+t*3.));bright=.37+1.56*wave;
  hue=.5+.45*j.y+.12*sin(j.z*4.+t);
  if(h<o){p=tor(a,b,1.32,.014+.13*sigma);p.yz=R(1.18)*p.yz;p.xy=R(.28)*p.xy;hue=.96;}
 }else if(mode==3){ // split blocks -> voxel lattice
  float count=n, steps=count-1.;
  vec3 cell=floor(vec3(u,v,w)*count)-.5*steps;
  vec3 local=axis(l,vec3((h-.5)*1.8,sgn(f)*.9,sgn(r)*.9));
  p=cell*(1.72/steps)+local*(.55/steps);
  float lock=smoothstep(0.,.65,k-.26*g);
  p+=(1.-lock)*vec3(1.13*sin(cell.y*5.+3.*cell.z),.79*sin(cell.x*9.+cell.z),1.01*sin(cell.z*11.+cell.x));
  p*=1.+.04*audio.y+m*.25*sin(length(cell)*2.-t*4.);
  hue=.5+.51*cell.z/steps+.23*cell.x/steps+.26*y;
 }else if(mode==4){ // serial data write
  float lanes=32.;
  float j=floor(v*lanes);float speed=sin(j*75.26)*.58+1.;
  float prog=fract(u+t*.22*speed);
  p=vec3((prog-.5)*6.3,(j-(lanes-1.)*.5)*.066,.3*cos(j*61.18));
  p.y+=.32*sin(prog*10.+t*2.+v*2.)*(m+.1)+tube*N.y*.26;
  float packet=fract(prog*2.8-speed*t*.82-.31*j);
  fade=smoothstep(.078,.11,packet)*(1.-smoothstep(.52,.54,packet));
  hue=fract(j*.237);bright=.25+3.*pow(packet*1.85,7.)*fade;
  if(h<.08){p.y+=N.y*sigma*.5;fade=1.;bright=1.;}
 }else if(mode==5){ // accretion disk
  float rr=pow(u,.7);
  a=floor(w*7.)*T/7.+r*.33+rr*(4.+q)-t*(.87+.44/(rr+.26));
  if(l<.35)a=b-t*1.24;
  float radius=.29+rr*1.33+.09*N.x*sigma;
  p=vec3(cs(a)*radius,(.006+.075*rr)*N.z*(.44+1.6*sigma));
  p.z+=m*.22*sin(a*2.+t*2.+rr*3.)*sin(PI*rr);
  p.yz=R(n)*p.yz;p.xy=R(o)*p.xy;
  hue=.12+.83*rr+.12*sin(a*3.+t*.54);
  bright=.32+.35*sq(sin(a*6.+t))+1.8*pow(1.-rr,4.);
  if(h<.134){p=tor(b,a,.256,.019*sigma);hue=.03;bright=1.5;}
 }else if(mode==6){ // hyperspace rail
  float lanes=floor(74.*v);
  float pp=fract(u+time*(n+.13*w));
  float rr=.6+.84*r+.024*g;
  a=lanes*T/74.+.13*cos(t+lanes)+.012*N.x*sigma;
  p=vec3(cs(a)*rr,pp*12.-6.15);
  p.xy+=m*vec2(.68*cos(p.z*.74+t),.35*sin(p.z*.95-t));
  p.xy=R(p.z*o+.17*t)*p.xy;
  bright=.23+1.4*pow(1.-pp,2.);fade=smoothstep(.0,.15,pp)*(1.-smoothstep(.88,1.,pp));hue=fract(lanes*.334);
 }else if(mode==7){ // gravitational braid
  float leg=duo; float lag=pow(u,1.7)*n;
  a=t*(1.+q)-lag;
  float rr=.32+m+.11*cos(a*3.+t*.83);
  p=vec3(1.36*cos(a),.63*sin(a*2.),.64*sin(a))*leg*rr;
  p+=N*(.012+lag*.058)*(.36+sigma*2.);
  hue=.5+leg*(.44-.14*v);bright=.27+1.5*pow(1.-u,3.);
 }else if(mode==8){ // scatterplot growing axes
  vec3 s=floor(vec3(u,v,w)*n)/(n-1.)*2.-1.;
  p=s+N*.012;
  p.y*=m;p.z*=o;
  if(h>.77){p=axis(l,vec3(1.45*x,0.,0.))+N*.004;bright=1.4;}
  else{p*=1.+.033*sin(4.*t+5.*s.y);bright=.89; }
  hue=.52+.51*dot(s,vec3(.52,.42,.19));
 }else if(mode==9){ // ellipse, orbit, radius
  float ring=floor(r*21.);
  a=T*u*m+t*.27;
  p=vec3(cs(a),.0);
  if(h<.47){p*=1.-(.006+pow(ring/21.,2.)*.45);p.yz=R(.8*(r-.5)*sin(t*1.6))*p.yz;bright=.215;}
  else if(h<.60){p=vec3(cs(T*m+t*.27)*u,.0);bright=.72;}
  else if(h<.72){p*=1.07+.046*step(.91,fract(a*48./T));fade=step(.26,fract(a*48./T));}
  p+=N*.016*(.18+sigma);hue=fract(.14*t+u); 
 }else if(mode==10){ // harmonic surface & tangent
  float ab=x*2.77;
  float theta=ab*2.33+2.*t;
  float row=(floor(v*34.)/33.-.5);
  float vol=.62+.064*audio.y;
  p=vec3(ab,vol*sin(theta+n*row*2.3)+.2*row*(n+1.),row*1.4*n);
  p.y*=1.-m;
  if(h<.16){p.y=vol*sin(theta)*(1.-m);p.z=.0;bright=2.;}
  if(o>.001 && h>.82){
   float pt=1.14*sin(1.42*t);float arg=pt*2.33+2.*t;float offs=x*o*1.38;
   p=vec3(pt+offs,vol*(sin(arg)+offs*2.33*cos(arg)),0.);hue=1.;bright=1.24;
  }else{hue=.23+.39*v-.17*sin(theta);}
  p+=N*(.005+sigma*.044);
 }else if(mode==11){ // lemniscate, focus around the crossing
  a+=t*.94;
  float band=floor(r*18.)/18.;
  float dd=.82+.4*band;
  p=vec3(1.55*cos(a),.71*sin(2.*a),.46*sin(a))*dd;
  p.yz=R(.23*sin(t*1.53)+.38*(band-.5))*p.yz;
  p+=N*(.009+.10*sigma);hue=.5+.43*cos(a)+.107*y;
  bright=.36+1.62*pow(.5+.5*sin(a*3.-5.*t),9.);
 }else if(mode==12){ // op art vertigo
  float j=floor(u*n);float radius=(j+1.)/n;
  a=b+2.*t+radius*6.;
  p=vec3(cs(a)*(radius*1.44+.04*cos(a*5.+t)),.7*sin(a+3.*t+radius*7.));
  p.xy+=.16*cs(radius*9.+2.*t);
  p+=N*.015;fade=smoothstep(.02,.046,fract(a*3./T+.12*t));hue=fract(.22*j);bright=.53+.64*sin(a+radius);
 }else if(mode==13){ // a clock reversing
  float ring=floor(v*4.);
  a=T*floor(60.*u)/60.+.015*sgn(f)*r;float mult=step(.79,fract(12.*u+.10));
  float radius=1.-(.105+.088*mult)*g;
  if(h<.5){a=b;radius=.72+ring*.102;bright=.31;}
  if(h>.84){radius=r*(.67+.24*step(.5,f));a=PI*.5-(3.1*t*n);if(f<.5)a=PI*.5-(3.1*t*n)*.08333;bright=.94;}
  p=vec3(cs(a)*radius,.0)+N*.009;
  hue=h>.84?.03:.7+.27*v;
 }else if(mode==14){ // parametrically tied loops
  float tr=floor(f*13.)/13.;a+=.68*t;
  p=curve(n*a,m*a+tr*o+.82*t)*.45;
  p+=N*tube*(.34+.33*sin(a*4.+t*.71));
  hue=.48+.42*sin(a+2.*tr)+.12*y;
  bright=.3+1.20*pow(.5+.5*cos(4.*a-6.*t),4.);
 }else if(mode==15){ // toroidal magnetic field
  float j=floor(68.*v);
  a=T*j/68.+t*.13;
  b=T*u+t*(1.+m);
  float rr=.53+.3*cos(a*6.+t*.8);
  p=tor(a+n*sin(b+a),b,.98,rr);
  p+=N*(.004+sigma*.045);bright=.32+1.5*pow(.5+.5*sin(2.*b+3.*a-t*7.),6.);
  hue=.48+.39*cos(b)+.11*z;
 }else if(mode==16){ // explosion with luminous plumes
  float j=floor(278.*v)*.0432;
  float life=fract(u+t*n);
  vec3 hdir=unit(fract(234.13*j),fract(43.3*j));
  p=hdir*(.18+pow(life,.8)*(1.4+1.3*fract(4.21*j)))+N*(.018+.11*life*sigma);
  p.xy=R(m*life*life+.48*t)*p.xy;
  p.y-=o*life*life;
  hue=life*.74+.27*w;bright=.37+pow(1.-life,2.)*2.;fade=sin(life*PI);
 }else if(mode==17){ // cage in perspective
  float j=floor(v*n);float rj=fract(j/n+t*.24),phasej=pow(rj,1.65);
  float side=floor(w*4.);
  vec2 point=R(side*PI*.5)*vec2(1.,x);
  p=vec3(point*(.20+1.4*phasej),0.);
  p.xy=R(phasej*m+t*o)*p.xy;p+=N*.007;
  bright=.51+1.24*phasej;hue=rj;fade=smoothstep(.0,.1,rj)*(1.-smoothstep(.92,1.,rj));

 }else if(mode==18){ // phyllotaxis
  float j=floor(v*480.);
  float rr=sqrt((j+.5)/480.);
  float path=j*2.399963+.19*t+u*.44;
  float rad=rr*(.77+.51*u);
  p=vec3(cs(path)*rad,.32*rr*sin(PI*u)+.29*cos(4.*rr-2.*t));
  p.z+=.062*N.z*sigma;p.xy+=N.xy*.009;
  if(h<.27){
   float petal=floor(w*n);
   path=petal*T/n+.19*t;
   p=vec3(cs(path+.27*sin(PI*u)*y)*(.18+u*1.29),sin(PI*u)*.37*(1.-y*y));
   p.z+=.2*cos(t*2.+T*u);p+=N*.038*sigma;
  }
  hue=rr*.81+.24*sin(path*3.);bright=.35+.54*sq(sin(path*6.-rr*12.+t*2.))+.26*audio.z;
 }else if(mode==19){ // transport between two poles
  float leg=duo;
  float side=fract(u+t*.253);
  float theta=floor(g*34.)/34.*T+.3*t;
  float spread=sin(side*PI)*(.25+.63*f);
  p=vec3((side-.5)*2.85,cs(theta+side*6.+1.18*t)*spread);
  p.x+=.19*sin(theta+4.*side);
  hue=.15+.68*side+.18*w;bright=.42+1.17*pow(.5+.5*cos(11.*side-4.*t),4.);
  if(h<.43){
   p=U*(.18+.30*leg*m+.20*r)+vec3(1.42*leg,0.,0.);
   hue=.52+.46*leg;bright=.55;
  }
  p+=N*(.006+.047*sigma);
 }else if(mode==20){ // fruit cross section
  float sect=floor(v*n),arc=(T*sect+PI+(u-.5)*5.31)/n+t*.49;
  float rad=.11+.91*pow(w,.61);
  p=vec3(cs(arc)*rad,.33*cos(PI*rad)*sin(5.*arc-2.3*t));
  p.z+=N.z*sq(sin(u*PI))*.18;
  if(f<.31){p=U*1.05;bright=.43;}
  else bright=.15+sq(cos(u*PI))*1.3+pow(w,8.);
  hue=.95-rad*.84;
 }else if(mode==21){ // audio topography
  float lane=floor(v*63.)/62.-.5;
  float X=x*2.91;
  float zeta=5.3*X+lane*6.+t*4.;
  float freq=sin(8.*X+t*2.8)+.31*cos(18.*X-4.*t);
  float amp=.31+.32*audio.x+.3*audio.y;
  p=vec3(X,(.19*freq+n*.27*sin(zeta)+.33*cos(X*2.+t*2.16))*amp*(1.+cos(lane*PI*2.))+.2*sin(2.*X+3.*lane+t),lane*3.);
  p.y+=.012*N.y;hue=v*.8+.15*sin(t+x);bright=.48+.65*pow(w,3.);
 }else if(mode==22){ // singularity, radiant spokes
  float ray=floor(v*177.)/177.;a=ray*T+.21*t;
  float rad=.67+pow(u,2.)*(.42+.74*sq(sin(ray*111.))+.34*audio.y);
  p=vec3(cs(a)*rad,z*.093);
  p+=N*.015;
  if(h<.32){p=tor(b,a,.63+.26*floor(6.*g)/6.,.007);p.yz=R(.58*sin(4.*w+t))*p.yz;bright=.61;}
  hue=.25+.54*r+.21*sin(t*1.4+a*3.);bright*=.19+1.7*(1.-u)*(1.-u);
 }else if(mode==23){ // binary split
  float leg=duo;
  a+=t*leg;
  p=tor(a,b,.69,.21*pow(r,.44));
  if(g>.35){p=tor(a,b,.69+.21*sin(a*3.+t*leg),tube*.29);p.yz=R(.8*cos(a*1.5+t))*p.yz;}
  p.xy=R(t*.26*leg)*p.xy;
  p.x+=n*leg;p.y+=m*leg;
  hue=.5+leg*(.39-.16*v);bright=.41+.73*sq(sin(2.*a-t*leg));
 }else if(mode==24){ // spring and interference
  float leg=duo;
  float row=floor(v*22.)/21.;
  a=5.*x+t*2.+row*.38;
  float rad=.58+.24*cos(2.*x+t)+.09*audio.x;
  p=vec3(x*2.72,cs(a*leg)*rad*leg);
  p.y+=.5*(row-.5)*sin(a+1.);p.z+=.39*(row-.5);
  p.yz=R(.21*t+x*2.)*p.yz;
  p+=N*tube*.58;hue=.5+leg*(.43-.14*y);bright=.38+.83*pow(.5+.5*cos(4.*a-15.*t),4.);
 }else if(mode==25){ // heart as a bundle of filaments
  a+=t*.51;
  float line=floor(v*67.)/66., rad=1.-.58*pow(line,2.);
  p=heart(a)*rad;
  p.z=.41*sin(PI*line)*sin(2.*a+2.*t+line*3.);
  p.z+=.05*sin(9.*a+line*6.+t*3.);
  p*=1.+.041*audio.y;
  p+=N*(.008+.052*sigma);
  hue=.5+.3*p.x+.13*sin(3.*a-2.*t);bright=.21+.95*pow(1.-line,4.)+1.1*pow(.5+.5*sin(4.*a-t*7.),9.);
  if(n>0.){
   float leg=sign(p.x-.072*sin(p.y*14.));
   p.x+=n*leg*(.35+.32*h);
   p.y+=n*(.29*leg-sq(f)*.7);
   p+=N*sigma*n*.56;hue=.5+.42*leg;
  }
 }else if(mode==26){ // raster becomes unreliable
  vec3 tar=texelFetch(cloud,ivec2(ix%512,ix/512),0).rgb;
  p=vec3(tar.xy,.025*N.z);
  float drain=smoothstep(.05,.65,n-((tar.x*.5+.5)+.24*y)*.49);
  float theta=p.y*9.+2.4*t+4.*w;
  p.xy+=drain*vec2(1.46+1.1*r+.39*sin(theta),.55*cs(theta).x+.88*N.y);
  p.z+=drain*z*1.25;
  float pull=1.-smoothstep(.0,.51,m-f*.49);
  p+=(N+vec3(1.26*sin(tar.y*5.+3.*t),.23*sin(tar.x*5.+t),.0))*pull*1.18;
  p.y+=.014*sin(t*4.+p.x*8.)*o;
  p.xy+=.012*sigma*N.xy;
  hue=.49+.38*tar.x+.19*sin(t+tar.y*4.);bright=.49+1.19*pow(r,4.);fade=1.-drain*.95;
 }else if(mode==27){ // gravity deletes the heap
  float lane=floor(89.*v);
  float ct=fract(u+time*(.43+.12*cos(lane*9.)));
  p=vec3((lane/89.-.5)*5.8,(.5-ct)*3.9,.68*z);
  p.x+=.018*N.x;p.y+=.035*h;
  float code=fract(ct*2.-time*.97+.13*lane);
  bright=.28+2.4*pow(code,6.);
  hue=fract(lane*.129);fade=step(.24,code)*sin(PI*ct);
  if(n>.0){
   float drop=smoothstep(.0,.72,n-.28*r);
   p.xy=R(drop*1.6)*p.xy*(1.-drop*.965);
   p.z*=1.-drop;bright*=1.-drop*.95;
  }
 }else if(mode==28){ // folded chaotic ribbons
  float j=floor(w*109.)/109.;
  float p1=a+t*.8,p2=T*j+t*.27;
  p=vec3(1.88*cos(p1)+.58*cos(p2*3.+p1),.80*sin(p1*n+.83*cos(p2+2.*t))+.34*sin(p2*3.+.5*t),.75*cos(p2+p1*m));
  p+=N*.015;hue=.48+.32*sin(p1+p2+t)+.15*z;bright=.25+.86*pow(.5+.5*cos(3.*p1-5.*t),5.);
 }else if(mode==29){ // forbidden parameter
  float line=floor(r*38.)/37.;
  p=vec3(x*1.2,x*duo*.87,.39*(line-.5));
  p.y+=(line-.5)*.3;
  p+=N*tube;
  if(h>.72){p=vec3(cs(a)*1.05,.0);fade=step(.17,fract(9.*u+t));p+=N*.048;}
  hue=line*.46+.19*r;bright=.47+.61*audio.x;
 }else if(mode==30){ // radial collapse / budding
  vec3 vv=unit(u,v);
  float ss=fract(w+time*.27);
  p=vv*pow(ss,1.35)*(1.+.21*sin(b*7.+a*4.+t));
  p.xy=R(ss*3.+t*.37)*p.xy;
  hue=.93*ss;bright=.08+ss*.83;
 }else if(mode==31){ // ellipsoidal orbits
  float path=floor(v*n)/n;
  a+=t*(.5+fract(path*72.)*1.65);
  p=vec3(cs(a)*(1.+.22*sin(path*7.+t*.53)),.0);
  p.yz=R(path*2.85+t*.25)*p.yz;
  p.xy=R(path*4.5+t*.4)*p.xy;
  p+=N*tube*.44;
  hue=path;bright=.33+1.88*pow(.5+.5*cos(a-path*T*3.-t*3.),10.);
 }else if(mode==32){ // rose window
  a+=.41*t;
  float tier=floor(v*65.)/64.;
  float radius=.84+.51*cos(n*a+.46*sin(t*2.)+tier*2.3);
  p=vec3(cs(a)*radius,.45*cos(a*m+t+tier*6.));
  p.xy=R(tier*.35)*p.xy;
  p+=N*tube*.21;hue=.52+.4*sin(n*a+t)+.1*z;bright=.48+.56*pow(.5+.5*cos(11.*a-5.*t),3.);
 }else if(mode==33){ // seismogram / fragments
  float lane=floor(v*184.);
  float X=(lane/184.-.5)*5.95;
  float amp=abs(sin(2.5*X+2.*t))*(.25+.34*sin(X*5.+3.*t)+.54*sq(cos(lane*7.3))+audio.x*.21)+.05;
  p=vec3(X,x*amp,.06*z)+N*.007;hue=.38+.30*x+.28*v;bright=.52;
 }else if(mode==34){ // falling code monoliths
  vec3 c=floor(vec3(u,v,w)*8.)-3.5;
  c.y=mod(c.y+time*(2.+1.5*cos(c.x*5.+c.z*7.))+4.,8.)-4.;
  p=c*vec3(.48,.48,.49);
  p+=axis(g,vec3((l-.5)*.3,.15*sgn(f),.15*sgn(h)));
  hue=.5+.12*c.x;bright=.43;
 }else if(mode==35){ // paired escape
  float life=pow(u,1.42);
  float arg=2.82*t-life*n;
  float rad=.79+.25*cos(t*2.-life);
  p=vec3(cs(arg)*rad,.48*sin(arg*2.));
  p+=N*(.012+.066*life)*(.4+sigma*1.3);
  p.x+=m*pow(1.-.64*life,2.);
  hue=life;bright=.18+1.22*sq(1.-life);
 }
 // energy trails and depth are generated before projection
 float blast=scatter*(.06+1.8*sq(r));
 float wind=spin;
 if(abs(blast)>.0001){
  p+=blast*(N*.77+U*.73+vec3(0.,.34,.0));
  p.xy=R(blast*(.6+.38*wind)+wind*sq(r))*p.xy;
  bright/=1.+abs(blast)*1.36;
 }
 p.xz=R(rot.x)*p.xz;
 p.yz=R(rot.y)*p.yz;
 p.xy=R(rot.z)*p.xy;
 return p;
}
void main(){
 ix=gl_InstanceID;id=float(ix);pid=id/float(total);
 uint j=hashU(uint(ix)+uint(seed)*10007u);
 u=rnd(j);v=rnd(j+1u);w=rnd(j+2u);r=rnd(j+3u);
 h=rnd(j+4u);g=rnd(j+5u);f=rnd(j+6u);l=rnd(j+7u);
 hh=rnd(j+8u);jit=rnd(j+9u);
 U=unit(u,v);N=unit(g,l)*(.22+1.3*hh);
 duo=sgn(h);
 float dt=shutter*(.16+.84*pow(hh,3.));
 vec3 prev=world(tick-dt,-dt);
 vec3 p=world(tick,0.);
 float depth=4.7-p.z;
 float zf=4.7/max(.66,depth);
 vec2 xy=origin+scale*p.xy*zf;
 vec2 vel=scale*(p.xy*zf-prev.xy*4.7/max(.66,4.7-prev.z));
 float len=min(length(vel),165.);
 vec2 ax=vel/max(.0001,length(vel));if(len<.02)ax=cs(0.);
 float width=diam*clamp(zf,.44,3.)*(.58+.53*jit+1.64*pow(jit,18.));
 float base=max(.47,width);
 float blur=clamp(abs(p.z)*zfocus-.35,.0,9.);
 float rad=base+blur;
 float fadez=smoothstep(.52,1.48,depth);
 float sparkle=pow(.5+.5*cos(tick*(2.1+3.*r)+T*l),14.);
 float energy=power*bright*fade*fadez*pow(width/rad,1.72)*pow(width/(width+.46*len),.52);
 energy*=.14+.66*jit+.4*pow(hh,4.)+.75*sparkle;
 vec3 paint=mix(mix(A,B,smoothstep(.02,.55,hue)),C,smoothstep(.52,.98,hue));
 col=paint*energy;
 uv=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;
 float tail=len*.5;
 if(kind==2){ax=cs(0.);tail=rad*.19;}
 if(kind==3){ax=cs(0.);rad*=4.2;tail=.0;col*=1.7;}
 info=vec3(rad,tail,float(kind));
 vec2 offset=mat2(ax,vec2(-ax.y,ax.x))*(uv*vec2(rad+tail,rad)-vec2(tail,0.));
 gl_Position=vec4((xy+offset)/vec2(960.,540.)-1.,.0,1.);
 if(fadez<.00001||energy<.0001)gl_Position.xy=vec2(-4.);
}
