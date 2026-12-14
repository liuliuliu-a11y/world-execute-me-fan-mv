#version 430
#ifdef VERT
in vec3 vp,vn;
in mat4 model;
in vec4 tint,pr;
out vec3 w,n,local;
out vec4 paint,mat;
uniform mat4 mvp;
void main(){
 vec4 p=model*vec4(vp,1.);
 w=p.xyz;
 n=normalize(transpose(inverse(mat3(model)))*vn);
 local=vp;paint=tint; mat=pr;
 gl_Position=mvp*p;
}
#else
in vec3 w,n,local;
in vec4 paint,mat;
uniform sampler2DShadow sh;
uniform mat4 lightmat;
uniform vec3 light,eye,fog,ambient;
uniform float time,haze;
layout(location=0) out vec4 frag;
float shade(vec3 N,float nl){
 vec4 pos=lightmat*vec4(w+.012*N,1.);
 vec3 q=pos.xyz*.5+.5;
 float mask=1.-smoothstep(.435,.495,max(abs(q.x-.5),abs(q.y-.5)));
 if(mask<.001 || q.z>=.999||q.z<.001)return 1.;
 q.z-=.00014+.0007*(1.-clamp(nl,0.,1.));
 vec2 r=1.45/vec2(textureSize(sh,0));
 float s=texture(sh,q)*.24;
 s+=(texture(sh,q+vec3(r,0.))+texture(sh,q-vec3(r,0.))+texture(sh,q+vec3(-r.x,r.y,0.))+texture(sh,q+vec3(r.x,-r.y,0.)))*.19;
 return mix(1.,s,mask);
}
float ss(float x){return clamp(x,0.,1.);}
void main(){
 vec3 N=normalize(n);vec3 V=normalize(eye-w);
 float dist=length(eye-w);
 if(mat.w>.5 && mat.w<1.5 && dot(N,V)<0.)N=-N;
 float m=mat.x,emit=mat.y,rough=mat.z;
 float nl=dot(N,light),nv=ss(dot(N,V));
 float shadow=shade(N,nl);
 vec3 refl=reflect(-V,N);
 float f=pow(1.-nv,3.);
 float br=ss(.52+.5*nl), lit=smoothstep(-.16,.45,nl);
 vec3 base=paint.rgb;
 if(mat.w>1.5 && mat.w<2.5){
    float y=local.y+.015*sin(local.x*7.+local.y*9.+local.z*2.);
    base*=.97+.1*sin(y*23.)+.04*cos(y*68.)+.1*sin(6.*y);
    base=mix(base,base.bgr*.72+.28, .48*smoothstep(.7,.77,cos(y*10.)));
 }
 if(mat.w>2.5 && mat.w<3.5){
   float a=atan(local.y,local.x)*12.;
   base*=.6+.4*smoothstep(.0,.2,cos(a));
 }
 vec3 diffuse=base*(mix(vec3(.42,.47,.58)*ambient,vec3(1.07,1.016,.96),.43*br+.57*lit)*(.73+.27*shadow));
 diffuse+=.09*base*vec3(1.,.56,.48)*ss(-N.y)+.03*ambient*(.6+.4*N.y);
 float bank=dot(refl,normalize(vec3(-.25,.88,.08)));
 float studio=smoothstep(-.09,.14,bank)*.48+.13+.19*smoothstep(-.21,-.83,bank);
 studio+=.64*smoothstep(.14,.02,abs(bank-.27))+.38*smoothstep(.18,.03,abs(bank+.33));
 studio+=.68*smoothstep(.18,.0,abs(refl.x-.72))+.53*smoothstep(.27,.018,abs(refl.x+.86));
 vec3 met=base*(studio+.18*br)*(.58+.42*shadow)+.06*ambient;
 vec3 c=mix(diffuse,met,m);
 vec3 spec=vec3(1.,.954,.83)*pow(ss(dot(N,normalize(light+V))),mix(220.,12.,rough))*(.72+.35*m)*shadow*(1.-.84*rough);
 float edge=ss(dot(N,normalize(vec3(.72,.58,-.74))));
 vec3 rim=(vec3(1.,.69,.38)*pow(edge,4.)*(.48+.62*f)+vec3(.42,.8,1.)*pow(ss(dot(N,normalize(vec3(-.75,.4,-.67)))),5.)*.33);
 c+=spec+rim*(.84+.16*shadow)+f*mix(vec3(.27,.27,.31),base*.58,m)*(.66+.59*ss(N.y));
 if(mat.w>3.5 && mat.w<4.5){
   float k=dot(refl,normalize(vec3(-.3,.65,.42)));
   c=base+.065*smoothstep(.04,.86,bank)*vec3(.5,.93,1.)+.13*pow(ss(k),18.)+.26*f*vec3(.49,.8,1.);
   c+=smoothstep(.02,.0,abs(bank-.72))*.032;
   c+=spec*.075+rim*.37;
 }
 c=mix(c,base*max(1.,emit),ss(emit)*.85);
 c+=max(0.,emit-1.)*.075;
 float fogFac=1.-exp(-haze*max(0.,dist-6.)*.045);
 c=mix(c,fog,fogFac);
 frag=vec4(c,dist);
}
#endif
