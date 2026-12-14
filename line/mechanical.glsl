vec3 dial(vec2 q,float turn,float open,float mood){
 vec2 p=q;
 float shade=length(p);
 vec3 base=mix(vec3(.741,.108,.087),vec3(.018,.072,.135),mood);
 vec3 enamel=mix(rice,vec3(.82,.18,.153),mood*.96);
 vec3 night=mix(black,vec3(.048,.021,.074),mood);
 vec3 brass=mix(vec3(.867,.561,.179),vec3(.898,.329,.102),mood);
 vec3 backdrop=mix(base*.716,base*1.14,sm(1.4,-.83,q.y+q.x*.58));
 vec3 c=paper(p,backdrop);
 float shine=exp(-sq(2.25*(q.y+.86*q.x+.62)));
 c+=shine*vec3(.113,.043,.05);
 float a=safeA(p);
 float r=length(p);
 c=mix(c,night,hoop(p,1.043,.008)*.69);
 c=mix(c,night,disk(p-vec2(.017,.052),1.003)*.79);
 c=mix(c,brass*(.782+.184*cos(3.*a-.56)),disk(p,1.007));
 c=mix(c,night,disk(p,.941));
 c=mix(c,enamel*(.89+.069*sin(a-.7)),disk(p,.912));
 c=mix(c,night,disk(p,.877));
 c=mix(c,rice*.84,disk(p,.848));
 float n=clamp(floor(mod(turn+.34+.262-a,TAU)/.525),0.,10.);
 vec2 numeral=cs(.34+turn-n*.525)*.718;
 float text=gph(int(n+1.)%10,(p-numeral)/.186);
 c=mix(c,n==9.?rust:night,text*step(n,9.1));
 float u=.34+turn;
 float i=floor(mod(u+.262-a,TAU)/.525);
 float hole=length(p-cs(u-.525*i)*.719)-.116;
 if(i>9.)hole=2.;
 vec3 face=mix(enamel*.84,enamel,sm(.41,-.65,p.x+p.y));
 face+=.096*shine+.038*sin(a*3.+.6);
 face=mix(face,brass,sm(.01,.0,abs(r-.555)));
 float side=min(.023,open*.031);
 float h=hole;
 face*=1.-.52*sm(.021,-.009,h);
 face+=.21*sm(.007,.002,abs(h-.022));
 c=mix(c,face,fill(max(max(r-.864,.53-r),-h)));
 c=mix(c,brass*(.86+.12*cos(a*4.)),disk(p,.534));
 c=mix(c,night,disk(p,.504));
 c=mix(c,enamel,disk(p,.481));
 c=mix(c,night,hoop(p,.44,.005));
 c=mix(c,night,hoop(p,.407,.003));
 float stamp=handset(p-vec2(.0,.018),.29,.03);
 c=mix(c,mix(base,night,.21),stamp);
 for(int n=-1;n<=1;n++){
  float arch=hoop(p+vec2(.0,.02),.202+float(n)*.035,.006)*sm(-.069,-.11,p.y)*sm(.135,.071,abs(p.x));
  c=mix(c,mix(base,night,.14),arch*(.43+.34*sin(b*4.2+float(n))));
 }
 vec2 stop=rot(-.85)*p;
 float guard=rect(stop-vec2(.845,.0),vec2(.23,.041))-.016;
 c=mix(c,night,fill(guard-.014));c=mix(c,brass*1.13,fill(guard));
 c=mix(c,rice,disk(stop-vec2(.99,0.),.026));
 if(open>.001){
   float g=hoop(p,1.13+.22*open,.006)+hoop(p,1.15+.22*open,.0025);
   float teeth=abs(fract(a/TAU*60.)-.5);
   g+=sm(.067,.032,teeth)*win(1.148+.22*open,1.205+.22*open,r,.003);
   c=mix(c,enamel,sat(g)*open);
 }
 return c;
}
vec3 timepiece(vec2 p,float phase){
 vec3 c=paper(p,black);
 float r=length(p),a=safeA(p);
 vec3 day=mix(vec3(.169,.63,.72),vec3(.998,.594,.214),.5+.5*sin(phase*TAU));
 vec3 sky=mix(black,day,.39+.58*sm(-.87,.3,p.y));
 sky=mix(sky,rice,disk(rot(phase*11.)*p-vec2(.56,0),.13));
 float sea=sm(.05,.06,p.y);
 sky=mix(sky,cyan*.56+ice*.11*sin(151.*p.y+.46*b),sea);
 c=mix(c,sky,disk(p,.766));
 c=mix(c,rice,hoop(p,.768,.01)+hoop(p,.828,.003));
 float teeth=abs(fract(a/TAU*60.+.5)-.5);
 c=mix(c,rice,sm(.066,.018,teeth)*win(.703,.752,r,.002));
 for(int j=0;j<2;j++){
    float k=float(j);
    vec2 d=rot(-phase*(k*17.+3.)-1.83)*p;
    c=mix(c,j==0?gold:rust,fill(seg(d,vec2(-.145,0.),vec2(.426+k*.224,0.))-.018+.01*k));
 }
 c=mix(c,rice,disk(p,.043));
 c=mix(c,black,disk(p,.024));
 return c;
}
vec3 change(vec2 p,float phase,bool time){
 float side=1.-2.*sm(.23,.72,phase);
 float x=p.x+.195*p.y-.36*side;
 vec3 left=time?vec3(.98,.578,.194):rust;
 vec3 right=time?vec3(.032,.167,.306):cyan;
 vec3 c=paper(p,mix(left,right,sm(-.006,.006,x)));
 float a=phase*PI;
 if(time){
   float y=p.y-.43+.34*sin(3.*p.x+1.);
   vec2 q=p-vec2(-1.03*cos(a),.124-.399*sin(a));
   vec2 m=p-vec2(1.03*cos(a),-.218+.417*sin(a));
   float sun=disk(q,.324);
   float moon=disk(m,.307)*(1.-disk(m-vec2(.119,-.086),.268));
   c=mix(c,rice,sat(sun+moon));
   for(int i=0;i<3;i++){
    float v=float(i);
    float curve=p.y-.24-v*.16-.135*sin(p.x*(3.1+v*.51)+phase*5.6+3.*v)-.024*cos(11.*p.x-2.*phase);
    c=mix(c,mix(ice,navy,.38+.25*v),fill(-curve));c=mix(c,rice,stripe(curve,.009));
   }
 }else{
   for(int j=0;j<2;j++){
    float k=float(j),sgn=2.*k-1.;
    vec2 q=p-vec2(.831*sgn*cos(a),.359*sgn*sin(a));
    q=rot(.072*sgn*cos(a))*q;
    float radius=.463+.119*(.5+sgn*.5*side)+.018*tick-.194*pow(sin(a),4.);
    float val=gph(j==0?(lens==0?10:11):12,q/(1.62*radius));
    c=mix(c,rice,disk(q,radius));
    c=mix(c,rice,hoop(q,radius+.049,.008));
    c=mix(c,rice,hoop(q,radius+.083,.003));
    c=mix(c,j==0?rust:cyan,val);
   }
 }
 return c;
}
vec3 diagram(vec2 p,int code){
 bool night=(code==16||code==20||code==25||code==40);
 vec3 bg=night?navy:rice;
 vec3 stroke=night?ice:black;
 vec3 c=paper(p,bg);
 float fine=.146;
 vec2 g=abs(fract(p/fine+.5)-.5)*fine;
 c=mix(c,stroke,max(stripe(g.x,.00068),stripe(g.y,.00068))*.164);
 if(code==13){
    vec2 q=rot(-.152)*p;
    float k=sm(.18,.76,f);
    for(int i=0;i<6;i++){
     float z=float(i)*.2;
     vec2 center=vec2(.512,-.38)*(z-.5)*k;
     vec2 w=q-center;
     w.x+=w.y*(.16+k*.15);
     float mask=fill(rect(w,vec2(.594,.428)));
     float dotmask=rdot(w,.141,.024+.015*lo);
     float show=sm(z*.37-.13,z*.37+.1,f);
     c=mix(c,z>.45?cyan:rust,mask*dotmask*show*(.68+.28*z));
     c=mix(c,stroke,fill(abs(rect(w,vec2(.574,.428)))-.002)*show*(.23+.49*k));
    }
 }else if(code==14){
   float ar=safeA(p);
   float r=.565+.048*sin(PI*f);
   float a=TAU*sm(.0,.82,f);
   float plane=mod(ar+1.5708+TAU,TAU);
   c=mix(c,cyan,disk(p,r)*.073);
   c=mix(c,cyan,hoop(p,r+.029,.0044));
   c=mix(c,rust,hoop(p,r,.016)*sm(a+.009,a,plane));
   vec2 end=cs(a-1.5708)*r;
   c=mix(c,stroke,fill(seg(p,vec2(0.),end)-.004));
   c=mix(c,stroke,hoop(p,.693,.002));
   c=mix(c,stroke,sm(.064,.015,abs(fract(plane/TAU*90.)-.5))*win(.657,.696,length(p),.002));
   c=mix(c,rust,disk(p-end,.058));c=mix(c,stroke,disk(p,.033));
 }else if(code==15||code==17){
   float val=code==17?1.-sm(.44,.78,f):1.;
   float k=3.31*p.x-2.1*f;
   float y=.42*sin(k)*val;
   float d=(p.y-y)/sqrt(1.+sq(1.3902*cos(k)*val));
   c=mix(c,cyan,fill(max(p.y-y,-p.y))*.1);
   c=mix(c,black,stripe(p.y,.003)*.58);
   c=mix(c,rust,stripe(d,.011));
   if(code==15){
    float x=mix(-1.02,1.02,ramp(f));
    float kk=3.31*x-2.1*f;
    vec2 q=vec2(x,.42*sin(kk));
    vec2 tangent=vec2(.927,1.3902*cos(kk)*.927);
    c=mix(c,cyan,fill(seg(p,q-tangent,q+tangent)-.006));
    c=mix(c,black,disk(p-q,.066));c=mix(c,rice,disk(p-q,.037));
   }
 }
 if(code!=20&&code!=40){
   for(int j=0;j<2;j++){
     float s=float(2*j-1);
     vec2 q=p-vec2(s*1.389,.03*sin(b*1.05+s));
     float a=s*1.563+.07*sin(b*1.11+s);
     vec3 tone=j>0?(night?ice:cyan):(night?pink:rust);
     c=mix(c,bg,disk(q,.398));
     c=mix(c,tone,handset(q,.386,a));
     if(code==13||code==14||code==16){
      vec2 w=vec2(s*q.x+.22,q.y);
      for(int n=1;n<=3;n++){
       float k=float(n);
       c=mix(c,tone,hoop(w,.133+k*.063,.006)*sm(-.08,-.18,w.x)*sm(.162,.064,abs(w.y))*(.33+.28*sin(b*2.7-k)));
      }
     }
   }
 }
 return c;
}
