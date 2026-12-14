vec3 stamp(vec3 under,vec2 q,float radius,int id,float angle){
 vec2 p=(rot(angle)*q)/radius;
 float d=rect(p,vec2(1.));
 vec2 m=abs(p);
 if(d>.21)return under;
 float sh=rect(p-vec2(.036,.056),vec2(1.017));
 vec3 c=under*(1.-.54*sm(.145,-.048,sh));
 float edge=min(length(vec2(fract(m.x*9.+.5)-.5,(m.y-1.)*9.)),length(vec2(fract(m.y*9.+.5)-.5,(m.x-1.)*9.)));
 float mask=fill(max(d,(.315-edge)/9.));
 vec3 hue=(id==1?vec3(.28,.18,.493):id==2?rust:cyan);
 vec3 texturePaper=paper(p,rice);
 vec3 artPaper=texture(specimens,vec2(float(id-1)/3.,-.018)+(p+.97)*vec2(.169,.513)).rgb;
 vec3 pigment=mix(texturePaper,artPaper,fill(rect(p,vec2(.851))));
 pigment=mix(pigment,hue,stripe(rect(p,vec2(.878)),.011));
 pigment=mix(pigment,hue,stripe(rect(p,vec2(.835)),.0027));
 for(int i=-1;i<=1;i+=2){
   vec2 k=abs(p)-vec2(.808);
   pigment=mix(pigment,hue,disk(k,.025));
 }
 return mix(c,pigment,mask);
}
vec3 airmail(vec2 p){
 float local=b-152.;
 vec3 c=paper(p,vec3(.059,.277,.306));
 vec2 q=rot(.14)*p;
 float corner=rect(q,vec2(1.47,.974));
 c=mix(c,paper(p,sand),fill(corner));
 float band=fract(3.28*(q.x-q.y*.49));
 vec3 tri=mix(rust,navy,step(.5,band));
 c=mix(c,tri,fill(abs(corner+.08)-.034)*sm(.42,.39,fract(band*2.)*.5));
 float sep=stripe(q.x-.279,.002)*sm(.81,.79,abs(q.y));
 c=mix(c,black,.2*sep);
 c=mix(c,navy,.37*stripe(fract(q.y*6.3+.31)-.5,.014)*win(.412,1.281,q.x,.007)*win(-.22,.51,q.y,.007));
 c*=1.-.18*sm(.61,.48,fbm(q*1.4+vec2(.17*t,.15)));
 if(lens==0){
  float ease=sm(.0,.66,f);
  vec2 center=vec2(-.18*ease,-.02);
  vec2 sz=mix(dim*.5,vec2(1.09,.613),ease);
  vec2 k=rot(.087*ease)*(p-center);
  c*=1.-.43*sm(.13,-.12,rect(k-vec2(.0,.049),sz+.061));
  c=mix(c,rice,fill(rect(k,sz+.059)));
  vec2 at=k/(2.*sz)+.5;
  vec3 printImg=scene(4,at);
  c=mix(c,printImg,fill(rect(k,sz)));
  if(f>.63){
   float g=sm(.63,.78,f);
   vec2 w=(rot(-.19)*(p-vec2(.812,.31+1.02*(1.-g))))/(.66+.35*(1.-g))+.5;
   c=mix(c,rust,texture(postmark,w).a*.89*fill(rect(w-.5,vec2(.499))));
  }
  return c;
 }
 float home=sm(182.8,185.4,b);
 for(int i=1;i<=3;i++){
   float n=float(i-1);
   if(b<159.87+8.*n)continue;
   float slide=sm(159.89+8.*n,161.72+8.*n,b);
   float enter=1.-slide;
   float old=sm(167.46+8.*n,169.17+8.*n,b);
   vec2 parked=vec2(-.946+n*1.0,-.051+.067*cos(n*2.+3.));
   vec2 store=vec2(-1.12+.31*n,.086-.28*n);
   vec2 place=mix(vec2(.11+.087*sin(.68*t),-.018),store,old);
   place=mix(place,parked,home);
   place+=vec2(.41*enter,-2.54*enter);
   float factor=mix(mix(.654-.019*cos(3.*sat((b-160.-8.*n)/8.)),.404,old),.472,home);
   float angle=mix(mix(.121-.23*mod(n,2.)+.027*cos(1.16*b),-.24+.19*n,old),.09*sin(n*4.+.66),home);
   c=stamp(c,p-place,factor+.14*enter,i,angle+enter*.38);
 }
 if(b>185.){
   float drop=1.-sm(185.5,186.14,b);
   vec2 w=(rot(.181)*(p-vec2(.046,.159-2.*drop)))/(1.22+.44*drop)+.5;
   c=mix(c,vec3(.63,.102,.071),texture(postmark,w).a*.95*fill(rect(w-.5,vec2(.496))));
 }
 return c;
}
vec3 paired(vec2 p){
 float a=sm(231.,238.,b);
 float w=.443+.103*cos(b*.91);
 float i=sm(-.013,.013,p.x);
 vec3 c=paper(p,mix(rust,cyan,i));
 float r=length(p);
 vec2 j=p;
 j=rot((1.-a)*.44*sin(1.61*b))*j;
 float mask=hoop(j,.752,.011)+hoop(j,.685,.003);
 c=mix(c,rice,mask*a*.71);
 for(int k=0;k<2;k++){
   float signX=float(2*k-1);
   vec2 q=j-vec2(signX*(.86-.51*a),0.);
   float phone=handset(q,.561+.092*a,signX*(1.44+.13*a));
   c=mix(c,rice,phone);
   c=mix(c,signX<0.?pink:ice,hoop(p,.311+.09*sin(2.*b),.008)*.8);
 }
 return c;
}
vec3 leftBehind(vec2 p){
 float l=0.;
 for(int i=0;i<6;i++){
   float v=241.78+2.*float(i)+step(3.,float(i));
   l+=sm(v-.42,v+.51,b);
 }
 float d=p.x+.13*p.y;
 vec3 c=scene(5,crop(uv,vec2(.477,.516),1.083+.12*f,-.012));
 vec3 v=scene(6,crop(uv,vec2(.658,.524),1.544-.18*f,.0));
 float k=1.-sm(251.52,254.04,b);
 float shutter=sm(.278,.261,abs(fract(d*1.68) - .5));
 float fade=sm(d-.127,d+.027,.27*l);
 float w=sm(-.012,.012,d);
 c=mix(c,v,w*k);
 c=mix(c,vec3(.013,.034,.067),w*fade*k*(.61+.16*shutter));
 c=mix(c,rice,stripe(d,.0035)*k);
 return c;
}
vec3 scatter(vec2 p){
 float lines=8.,site=floor(uv.x*lines),id=hash(site);
 float q=sm(.006+id*.46,.418+id*.67,f);
 vec3 c=scene(5,crop(uv,vec2(.58,.54),1.451,-.032));
 vec2 tile=vec2((site+.5)/lines,.46);
 vec2 moved=(uv-tile)*dim;
 vec2 local=rot((.5-id)*.65*q)*moved-vec2(0.,q*3.73*(.88+.41*id));
 vec2 sampleAt=vec2(local.x/dim.x+tile.x,local.y*.5+tile.y);
 int pic=(int(site)*5+1)%5;
 vec3 memory=paint(pic,crop(sampleAt,vec2(.5),1.01,.0));
 float edge=rect(local,vec2(.212,.74));
 vec3 board=mix(memory,rice,sm(-.038,-.008,edge));
 c=mix(c,board,fill(edge));
 return c;
}
vec3 spindle(vec2 p){
 vec3 c=paper(p,black*.67);
 float a=safeA(p)+b*.64;
 float r=length(p);
 float v=log(.056+r)*2.1;
 float wave=abs(fract((a+v*2.63)/PI)-.5);
 c=mix(c,mix(rust,ice,step(.5,fract((a+v*2.63)/TAU))),sm(.201,.198,wave));
 vec2 q=rot(.6*b)*p;
 c=mix(c,rice,disk(q,.348));
 c=mix(c,navy,handset(q,.297,-.49));
 return c;
}
