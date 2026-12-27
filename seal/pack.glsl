#version 330
// Four bytes per destination texel. Native NV12 encoder surface order.
uniform sampler2D src;
uniform int height;
in vec2 uv;
out vec4 data;
const vec3 Y=vec3(.2126,.7152,.0722);
float luma(int x,int y){
    return dot(Y,texelFetch(src,ivec2(x,y),0).rgb)*(219./255.)+16./255.;
}
vec2 cbcr(int x,int y){
    vec2 center=(vec2(x,y)+vec2(1.))/vec2(textureSize(src,0));
    vec3 c=textureLod(src,center,0.).rgb;
    float y0=dot(c,Y);
    return (c.br-vec2(y0))*vec2(.538909,.635001)*(224./255.)+128./255.;
}
void main(){
    int x=4*int(gl_FragCoord.x);
    int y=int(gl_FragCoord.y);
    if(y<height)
        data=vec4(luma(x,y),luma(x+1,y),luma(x+2,y),luma(x+3,y));
    else{
        y=(y-height)*2;
        data=vec4(cbcr(x,y),cbcr(x+2,y));
    }
}
