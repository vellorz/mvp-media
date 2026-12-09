"""C16 H1 cap-type hats as 3D meshes (costume thread, Dec 7 2026): police, conductor, kepi, guardcap, trucker, visor, hardhat.
fn(name, D) -> object, origin = band bottom centre, +Z up, front faces -Y. Parts (peak, badge, band) are parented children.
Rendered and inked by hatrig.py (Freestyle on the hat collection). Rick sources and dims: HATS_NOTES_caps.md."""
import bpy, bmesh, math
from mathutils import Vector
from hat3d_base import _mat
def srgb(c): return tuple((v/255.0)**2.2 for v in c)
def M(name, rgb255, **k): return _mat(name, srgb(rgb255), **k)
def _obj(name, bm, mats, smooth=True, parent=None):
    me=bpy.data.meshes.new(name); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    for m in mats: me.materials.append(m)
    for p in me.polygons: p.use_smooth=smooth
    if parent is not None: ob.parent=parent
    return ob
def lathe(name, prof, mats, matidx=None, segs=96, sy=1.0, parent=None, smooth_flat=True, zfun=None):
    """prof [(r,z)] from the top centre outward/down; sy squashes depth (y); zfun(x,y,z)->z for tilts/dips"""
    bm=bmesh.new(); rings=[]
    for r,z in prof:
        if r<1e-6: rings.append(bm.verts.new((0,0,z))); continue
        ring=[]
        for k in range(segs):
            a=2*math.pi*k/segs; x,y=r*math.cos(a),r*math.sin(a)*sy; zz=zfun(x,y,z) if zfun else z
            ring.append(bm.verts.new((x,y,zz)))
        rings.append(ring)
    for i in range(len(rings)-1):
        A,B=rings[i],rings[i+1]
        for k in range(segs):
            if not isinstance(A,list): f=bm.faces.new((A,B[(k+1)%segs],B[k]))
            elif not isinstance(B,list): f=bm.faces.new((A[k],A[(k+1)%segs],B))
            else: f=bm.faces.new((A[k],A[(k+1)%segs],B[(k+1)%segs],B[k]))
            if matidx: f.material_index=matidx(i)
    ob=_obj(name,bm,mats,parent=parent)
    if smooth_flat:
        for p in ob.data.polygons: p.use_smooth=abs(p.normal.z)<0.97
    return ob
def peak(name, r0, r1, half_deg, z, droop, thick, mat, sy=1.0, parent=None, curl=0.0, n=40, m=8, center=-90):
    """curved cap peak: an annulus sector in front (-Y), r0 (under the band) -> r1 (tip), dropping `droop` at the tip, solid `thick`"""
    bm=bmesh.new(); top=[]; bot=[]
    for i in range(n+1):
        a=math.radians(center-half_deg+2*half_deg*i/n); rowt=[]; rowb=[]
        for j in range(m+1):
            t=j/m; u=(i/n-0.5)*2
            rr=r0+(r1-r0)*t*(1-0.35*u*u)          # rounded D-shaped tip
            x,y=rr*math.cos(a),rr*math.sin(a)*sy; zz=z-droop*t**1.3+curl*u*u*t
            rowt.append(bm.verts.new((x,y,zz))); rowb.append(bm.verts.new((x,y,zz-thick)))
        top.append(rowt); bot.append(rowb)
    for i in range(n):
        for j in range(m):
            bm.faces.new((top[i][j],top[i+1][j],top[i+1][j+1],top[i][j+1])); bm.faces.new((bot[i][j],bot[i][j+1],bot[i+1][j+1],bot[i+1][j]))
    for i in range(n): bm.faces.new((top[i][m],top[i+1][m],bot[i+1][m],bot[i][m])); bm.faces.new((top[i][0],bot[i][0],bot[i+1][0],top[i+1][0]))
    for j in range(m): bm.faces.new((top[0][j],top[0][j+1],bot[0][j+1],bot[0][j])); bm.faces.new((top[n][j],bot[n][j],bot[n][j+1],top[n][j+1]))
    return _obj(name,bm,[mat],parent=parent)
def flat_shape(name, pts2d, at, mat, thick, parent=None, tilt=0.0):
    """flat badge (star, X, disc) facing -Y at location `at`, pts in metres (x,z), leaned back by `tilt` rad"""
    bm=bmesh.new(); f=[bm.verts.new((x,0,z)) for x,z in pts2d]; b=[bm.verts.new((x,thick,z)) for x,z in pts2d]
    bm.faces.new(f[::-1]); bm.faces.new(b)
    n=len(f)
    for i in range(n): bm.faces.new((f[i],f[(i+1)%n],b[(i+1)%n],b[i]))
    ob=_obj(name,bm,[mat],smooth=False,parent=parent); ob.location=at; ob.rotation_euler=(-tilt,0,0); return ob
