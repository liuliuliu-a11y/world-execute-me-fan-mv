#version 430
in vec2 uv;
layout(location=0) out vec4 frame;
#define PI 3.14159265
#define TAU 6.28318531
const vec2 dim=vec2(3.55555556,2.);
const vec3 rice=vec3(.989,.948,.825), sand=vec3(.917,.822,.646),
 black=vec3(.039,.112,.17), rust=vec3(.84,.162,.096), cyan=vec3(.004,.416,.467),
 ice=vec3(.355,.779,.774), navy=vec3(.03,.162,.226), pink=vec3(1.,.285,.24), gold=vec3(.989,.645,.157);
uniform sampler2DArray art;
uniform sampler2D ink,letters,receiver,postmark,specimens;
uniform vec4 cam;
uniform float t,b,f,lo,mid,hi,vol,tick,from,px;
uniform int seq,lens;
float sat(float a){return clamp(a,0.,1.);}
float sq(float a){return a*a;}
float sm(float a,float d,float x){float g=sat((x-a)/(d-a));return g*g*(3.-2.*g);}
float win(float a,float d,float x,float softness){return sm(a-softness,a+softness,x)*sm(d+softness,d-softness,x);}
float ramp(float a){return sm(0.,1.,a);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
vec2 cs(float a){return vec2(cos(a),sin(a));}
float hash(float p){return fract(sin(p*111.391)*3122.1677);}
float grain(vec2 x){return fract(52.982*.99999*fract(dot(x,vec2(.06711056,.00583715))));}
float safeA(vec2 p){return atan(p.y,p.x+1.e-7);}
float noise(vec2 p){return textureLod(ink,p/1024.,0.).r;}
float fbm(vec2 p){
 mat2 r=mat2(1.62,1.18,-1.18,1.62);
 float a=.54*noise(p);p=r*p;a+=.27*noise(p);p=r*p;a+=.13*noise(p);p=r*p;a+=.06*noise(p);
 return a;
}
float rect(vec2 p,vec2 h){vec2 d=abs(p)-h;return min(max(d.x,d.y),0.)+length(max(d,vec2(0.)));}
float seg(vec2 p,vec2 a,vec2 z){vec2 d=z-a;return length(p-a-d*clamp(dot(p-a,d)/max(.000001,dot(d,d)),0.,1.));}
float stripe(float d,float w){float aa=max(.00043/px,.55*fwidth(d));return sm(w+aa,w-aa,abs(d));}
float fill(float d){float aa=max(.00047/px,.63*fwidth(d));return sm(aa,-aa,d);}
float disk(vec2 p,float r){return fill(length(p)-r);}
float hoop(vec2 p,float r,float w){return stripe(length(p)-r,w);}
float signum(float x){return x<0.?-1.:1.;}
float rdot(vec2 p,float pitch,float rad){return disk((fract(p/pitch+.5)-.5)*pitch,rad);}
float gph(int k,vec2 p){
 vec2 st=p+.5;
 if(any(lessThan(st,vec2(.002)))||any(greaterThan(st,vec2(.998))))return 0.;
 return texture(letters,(st+vec2(k%4,k/4))*.25).a;
}
float handset(vec2 p,float sc,float a){
 vec2 st=(rot(-a)*p)*vec2(.5,1.)/sc+.5;
 if(any(lessThan(st,vec2(.001)))||any(greaterThan(st,vec2(.999))))return .0;
 return texture(receiver,st).a;
}
vec3 paint(int img,vec2 u){return texture(art,vec3(clamp(u,.0,1.),float(img))).rgb;}
vec2 crop(vec2 st,vec2 pos,float z,float a){
 vec2 q=rot(a)*((st-.5)*dim)/(z*dim);
 return pos+q;
}
float stock(vec2 p){
 return .42*(noise(p*353.)-.5)+.34*(noise(p*411.+.08)-.5)+.24*(noise(p*vec2(115.,335.))-.5);
}
vec3 paper(vec2 p,vec3 tint){
 float wash=fbm(p*4.9)*.044;
 return tint*(.956+wash-.029*dot(p,p)*.174)+vec3(.099*stock(p));
}
float drops(vec2 p,float scale,float speed){
 vec2 q=vec2(p.x+speed*.09*p.y,p.y)*vec2(37.,2.1)*scale;
 float id=floor(q.x);
 float n=hash(id+3.);
 q.y-=t*(.88+n*.8)*speed+n*76.;
 vec2 v=fract(q)-.5;
 float x=abs(v.x-.18-.18*sin(id));
 return sm(.054,.002,x)*sm(.13,.0,abs(v.y))*sm(.13,.88,n)*(.3+.6*grain(floor(q)+.5));
}
vec3 light(vec3 c,vec2 delta,float a,float size){
 float d=length(delta);
 float line=exp(-abs(delta.y)*360.-abs(delta.x)*12.);
 return c+vec3(1.,.753,.38)*a*(.27*exp(-d*9.)+.69*exp(-d*67.)+.22*line+sm(size,.0,d));
}
vec3 scene(int k,vec2 st){
 vec2 p=(st-.5)*dim;vec3 col=paint(k,st);
 float sea=.0;
 if(k==0||k==9){sea=sm(.535,.562,st.x)*win(.39,.601,st.y,.011);}
 if(k==1)sea=sm(.66,.72,st.x)*win(.36,.485,st.y,.008);
 if(k==2||k==6)sea=win(.114,.44,st.x,.023)*win(.38,.545,st.y,.013);
 if(k==3)sea=sm(.782,.87,st.y);
 if(k==4)sea=sm(.36,.62,st.x-.29*st.y)*sm(.145,.22,st.y);
 if(k==8)sea=sm(.593,.606,st.y)*sm(.97,.76,st.x-.42*(st.y-.6));
 if(sea>.001){
   vec2 q=vec2(p.x,p.y*16.)*4.9;
   float a=noise(q+vec2(t*.63,t*3.6));
   float rt=noise(q*2.-vec2(t*1.1,t*2.9));
   float glint=sm(.71,.94,a*.56+rt*.44);
   float y=sm(.73,1.,col.b);
   col+=(.054*(a-.47)+.28*glint*(.64+y))*vec3(1.,.966,.86)*sea;
   if(k==8)col+=vec3(.18,.126,.045)*sea*glint*exp(-sq((st.x-.34)*5.));
 }
 if(k==0||k==1||k==2||k==9){
  float d=fbm(p*5.2+vec2(sin(t*.83)*.34,t*.085)+fbm(p*7.+t*.38)*.56);
  float sun=sm(.48,.68,d);
  float filterx=k==2?sm(.42,.73,st.x):sm(.71,.34,st.x);
  col=mix(col,col*(.851+sun*.16)+sun*vec3(.041,.022,.005),max(filterx,sm(.67,.87,st.y)));
 }
 if(k==0||k==9)col=light(col,(st-vec2(.668,.312))*dim,k==9?.57+.42*sin(b*.73):.05,.003);
 if(k==6){
  float lighted=.07+.055*sin(3.*t)+.04*sin(4.2*t);
  col+=vec3(.95,.54,.19)*exp(-5.7*length(p-vec2(.948,-.736)))*lighted;
 }
 if(k==7||k==5||k==6){
  vec2 pos=k==7?vec2(.781,.197):vec2(.542,.273);
  float v=1.08*sin(.812*t)+(k==7?.14:.0);
  vec2 d=(st-pos)*dim;
  float beam=sm(.0,.33,-d.x)*exp(-sq((d.y+.17*sin(.63*t)*d.x)/(.042+.176*abs(d.x))));
  float glow=.16+.64*pow(max(.0,cos(1.47*t)),3.);
  if(k!=6){
   col=light(col,d,glow*(k==7?1.14:.47),.022);
   col+=vec3(.186,.126,.062)*beam*glow;
  }
  float cut=k==6?sm(.548,.49,st.x):k==5?sm(.52,.28,st.y):1.;
  float rain=drops(p,1.4,k==7?2.7:1.62)+drops(p,.61,k==7?3.1:1.07);
  col+=vec3(.52,.71,.93)*rain*cut*(k==7?.237:.137);
  if(k==7){
   float front=sm(.51,.87,st.y);
   col+=front*sm(.5,.95,col.g)*vec3(.33,.46,.57)*fbm(p*14.+t*vec2(0.,4.5))*(.61+.45*lo);
  }
 }
 if(k==8)col=light(col,(st-vec2(.325,.565))*dim,.26+.06*sin(t*1.77),.05);
 return col;
}
vec3 flyby(vec3 c,vec2 p,float time,int type){
 float speed=type==2?1.44:.88;
 for(int j=0;j<2;j++){
  float jx=float(j);
  float spacing=3.52+1.62*jx;
  float x=mod(p.x+speed*time*(1.26+jx*1.31)+spacing*.5+1.35*jx,spacing)-spacing*.5;
  float z=x/spacing;
  float pole=.56+.43*jx;
  float sag=.72+.16*jx;
  float y=p.y+.31+.32*jx-.34*abs(z)*(1.-abs(z));
  float sil=stripe(x+.033*p.y,.032*pole)*sm(-.23,-.22,y);
  sil=max(sil,fill(rect(vec2(x,y+.049),vec2(.348,.023)*pole)));
  for(int r=-1;r<=1;r++){
   float q=float(r);
   sil=max(sil,stripe(y+.114-.104*q,.0048*pole));
   sil=max(sil,fill(rect(vec2(x-q*.282*pole,y+.13),vec2(.025,.071)*pole)));
  }
  vec3 tone=type==2?vec3(.045,.074,.104):vec3(.045,.124,.193);
  c=mix(c,tone,sil*(.79+.2*jx));
 }
 return c;
}
vec3 blinds(vec3 c,vec2 p,float phase){
 float shift=.5+.47*cos(.91*phase);
 float w=sm(.14,.68,shift)*.81+.014;
 float ang=-.23+.29*sin(.56*phase);
 float d=fract((rot(ang)*p).y*3.69+t*.72);
 return mix(c,black*(.35+d*.67),sm(w,w+.036,d));
}
