#RUN THIS SCRIPT IN PYTHONISTA

from scene import *; import math

class SphereWithRings(Scene):
    def setup(self): self.rot=self.t=0

    def draw(self):
        background(0,0,0); stroke_weight(1)
        self.rot+=0.01; self.t+=0.01

        gold=[(1,0.9,0.4),(1,0.8,0.2),(1,0.6,0),(0.8,0.5,0)]
        pink=[(1,0.6,0.8),(1,0.4,0.7),(1,0.2,0.5),(0.8,0,0.3)]
        fade=(math.sin(self.t*0.5)+1)/2
        cols=[[g[j]*(1-fade)+p[j]*fade for j in range(3)] for g,p in zip(gold,pink)]

        f,r,d=200,30,15; pts,ys=[],[]
        for i in range(d):
            θ=math.pi*i/(d-1)
            for j in range(d):
                φ=2*math.pi*j/(d-1)
                x=r*math.sin(θ)*math.cos(φ); y=r*math.cos(θ); z=r*math.sin(θ)*math.sin(φ)
                x,z=x*math.cos(self.rot)-z*math.sin(self.rot),x*math.sin(self.rot)+z*math.cos(self.rot)
                z+=70; pts.append((x*f/z+self.size.w/2,-y*f/z+self.size.h/2)); ys.append(y)

        mn,mx=min(ys),max(ys)
        for i in range(len(pts)-d-1):
            if i%d!=d-1:
                t=(ys[i]-mn)/(mx-mn); k=int(t*3); f2=t*3-k
                c1,c2=cols[k],cols[min(k+1,3)]
                stroke(*[c1[p]*(1-f2)+c2[p]*f2 for p in range(3)])
                line(*pts[i],*pts[i+1]); line(*pts[i],*pts[i+d])

        # Rings
        for rr in [40,43,46]:
            ring=[]
            for i in range(60):
                θ=2*math.pi*i/60
                x=rr*math.cos(θ); y=rr*math.sin(θ)*0.05; z=rr*math.sin(θ)
                x,z=x*math.cos(self.rot)-z*math.sin(self.rot),x*math.sin(self.rot)+z*math.cos(self.rot)
                z+=70; ring.append((x*f/z+self.size.w/2,-y*f/z+self.size.h/2))
            ring_col=[sum(c[p] for c in cols)/len(cols) for p in range(3)]
            stroke(*ring_col)
            for i in range(len(ring)): line(*ring[i],*ring[(i+1)%len(ring)])

run(SphereWithRings())
