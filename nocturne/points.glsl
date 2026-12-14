uniform int count,back;
uniform float move,sweep,twins,nightfall;
uniform vec3 framing;
void main(){
 int n=gl_VertexID;
 bool air=n>=count;
 vec3 p,c;float sz; float fog=0.;
 if(!air){
   float d=pow2(ra.y-.5),m=xfade;
   float phase=0.;
   S s=surface(shots.x,progress.x);
   if(m>0.){
    S h=surface(shots.y,progress.y);
    float phaseMode=mod(float(shots.y),4.);
    float delay=phaseMode<1.?ra.x:phaseMode<2.?ra.z:phaseMode<3.?ra.y:ra.w;
    if(shots.y==32 || shots.y==15 || shots.y==41 || shots.y==20)delay=.5+.12*rn.w;
    if(shots.y==12||shots.y==13||shots.y==11||shots.y==10||shots.y==42)
       m=smo(m+sin(PI*m)*(.08*rn.w+.12*(delay-.5)));
    else
       m=smo((m-.5)*2.28+.5+1.31*(delay-.5)+.07*rn.w);
    if(shots.x==30 && shots.y==32)m=step(.5,m);
    phase=sin(PI*m);
    s.p=mix(s.p,h.p,m);s.color=mix(s.color,h.color,m)*mix(1.,.53,phase);
    s.p.xy=rot(.26*phase*(ra.y-.5)+.57*phase*sin(2.83*ra.x+float(shots.y)))*s.p.xy;
    s.p+=phase*(.055*rn.xyz+.12*vec3(sin(3.*s.p.y+t),cos(2.*s.p.x-t),sin(t*4.)));
   }
   p=s.p;c=s.color*strength;
   p*=framing.z;
   p.xy+=framing.xy;
   p.z+=.045*sin(.84*t)+bas*.034+.053*punch;
   float jitter=pow(rb.w,5.);
   c*=(.27+.68*rb.x)*(.66+.24*bas+.16*punch+.13*hi)*(1.+1.92*jitter);
   sz=(1.19+1.09*rb.x+.51*rb.w+.42*hi);
   if(rb.y>.976){sz+=1.81*rb.z+1.1*hi;c*=1.23+.97*sin(t*(1.+3.*rb.z)+ra.x*TAU);}
   fog=max(0.,abs(p.z)-.33)*.8;
 }else if(n<count+back){
   float z=fract(ra.z+t*.019+.14*sweep);
   p=vec3((ra.x-.5)*6.3,(ra.y-.5)*3.91,z*4.1-1.9);
   p.x+=.18*sin(.18*t+6.*rb.z);p.y+=.13*sin(z*3.+.41*t+rn.y)+.061*t-10.*floor((.061*t+5.)/10.);
   p.y=mod(p.y+1.955,3.91)-1.955;
   p.xy=rot(t*.021)*p.xy;
   float glim=sin(ra.w*17.+t*(.41+rb.x*1.8));
   c=mix(spectrum(rb.z),peach,step(.73,rb.w))*(.024+.38*pow(ra.w,9.))*(.54+.43*glim)*sm(.0,.13,z)*sm(1.,.85,z)*nightfall;
   sz=(.91+1.64*pow(rb.y,6.));fog=.14;
   if(rb.x>.977){fog=z*2.8+.25;sz*=2.6;c*=1.46;}
   if(rb.y>.9935){sz*=1.54;c*=3.5;}
 }else{
   float a=pow(ra.x,1.8);
   float s=ra.y<.5?.25:.75;
   vec4 q=textureLod(path,vec2(a,s),0.);
   p=vec3(q.xy,0.);
   p.xy+=rn.xy*(.003+.032*a)*(.14+1.58*rb.y);
   p.xy+=a*.035*vec2(cos(rb.y*6.+t*3.),sin(rb.y*12.-t*2.));
   c=(s<.5?mix(mint,sky,a):mix(peach,gold,a))*pow(1.-a,1.7)*.19*q.z*twins;
   sz=1.19+1.61*rb.w;fog=.12;
 }
 float perspective=4.2/max(.05,4.2-p.z);
 vec2 center=p.xy*perspective;
 float weight=sat(.6+perspective*.4);
 float rad=sz*sqrt(clamp(perspective,.46,2.6));
 float blur=.0;
 if(!air)blur=min(4.,fog*2.1); else blur=min(20.,fog*4.4);
 float wide=rad+blur;
 focus=clamp(blur*.19,0.,1.);
 gl_PointSize=max(1.3,wide*px);
 c*=pow2(rad*px/gl_PointSize);
 vec3 hot=mix(vec3(.92,.009,.055),vec3(1.3,.34,.11),pow2(c.r/(.15+length(c))));
 c=mix(c,hot*length(c)*1.07,red);
 shine=max(vec3(0),c)*weight*ends;
 gl_Position=vec4(center.x*.5625,center.y,0.,1.);
}
