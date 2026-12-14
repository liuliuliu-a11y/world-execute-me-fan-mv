#version 430
uniform sampler2D src;
uniform float time,focus,blur,bloom,tear,lighten,fade,punch,iris,black;
uniform vec3 flashColor;
in vec2 uv;
out vec4 frag;
float hash(vec2 p){
 vec3 a=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));
 a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);
}
vec3 glow(vec2 q,float lod){
 vec3 a=textureLod(src,q,lod).rgb;
 return max(vec3(0),a-.76)*.74+max(vec3(0),a-.42)*.26;
}
void main(){
 vec2 p=(uv-.5);
 vec2 q=uv-.014*p*punch;
 if(tear>.0001){
   float a=hash(vec2(floor(uv.y*19.),floor(time*22.)));
   float b=hash(vec2(floor(uv.y*131.),floor(time*18.)));
   q.x+=tear*(step(.79,a)*(a-.88)*.74+step(.9,b)*(b-.95)*.67);
   q.y+=tear*.004*cos(time*75.+a*21.);
 }
 vec2 px=1./vec2(textureSize(src,0));vec4 a=textureLod(src,q,0.);
 float r2=dot(p,p);
 float coc=blur*abs(a.a-focus)/max(a.a,.81);
 coc*=a.a>35.?.19:1.;
 float lod=clamp(log2(max(coc,1.)),0.,4.25);
 vec3 c=textureLod(src,q,lod).rgb;
 if(lod<.69){
  vec2 d=px*.48;
  vec3 aa=(textureLod(src,q+d,0.).rgb+textureLod(src,q-d,0.).rgb+textureLod(src,q+vec2(d.x,-d.y),0.).rgb+textureLod(src,q+vec2(-d.x,d.y),0.).rgb)*.25;
  c=mix(c,aa,.52);
 }
 vec2 shift=(.0016+.003*r2+.006*punch)*p+vec2(tear*.017,0.);
 c.r=mix(c.r,textureLod(src,q+shift,lod).r,.43+.41*tear);
 c.b=mix(c.b,textureLod(src,q-shift,lod).b,.43+.32*tear);
 c+=bloom*(glow(q,2.6)*.28+glow(q,3.8)*.43+glow(q,5.1)*.45+glow(q,6.1)*.32+glow(q,7.)*.21);
 c=mix(c,vec3(1.)-.17*exp(-max(vec3(0.),c-.83)*5.88),step(vec3(.83),c));
 c=clamp((c-.41)*1.054+.406,0.,1.);
 c*=1.-.32*pow(r2,1.08);
 c=mix(c,flashColor,lighten);
 c+=.022*(hash(gl_FragCoord.xy+fract(time)*73.)-.5);
 c-=tear*.058*(.5+.5*cos(uv.y*1450.));
 float mask=smoothstep(iris-.003,iris+.005,length(p*vec2(1.77778,1.)));
 c=mix(c,vec3(.024,.025,.066),mask);
 frag=vec4(mix(vec3(black),c,fade),1.);
}
