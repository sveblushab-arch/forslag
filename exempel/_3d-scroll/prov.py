import sys;import os;ARB=os.environ.get('ARB','/tmp/k');sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy;from lib import *
bpy.ops.wm.read_factory_settings(use_empty=True)
P=cup(ARB+'/img/skum.jpg');studio();camera((700,800),target=(.06,0,.5),dist=5.2);setup(32)
import math;P.rotation_euler=(0,0,math.radians(-20));bpy.context.scene.render.filepath=ARB+'/p.png';bpy.ops.render.render(write_still=True)