def star(r,n=5,k=0.45): return [((r if i%2==0 else r*k)*math.sin(math.pi*i/n),(r if i%2==0 else r*k)*math.cos(math.pi*i/n)) for i in range(2*n)]
def disc(r,n=32): return [(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)) for i in range(n)]
def bar(cx,cz,L,w,ang): 
    c,s=math.cos(ang),math.sin(ang); return [(cx+c*dx-s*dz,cz+s*dx+c*dz) for dx,dz in ((-L/2,-w/2),(L/2,-w/2),(L/2,w/2),(-L/2,w/2))]
def front_y(r,sy): return -r*sy
NAVY=(30,56,140); NAVYL=(64,104,206); BLACK=(26,24,30); GOLD=(246,196,52)

def police(name='police', D=0.40):
    """Rick #13 17.8 s: tall navy peaked cap. band 1.02 D wide, top plate 1.14 D, height 0.42 D, black band 0.10 D, glossy black peak,
    gold star on the crown front. Satin navy (soft sheen)."""
    rb,rt,h,sy=0.52*D,0.62*D,0.44*D,0.80
    prof=[(0,h),(rt*0.85,h+0.005*D),(rt,h-0.02*D),(rt*0.98,h-0.06*D),(rb*1.02,0.16*D),(rb,0.10*D),(rb,0.0),(rb*0.96,0.0)]
    F=M(name+'_navy',(4,22,100),rough=0.42,spec=0.5,coat=0.15); B=M(name+'_band',BLACK,rough=0.35,spec=0.6)
    ob=lathe(name,prof,[F,B],matidx=lambda i:1 if i>=5 else 0,sy=sy)
    P=M(name+'_peak',(14,13,18),rough=0.5,spec=0.3,coat=0.0)
    peak(name+'_peak',rb*0.97,rb*1.30,46,0.015*D,0.09*D,0.025*D,P,sy=sy,parent=ob)
    G=M(name+'_gold',GOLD,rough=0.3,metal=0.5)
    flat_shape(name+'_star',star(0.08*D),(0,front_y(rb*1.12,sy)-0.004,0.29*D),G,0.008*D,parent=ob,tilt=math.radians(8))
    return ob
def conductor(name='conductor', D=0.40):
    """Rick #03 23.3 s: railway peaked cap, navy crown (lighter top), black band with a gold cord over it, gold winged badge,
    big glossy black peak. Crown softer/puffier than police (top 1.18 D)."""
    rb,rt,h,sy=0.52*D,0.68*D,0.40*D,0.82
    prof=[(0,h),(rt*0.8,h+0.01*D),(rt,h-0.04*D),(rt*0.94,h-0.10*D),(rb*1.03,0.20*D),(rb,0.14*D),(rb,0.0),(rb*0.96,0.0)]
    F=M(name+'_navy',(12,46,110),rough=0.45,spec=0.5,coat=0.1); B=M(name+'_band',BLACK,rough=0.3,spec=0.6)
    zf=lambda x,y,z: z-(-y/(rt*sy))*0.06*D*max(0,(z-0.2*D)/(h-0.2*D)) if z>0.2*D else z   # crown droops toward the front
    ob=lathe(name,prof,[F,B],matidx=lambda i:1 if i>=5 else 0,sy=sy,zfun=zf)
    G=M(name+'_gold',(232,186,60),rough=0.3,metal=0.5)
    lathe(name+'_cord',[(rb*1.035,0.085*D),(rb*1.045,0.075*D),(rb*1.035,0.065*D),(rb*1.02,0.075*D),(rb*1.035,0.085*D)],[G],sy=sy,parent=ob,segs=96)
    P=M(name+'_peak',(14,13,18),rough=0.45,spec=0.35,coat=0.1)
    peak(name+'_peak',rb*0.97,rb*1.40,52,0.02*D,0.13*D,0.025*D,P,sy=sy,parent=ob)
    wing=[(-0.20*D,0.025*D),(-0.05*D,-0.02*D),(0,-0.04*D),(0.05*D,-0.02*D),(0.20*D,0.025*D),(0.05*D,0.005*D),(0,0.03*D),(-0.05*D,0.005*D)]
    flat_shape(name+'_wing',wing,(0,front_y(rb*1.02,sy)-0.012,0.12*D),G,0.008*D,parent=ob,tilt=math.radians(6))
    flat_shape(name+'_disc',disc(0.045*D),(0,front_y(rb*1.02,sy)-0.015,0.12*D),G,0.01*D,parent=ob,tilt=math.radians(6))
    return ob
