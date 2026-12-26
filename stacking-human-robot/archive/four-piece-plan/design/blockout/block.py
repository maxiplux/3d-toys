import bpy, bmesh, math, sys, os
from mathutils import Vector
out=os.path.dirname(os.path.abspath(__file__))
def clear():
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
def obj(bm,n):
    m=bpy.data.meshes.new(n); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(m); bm.free()
    o=bpy.data.objects.new(n,m); bpy.context.collection.objects.link(o); return o
def prism(pts,axis,a,b,n='p'):
    # pts in the plane, extruded along axis from a to b
    bm=bmesh.new()
    f=(lambda p,t:(p[0],p[1],t)) if axis=='z' else (lambda p,t:(p[0],t,p[1]))
    A=[bm.verts.new(f(p,a)) for p in pts]; B=[bm.verts.new(f(p,b)) for p in pts]
    bm.faces.new(A); bm.faces.new(B)
    for i in range(len(pts)):
        j=(i+1)%len(pts); bm.faces.new((A[i],A[j],B[j],B[i]))
    return obj(bm,n)
def rbox(w,d,h,r=6):
    p=[]
    for cx,cy,s in((w/2-r,d/2-r,0),(-w/2+r,d/2-r,90),(-w/2+r,-d/2+r,180),(w/2-r,-d/2+r,270)):
        for k in range(7):
            a=math.radians(s+15*k); p.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return prism(p,'z',0,h)
def lathe(prof,N=96):
    bm=bmesh.new(); rings=[[bm.verts.new((r*math.cos(2*math.pi*i/N),r*math.sin(2*math.pi*i/N),z)) for i in range(N)] for r,z in prof]
    for a,b in zip(rings,rings[1:]):
        for i in range(N): bm.faces.new((a[i],a[(i+1)%N],b[(i+1)%N],b[i]))
    bm.faces.new(rings[0]); bm.faces.new(rings[-1]); return obj(bm,'l')
def op(a,b,kind):
    bpy.context.view_layer.objects.active=a
    m=a.modifiers.new('b','BOOLEAN'); m.operation=kind; m.object=b; m.solver='EXACT'
    bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(b)
def peg(a,s): op(a,lathe([(22,s-1),(22,s+6),(14,s+14)]),'UNION')
def socket(a,c=0.7):
    r=22+c; op(a,lathe([(r+3.5,-1),(r,2.5),(r,6.6),(4,6.6+r-4)]),'DIFFERENCE')
def save(a,n):
    bm=bmesh.new(); bm.from_mesh(a.data); bad=sum(not e.is_manifold for e in bm.edges); v=bm.calc_volume(); bm.free()
    bpy.ops.object.select_all(action='DESELECT'); a.select_set(True); bpy.context.view_layer.objects.active=a
    bpy.ops.wm.stl_export(filepath=os.path.join(out,n+'.stl'),export_selected_objects=True)
    print('PART',n,[round(x,1) for x in a.dimensions],'vol cm3',round(v/1000,1),'open edges',bad); clear()
clear()
a=rbox(80,76,41); peg(a,41); socket(a); op(a,prism([(-7,-1),(7,-1),(7,22),(0,29),(-7,22)],'y',-60,60),'DIFFERENCE'); save(a,'legs')
a=rbox(76,62,18); peg(a,18); socket(a); save(a,'hips')
a=rbox(96,60,40); peg(a,40); socket(a)
for x in(-31,31):
    for y in(-30,30): op(a,prism([(x-2.5,y-3),(x+2.5,y-3),(x+2.5,y+3),(x-2.5,y+3)],'z',-1,60),'DIFFERENCE')
save(a,'chest')
a=rbox(72,64,31); socket(a); save(a,'head')
