"""Headless Blender test: 9:16 cutaway diorama, EEVEE, a few frames + 2D anchor JSON.

Run: blender -b --factory-startup --python blender_test.py -- <out_dir>
"""
import json
import math
import os
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

out_dir = sys.argv[sys.argv.index("--") + 1]
os.makedirs(out_dir, exist_ok=True)

# clean scene
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
scene.render.resolution_x = 1080
scene.render.resolution_y = 1920
scene.render.resolution_percentage = 100
scene.render.fps = 30
scene.frame_start = 1
scene.frame_end = 90
scene.view_settings.view_transform = "AgX"
scene.render.image_settings.file_format = "PNG"

world = bpy.data.worlds.new("World")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.012, 0.016, 0.035, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.6


def mat(name, rgb, rough=0.8, metal=0.0, emit=None, emit_strength=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    if emit:
        p.inputs["Emission Color"].default_value = (*emit, 1)
        p.inputs["Emission Strength"].default_value = emit_strength
    return m


def box(name, size, loc, material):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    bev = o.modifiers.new("bevel", "BEVEL")
    bev.width = 0.02
    bev.segments = 2
    o.data.materials.append(material)
    return o


# cutaway soil layers (front face flat)
W, D = 6.0, 4.0
layers = [(0.3, (0.18, 0.40, 0.12), 0.95), (0.8, (0.26, 0.15, 0.07), 0.9),
          (0.8, (0.55, 0.33, 0.12), 0.85), (0.6, (0.30, 0.30, 0.32), 0.8)]
y = 0.0
for i, (h, rgb, rough) in enumerate(layers):
    box(f"layer{i}", (W, D, h), (0, 0, y - h / 2), mat(f"soil{i}", rgb, rough))
    y -= h

box("house", (1.4, 1.2, 1.0), (-1.6, 0.4, 0.5), mat("wall", (0.9, 0.88, 0.84), 0.7))

bpy.ops.mesh.primitive_cylinder_add(radius=0.55, depth=1.1, vertices=64, location=(1.3, -0.6, 0.55))
tank = bpy.context.active_object
tank.name = "tank"
tank.data.materials.append(mat("tankmat", (0.12, 0.30, 1.0), 0.45))
bpy.ops.object.shade_smooth()

# tank drops in (frames 20 -> 38) with back-out style overshoot via keyframes
tank.location.z = 4.6
tank.keyframe_insert("location", index=2, frame=20)
tank.location.z = 0.45
tank.keyframe_insert("location", index=2, frame=34)
tank.location.z = 0.55
tank.keyframe_insert("location", index=2, frame=38)

# lights: sun key + area rim
bpy.ops.object.light_add(type="SUN", location=(5, -7, 10))
sun = bpy.context.active_object
sun.data.energy = 3.5
sun.rotation_euler = (math.radians(50), 0, math.radians(35))
bpy.ops.object.light_add(type="AREA", location=(-6, 8, 4))
rim = bpy.context.active_object
rim.data.energy = 600
rim.data.size = 4
rim.data.color = (0.62, 0.76, 1.0)
rim.rotation_euler = (math.radians(-60), 0, math.radians(200))
# fill: without it the shadows go pitch black
bpy.ops.object.light_add(type="AREA", location=(-7, -9, 6))
fill = bpy.context.active_object
fill.data.energy = 900
fill.data.size = 8
fill.data.color = (0.85, 0.9, 1.0)
fill.rotation_euler = (math.radians(60), 0, math.radians(-40))

# the tank stays hidden until it starts to fall (frame 20)
for f, hidden in ((1, True), (19, True), (20, False)):
    tank.hide_render = hidden
    tank.hide_viewport = hidden
    tank.keyframe_insert("hide_render", frame=f)
    tank.keyframe_insert("hide_viewport", frame=f)

# camera: vertical 9:16, push-in frames 24 -> 90
bpy.ops.object.camera_add(location=(0, -14, 6))
cam = bpy.context.active_object
scene.camera = cam
cam.data.sensor_fit = "VERTICAL"
cam.data.angle = math.radians(40)
target = bpy.data.objects.new("cam_target", None)
scene.collection.objects.link(target)
con = cam.constraints.new("TRACK_TO")
con.target = target
con.track_axis = "TRACK_NEGATIVE_Z"
con.up_axis = "UP_Y"
target.location = (0, 0, -0.6)
target.keyframe_insert("location", frame=24)
cam.keyframe_insert("location", frame=24)
cam.location = (1.2, -8.2, 3.2)
target.location = (1.0, -0.4, 0.2)
cam.keyframe_insert("location", frame=90)
target.keyframe_insert("location", frame=90)

# render 3 frames + anchor JSON for every frame
anchors = {}
for f in range(scene.frame_start, scene.frame_end + 1):
    scene.frame_set(f)
    tip = tank.matrix_world @ Vector((0, 0, 0.6))
    co = world_to_camera_view(scene, cam, tip)
    anchors[f] = {"x": round(co.x * 1080, 1), "y": round((1 - co.y) * 1920, 1), "on": co.z > 0}

for f in (10, 40, 90):
    scene.frame_set(f)
    scene.render.filepath = os.path.join(out_dir, f"frame_{f:04d}.png")
    bpy.ops.render.render(write_still=True)

with open(os.path.join(out_dir, "anchors.json"), "w", encoding="utf-8") as fh:
    json.dump({"fps": 30, "size": [1080, 1920], "tank_tip": anchors}, fh)
print("ENGINE", scene.render.engine, "DONE", out_dir)
