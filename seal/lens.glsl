#version 330
uniform sampler2D src,tex;
uniform vec2 center,drag,shake;
uniform float still;
uniform int hasSet;
uniform float fury,firelight;
uniform float t,blur,flash,fade,grayfilm,etch,glow,grade,negative,haze,focus,dark,rim,tilt,bloom;
in vec2 uv;
out vec4 frag;
vec3 readAt(vec2 q,float lod){return textureLod(src,vec2(q.x,1.-q.y),lod).rgb;}
vec2 noise(vec2 k){return texture(tex,k/256.).rg;}
void main(){
    vec2 size=vec2(1280.,720.);
    vec2 s=uv*size;
    vec2 q=uv-.5;
    vec2 drift=vec2(5.2,3.7)*floor(t*12.);
    vec2 ink=(noise(s*.16+drift)-.5)*.84+(noise(s*.045+drift)-.5)*1.58+(noise(s*1.06)-.5)*.58;
    ink+=fury*((noise(s*.052+drift)-.5)*3.4+(noise(s*.021+drift*1.2)-.5)*4.82+(noise(s*.009+drift)-.5)*7.41);
    if(hasSet!=0)ink=.54*(noise(s*.17)-.5)+.89*(noise(s*.038)-.5);
    vec2 p=(s+etch*ink+shake+tilt*vec2(q.y,-q.x))/size;
    if(hasSet!=0){
        float a=tilt/960.;
        vec2 d=(s-.5*size)*(1.-min(.065,abs(a)*1.65));
        p=.5+(mat2(cos(a),-sin(a),sin(a),cos(a))*d+etch*ink+shake)/size;
    }
    vec2 ray=p-center/size;
    vec3 c=readAt(p,0.);
    vec2 smear=ray*blur+drag/size;
    float l=length(smear*size);
    if(l>.4){
        vec3 z=vec3(0.);
        for(int j=0;j<11;j++){
            float a=float(j)/10.-.31;
            z+=readAt(p-a*smear,clamp(abs(a)*l*.087-.42,0.,1.5));
        }
        c=mix(c,z/11.,smoothstep(.34,11.,l)*.96);
    }
    if(focus>0.)c=mix(c,readAt(p,2.),focus*smoothstep(.115,.48,length(ray)));
    vec3 glow1=readAt(p,3.);
    vec3 glow2=readAt(p,4.5);
    vec3 g=max(vec3(0.),glow1-vec3(.64));
    c+=max(glow2-.725,vec3(0.))*.076+glow*(g*.31+.12*(glow2-.48));
    c+=vec3(.02,.55,1.)*glow*max(0.,glow1.b-glow1.r-.21)*smoothstep(.56,.96,glow1.g);
    c+=bloom*max(vec3(.0),glow1-.46);
    float yy=dot(c,vec3(.24,.68,.08));
    vec2 d=vec2(1.,-.68)*(1.65+noise(s*.029).x*2.6)/size;
    vec3 w=min(readAt(p+d,0.),readAt(p-d*.5,.1));
    float nib=noise((s+vec2(0.,.464*s.x))*vec2(.13,.94)+drift).x;
    float fleck=smoothstep(.62,.96,nib)*smoothstep(.38,.88,yy)*(1.-smoothstep(.09,.32,w.g));
    c=mix(c,vec3(.061,.063,.072),etch*.43*fleck);
    float density=noise(s*.72).x*.43+noise(s*.14).y*.4+noise(s*.025).x*.17;
    c-=etch*.029*(density-.41);
    float b=dot(c,vec3(.285,.593,.122));
    float sat=max(max(c.x,c.y),c.z)-min(min(c.x,c.y),c.z);
    float y=mix(b,smoothstep(.05,.94,b),.22*etch);
    y-=sat*.16;
    if(c.r>c.b)y+=sat*(.062+firelight*max(0.,c.r-c.g));
    if(still<.5){
        // Two ink densities and a few surviving half-tones. Short slivers
        // of dry ink are pulled from the edges in the direction of the blow.
        vec2 br=vec2(s.x+.72*s.y,s.y-.29*s.x);
        float model=textureLod(src,vec2(p.x,1.-p.y),.0).a;
        float paper=noise(br*vec2(.072,.641)).x;
        float shade=noise(br*.035).y;
        float taper=.6*paper+.29*shade+.11*density;
        vec2 travel=drag+ray*blur*size;
        float v=smoothstep(1.5,26.,length(travel));
        vec2 scratch=(vec2(2.96,-1.73)+(travel*.45+vec2(5.36,-.973))*v)*(2.*taper-.62);
        vec3 dragInk=readAt(p+scratch/size,.12);
        float edge=dot(dragInk,vec3(.25,.68,.07));
        float fibres=smoothstep(.61,.81,taper);
        float pressure=clamp(.3+fury*.64+v*.36,.31,1.);
        float inked=mix(y,min(y,edge),fibres*pressure*.86);
        float tone=inked+.055*(paper-.5)+.051*(shade-.5);
        float fill=.022+.235*smoothstep(.167,.30,tone)+.52*smoothstep(.339,.589,tone)+.225*smoothstep(.65,.787,tone);
        y=mix(inked,fill,.57+.19*pressure-.37*model);
        if(hasSet!=0) y=mix(y,.79*y+.167,(1.-model)*.68);
        // Cross-grain breaks only the shadow edge, leaving broad clean paper.
        float dry=smoothstep(.08,.23,y)*(1.-smoothstep(.42,.81,y));
        y-=dry*pressure*(.17*fleck+.164*fibres);
        y+=.069*(density-.5);
        c=clamp(c*(1.17-.24*smoothstep(.78,1.,yy))+(y-b)*.8,0.,1.);
    }
    c=mix(c,vec3(y),max(grayfilm,grade));
    c=mix(c,vec3(1.)-smoothstep(.23,.65,c),negative);
    c=mix(c,glow1,haze);
    c*=1.-min(.74,.102+dark)*smoothstep(.23,.738,length(q*vec2(1.039,.967)));
    c+=(noise(s+drift).g-.5)*.033*etch;
    c=(c-.5)*1.045+.5;
    c=mix(c,vec3(1.),max(flash,0.))*min(1.,1.+flash);
    if(still>0.){
        // Grain, perforation scratches and the exposure are held with the cel.
        float paper=noise(s*.76).r*.32+noise(s*.227).g*.4+noise(s*.06).r*.22+noise(s*.012).r*.06;
        vec2 st=uv-vec2(.495,.436);
        float edge=smoothstep(.32,.748,length(st*vec2(1.14,1.39)));
        float dusk=smoothstep(.485,.967,uv.y);
        float rim=smoothstep(.29,.618,length(st*vec2(.79,1.19)));
        float stain=smoothstep(.73,.87,noise(s*.022).x);
        float scratches=0.;
        for(int i=0;i<4;i++){
            float x=vec4(161.3,521.9,816.6,1081.3)[i] +.007*s.y+noise(s*.032).r*.67;
            scratches+=max(0.,1.-abs(s.x-x)/1.12)*(.4+.51*noise(vec2(.2,s.y*.014)).x);
        }
        // The paper picks up a soft halo. Don't let the sky colour leak
        // back into the monochrome master after the main grading pass.
        vec3 halo=glow1;
        if(grayfilm>.5) halo=vec3(dot(halo,vec3(.2126,.7152,.0722)));
        c=mix(c,halo,.12);
        c=c*.743+.057;
        float seedLight=exp(-pow(length((s-vec2(1146.,511.))/vec2(94.,84.)),2.));
        c*=1.-.53*edge-.14*rim+.22*seedLight;
        c*=1.-.63*dusk+.14*seedLight;
        c+=.031+.178*(paper-.5)-.068*scratches+.017*stain;
    }
    frag=vec4(c*fade,1.);
}
