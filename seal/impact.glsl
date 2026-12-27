// The hemisphere is seen from directly underneath, then from beyond the valley.
// It has kiln-black facets, a concave collar of burning material, moving cracks
// and actual parallax against the horizon and the distant terraces.
vec3 mantle(vec2 p){
    float y=h-p.y;
    float v=clamp(y/640.,0.,1.);
    float energy=basin.z;
    float scroll=basin.w;
    vec2 a=vec2(p.x-640.,y);
    float aur=fb(a/vec2(284.,61.)+vec2(.13*t,0.));
    vec3 low=mix(vec3(1.,.92,.77),vec3(1.,.195,.094),energy);
    vec3 highsky=mix(vec3(.096,.221,.578),vec3(.18,.011,.055),energy);
    vec3 c=mix(low,highsky,sqrt(v));
    c+=smoothstep(.61,.7,aur)*.15+.13*(aur-.44);
    if(basin.y<=0.)return c;
    float radius=max(basin.y,1.);
    vec2 d=p-vec2(640.,basin.x-radius);
    float r=length(d);
    vec2 n=d/r;
    float z=r-radius;
    float k=clamp(-z,0.,1024.);
    // Perspective foreshortening shortens the boulders along the receding limb.
    vec2 world=vec2(n.x*radius*.016+1.1*scroll,
                    sqrt(k+35.)*1.78-1.41*scroll);
    float seed=fb(world*.337);
    vec2 st=world+vec2(seed*1.56,fb(.45*world)*2.44);
    float f=fb(st+.36*scroll);
    float g=fb(st*1.9-f*.38+vec2(.29*t,-.72*t));
    float outline=fb(p*.037+scroll);
    float edge=z+15.*(outline-.5)+5.*noise2(p*.15);
    float emission=smoothstep(-243.,17.,edge+54.*(f-.5));
    float vein=abs(f+.113*g-.575);
    float veins=(1.-smoothstep(.005,.042,vein))*smoothstep(.35,.67,seed+.26*g);
    float stripe=1.-smoothstep(.006,.027,abs(g-.53+f*.17));
    float shadow=1.-smoothstep(.31,.61,f);
    float cut=smoothstep(.46,.5,seed*.47+f*.43+g*.14);
    float fire=emission*(.64+.26*cut-.24*shadow)+.38*veins+.16*stripe;
    float flare=smoothstep(-45.,4.,edge+112.*(g+f*.33-.61));
    vec3 dark=vec3(.022,.012,.025)+vec3(.104,.029,.051)*cut;
    vec3 coal=mix(dark,vec3(.76,.028,.079),smoothstep(.24,.443,fire));
    coal=mix(coal,vec3(1.,.173,.048),smoothstep(.42,.88,fire+.27*veins));
    coal+=vec3(.38,.17,.157)*stripe*smoothstep(.32,.64,seed);
    coal=mix(coal,vec3(1.,.627,.144),smoothstep(.63,.82,flare*.41+.44*emission+.27*f-.22));
    float jet=exp(-abs(edge)*.024);
    float rod=clamp(.18+2.5*fire-1.41*shadow,0.,1.);
    float corona=exp(-abs(z)*.0084);
    float plume=smoothstep(.49,.57,fb(p/vec2(106.,34.)-n*(t*.47))+corona*.21);
    c+=vec3(1.,.118,.036)*(jet*.72+corona*.64+plume*corona*.44);
    c=mix(c,coal,1.-smoothstep(-1.,1.,edge));
    c+=vec3(.88,.59,.24)*exp(-abs(edge)*.063)*rod;
    float core=length(vec2((p.x-640.)*.49,basin.x-p.y));
    c+=vec3(1.,.56,.33)*max(0.,energy-.55)*exp(-core*.006);
    return c;
}
// Bird's eye over the far river. Valleys are lit by the core, ridges are inked.
vec3 hinterland(vec2 p){
    float x=p.x-640.;
    float h1=h-.000062*x*x;
    vec3 c=mantle(p);
    float ridge=fb(vec2(p.x*.0063,4.))*.61+.27*noise2(vec2(.057*p.x,11.))+.12*noise2(vec2(.11*p.x,16.));
    float d=p.y-h1+56.*(ridge-.18)+12.*exp(-abs(x)*.007);
    if (d<0.)return c;
    float border=d;
    // Preserve a distinct pen edge on the distant mountains.
    if(p.y<h-15.){
        float face=fb(vec2(.036*p.x,p.y*.023));
        vec3 mountain=mix(white,vec3(.37,.301,.359),step(.50,face+.18*ridge));
        mountain=mix(mountain,black,1.-smoothstep(.33,1.87,border));
        mountain=mix(mountain,mix(white,vec3(1.,.51,.4),basin.z),.42);
        mountain+=.16*step(.62,fb(p/13.));
        return mountain;
    }
    d=max(.11,p.y-h+15.+6.*smoothstep(-11.,132.,d)*(ridge-.47));
    float deep=clamp(d/307.,0.,1.);
    float heat=basin.z;
    vec3 ember=mix(white,vec3(1.,.63,.404),heat);
    vec3 white0=mix(white,vec3(1.,.785,.666),heat);
    vec2 lands=vec2(1.49*x/(d+96.),-1333./(112.+d)+.16*sky);
    float f=fb(lands*1.62);
    vec2 q=lands*3.77+vec2(f*1.68,.48*f);
    float value=fb(q);
    float hum=fb(q*4.47);
    float ink=abs(f-.44+value*.26);
    float edge=abs(value-.426-hum*.07);
    float path=abs(lands.x-.706*sin(lands.y*.72)-.29*cos(lands.y*.61)-.47*value-.18*f);
    vec3 land=mix(white0,vec3(.69,.634,.63),smoothstep(.489,.51,value*.53+f*.37+.11*hum));
    float shadow=smoothstep(.524,.566,value*.53+f*.36+.088*hum);
    land=mix(land,black,.81*shadow);
    land+=vec3(.33,.27,.24)*step(.525,hum)*shadow;
    land=mix(land,black,1.-smoothstep(.001,.011,edge));
    land=mix(land,black,.94*(1.-smoothstep(.002,.011,ink)));
    land=mix(land,black,smoothstep(.746,.79,hum));
    vec3 water=mix(vec3(.041,.489,.894),vec3(.84,.09,.073),heat);
    water+=.52*step(.61,hum)+.44*step(.55,f);
    land=mix(land,black,1.-smoothstep(.16,.19,path));
    land=mix(land,water,1.-smoothstep(.136,.161,path));
    land=mix(black,land,smoothstep(.0,4.1,border));
    land=mix(ember,land,smoothstep(1.,43.,border)*.658+.34);
    return land*(1.-.25*deep);
}

