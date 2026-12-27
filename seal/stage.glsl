#version 330
uniform sampler2D drawing,tex,architecture;
uniform int hasSet, surfaceKind;
uniform vec4 street;
uniform vec2 basis;
uniform float fury,etch;
uniform float t,h,side,sky,road,vanish,night,tide,deep,dust,rime,flatten,high;
uniform vec4 shock,whirl,basin,field;
uniform vec3 sun;
uniform int mode;
in vec2 uv;
out vec4 frag;
const vec2 SIZE=vec2(1280.,720.);
const vec3 black=vec3(.026,.031,.049),white=vec3(1.,1.,.992);
float sat(float a){return clamp(a,0.,1.);}
float noise2(vec2 x){return texture(tex,(x+.5)/256.).x;}
float hash(vec2 x){return noise2(floor(x));}
float fb(vec2 a){
    mat2 m=mat2(1.79,1.09,-1.09,1.79);
    return .55*noise2(a)+.26*noise2(m*a+3.31)+.131*noise2(m*m*a+26.)+.064*noise2(m*m*m*a+191.);
}
vec3 sky_col(vec2 p){
    float d=h-p.y;
    float gt=sat(.91*d/max(160.,h));
    vec3 c=mix(vec3(.31,.81,1.0),vec3(.055,.276,.768),pow(gt,.69));
    c+=vec3(.017,.027,.068)*sin(p.x*.004+.4);
    if(sun.z>0.){
        float u=length(p-sun.xy)/sun.z;
        c+=vec3(.56,.5,.31)*exp(-u*.25)+.42*smoothstep(1.08,.92,u);
    }
    vec2 a=vec2(p.x+sky+8.*t,p.y-h);
    if(surfaceKind>0){
        float dx=(p.x-vanish)/street.w;
        float zz=basis.y-basis.x*dx;
        a=vec2(640.+960.*(dx*basis.y+basis.x)/zz+5.5*t,960.*(p.y-h)/(street.w*zz));
    }
    vec2 q=a/vec2(115.,89.);
    float bias=.54+.081*sin(.79*q.x)+.12*pow(max(0.,-q.y-1.27),1.46)-.051*abs(p.x-640.)/620.;
    float f=fb(q)+.048*noise2(13.*q)+.032*noise2(24.*q)-bias;
    float g=fb(q+vec2(.081,.168))+.063*noise2(11.*q)-bias;
    vec3 cloud=mix(white,vec3(.39,.75,.958),smoothstep(.05,.13,g));
    cloud=mix(vec3(.44,.64,.911),cloud,smoothstep(-.021,.009,f));
    c=mix(c,cloud,smoothstep(-.035,-.014,f));
    c=mix(c,white,.84*(1.-smoothstep(8.,115.,d)));
    if(night>0.)c=mix(c,mix(black,vec3(.13,.162,.236),sat(.43-gt+f*1.8)),night);
    return c;
}
// Ground ray, expressed in the same frame as survey.Camera.pixel.
// X is shared by the buttresses, the coursing, the shadows and the dancers.
vec2 atLevel(vec2 p,float height){
    float ratio=(street.z-height)/max(p.y-h,.48);
    vec2 ray=(p.x-vanish)*vec2(basis.y,-basis.x)+street.w*basis;
    return street.xy+ratio*ray;
}
vec3 coursing(vec2 p){
    vec2 xz=atLevel(p,0.);
    vec2 tile=xz/vec2(188.,158.);
    vec2 fpx=max(fwidth(tile),vec2(.0001));
    vec2 cell=floor(tile+vec2(.5*mod(floor(tile.y),2.),0.));
    float local=hash(cell);
    vec2 t=tile-vec2(.5*mod(floor(tile.y),2.),0.);
    float chisel=fb(xz*.043)-.5;
    float weather=fb(xz*.0083);
    vec2 jitter=(vec2(fb(xz*.018),fb(xz*.017+87.))-.49)*.103;
    vec2 boundary=(.5-abs(fract(t+jitter)-.5))/fpx;
    float edge=min(boundary.x,boundary.y);
    float scrape=fb(xz*vec2(.0076,.031)+17.);
    float weight=1.71*sat(6.*(scrape-.352))*smoothstep(.251,.499,weather);
    float line=(1.-smoothstep(.0,weight+.089,edge))*clamp(.31/fpx.y,0.,1.);
    float second=smoothstep(.62,1.3,edge)*(1.-smoothstep(1.41,2.53,edge));
    float stain=smoothstep(.573,.67,weather)*smoothstep(.36,.57,local+chisel);
    float base=.998+.042*local+.132*chisel-.16*stain;
    vec3 color=mix(vec3(base*1.015,base,base*.957),vec3(.47,.543,.655),smoothstep(.64,.76,weather)*.52);
    float grit=fb(vec2((xz.x+.611*xz.y)*.044,xz.y*.157));
    color*=1.-.82*smoothstep(.76,.836,grit)*smoothstep(.46,.64,scrape);
    // A long cast shadow projected from the right return. Its boundary is fixed in the paving.
    float dusk=1.-smoothstep(-1187.,-1162.,xz.x-64.*sin(xz.y*.0075));
    float joint=1.-smoothstep(.0,64.,min(1660.-xz.y,1344.-abs(xz.x)));
    float stripe=smoothstep(.947,.99,sin((xz.x-.51*xz.y)*.02805));
    float inner=smoothstep(1257.,1433.,xz.y+.48*xz.x);
    color=mix(color,vec3(.286,.354,.456),clamp(.36*dusk+.29*joint+.23*inner+.24*stripe*inner,0.,.63));
    color+=.092*second*(1.-line);
    color=mix(color,black,.87*line+.087*stain);
    return mix(vec3(.845,.872,.91),color,smoothstep(0.,46.,p.y-h));
}
vec3 stone(vec2 p){
    float x=p.x-vanish, y=p.y-h;
    float stretch=max(y,3.);
    vec2 pos=vec2(x*1.03/stretch+side,road-900./stretch);
    vec2 texel=vec2(stretch*.97,stretch*stretch/900.);
    vec2 k=floor(pos);float l=hash(k);
    float n=fb(p*.029);
    vec2 bound=(.5-abs(fract(pos)-.5))*texel;
    float seam=min(bound.x,bound.y)-1.38*(n-.53)-.33*noise2(p*.12);
    float val=.919+.07*l+.045*n;
    vec3 albedo=mix(vec3(val,val,val+.004),vec3(.42,.50,.63),smoothstep(.57,.86,n)*.27);
    albedo=mix(albedo,black,(1.-smoothstep(.01,1.8,seam))*smoothstep(40.,161.,y));
    float w=max(0.,sin(pos.x*2.+pos.y*.96+10.*(n-.56)))*.16;
    albedo-=w*smoothstep(.72,.91,noise2(p*vec2(.115,.331)));
    return albedo;
}
vec3 deepsea(vec2 p){
    vec2 q=(p+vec2(0.,26.*t))/vec2(101.,62.);
    float f=fb(q+vec2(.1*t,0.));
    float cap=smoothstep(.72,.8,fb(q*1.41+.28*vec2(t,0.)));
    float wave=sin(.019*p.x-.009*p.y+.29*f+t*.52);
    vec3 c=mix(vec3(.16,.79,.884),vec3(.006,.046,.133),sat((p.y+deep)/740.));
    return c*(.94+.11*wave)+.34*cap*(1.-smoothstep(-42.,239.,p.y+deep));
}
vec3 lava(vec2 p){
    vec2 q=(p+vec2(t*41.+sky,-t*8.))/vec2(111.,64.);
    float f=fb(q)+.63*fb(q*3.4+vec2(0.,t*.21));
    vec3 c=mix(black,vec3(.44,.028,.013),smoothstep(.53,.829,f));
    c=mix(c,vec3(1.,.13,.035),smoothstep(.831,.87,f));
    c=mix(c,vec3(1.,.77,.23),smoothstep(.951,1.1,f));
    c=mix(c,white,smoothstep(1.16,1.24,f));
    return c;
}
vec3 basin_water(vec2 p){
    float d=p.y-h;
    float z=920./(d+100.);
    vec2 uvw=vec2((p.x-vanish)*z*.55+sky,z*187.+road*85.);
    vec2 q=uvw/vec2(133.,116.);
    if(surfaceKind==2){
        vec2 pos=atLevel(p,0.);
        q=pos/vec2(198.,292.);
    }
    float a=fb(q+vec2(-t,0.));
    float b=fb(q*.57+vec2(.25*t,-.47*t));
    float w=abs(.38*sin(q.x*.94+q.y+b*6.2)+a-.49);
    vec3 water=mix(vec3(.02,.194,.451),vec3(.019,.726,.899),a);
    water+=.23*smoothstep(.21,.41,w);
    water=mix(water,vec3(.94,.99,1.),smoothstep(.41,.49,w)*smoothstep(.27,.55,a));
    water=mix(water,white,.6*(1.-smoothstep(5.,77.,d)));
    if(rime>0.){
        vec2 f=vec2(.77*(p.x-vanish),d*1.46-215.);
        if(surfaceKind==2)f=(atLevel(p,0.)-field.xy)*vec2(.847,.917);
        float grain=fb(q*.62+27.);
        float s=length(f)+21.*grain+13.*fb(q*5.)-rime;
        vec3 ice=mix(vec3(.34,.609,.791),vec3(.926,.975,1.),smoothstep(.23,.65,grain));
        ice+=.047*step(.51,fb(q*.37));
        ice+=.5*(1.-smoothstep(.003,.031,abs(grain-.39)));
        water=mix(ice,water,smoothstep(-10.,8.,s));
        water+=vec3(.65,.9,.97)*(1.-smoothstep(.4,16.,abs(s)));
    }
    return water;
}
// Seen from below, a shock front is a stack of tilted, irregular wave rings.
vec3 bellfield(vec3 c,vec2 p){
    vec2 d=p-whirl.xy;
    float s=sin(high),q=cos(high);
    vec2 a=mat2(q,s,-s,q)*d;
    a.y/=max(field.w,.14);
    float R=max(whirl.z,1.);
    vec2 k=a/R;
    float rad=length(k);
    vec2 dir=k/(rad+.0001);
    float f=fb(dir*13.+vec2(15.*t,0.)+k*6.);
    float j=fb(dir*44.+k*26.+vec2(0.,20.*t));
    float rn=rad+(f-.51)*.161+(j-.47)*.059;
    float rim=abs(rn-1.);
    float core=exp(-abs(rn-1.)*43.);
    float halo=exp(-abs(rad-1.)*6.);
    float filaments=abs(fb(k*14.-dir*(t*4.7))-fb(k*26.+j+t));
    float gaps=smoothstep(.14,.43,abs(rad-1.));
    float sparks=max(1.-smoothstep(.014,.064,filaments),1.-smoothstep(.029,.069,abs(f-.413)));
    vec3 hue=field.rgb;
    float stripes=(1.-smoothstep(.002,.015,abs(rn-.72)))*step(.58,j)
                 +.43*(1.-smoothstep(.001,.006,abs(rad-1.22)));
    float inner=exp(-rad*3.77);
    c+=whirl.w*(hue*(1.59*core+.59*halo+inner*.7)+vec3(1.)*(1.-smoothstep(.001,.013,rim)));
    c+=whirl.w*mix(hue,white,.25)*(sparks*halo*(1.-gaps)*1.6+stripes);
    float jet=exp(-abs(a.x)/max(8.,whirl.z*.099))*smoothstep(.05,.52,a.y/R);
    c+=jet*hue*.62*whirl.w;
    return c;
}
vec3 space(vec2 p){
    vec2 pp=p+vec2(sky,t*.86);
    float k=hash(floor(pp/4.));
    float star=smoothstep(.978,1.,k)*(1.-smoothstep(.07,.34,length(fract(pp/4.)-.5)));
    vec3 c=black+.37*star+.09*vec3(.45,.57,.97)*fb(pp/145.);
    return c;
}
// #impact
void main(){
    vec2 p=vec2(uv.x,1.-uv.y)*SIZE;
    if(shock.z>0. && shock.w!=0.){
        vec2 v=p-shock.xy;
        float x=(length(v)-shock.z)/62.;
        p+=normalize(v+vec2(.001))*x*exp(-x*x)*shock.w;
    }
    if(tide>0.){
        vec2 n=vec2(sin(.048*p.y+t*5.2),sin(.073*p.x+t*4.5));
        p+=tide*(n*1.37+3.46*(vec2(fb(.018*p+t*.75),fb(p*.014-t*.73))-.5));
    }
    vec2 art=p;
    float pressure=clamp(fury+.24*etch,.0,1.46);
    if(hasSet!=0){
        vec2 drift=vec2(5.2,3.7)*floor(t*10.);
        vec2 tooth=texture(tex,(p*.11+drift)/256.).rg-.5;
        vec2 knot=texture(tex,(p*.033+drift*1.2)/256.).rg-.5;
        vec2 nib=texture(tex,vec2(p.x-.38*p.y,p.y)*vec2(.041,.39)/256.).rg-.5;
        art+=etch*(pressure*(tooth*2.4+knot*5.14)+nib*1.77);
    }
    if(surfaceKind!=0)p=vec2(uv.x,1.-uv.y)*SIZE;
    vec4 cel=texture(drawing,vec2(art.x,720.-art.y)/SIZE);
    vec3 bg=white;
    if(mode==0){bg=sky_col(p);}
    if(mode==1){if(p.y<h)bg=sky_col(p);else bg=surfaceKind==1?coursing(p):stone(p);}
    if(mode==2){bg=white;}
    if(mode==3){bg=black;}
    if(mode==4){bg=lava(p);}
    if(mode==5){bg=deepsea(p);}
    if(mode==6){
        float y=p.y-h;
        if (y<0.) bg=sky_col(p);
        else{
          vec2 plane=vec2((p.x-vanish)*633./max(20.,y)+sky, -320000./(y+41.)+road*111.);
          if(surfaceKind==4)plane=atLevel(p,-1740.)*.53;
          bg=mix(vec3(1.,.906,.873),lava(plane),smoothstep(10.,256.,y)*.9);
        }
    }
    if(mode==7){bg=p.y>h?basin_water(p):sky_col(p);}
    if(mode==8)bg=space(p);
    if(mode==9){
        bg=mantle(p);
        if(surfaceKind==1 && p.y>h){
            vec3 c=coursing(p);
            float k=smoothstep(0.,280.,p.y-h);
            bg=mix(c*vec3(.98,.697,.48),c*vec3(.44,.163,.17),k);
        }
    }
    if(mode==10)bg=hinterland(p);
    if(hasSet!=0){
        // Fixed imperfections in the pen, no random displacement of whole buildings.
        vec2 q=vec2(p.x-.36*p.y,p.y);
        vec2 bristle=texture(tex,q*vec2(.037,.39)/256.).rg-.5;
        vec2 tooth=texture(tex,(p*.15)/256.).rg-.5;
        vec2 lean=texture(tex,(p*.024)/256.).rg-.5;
        vec2 chip=bristle*1.59+tooth*2.13+lean*5.84;
        vec2 pa=p+chip;
        vec2 ad=vec2(pa.x,720.-pa.y)/SIZE;
        vec4 scenery=texture(architecture,ad);
        vec4 dry=texture(architecture,ad+vec2(1.,.42)*(tooth.x*9.+2.)/SIZE);
        float taper=smoothstep(.23,.39,bristle.y);
        vec3 darkInk=min(scenery.rgb,dry.rgb);
        scenery.rgb=mix(scenery.rgb,darkInk,.67*taper*dry.a);
        float kw=dot(scenery.rgb,vec3(.26,.63,.11));
        // Broad washes; let small shadows break into paper away from the silhouette.
        float k=clamp(.053*lean.x+.094*bristle.x+.13*tooth.y,-.1,.1);
        vec3 stained=scenery.rgb*(.92+smoothstep(.36,.85,kw)*.31);
        scenery.rgb=mix(stained,stained*smoothstep(.16,.57,kw+k),.44);
        bg=scenery.rgb+bg*(1.-scenery.a);
    }
    vec3 c=cel.rgb+bg*(1.-cel.a);
    if(flatten>0.){
        vec2 xy=vec2(p.x,720.-p.y)/SIZE;
        vec2 offset=vec2(1.64,1.15)/SIZE;
        vec2 actorUV=vec2(art.x,720.-art.y)/SIZE;
        vec4 u=texture(drawing,actorUV-offset),w=texture(drawing,actorUV+offset);
        float ink=dot(cel.rgb,vec3(.29,.60,.11));
        float border=length(u.rgb-w.rgb)*.85+abs(u.a-w.a);
        if(hasSet!=0){
            vec4 a=texture(architecture,xy-offset),b=texture(architecture,xy+offset);
            float edge=length(a.rgb-b.rgb)*1.07+abs(a.a-b.a)*1.13;
            border=max(border,edge*(1.-max(cel.a,max(u.a,w.a))));
        }
        vec3 linework=black+vec3(.95,.98,1.)*min(1.,smoothstep(.19,.99,border)+.051*ink);
        c=mix(c,linework,flatten);
    }
    if(whirl.z>0.)c=bellfield(c,p);
    if(tide>0.){
        vec2 a=vec2(p.x-.42*p.y,p.y)+vec2(34.*t,-46.*t);
        float shaft=fb(a/vec2(78.,711.));
        float d=clamp((p.y+deep)/711.,0.,1.);
        c=mix(c,vec3(.021,.146,.294),tide*(.105+.12*d));
        c+=tide*vec3(.123,.372,.396)*pow(max(.0,1.-d),2.)*(.16+1.45*smoothstep(.28,.66,shaft));
        vec2 z=vec2(p.x,p.y+144.*t);
        float ridges=abs(fb(z/70.+t*.42)-.47);
        c+=tide*vec3(.291,.67,.73)*(1.-smoothstep(.005,.022,ridges))*.28*(1.-d);
    }
    frag=vec4(c,cel.a);
}