def kepi(name='kepi', D=0.40):
    """Rick #15 53.8 s: navy kepi, near-vertical crown 1.08 D wide, flat top sloping DOWN to the front (back 0.50 D, front 0.42 D tall),
    gold crossed-cannon X on the front, small black peak tilted down, black band line at the bottom."""
    rb,h,sy=0.55*D,0.56*D,0.82
    prof=[(0,h),(rb*0.92,h),(rb*1.0,h-0.04*D),(rb*1.02,h-0.10*D),(rb*1.0,0.06*D),(rb,0.0),(rb*0.96,0.0)]
    F=M(name+'_navy',(6,26,94),rough=0.4,spec=0.55,coat=0.2); B=M(name+'_band',(24,26,48),rough=0.4)
    zf=lambda x,y,z: z+(y/(rb*sy))*0.05*D*(z/h) if z>0.02*D else z      # top slopes down to the front (-Y)
    ob=lathe(name,prof,[F,B],matidx=lambda i:1 if i>=4 else 0,sy=sy,zfun=zf)
    P=M(name+'_peak',(14,13,18),rough=0.5,spec=0.3,coat=0.0)
    peak(name+'_peak',rb*0.97,rb*1.22,44,0.01*D,0.09*D,0.022*D,P,sy=sy,parent=ob)
    G=M(name+'_gold',(240,196,70),rough=0.35,metal=0.4)
    for a in (0.7,-0.7): flat_shape(name+'_x%.0f'%(a*10),bar(0,0,0.24*D,0.035*D,a),(0,front_y(rb*1.02,sy)-0.004,0.30*D),G,0.007*D,parent=ob,tilt=math.radians(3))
    return ob
def guardcap(name='guardcap', D=0.40):
    """Rick #02 0.3 s prison guard: navy baseball-style cap, round soft crown 1.08 D, low (0.30 D), black long peak, no badge seen."""
    rb,h,sy=0.54*D,0.32*D,0.90
    prof=[(0,h),(rb*0.45,h-0.015*D),(rb*0.80,h-0.06*D),(rb*0.97,h-0.15*D),(rb*1.01,0.05*D),(rb,0.0),(rb*0.96,0.0)]
    F=M(name+'_navy',(28,44,92),rough=0.55,spec=0.4)
    ob=lathe(name,prof,[F],sy=sy)
    lathe(name+'_btn',[(0,h+0.025*D),(0.04*D,h+0.01*D),(0.045*D,h-0.005*D),(0,h-0.01*D)],[F],parent=ob,segs=24)
    P=M(name+'_peak',(22,24,34),rough=0.35,spec=0.6)
    peak(name+'_peak',rb*0.95,rb*1.65,52,0.03*D,0.06*D,0.022*D,P,sy=sy,parent=ob,curl=-0.03*D)
    return ob
def trucker(name='trucker', D=0.40):
    """Rick #24 0.3 s: trucker cap, white foam front panels with a centre seam, red sides/back and red piping along the front panel edge,
    crown 1.04 D, 0.36 D tall, red peak (mostly hidden from the front, seen as a red rim), red button."""
    rb,h,sy=0.53*D,0.48*D,0.92
    prof=[(0,h),(rb*0.45,h-0.025*D),(rb*0.80,h-0.09*D),(rb*0.97,h-0.22*D),(rb*1.01,0.05*D),(rb,0.0),(rb*0.96,0.0)]
    W_=M(name+'_white',(244,240,236),rough=0.7,spec=0.3); R=M(name+'_red',(214,44,48),rough=0.5,spec=0.4)
    ob=lathe(name,prof,[R],sy=sy)
    # front foam panel: a slightly larger shell over the front ~150 deg, inset from the edge so the red piping shows
    bm=bmesh.new(); n,m=36,14; grid=[]
    for i in range(n+1):
        a=math.radians(-90-70+140*i/n); row=[]
        for j in range(m+1):
            t=j/m; z=0.03*D+t*(h-0.06*D); import numpy as _n
            r=_n.interp(z,[p[1] for p in prof[::-1]],[p[0] for p in prof[::-1]])*1.012+0.002
            row.append(bm.verts.new((r*math.cos(a),r*math.sin(a)*sy,z)))
        grid.append(row)
    for i in range(n):
        for j in range(m): bm.faces.new((grid[i][j],grid[i+1][j],grid[i+1][j+1],grid[i][j+1]))
    fp=_obj(name+'_front',bm,[W_],parent=ob)
    sm=fp.modifiers.new('thick','SOLIDIFY'); sm.thickness=0.006*D; sm.offset=1
    seam=M(name+'_seam',(206,200,198),rough=0.8)
    flat_shape(name+'_seam',[(-0.005*D,0.05*D),(0.005*D,0.05*D),(0.005*D,0.40*D),(-0.005*D,0.40*D)],(0,front_y(rb*1.05,sy)-0.003,0),seam,0.004*D,parent=ob,tilt=math.radians(25))
    lathe(name+'_btn',[(0,h+0.02*D),(0.035*D,h+0.008*D),(0.04*D,h-0.005*D),(0,h-0.01*D)],[R],parent=ob,segs=24)
    peak(name+'_peak',rb*0.95,rb*1.55,55,0.03*D,0.03*D,0.02*D,R,sy=sy,parent=ob,curl=-0.04*D)
    return ob
