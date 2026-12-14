#version 430
uniform sampler2D base;
layout(location=0) out vec4 data;
const vec3 y709=vec3(.21260,.7152,.0722);
const vec3 cb=vec3(-.114572,-.385428,.5);
const vec3 cr=vec3(.5,-.454153,-.045847);
void main(){
 ivec2 P=ivec2(gl_FragCoord.xy);int x=P.x*4;int y=P.y;ivec2 size=textureSize(base,0);
 if(y<size.y){
  for(int i=0;i<4;i++){data[i]=(16.+219.*dot(y709,texelFetch(base,ivec2(x+i,y),0).rgb))/255.;}
 }else{
  y-=size.y;bool chroma=y>=size.y/4;
  if(chroma)y-=size.y/4;
  int u=x*2;int v=y*4;
  if(u>=size.x){u-=size.x;v+=2;}
  for(int i=0;i<4;i++){
   vec2 st=vec2(u+2*i+1,v+1)/vec2(size);
   data[i]=(128.+224.*dot(chroma?cr:cb,textureLod(base,st,.0).rgb))/255.;
  }
 }
}
