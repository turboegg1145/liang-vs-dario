"""One world coordinate system for the set and its floor.
X points screen right, Y up, Z away. A lens shift reframes tall buildings
without rolling the horizon. Units match the 1280 by 720 layout at zoom 1.
"""
from dataclasses import dataclass
from math import sin,cos,radians

@dataclass(frozen=True)
class Camera:
    horizon: float = 424.
    height: float = 208.
    track: float = 0.
    zoom: float = 1.
    yaw: float = 0.
    focal: float = 1050.
    cx: float = 640.
    target_z: float = 0.

    def __post_init__(self):
        a=radians(self.yaw)
        s,c=sin(a),cos(a)
        object.__setattr__(self,'sn',s)
        object.__setattr__(self,'cs',c)
        object.__setattr__(self,'dist',self.focal/self.zoom)
        object.__setattr__(self,'ex',self.track-self.dist*s)
        object.__setattr__(self,'ez',self.target_z-self.dist*c)

    def depth(self,x,z):
        return self.dist + (x-self.track)*self.sn + (z-self.target_z)*self.cs

    def ratio(self,x,z):
        return self.focal/self.depth(x,z)

    def pixel(self,x,y,z):
        s=self.ratio(x,z)
        return (self.cx + ((x-self.track)*self.cs-(z-self.target_z)*self.sn)*s,
                self.horizon+(self.height-y)*s)

    def foot(self,x,z=0):
        return (*self.pixel(x,0,z), self.ratio(x,z))

    def floor(self,px,py):
        q=self.height/(py-self.horizon)
        return (self.ex+q*((px-self.cx)*self.cs+self.focal*self.sn),
                self.ez+q*(self.focal*self.cs-(px-self.cx)*self.sn))

    def on_plane(self,px,py,z=0):
        dx=(px-self.cx)/self.focal
        d=(z-self.ez)/(self.cs-self.sn*dx)
        return (self.ex+d*(self.sn+self.cs*dx),self.height-d*(py-self.horizon)/self.focal)

    def rect(self,x0,z0,x1,z1,top,base=0):
        return [self.pixel(x0,top,z0),self.pixel(x1,top,z1),
                self.pixel(x1,base,z1),self.pixel(x0,base,z0)]

    def uniforms(self):
        return ((float(self.ex),float(self.ez),float(self.height),float(self.focal)),(self.sn,self.cs))

    def solar(self,azimuth=.34,elevation=.328,radius=.047):
        depth=azimuth*self.sn+self.cs
        return (self.cx+self.focal*(azimuth*self.cs-self.sn)/depth,
                self.horizon-self.focal*elevation/depth,self.focal*radius/depth)

