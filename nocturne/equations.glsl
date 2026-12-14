} else if(id==9||id==19||id==44){ // swallowtail, ink veins traced in gold
  float k=w<.5?-1.:1.;
  float C=filament(u,14.,r<.19?1.:0.);
  float phi=mix(-1.25,1.13,C);
  float theta=phi+.052*sin(8.*C);
  float edge=.19+.91*pow2(sin(phi*2.04+PI*.44))*.32
    +.82*exp(-pow2((phi-.65)*1.75))+.41*exp(-pow2((phi+.63)*2.8))
    +.22*exp(-pow2((phi+.96)*21.))+.024*cos(phi*45.);
  float st=pow(v,.59);
  if(r>.79)st=1.-rb.z*.045;
  if(r>.68&&r<.79)st=.88+.025*cos(phi*37.)+.012*rn.x;
  float d=edge*st;
  p=vec3(cos(theta)*d, sin(theta)*d*.81+.06*sin(3.*phi), .16*sin(st*PI)*sin(3.*phi));
  float flap=.46+.51*sin(2.2*b+.8*sin(t*3.));
  p.xz=rot(-flap+.28*d)*p.xz;p.x*=k;
  c=mix(mauve,sea(.82),sm(.08,.97,st))*(.45+.3*cos(phi*36.));
  if(st>.965||r<.19)c=mix(sky,peach,sm(.24,1.,st))*.39;
  if(r>.68&&r<.79)c=mix(mint,pearl,w)*.52;
  if(rb.w<.034){p=vec3(.012*rn.x,Y*.215,.012*rn.y);c=peach*.11;}
  if(rb.w>.982){p=vec3(k*(.015+.139*u),.136+.204*sin(u*PI*.55),-.02*u);c=gold*.22;}
  p.xy=rot(.15*sin(b*.4))*p.xy;
  p.xz=rot(.46*sin(b*.29))*p.xz;
  p.y+=.06*sin(b*1.15);c*=.66+.31*sm(-.5,.4,p.y);
  if(id==9){p*=.8+.57*f*f;p.x+=.33*sin(b*.34);}
  if(id==19){p*=1.02+.23*sin(.48*b);p.x+=.29*cos(.5*b);}
  if(id==44){p*=.71-.41*smo(f);p.y+=.21+.17*f;p.x+=.55*sin(b*.3);c*=.68;}
 } else if(id==10){ // give a dimension to a plane
  float n=13., level=sm(.18,.72,f);
  p=vec3(filament(X,n*.5,w<.96?1.:0.),filament(Y,n*.5,w<.96?1.:0.),round(r*10.)/5.-1.);
  p.z*=level;
  p.xz=rot(.15+b*.41)*p.xz;
  p.yz=rot(.29+.32*sin(b*.35))*p.yz;
  p.xy=rot(.18*f)*p.xy;p*=.547;
  c=(r<.89?spectrum(.14+.7*u):gold)*(.063+.094*level);
  if(abs(round(X*n*.5))==6.||abs(round(Y*n*.5))==6.)c*=1.71;
  p-=rn.xyz*.001;
 } else if(id==11){
  float d=.672+tw*.043*sin(a*4.+b*1.1+tw*2.);
  p=ring(a,d,.3*sin(b*.62),.17*b);
  c=mix(sky,mint,v)*.18;
  if(r<.29){
   p=ring(a,.754+.018*floor(w*3.),.3*sin(b*.62),.17*b);c=metal(w)*.14;
  }
  if(r>.83){p=ring(floor(u*120.)/120.*TAU,.68+.048*w,.3*sin(b*.62),.17*b);c=pearl*.10;}
  if(r>.955){p=ring((b-72.)*PI*.25,.67*v,.3*sin(b*.62),.17*b);c=gold*.1;}
 } else if(id==12){ // tangent follows analytical derivative
  float q=X*2.13;
  float phi=q*3.7-.53*b;
  p=vec3(q,.423*sin(phi+tw*.5)+.04*tw,.265*tw*cos(phi*.6));
  c=mix(sky,mint,v)*(.48+.28*cos(10.*tw+phi));
  if(r<.225){
    float x=sinex(),m=1.5651*cos(x*3.7-.53*b);
    float z=X*1.23;
    p=vec3(x+z,.423*sine(x)+z*m+.005*rn.z,0);
    c=metal(v)*(.08+.14*(1.-abs(X)));
  }
 } else if(id==13){
  float h=tw*.14*cos(a*3.+b*.47+tw*3.);
  p=vec3(1.05*sin(a),(.485+h)*sin(a*2.),.34*cos(a)+tw*.12);
  p.xy=rot(.105*sin(.4*b))*p.xy;
  p.yz=rot(.62*sin(.68*b))*p.yz;
  c=mix(sea(v),metal(v),sm(-.27,.27,p.z))*(.38+.19*sin(a*6.+.31*b));
 } else if(id==14){
  float q=X*2.16;
  float d=(.41+.1*tw)*(1.-sm(.5,.79,f));
  p=vec3(q,d*sin(4.*q-b*1.73+tw*.37)+tw*.017,.34*tw);
  c=(w>.68?gold:mint)*(.16+d*1.1);
 } else if(id==16){ // iris macro
  float phi=filament(a,105.,.93);
  float d=.19+.48*v;
  p=vec3(cs(phi+.042*sin(d*12.+3.*a+t))*d,.25-.42*d);
  c=mix(sea(.96),iris(w),smo(.5+.5*cos(3.*phi+b)))*(.41+.39*cos(131.*phi+3.*v));
  if(r<.29){
    p=vec3(1.36*X,sg*(.57+.06*tw)*pow(max(.0,cos(1.57*X)),1.35),.13*X);
    c=mix(peach,pearl,v)*.39;
  }else if(r<.41){p=vec3(cs(a)*(.188+.049*v),.35);c=metal(r)*.062;}
  else if(r<.61){p=ring(a,.73+.008*floor(w*4.),0.,0.);c=sea(v)*.16;}
  float open=1.-.99*sm(.64,.88,f);
  if(r>.29&&abs(p.y)>.56*open*cos(p.x*1.17))c*=.008;
  if(r<.29)p.y*=open;
  p*=.95+.4*f;
 } else if(id==17){
  float volume=.46*pow(abs(Y),.81)*(.69+.31*sm(.1,.47,abs(Y)));
  p=vec3(cs(a)*volume,Y*.68);
  c=mix(sea(.47),pearl,v)*.41;
  if(r<.44){
    p.xy*=sqrt(w);c=metal(w)*.51;
    if(Y<0.&&Y>-.13-.78*f)c*=.01;
    if(Y>0.&&Y<.72-.61*f)c*=.01;
  }
  if(r<.097){p.xy*=.057;p.z=(fract(u+1.53*b)-.5)*1.24;c=peach*.052;}
  if(r>.885){p.xy=cs(a)*(.45+.055*v);p.z=sg*.683;c=metal(w)*.3;}
  p.yz=rot(-1.76+.27*sin(b*.41))*p.yz;p.xy=rot(.08+.21*f+PI*sm(.26,.75,f))*p.xy;
