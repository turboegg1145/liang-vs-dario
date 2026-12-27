#version 330
// The cel including the paper grain has been exposed once. Pan its texture
// with a separable Catmull-Rom filter. The lettering sits on the glass.
uniform sampler2D art, words;
uniform vec2 shift;
uniform float scale;
in vec2 uv;
out vec4 frag;

vec3 sampleCel(vec2 at) {
    vec2 texSize = vec2(textureSize(art, 0));
    vec2 px = at * texSize;
    vec2 p = floor(px - .5) + .5;
    vec2 f = px - p;
    vec2 w0 = f * (-.5 + f * (1. - .5*f));
    vec2 w1 = 1. + f*f * (-2.5 + 1.5*f);
    vec2 w2 = f * (.5 + f * (2. - 1.5*f));
    vec2 w3 = f*f * (-.5 + .5*f);
    vec2 mid = w1 + w2;
    vec2 lo = (p - 1.)/texSize;
    vec2 hi = (p + 2.)/texSize;
    vec2 ctr = (p + w2/mid)/texSize;
    vec3 c = vec3(0.);
    c += textureLod(art,lo,0.).rgb * (w0.x*w0.y);
    c += textureLod(art,vec2(ctr.x,lo.y),0.).rgb * (mid.x*w0.y);
    c += textureLod(art,vec2(hi.x,lo.y),0.).rgb * (w3.x*w0.y);
    c += textureLod(art,vec2(lo.x,ctr.y),0.).rgb * (w0.x*mid.y);
    c += textureLod(art,ctr,0.).rgb * (mid.x*mid.y);
    c += textureLod(art,vec2(hi.x,ctr.y),0.).rgb * (w3.x*mid.y);
    c += textureLod(art,vec2(lo.x,hi.y),0.).rgb * (w0.x*w3.y);
    c += textureLod(art,vec2(ctr.x,hi.y),0.).rgb * (mid.x*w3.y);
    c += textureLod(art,hi,0.).rgb * (w3.x*w3.y);
    return c;
}

void main() {
    vec2 tap = (uv - .5 - shift/vec2(1280,720)) / scale + .5;
    vec3 c = scale > 1.0 ? sampleCel(tap) : textureLod(art,tap,0.).rgb;
    vec4 letters = textureLod(words,vec2(uv.x,1.-uv.y),0.);
    // Lettering is drawn after the main monochrome pass. Neutralise the paper tint
    // while the strokes are still premultiplied, including their antialiased edges.
    float inkY = dot(letters.rgb,vec3(.2126,.7152,.0722));
    frag = vec4(vec3(inkY) + (1.-letters.a)*c,1.);
}
