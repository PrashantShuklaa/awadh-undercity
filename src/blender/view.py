import sys; sys.argv=['x']; exec(open('/home/claude/work/sb/sb.py').read().split("out={}")[0])
import bpy, mathutils
L.reset()
def place(m,name,dz=0,dy=0):
    o=m.obj(name); o.location=(0,-dy,dz); return o
place(body(),'b'); place(fork(),'f'); place(wheel(.31,.12,True),'wf',.31,.76); place(wheel(.315,.18,False),'wr',.315,-.70)
import json,base64,numpy as np
d=json.load(open('/home/claude/game/data/bijli.json'))['bijli_rider']
P=np.frombuffer(base64.b64decode(d['p']),np.int16).reshape(-1,3)/d['q']; I=np.frombuffer(base64.b64decode(d['i']),np.uint16).reshape(-1,3)
me=bpy.data.meshes.new('rd'); me.from_pydata([(p[0],-p[2],p[1]) for p in P],[],[tuple(int(x) for x in f) for f in I]); ro=bpy.data.objects.new('rd',me); bpy.context.collection.objects.link(ro)
sc=bpy.context.scene; sc.render.engine='BLENDER_WORKBENCH'; sh=sc.display.shading; sh.color_type='VERTEX'; sh.light='STUDIO'; sh.show_shadows=True
sc.render.resolution_x=1200; sc.render.resolution_y=700
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.lens=50
def shot(pos,f,rider):
    ro.hide_render=not rider
    co.location=pos; d=mathutils.Vector((0,0,.6))-mathutils.Vector(pos); co.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f; bpy.ops.render.render(write_still=True)
shot((3.2,-2.0,1.2),'/home/claude/work/sb/v1.png',False); shot((-3.6,0.2,.9),'/home/claude/work/sb/v2.png',False); shot((2.6,-2.4,1.5),'/home/claude/work/sb/v3.png',True)
