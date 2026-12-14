#version 430
in vec3 shine;
in float focus;
layout(location=0) out vec4 pix;
void main(){
 vec2 q=gl_PointCoord-.5;float d=dot(q,q)*4.;
 float value=mix(max(.0,1.-d)*max(.0,1.-d),1.-smoothstep(.66,1.,d),focus);
 pix=vec4(shine*value,1.);
}
