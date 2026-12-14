#version 430
in vec2 uv;in vec3 col;flat in vec3 info;
out vec4 color;
void main(){
 vec2 q=abs(uv);
 float a=info.x, t=info.y;
 vec2 d=vec2(max(q.x*(a+t)-t,0.)/a,q.y);
 float br=exp2(-4.6*dot(d,d))*(1.-.64*min(1.,t/a)*(.5-.5*uv.x));
 if(info.z==2.)br=smoothstep(1.,.56,max(q.x,q.y))*.72;
 if(info.z==3.)br=pow(1.-min(1.,max(q.x,q.y)),2.)*(1./(1.+2900.*q.x*q.y)+3.1*exp(-68.*dot(q,q)));
 color=vec4(col*br,0.);
}
