"""Deterministic visual-hull approximation from calibrated component outlines.

No depth inference from one image. Cross sections are superellipses, not recovered anatomy.
"""
import math

def _finite(values):
    return all(isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) for v in values)

def validate_polygon(points):
    p=[list(v) for v in points]
    if len(p)<3 or any(len(v)!=2 or not _finite(v) for v in p):raise ValueError('Need finite 2D polygon')
    def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    n=len(p)
    for i in range(n):
        if p[i]==p[(i+1)%n]:raise ValueError('Repeated adjacent point')
        for j in range(i+1,n):
            if j in (i,(i+1)%n) or (j+1)%n==i:continue
            a,b,c,d=p[i],p[(i+1)%n],p[j],p[(j+1)%n]
            if cross(a,b,c)*cross(a,b,d)<=0 and cross(c,d,a)*cross(c,d,b)<=0 and max(min(a[0],b[0]),min(c[0],d[0]))<=min(max(a[0],b[0]),max(c[0],d[0])) and max(min(a[1],b[1]),min(c[1],d[1]))<=min(max(a[1],b[1]),max(c[1],d[1])):raise ValueError('Self intersecting outline')
    if abs(sum(p[i][0]*p[(i+1)%n][1]-p[(i+1)%n][0]*p[i][1] for i in range(n)))<1e-12:raise ValueError('Degenerate polygon')
    return p

def pixel_outline(points,origin,pixels_per_unit):
    if not _finite([*origin,pixels_per_unit]) or pixels_per_unit<=0:raise ValueError('Invalid calibration')
    if any(len(v)!=2 or not _finite(v) for v in points):raise ValueError('Invalid pixels')
    return [[(x-origin[0])/pixels_per_unit,(origin[1]-y)/pixels_per_unit] for x,y in points]

def _span(p,z):
    hits=[]
    for a,b in zip(p,p[1:]+p[:1]):
        if min(a[1],b[1])<=z<max(a[1],b[1]):hits.append(a[0]+(z-a[1])*(b[0]-a[0])/(b[1]-a[1]))
    hits.sort()
    if len(hits)!=2:raise ValueError('Outline must have one interval per height; split components')
    return hits

def loft_profiles(front,side,levels=16,segments=32,exponent=2):
    f,s=validate_polygon(front),validate_polygon(side)
    if isinstance(levels,bool) or not isinstance(levels,int) or levels<2 or isinstance(segments,bool) or not isinstance(segments,int) or segments<8 or segments%4 or not _finite([exponent]) or not .5<=exponent<=16:raise ValueError('Invalid loft resolution/exponent')
    lo,hi=min(p[1] for p in f),max(p[1] for p in f)
    if abs(lo-min(p[1] for p in s))>1e-8 or abs(hi-max(p[1] for p in s))>1e-8:raise ValueError('Calibrate shared height range first')
    # Include polygon corners: uniform sampling alone can skip narrow forks/features.
    zs=sorted(set([lo+(hi-lo)*i/(levels-1) for i in range(levels)]+[v[1] for v in f+s]))
    for a,b in zip(zs,zs[1:]):_span(f,(a+b)/2);_span(s,(a+b)/2)
    for poly in (f,s):
        for a,b in zip(poly,poly[1:]+poly[:1]):
            if abs(a[1]-b[1])<1e-10 and lo+1e-9<a[1]<hi-1e-9:raise ValueError('Horizontal interior ledge: split into separate components')
    verts=[];sections=[]
    for z in zs:
        # Evaluate boundary limit inward; keep authored z exactly.
        q=min(hi-(hi-lo)*1e-9,max(lo+(hi-lo)*1e-9,z))
        xmin,xmax=_span(f,q);ymin,ymax=_span(s,q)
        if min(xmax-xmin,ymax-ymin)<1e-8:raise ValueError('Pointed endpoint needs a separate pole/cap component')
        sections.append(dict(z=z,x_min=xmin,x_max=xmax,y_min=ymin,y_max=ymax))
        for i in range(segments):
            t=2*math.pi*i/segments
            def power(v):return math.copysign(abs(v)**(2/exponent),v)
            verts.append([(xmin+xmax)/2+(xmax-xmin)/2*power(math.cos(t)),(ymin+ymax)/2+(ymax-ymin)/2*power(math.sin(t)),z])
    faces=[list(reversed(range(segments)))]
    for j in range(len(zs)-1):
        for i in range(segments):faces.append([j*segments+i,j*segments+(i+1)%segments,(j+1)*segments+(i+1)%segments,(j+1)*segments+i])
    faces.append(list(range((len(zs)-1)*segments,len(zs)*segments)))
    return dict(vertices=verts,faces=faces,sections=sections,assumptions=['Calibrated orthographic component envelopes','Superellipse sections; hidden shape and cavities not reconstructed'])

def solve_landmark(observations):
    rows=[]
    for obs in observations:
        u,v,xy=obs['u'],obs['v'],obs['xy'];o=obs.get('origin',[0,0,0]);w=obs.get('weight',1)
        if len(u)!=3 or len(v)!=3 or len(o)!=3 or len(xy)!=2 or not _finite([*u,*v,*o,*xy,w]) or w<=0:raise ValueError('Invalid observation')
        if abs(sum(a*b for a,b in zip(u,v)))>1e-6 or any(abs(sum(a*a for a in axis)-1)>1e-6 for axis in (u,v)):raise ValueError('Use orthonormal projection axes')
        for axis,target in zip((u,v),xy):rows.append((axis,target+sum(a*b for a,b in zip(axis,o)),w))
    if not rows:raise ValueError('Observations required')
    scale=max(w for a,b,w in rows);rows=[(a,b,w/scale) for a,b,w in rows]
    m=[[sum(w*a[i]*a[j] for a,b,w in rows) for j in range(3)]+[sum(w*a[i]*b for a,b,w in rows)] for i in range(3)]
    for i in range(3):
        k=max(range(i,3),key=lambda k:abs(m[k][i]))
        m[i],m[k]=m[k],m[i]
        if abs(m[i][i])<1e-10:raise ValueError('Depth is underdetermined')
        d=m[i][i];m[i]=[v/d for v in m[i]]
        for j in range(3):
            if j!=i:
                d=m[j][i];m[j]=[a-d*b for a,b in zip(m[j],m[i])]
    point=[r[3] for r in m];res=[sum(a*b for a,b in zip(axis,point))-target for axis,target,w in rows]
    return dict(point=point,residuals=res,rms_residual=math.sqrt(sum(w*r*r for (_,_,w),r in zip(rows,res))/sum(w for a,b,w in rows)))
