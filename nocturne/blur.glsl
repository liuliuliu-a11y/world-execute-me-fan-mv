#version 430
in vec2 uv;
uniform vec2 delta;
uniform sampler2D base;
layout(location=0) out vec4 frag;
void main(){
 vec3 c=texture(base,uv).rgb*.227027;
 c+=.316216*(texture(base,uv+1.384615*delta).rgb+texture(base,uv-1.384615*delta).rgb);
 c+=.070270*(texture(base,uv+3.23077*delta).rgb+texture(base,uv-3.23077*delta).rgb);
 frag=vec4(c,1.);
}
