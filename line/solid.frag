#version 430
in vec3 col;
in float distanceFromLine;
layout(location=0) out vec4 pixel;
void main(){
 float v=distanceFromLine;
 float a=abs(v);
 float light=.91+.12*(1.-a*a)+.17*exp(-158.*(v+.53)*(v+.53))-.31*smoothstep(.52,1.,v);
 vec3 g=col*light+vec3(.16,.143,.128)*exp(-258.*(v+.44)*(v+.44));
 if(a<.00001){
   vec2 q=gl_FragCoord.xy;
   float grain=fract(52.982*.99999*fract(dot(q,vec2(.06711056,.00583715))));
   g=col+.031*(grain-.5);
 }
 float alpha=1.-smoothstep(.887,1.,a);
 pixel=vec4(g,alpha);
}
