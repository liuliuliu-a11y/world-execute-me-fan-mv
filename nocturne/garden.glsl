} else if(id==18||id==31||id==39){ // blooming peony
  float layer=floor(r*4.);
  float phi=TAU*(layer*.046+floor(w*(7.+layer*2.))/(7.+layer*2.))+.155*b;
  float q=filament(Y,12.,rb.y<.52?1.:.0);
  float h=v;
  if(rb.x>.76){q=sign(Y)*(.98+.012*rn.x);}
  float length=.39+.21*layer;
  float bend=1.7-.37*layer-.68*sm(.0,.81,f)+.18*sm(.94,.45,v)+.1*sin(t*3.+phi*3.);
  float width=.31-.028*layer;
  float rr=length*pow(sin(1.45*u),1.29);
  p=vec3(rr*(1.-.15*q*q),width*q*pow(max(0.,sin(PI*u)),.62),.058*q*q+.08*cos(3.*u));
  p.xz=rot(bend+.48*(u-.6))*p.xz;
  p.xy=rot(phi+.25*u)*p.xy;
  c=mix(peach,layer>1.?spectrum(.93-u*.85):dusk(v),sm(.21,.94,u))*(.035+.58*u*u);
  if(rb.x>.76)c=mix(mint,peach,sm(.15,.7,w))*.5;
  if(r<.099){p=node(a,Y)*(.175*sqrt(rb.y));p.z+=.18;c=gold*.067;}
  p.yz=rot(.41+.34*sin(.29*b))*p.yz;
  p.xy=rot(.2*sin(.51*b))*p.xy;
  if(id==31){p*=.83;float q=sm(0.,.94,f);p.x+=.37*q;p.y+=.13*q;}
  if(id==39){c=mix(c,c.bgr,.17);p*=.76+.61*f;}
 } else if(id==20||id==41||id==45){ // corona on character reveal
  float d=.72+.72*v;
  float z=tw*1.32+u*3.+sin(a*4.+t)*.35;
  p=vec3(d*cs(a+.17*b),z*.46-.76);
  p.x*=1.6;p.xz=rot(.16*sin(b*.32))*p.xz;
  float rays=pow(max(0.,cos(77.*a+.28*b)),4.);
  c=mix(spectrum(v),peach,w)*(.31+.54*rays)*(.82+hi);
  if(id==41){p*=1.25;p.y+=.1;c*=1.42;}
  if(id==45){p.xy=rot(.26*b)*p.xy;p*=.84;}
 } else if(id==21){ // aubergine, fluted body, calyx, stem
  float h=.586*Y,d=.308*(1.-.45*Y-.28*cos(2.64*Y+1.03))*sqrt(max(.0,1.-Y*Y));
  p=vec3(d*cs(a),h);
  float lane=sin(38.*a+4.*Y);
  c=mix(vec3(.51,.012,.78),sky,.36+.25*sin(3.*a+Y))* (.34+.23*lane);
  if(r<.195){p=vec3((.038+.188*u)*cs(g),.6-u*(.092+.12*pow2(cos(3.*g))));c=mix(mint,lime,r)*.22;}
  if(r<.048){p=vec3(.035*cs(g)+vec2(-.113*u*u,0.),.568+.18*u);c=lime*.2;}
  p.x+=.107*sin(Y*2.+.26);
  p.xy=rot(.73*b)*p.xy;
  p.yz=rot(-1.32+.16*sin(b*.64))*p.yz;p.xy=rot(-.39)*p.xy;
  p*=1.09;p.y-=.048;
 } else if(id==22){ // tomato
  float az=a+.49*b, d=.625*sqrt(1.-Y*Y)*(1.-.055*cos(6.*a+Y));
  p=vec3(d*cs(az),.564*Y*(1.-.29*pow(abs(Y),15.)));
  c=mix(ruby*vec3(1.,.3,.41),gold,.17+.112*Y+.113*sin(6.*a+Y))*(.42+.122*cos(127.*a));
  if(r<.146){
    float q=round(u*6.)*TAU/6.+.49*b;
    p=vec3(cs(q+.25*(w-.5)*sin(v*PI))*.52*v,.447+.083*sin(v*5.)+.02*v);
    c=mix(lime,mint,v)*.46;
  }
  if(r<.034){p=vec3(.027*cs(g)+vec2(-.1*u*u,0.),.52+.21*u);c=lime*.31;}
  p.yz=rot(-1.15+.16*sin(b*.7))*p.yz;p.xy=rot(.17)*p.xy;
 } else if(id==23){ // tabby
  p=portrait.xyz;
  if(portrait.w>4.){p.y+=sin(b*.92+2.*p.x)*.105*sm(.42,1.12,p.x);p.x+=.048*cos(b*.91)*sm(.38,1.,p.x);}
  p.y+=.011*sin(b*2.+p.x*3.)*(.7+p.y);
  p.xz=rot(.39*sin(.4*b))*p.xz;
  c=portrait.w<1.?mix(gold,peach,.4)*.054:portrait.w<2.?vec3(.44,.74,1.)*.023:portrait.w<3.?peach*.142:portrait.w<4.?mint*.125:metal(w)*.091;
 } else if(id==24){ // halo and rays
  float d=.55+.119*sin(a*17.+b*.49)*sin(a*5.+tw*3.)+.12*tw;
  p=ring(a,d,.22*cos(b*.34),b*.09);c=mix(peach,sky,.18+.33*v)*.45;
  if(r<.38){p=vec3(cs(floor(u*263.)/263.*TAU+.067*b)*(.57+v*(.37+.64*hash(floor(u*263.)))),rn.x*.018);c=peach*(1.-v)*1.12;}
  if(r>.857){p=vec3(cs(a)*(.35+.057*v),.01);c=sea(v)*.13;}
 } else if(id==25){ // Venus into Mars
  float q=sm(.31,.59,f);
  p=ring(a,.398+.036*tw*sin(4.*a+b+tw),.12*sin(b),.13);
  c=mix(dusk(v),sea(v),q)*.25;
  if(r<.35){
    p=vec3(.014*rn.x,-.40-.445*u,.012*rn.y);
    if(r<.18)p=vec3(.244*X,-.69+.16*q*abs(X)-.16*q+.013*rn.x,.02*rn.y);
    p.xy=rot(q*2.36)*p.xy;
    c=metal(v)*.088;
  }
  p.xy+=mix(vec2(0.,.24),vec2(-.108,-.09),q);p*=1.1;
 } else if(id==26){ // eclipse with fiery corona
  float d=.59+.21*pow(v,3.)*(1.+.47*cos(a*47.+tw+b));
  p=vec3(cs(a+b*.12)*d,.08*rn.x*v);
  c=mix(peach,mint,f)*(.47-.4*v)*sm(-.5,.5,p.x+cos(f*TAU));
  if(r<.27){p=ring(a,.585+.01*rn.x,.08,.3);c=mix(peach,mint,f)*.11;}
 } else if(id==27||id==28){ // flipping orbit, trance
  float phi=2.*PI*u+.31*b;
  float z=tw*.22;
  p=vec3(1.12*cos(3.*phi+.45*b),.57*sin(2.*phi)+z*cos(phi*4.+b+tw*2.),.55*sin(3.*phi)+z);
  p.xz=rot(.34*b)*p.xz;
  c=mix(iris(w),peach,sm(-.42,.62,p.z))*.69;
  if(id==28){
    float z=filament(Y,31.,step(.33,w));
    float l=a*3.8+z*.66-b*1.18;
    p=vec3(cs(l)*(.08+1.61*u+.22*z*sin(9.*u-b+z)),1.52*u-.7);
    p.yz=rot(.39*sin(b*.67))*p.yz;
    c=mix(sea(v),dusk(u),sm(-.57,.44,z))*.76;
  }
 } else if(id==29){ // standing waves
  float x=X*2.61,z=tw*2.31;
  float d1=length(vec2(x-.57,z)),d2=length(vec2(x+.57,z));
  float y=.246*(cos(d1*5.8-b*2.2)+cos(d2*5.8-b*2.2))*(.77+.51*bas);
  p=vec3(x,y,z);
  p.yz=rot(.26+.22*cos(b*.52))*p.yz;
  p.xz=rot(.35*sin(.43*b))*p.xz;
  p.xy=rot(.13*sin(.32*b))*p.xy;
  c=mix(sea(v),peach,sm(-.46,.42,x))*(.76+y*1.25);
