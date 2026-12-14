#version 430
in vec2 uv;
uniform sampler2D field,blur1,blur2,blur3,randomMap,words,scene;
uniform float t,b,punch,bas,hi,px,red,nightfall,ends,warm,pool,flare,sunrise;
uniform vec3 blue,amber;
uniform vec4 printCue,cel;
uniform float masking,skyline;
layout(location=0) out vec4 frame;
float sat(float x){return clamp(x,0.,1.);}
float sq(float x){return x*x;}
float s(float a,float b,float x){x=sat((x-a)/(b-a));return x*x*(3.-2.*x);}
float grain(vec2 x){return fract(52.982*.99999*fract(dot(x,vec2(.06711056,.00583715))));}
float noise(vec2 p){return textureLod(randomMap,p*(1./1024.),0.).r;}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float wind(vec2 p){
 float h=noise(p)*.51;
 mat2 m=mat2(1.62,1.18,-1.18,1.62);
 p=m*p+t*.018;h+=.266*noise(p);
 p=m*p;h+=.133*noise(p);p=m*p;h+=.071*noise(p);p=m*p;h+=.03*noise(p);
 return h;
}
vec3 dust(vec2 p){
 vec2 z=rot(-.43+.19*sin(t*.091))*p;z.x+=t*.012;z.y+=.11*sin(t*.17);
 float i=wind(z*2.+vec2(.15*t,5.));
 float n=wind(z*6.+i*3.5);
 float f=wind(z*26.+n*4.5+36.7);
 float along=exp(-sq((z.y+.19*sin(z.x*3.+t*.1)+.43*(n-.4))*1.84));
 float h=.16+.71*along;
 float puff=pow(sat((i*.50+n*.35+f*.15-.27)*1.7),3.)*h;
 float glow=exp(-.85*dot(p,p));
 vec3 ether=mix(vec3(.026,.061,.36),vec3(.012,.29,.54),sat(i*2.+p.x*.41-.4));
 ether=mix(ether,vec3(.32,.065,.36),warm*(.56+.44*n));
 ether=mix(ether,vec3(.45,.016,.078),red);
 vec3 base=vec3(.00062,.00105,.00348)*(1.-.65*red);
 return base+ether*(.015*(.85+.36*bas)*glow+.34*puff+.012*along*i+.003*hi*glow);
}
vec3 beacon(vec2 q,vec3 shade,float v){
 if(v<=.001)return vec3(0.);
 float amp=v*(.97+punch*.078+.09*hi);
 q/=max(.06,sqrt(amp));
 float d=length(q);
 float l=dot(q,q);
 vec2 k=abs(rot(.055*sin(t*.54))*q);
 float cross=exp(-k.x*12.5-k.y*1550.*sat(.15+k.x*10.))+exp(-k.y*9.8-k.x*1560.*sat(.15+k.y*10.));
 k=abs(rot(.76)*q);
 float rays=exp(-k.x*23.-k.y*1113.)+exp(-k.y*23.-k.x*1113.);
 float halo=.0045/(l+.00075)*exp(-d*6.8);
 float horiz=exp(-abs(q.x)*2.7-abs(q.y)*261.)*.31;
 return amp*(shade*(halo+cross*2.1+rays*.58+horiz+.097*exp(-d*4.8))+
  vec3(1.,.92,.74)*(exp(-l*3970.)*4.+cross*.22));
}
vec3 water(vec2 p,float shore,vec3 B,vec3 A){
 float h=shore-p.y;
 float d=clamp(h,.0,1.45);
 vec2 at=vec2(p.x/(d+.32),4./(d+.22));
 float v=noise(at*vec2(11.,18.)+vec2(.33*t,t*2.6));
 float v2=noise(at*vec2(33.,54.)+t*1.92);
 float rip=v*.67+v2*.33-.5;
 vec2 ref=vec2(.5+p.x*.28125,.5+shore*.5+.5*h*(1.36+v*.72));
 ref+=vec2(rip*d*.109,rip*d*.62);
 vec3 g=texture(blur1,ref).rgb+texture(blur2,ref).rgb*1.8+texture(blur3,ref).rgb*1.8;
 float shimmer=pow(v*.69+v2*.31,5.)*5.7;
 vec3 sh=A*(exp(-sq((p.x-amber.x)/(.086+.35*d)))*amber.z)+B*(exp(-sq((p.x-blue.x)/(.084+.34*d)))*blue.z);
 vec3 color=mix(vec3(.014,.049,.13),vec3(.125,.019,.034),red);
 g+=sh*.12+color*.54*exp(-1.3*p.x*p.x);
 vec3 w=(g*(.042+shimmer)+vec3(.001,.002,.005))*exp(-d*3.2);
 return w;
}
void main(){
 vec2 p=vec2((uv.x-.5)*3.55555556,1.-2.*uv.y);
 vec2 q=vec2(uv.x,1.-uv.y);
 vec3 B=mix(vec3(.066,.63,1.),vec3(1.,.018,.051),red);
 vec3 A=mix(vec3(1.,.409,.071),vec3(1.,.113,.044),red);
 vec3 stars=beacon(p-blue.xy,B,blue.z)+beacon(p-amber.xy,A,amber.z);
 vec3 bg=dust(p)*nightfall;
 float y=p.y-skyline;
 if(pool>.005){
   vec3 glow=mix(vec3(.18,.31,.85),vec3(.99,.083,.044),red);
   bg+=glow*(.32*exp(-abs(y)*91.)+.059*exp(-abs(y)*7.4))*exp(-.87*p.x*p.x)*pool;
 }
 if(sunrise>.001){
   float lim=length(p-vec2(0.,.125))-.589;
   vec3 dusk=mix(vec3(1.,.41,.12),vec3(.096,.49,1.),s(199.,207.,b));
   bg=mix(bg,vec3(.0012,.0006,.004),sunrise*s(.0,-.005,lim));
   bg+=dusk*sunrise*(.033*exp(-abs(lim)*4.8)+.48*exp(-abs(lim)*83.))*s(-.008,.0,lim);
 }
 vec3 glow=texture(blur1,q).rgb*.73+texture(blur2,q).rgb*.74+texture(blur3,q).rgb*1.05;
 vec3 inraw=texture(field,q).rgb;
 vec3 lum=bg+inraw*1.48+glow+stars;
 lum+=mix(vec3(.46,.58,1.),vec3(1.,.025,.022),red)*flare*(.19+.92*exp(-dot(p,p)*1.53));
 if(pool>.001&&y<.0)lum=mix(lum,water(p,skyline,B,A),pool*s(.0,-.014,y));
 float vign=1.-.68*smoothstep(.58,2.28,length(p*vec2(.89,1.11)));
 lum*=vign;
 float tint=printCue.y;
 if(tint>0.)lum*=1.-.83*exp(-sq(p.y*2.27))*tint;
 // A soft shoulder preserves hue at the peaks of the emission.
 float over=max(max(lum.r,lum.g),lum.b);
 lum*=(1.0+.10*min(1.,over))/(1.+.158*max(.0,over-.41));
 vec3 col=pow(max(vec3(0),vec3(1.)-exp(-lum*1.37)),vec3(.497));
 if(cel.x>.0001){
   vec2 coord=vec2(.5+cel.z,.5+cel.w)+(uv-.5)/cel.y;
   vec3 plate=texture(scene,coord).rgb;
   if(red>.01){
     float k=dot(plate,vec3(.421,.39,.189));
     vec3 ink=mix(vec3(.052,.014,.065),vec3(.96,.084,.168),pow(k,2.68));
     ink+=vec3(.17,.71,.72)*pow(k,9.);
     plate=mix(plate,ink,red*.92);
   }
   float fromStar=length((p-vec2(.0,.22))*vec2(.8,1.));
   float show=cel.x*1.91-.65*fromStar-.04+masking*.27*(noise(p*8.)-.5);
   float opacity=s(-.12,.46,show)*s(.0,.46,cel.x);
   vec3 edge=vec3(1.,.78,.43)*exp(-sq((show-.18)*9.7))*.64;
   vec3 flare=1.-exp(-(stars*.43+inraw*.44+glow*.21));
   // The ink in the two illuminated portraits catches the starlight before the colour.
   if(red<.55){
    vec2 tex=1.72/vec2(textureSize(scene,0));
    vec3 dx=texture(scene,coord+vec2(tex.x,0.)).rgb-texture(scene,coord-vec2(tex.x,0.)).rgb;
    vec3 dy=texture(scene,coord+vec2(0.,tex.y)).rgb-texture(scene,coord-vec2(0.,tex.y)).rgb;
    float etch=sat(1.43*length(dx)+1.27*length(dy));
    float point=grain(floor(coord*vec2(1462.,816.)));
    vec3 line=mix(vec3(.36,.66,1.),vec3(1.,.65,.26),sat(.56+sin(8.*p.y+2.*p.x-4.*t)*.51));
    float lantern=s(.01,.33,cel.x)*s(.81,.53,cel.x);
    vec3 drawing=col*.19+line*etch*(.39+point*.84)+plate*pow(point,5.)*.54+flare*.9;
    col=mix(col,drawing,lantern);
    opacity*=s(.42,.84,cel.x);
   }
   col=mix(col,1.-(1.-plate)*(1.-flare),opacity)+edge*opacity;
   float grains=noise(p*2.5+vec2(.0,-.7*t));
   col+=pow(max(0.,grains-.38),4.)*vec3(.55,.41,.13)*opacity;
 }
 // A small number of bright diffraction points, at several depths.
 if(nightfall>.02){
  vec2 grid=p*vec2(4.5,4.5)+vec2(.13*t,-.26*t);
  vec2 cell=floor(grid);float a=grain(cell*7.47+.27);
  if(a>.76){
   vec2 k=abs(fract(grid)-.5-.67*(vec2(grain(cell+5.13),grain(cell*4.23))-.5));
   float d=length(k);
   float fire=pow(.5+.5*sin(39.*a+2.57*t),6.)*s(.76,.96,a);
   float blade=exp(-k.x*224.-k.y*14.)+exp(-k.y*224.-k.x*14.);
   vec3 sparkle=mix(B,A,step(.82,a))*(.28*blade+.51*exp(-d*49.)+.093*exp(-d*11.))*fire;
   col+=(1.-col)*sparkle*nightfall*s(.155,.06,d);
  }
 }
 // Keep the shadows in the red movement in the plum / carmine gamut.
 if(red>.0){
    vec2 mauve=col.r*vec2(.172,.303);
    col.gb=mix(col.gb,max(col.gb,mauve),s(.0,.51,red));
 }
 if(tint>.001){
   vec2 st=vec2((uv.x-.5)/printCue.w+.5,(uv.y-.5)/(printCue.w*850./2160.)+.5);
   if(st.y>0.&&st.y<1.&&st.x>=0.&&st.x<1.){
    vec4 title=texture(words,st);
    col=mix(col,title.rgb,title.a*tint);
   }
 }
 if(printCue.x>.001){
   float a=printCue.x;
   float fade=s(.64,.92,uv.y);
   float protect=fade*exp(-.26*pow(abs(p.x),4.))*.87;
   col*=1.-protect;
   vec2 st=vec2(uv.x,(uv.y-.81)*6.75);
   if(st.y>0.&&st.y<1.){
     float written=texture(words,st).a;
     float shadow=texture(words,st-vec2(.00056,.012)).a;
     float acc=s(-.006,.006,printCue.z-uv.x);
     vec3 target=mix(vec3(.86,.89,.99),vec3(1.,.822,.583),.92*acc);
     if(st.y>.51)target=vec3(1.,.973,.944);
     col=mix(col*(1.-shadow*.66*a),target,written*a);
   }
 }
 float noiseLevel=(grain(gl_FragCoord.xy+t*.7)-.5)*.010;
 frame=vec4(clamp((col+noiseLevel)*ends,0.,1.),1.);
}
