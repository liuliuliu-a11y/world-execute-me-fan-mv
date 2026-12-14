#version 430
uniform sampler2D field,glow,noiseTex;
uniform vec3 wash,flarecol;
uniform float maskzone,graph,console;
uniform float time,fault,flare,lum,stepper,star,fade,grade,quiet;
uniform vec2 fp;
in vec2 uv;
out vec4 color;
float hash(vec2 p){
 vec3 p3=fract(p.xyx*vec3(.1031,.1030,.0973));
 p3+=dot(p3,p3.yzx+33.33);
 return fract((p3.x+p3.y)*p3.z);
}
vec3 neb(vec2 p){
 vec2 q=vec2(p.x*.28,p.y*.42)+.052*vec2(cos(time*.23),sin(time*.31));
 vec3 n=texture(noiseTex,q*.27).rgb;
 vec3 f=texture(noiseTex,q*.87+n.xy*.06).rgb;
 float h=texture(noiseTex,q*1.84+f.xy*.07).r;
 float den=.16+.86*n.x+.45*f.y+.14*h;
 return den*vec3(1.06-.48*p.y,.85+.23*f.x,.96+.57*p.x);
}
void main(){
 vec2 pix=uv;
 float slice=floor(pix.y*82.);
 float sh=hash(vec2(slice,floor(time*24.)));
 float g1=step(.86,sh)*fault;
 float g2=step(.88,hash(vec2(floor(pix.y*18.),floor(time*14.))))*fault;
 pix.x+=(sh-.5)*(.15*g1+.08*g2);
 vec2 p=pix-.5;
 vec2 d=vec2(.00038,.00016)*p*(1.+3.*dot(p,p))+vec2(.0048*fault+.009*g1,0.);
 vec3 v=texture(field,pix).rgb;
 vec3 gl=texture(glow,pix).rgb;
 vec3 c=mix(v,vec3(texture(field,pix+d).r,v.g,texture(field,pix-d).b),.49);
 c+=gl*(1.63+.31*lum);
 vec2 f=(pix-fp)*vec2(1.778,1.);
 float rr=length(f);
 float stripe=(exp(-abs(f.y)*540.)*.83+exp(-abs(f.y)*73.)*.15)/(1.+28.*f.x*f.x);
 vec3 m=flarecol;
 c+=flare*m*(.0020/(.00019+rr*rr)+stripe+.16*exp(-.89*rr*rr));
 c+=m*star*(.00062/(.00004+rr*rr)+.88/(1.+abs(f.x*f.y)*67000.)*exp(-rr*5.)+stripe);
 float vignette=1.-.38*dot(p,p)*2.;
 c+=wash*neb(p)*(.48+.58*lum);
 c*=vignette*lum;
 c+=vec3(.0024,.0031,.0076);
 c*=1.+.19*g1-.33*g2;
 // Shoulder for the super-white cores and a gently raised blue toe
 vec3 raw=c;
 float pk=max(max(c.r,c.g),c.b);
 c=mix(c,c+pk*.085*vec3(.8,.85,1.),smoothstep(.56,5.,pk));
 vec3 film=1.-exp(-1.58*c);
 film=pow(max(film,vec3(0.)),vec3(.70));
 film=mix(film,vec3(.995,.97,.898)-film.bgr*vec3(.99,.94,.82),grade);
 float dust=hash(gl_FragCoord.xy+fract(time)*1e3)-.5;
 film+=dust*.016;
 vec2 pixel=vec2(1920.,1080.)*uv;
 float mask=smoothstep(maskzone-.024,maskzone+.155,uv.x);
 if(maskzone>0.)film=mix(film*.045+vec3(.024,.034,.064),film,mask);
 if(graph>0.){
  vec2 dist=abs(fract((pixel-vec2(1380,652))/54.+.5)-.5);
  float grid=1.-smoothstep(.003,.021,min(dist.x,dist.y));
  film+=vec3(.039,.116,.146)*(.66*grid+.28*(1.-smoothstep(.015,.083,length(dist))))*graph;
 }
 if(console>0.){
  float vig=1.-.5*dot(p,p);
  film+=console*vec3(.005,.018,.019)*vig;
  film*=1.-.045*console*(.5+.5*cos(pixel.y*2.08));
 }
 film*=1.-quiet*(1.-smoothstep(.045,.289,uv.y))*.79*(1.-grade);
 color=vec4(film*fade,1.);
}