def visor(name='visor', D=0.40):
    """Rick #05 40.3 s clerk: green celluloid eyeshade: a thin white/green headband round the head and a translucent green visor
    sloping down at the front, 1.25 D wide. No crown (head top shows)."""
    rb,sy=0.50*D,0.80
    Wb=M(name+'_band',(236,240,232),rough=0.5)
    ob=lathe(name,[(rb*1.0,0.06*D),(rb*1.02,0.06*D),(rb*1.02,0.0),(rb*1.0,0.0),(rb*1.0,0.06*D)],[Wb],sy=sy,smooth_flat=False)
    G=bpy.data.materials.new(name+'_green'); G.use_nodes=True; b=G.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*srgb((40,200,90)),1); b.inputs['Roughness'].default_value=0.2; b.inputs['Alpha'].default_value=0.85
    if 'Transmission Weight' in b.inputs: b.inputs['Transmission Weight'].default_value=0.3
    peak(name+'_visor',rb*0.98,rb*1.55,80,0.05*D,0.14*D,0.012*D,G,sy=sy,parent=ob)
    return ob
def hardhat(name='hardhat', D=0.40):
    """Rick #09 19.8 s: yellow hard hat, dome 1.02 D wide 0.48 D tall with a raised centre ridge front-to-back, a full brim
    (1.30 D, wider/longer at the front), orange disc logo on the left front. Glossy plastic."""
    rb,h,sy=0.52*D,0.48*D,0.88
    Y=M(name+'_yel',(236,156,12),rough=0.25,spec=0.6,coat=0.5)
    import math as m_
    prof=[(0,h)]+[(rb*m_.sin(t),0.04*D+(h-0.04*D)*m_.cos(t)) for t in [i*m_.pi/2/12 for i in range(1,13)]]+[(rb,0.0),(rb*0.96,0.0)]
    ob=lathe(name,prof,[Y],sy=sy)
    lathe(name+'_brim',[(rb*0.97,0.03*D),(rb*1.30,0.0),(rb*1.31,-0.02*D),(rb*0.97,0.0)],[Y],sy=sy,parent=ob,
          zfun=lambda x,y,z: z-(0.03*D if y<0 else 0)*min(1,abs(y)/(rb*sy))*(math.hypot(x,y)>rb))
    bm=bmesh.new(); n,m=40,4; g=[]
    for i in range(n+1):
        t=-math.pi/2+math.pi*i/n; row=[]
        for j in range(m+1):
            x=(-0.08+0.16*j/m)*D; y=rb*sy*1.03*math.sin(t); z=0.04*D+(h-0.04*D)*1.06*math.cos(t)
            row.append(bm.verts.new((x,y,max(0.03*D,z))))
        g.append(row)
    for i in range(n):
        for j in range(m): bm.faces.new((g[i][j],g[i+1][j],g[i+1][j+1],g[i][j+1]))
    rd=_obj(name+'_ridge',bm,[Y],parent=ob); sm=rd.modifiers.new('thick','SOLIDIFY'); sm.thickness=0.016*D; sm.offset=-1
    O=M(name+'_logo',(236,110,30),rough=0.4)
    lg=flat_shape(name+'_logo',disc(0.075*D),(0.20*D,front_y(rb*0.86,sy)-0.002,0.31*D),O,0.006*D,parent=ob,tilt=math.radians(28))
    lg.rotation_euler=(-math.radians(28),0,math.radians(-15))
    return ob
