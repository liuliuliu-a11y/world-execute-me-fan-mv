} else if(id==30||id==32||id==38){
  float x=sin(a),y=cos(a);
  if(id==38){
    float scale=.070*.694;
    p=vec3(x*x*x*16.,13.*y-5.*cos(2.*a)-2.*cos(3.*a)-cos(4.*a)+2.,0.)*scale;
    float ring=filament(v,23.,r<.79?1.:0.);
    float st=.33+.69*ring;
    p.xy*=st;
    p.z=.34*sg*sin(PI*ring);
    p.y+=.048;
    p.xy*=.94+.07*punch+.075*bas;
    p.xz=rot(.33*sin(.61*b))*p.xz;
    c=mix(dusk(r),peach,sm(.36,.99,v))*.38;
    if(b>408.){
      float breakaway=sm(407.8+4.*v,413.9+1.8*v,b);
      p.xy=rot(-breakaway*2.2)*p.xy;
      p+=breakaway*vec3(.36+1.43*u,.48+.22*cos(a),-.19)+rn.xyz*breakaway*.25;
      c*=1.-breakaway*.7;
    }
  }else{
    float z=tw*.28;
    float phi=a+.22*b;
    vec3 loop=vec3(cs(phi)*.448,0.);
    loop.yz=rot(.97+.24*sin(b*.78)+z)*loop.yz;loop.xy=rot(sg*(.93+.36*cos(b*.79))+.11*tw)*loop.xy;
    loop.z+=.16*tw;
    loop.x+=sg*(.226+.094*cos(.82*b));
    p=loop*1.44;
    c=(sg<0.?sea(v):metal(v))*.54;
    if(id==32){
      float lost=(sm(240.,241.5,b)+sm(242.,243.5,b)+sm(244.,245.5,b)+sm(247.,248.5,b)+sm(249.,250.5,b)+sm(251.,252.5,b))/6.;
      if(sg>0.){
        float m=sm(rb.z*.58,.42+rb.z*.58,lost);
        p.x+=m*(1.+2.12*rb.y);p.y+=m*(.63+sin(p.x*2.2+rn.z*.2)*.26);
        p+=rn.xyz*m*.12;c*=1.-.95*m;
      }else{
        float k=f*f;p*=1.-.68*k;p.y-=.21*k;p.x+=.25*k;c*=1.-k*.985;
      }
    }
  }
 } else if(id==33){ // fragments
  float k=floor(r*158.),q=k*2.389;
  float d=hash(k+73.);
  p=vec3(.22*(u-.5),Y*(.19-.17*u),.0);
  if(w<.64)p.y=sg*(.19-.17*u);
  p*=.26+.71*hash(k+9.);
  p.xy=rot(q+.56*b)*p.xy;p.xz=rot(.63*b+k)*p.xz;
  p+=vec3(cs(q)*d*.87,hash(k+8.)-.5);
  p.x+=.22*sin(b*.25);
  p*=1.+.74*f;
  p.y+=.43*f;
  c=(d<.34?metal(v):iris(d))*(.14+.19*hash(k))*(1.-sm(.04+.83*d,.37+.63*d,f));
 } else if(id==34){ // broken halo
  float n=floor(u*43.);
  float d=hash(n);
  float broken=sm(.12+.42*d,.51+.58*d,f);
  float h=sin(a),g1=cos(a);
  float l=.039*(.78+.22*v);
  p=vec3(16.*h*h*h,13.*g1-5.*cos(2.*a)-2.*cos(3.*a)-cos(4.*a)+2.,0.)*l;
  p.z=.065*cos(v*7.);
  p.x+=sign(h)*(.061+.025*sin(g1*11.)+f*.12);
  p.xy=rot(-sign(h)*f*.23)*p.xy;
  p.x+=.17*broken*rn.x;
  p.y+=.067-.091*sign(h)-broken*(1.48+.34*d);
  p.y+=.092*d+rn.y*.09*broken;
  c=mix(spectrum(v),pearl,w*.57)*(.17+.35*d)*(1.-broken*.8);
  if(r<.12){
    p=vec3(.66*sign(h)*(.26+d)+.033*rn.x,.73-1.55*fract(Y+t*.63),rn.z*.15);
    c=mix(mint,pearl,w)*.22;
  }
 } else if(id==36){ // moving, infinitely nested rose windows
  float z=fract((floor(w*11.)+(.32+.67*f)*(b-286.))/11.);
  float opening=sm(.16,.47,f)*sm(.99,.7,f);
  float arc=fract(w*11.);
  float petals=5.+floor(3.*arc);
  float bud=cos(a*8.+tw*.46+(b-300.)*.67);
  float flash=.6+.4*pow2(cos((z-.8*f)*7.4));
  float side=filament(Y,12.,.94*step(.27,r));
  float phi=a+side*.177*sin(6.*a)+z*2.39+.13*b;
  float d=1.02+.155*side+(.12+.08*side)*cos(a*12.);
  if(r<.33){d=.86+.4*v;phi=round(a*36./TAU)*TAU/36.+z*2.39+.13*b;}
  if(r>.87){d=1.24+.038*side;phi=a+.13*b;}
  p=vec3(cs(phi)*d,4.1-13.4*(1.-z));
  p.xy+=vec2(.25*sin(b*.43+p.z*.61),.19*cos(b*.49+p.z*.41));
  p.xy=rot(.39*b)*p.xy;p.z+=.13*cos(9.*a);
  c=mix(spectrum(v),metal(v),step(.73,r))*(.21+2.1*z*z)*(1.-smo((z-.93)/.07));
  if(rb.y<.43){
   float radius=1.03+.16*tw+.21*cos(6.*a);
   radius=mix(radius,.13+.076*tw+.625*pow(abs(cos(a*4.+.22*tw)),1.28),opening);
   p=vec3(cs(a+.23*b+tw*.15)*radius,.3*cos(a*4.)+.15*tw);
   p.xy*=1.+.054*punch;
   p.yz=rot(.51*cos(b*.41))*p.yz;
   p.xy+=vec2(.17*sin(b*.41),.21*cos(b*.39));
   c=mix(mauve,metal(w),sm(.22,.97,v))*(.21+.5*opening)*opening*flash;
  }
 } else if(id==46){ // six-point countdown
  float n=floor(6.*w);
  float phi=PI*.5-n*PI/3.;
  p=vec3(cs(phi)*.61,0.)+.092*node(a,Y);
  c=metal(v)*.132*sm(343.9+n,344.16+n,b);
  if(r<.36){
   p=vec3(mix(cs(phi),cs(phi-PI/3.),u)*.61,.0);
   p+=rn.xyz*.009;c=sky*.168*sm(343.94+n,345.+n,b);
  }
  p*=1.-.96*sm(349.41,350.,b);
 } else if(id==47){ // spear
   p=vec3(.006*rn.x,2.*Y,.013*rn.y);p.xy=rot(-.68*(1.-f))*p.xy;
   c=peach*(.035+.027*punch);
 } else if(id==48){ // negative double helix nest, falling
  float n=floor(v*18.);
  float phi=n*TAU/18.+b*.4+.48*X;
  p=vec3(cs(phi)*(.7+.012*rn.x)*cos(X*PI*.54),X*.96);
  p.yz=rot(1.22)*p.yz;p.xy=rot(.18*sin(b*.58))*p.xy;
  c=mix(mauve,peach,v)*.18;
  if(r<.25){p=ring(a,.759+.08*Y,1.42+tw*.32,.32);c=mint*.35;}
 } else if(id==49){ // zero and a single falling star
  p=vec3(cs(a)*(.3+.8*u)*(.48+.19*sin(b+t)),0.);
  c=sky*.001;
 }
 float outlier=pow(rb.z,7.);
 vec3 bend=vec3(sin(g*1.36+t+p.y*5.),cos(u*7.+t+p.x*5.),cos(g+t));
 float dust=(id==0?.23:id==23?.56:1.);
 p+=dust*rn.xyz*(.0014+.001*hi+.054*outlier);
 p+=dust*outlier*.088*bend;
 c*=.99-.65*outlier;
 return make(p,max(c,vec3(.0)));
}
