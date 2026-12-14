#version 430
layout(location=0) in vec3 xyz;
layout(location=1) in vec3 tint;
layout(location=2) in float side;
out vec3 col;
out float distanceFromLine;
void main(){
 float w=1.-xyz.z*.162;
 gl_Position=vec4(xyz.x*.5625,xyz.y,-xyz.z*.25,w);
 col=tint;
 distanceFromLine=side;
}
