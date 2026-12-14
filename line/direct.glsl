vec3 duotone(vec3 c,float satV){
 float l=dot(c,vec3(.244,.626,.130));
 vec3 low=vec3(.059,.045,.098), dark=vec3(.104,.191,.238);
 vec3 v=mix(low,dark,sm(.0,.28,l));
 v=mix(v,vec3(.819,.167,.162),sm(.19,.57,l));
 v=mix(v,vec3(1.,.84,.68),sm(.61,.95,l));
 return mix(c,v,satV);
}
vec3 press(vec2 p,int j){
 float h=mod(float(j),3.);
 float wp=pow(1.-ramp(f*3.),3.);
 float a=(.099+float(j)*.027)*signum(h-.76);
 float turn=1.09*sm(.01,.25,f)-1.09*sm(.26,.93,f);
 vec2 q=rot(a)*(p-vec2(.126*cos(float(j)*2.32),.0));
 float m=1.+.046*float(j)+wp*.16;
 vec3 c=vec3(0.);
 if(j%3==0){
  c=dial(q/((.85+.21*f)*m),turn+float(j)*1.23,tick*.88,.92);
 }else if(j%3==1){
  int img=j<3?0:j<6?2:j<9?1:6;
  vec2 center=j==1?vec2(.29,.55):j==4?vec2(.768,.54):j==7?vec2(.492,.62):vec2(.731,.49);
  vec2 st=center+rot(a)*(uv-.5)*.456/m;
  c=duotone(paint(img,st),.999);
  float halftone=rdot(rot(.813)*p,.017,.004);
  c*=1.-.245*halftone;
 }else{
  float r=length(p);
  float phi=safeA(p);
  vec2 v=rot(3.356+float(j)+f*1.36)*p;
  c=paper(p,vec3(.121,.048,.106));
  float cut=fract(r*5.-f*.766);
  c=mix(c,rust,sm(.36,.355,cut)*.68);
  float d=handset(v,.69+.21*f,-.63);
  c=mix(c,rice,d);
  c=mix(c,black,hoop(p,.73,.017));
  c=mix(c,pink,hoop(p,.82,.003));
  if(j==11)c=mix(c,navy,sm(.6,1.,f));
 }
 return c;
}
vec3 countDown(vec2 p){
 int index=int(clamp(floor(b-343.898),0.,5.));
 float time=fract(b-343.898);
 vec3 c=paper(p,vec3(.088,.045,.094));
 float r=length(p);
 float a=safeA(p)+PI*.5;
 float g=mod(a+TAU,TAU)/TAU;
 float h=.64+.06*sm(.0,.9,time);
 c=mix(c,rust,hoop(p,h,.008));
 c=mix(c,pink,hoop(p,h+.06,.003));
 c=mix(c,vec3(.403,.091,.116),disk(p,h)*sm(g-.002,g+.002,time));
 c=mix(c,rice,gph(index+1,p/(1.24+.12*tick)));
 for(int j=0;j<6;j++){
   vec2 q=p-cs((float(j)-1.5)*PI/3.)*(h+.06);
   c=mix(c,j>index?rust:rice,disk(q,.046));
 }
 return c;
}
vec3 hotline(vec2 p){
 vec3 c=paper(p,vec3(.06,.065,.119));
 float d=length(p);
 float q=cos(.26*b);
 for(int j=0;j<2;j++){
  float i=float(2*j-1);
  vec2 w=p-vec2((.74+.09*cos(.723*b))*i,.063*i*cos(.77*b));
  c=mix(c,rust,hoop(w,.53+.12*cos(2.*b),.013));
  c=mix(c,ice,hoop(w,.68-.08*cos(2.*b),.003));
  c=mix(c,rice,handset(w,.64,i*(1.61+.39*sin(b*.73))));
 }
 return c;
}
vec3 selected(vec2 p){
 vec2 q=p;
 vec2 at=crop(uv,cam.xy,cam.z,cam.w);
 if(seq<=9){
  vec3 c=scene(seq,at);
  if(seq==0){
   vec2 d=(at-vec2(.271,.515))*dim;
   float phi=abs(d.x);
   float z=length(d);
   float ray=sm(.389,.44,phi)*sm(-.09,-.231,d.y);
   for(int i=0;i<3;i++){
    float k=float(i),v=fract(.445*b-.126*k+.41);
    c=mix(c,rice,stripe(z-.48-.245*v,.006)*ray*sin(PI*v)*sm(.6,1.,b)*sm(7.8,6.3,b)*.92);
   }
   c*=.42+.58*sm(-.23,.39,b+.34*uv.x);
  }
  return c;
 }
 if(seq==10){
   float k=mod(max(b-8.,0.),4.);
   float h=sm(.0,1.42,k)-sm(1.66,3.8,k);
   float d=.712+.115*sm(0.,1.,f);
   if(lens==1)d=.827+.611*sm(.0,1.,f);
   p.x+=.21*sin(PI*f)*float(lens);
   return dial(p/d,h*(lens==0?1.88:3.56),sm(.0,.35,f)*sm(1.,.8,f),.0);
 }
 if(seq==11){
   vec2 w=crop(uv,vec2(.357+.23*f,.548),1.416,.0);
   return flyby(scene(4,w),p,b-24.,1);
 }
 if(seq==17){
  vec3 c=scene(3,crop(uv,vec2(.335+.286*f,.549),1.563,.0));
  c=flyby(c,p,b-96.,1);
  float r=.27*(1.-sm(.39,.772,f));
  float d=p.y-r*sin(4.05*p.x-b*1.43);
  c=mix(c,black,stripe(d,.017));
  c=mix(c,rice,stripe(d,.008));
  c=mix(c,rust,disk(vec2(p.x-(3.6*f-1.8),p.y-r*sin(4.05*(3.6*f-1.8)-b*1.43)),.054+.026*vol));
  return c;
 }
 if(seq==18){
   vec2 v=crop(uv,vec2(.5),1.61,.41*sin((b-104.)*1.19));
   return blinds(scene(4,v),p,b-104.);
 }
 if(seq==19)return timepiece(p,f);
 if(seq==21)return airmail(p);
 if(seq==22||seq==23)return change(p,f,seq==23);
 if(seq==24)return spindle(p);
 if(seq==26)return paired(p);
 if(seq==27)return leftBehind(p);
 if(seq==28)return scatter(p);
 if(seq==29){
   vec3 c=scene(7,crop(uv,vec2(.53,.48),1.178,f*.048));
   return mix(duotone(c,.682),black,sm(.5,1.,f)*.51);
 }
 if(seq==30){
   float cut=sm(.12,.93,f);
   vec3 c=dial(rot(-f*f*4.)*p/(1.38-.78*cut),b*.94,1.,f);
   return duotone(c,.44+.48*f);
 }
 if(seq==31)return press(p,lens);
 if(seq==32)return countDown(p);
 if(seq==33){
   vec3 c=paper(p,black*.48);
   q=rot(-.64)*p;
   return mix(c,pink,stripe(q.x,.01+.066*exp(-f*6.))*sm(-1.,.06,q.y+f*3.));
 }
 if(seq==34){
   vec2 v=crop(uv,vec2(.59,.46),1.39+.25*f,-.079+.18*f);
   vec3 c=duotone(scene(7,v),.355+.38*f);
   return flyby(c,p,1.37*(b-352.),2);
 }
 if(seq==35)return hotline(p);
 if(seq==36){
   vec2 q=crop(uv,vec2(.526,.521),1.23+.413*f,.0);
   vec3 c=duotone(scene(5,q),.33);
   float w=sm(.04,.51,f)*sm(1.,.81,f);
   float r=length(p);
   float k=abs(atan(p.y,p.x+.00001));
   float rings=pow(.5+.5*cos(39.*r-5.*b),5.)*sm(.13,.91,r);
   c=mix(c,pink,.57*rings*w);
   return c;
 }
 if(seq==37){
   vec3 c=scene(7,crop(uv,vec2(.5,.51),1.112+.08*sin(PI*f),.0));
   return duotone(c,.4+.5*f);
 }
 if(seq==38){
   vec3 c=paper(p,rice);
   vec2 q=rot(-.045)*p;
   c=mix(c,navy,stripe(fract((q.y+.713)/.184+.5)-.5,.006)*.24);
   c=mix(c,rust,stripe(q.x+1.286,.002)*.47);
   return c;
 }
 if(seq==39){
   vec3 c=scene(1,crop(uv,vec2(.58,.425),1.385-.146*f,.0));
   return c*vec3(.922,.83,.769);
 }
 if(seq==41){
   vec3 c=paper(p,navy);
   float d=length(p);
   c=mix(c,black,sm(.16,1.5,d)*.82);
   return c;
 }
 return diagram(p,seq);
}
void main(){
 vec2 p=(uv-.5)*dim+vec2(0.,.128);
 frame=vec4(clamp(selected(p),.0,1.),1.);
}
