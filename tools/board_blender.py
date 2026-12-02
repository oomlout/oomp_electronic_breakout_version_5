"""Render KiCad polygon contours as extruded Blender curves; the only output is a WebP."""
import json
import sys
from pathlib import Path

import bpy
from mathutils import Vector


def render(source, output):
    data = json.loads(Path(source).read_text(encoding="utf-8"))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    xs, ys = zip(*(point for ring in data["board"] for point in ring))
    cx, cy = (min(xs)+max(xs))/2, (min(ys)+max(ys))/2
    width, height = max(xs)-min(xs), max(ys)-min(ys)
    span = max(width, height)
    thick = data["thickness"]

    def layer(key, color, z, thickness=0, metallic=0):
        if not data[key]:
            return
        curve = bpy.data.curves.new(key, "CURVE")
        curve.dimensions = "2D"
        curve.fill_mode = "BOTH"
        curve.extrude = thickness/2
        for ring in data[key]:
            if len(ring) < 3:
                continue
            spline = curve.splines.new("POLY")
            spline.points.add(len(ring)-1)
            spline.points.foreach_set("co", [v for x,y in ring for v in (x-cx, y-cy, 0, 1)])
            spline.use_cyclic_u = True
        obj = bpy.data.objects.new(key, curve)
        scene.collection.objects.link(obj)
        obj.location.z = z
        material = bpy.data.materials.new(key)
        material.use_nodes = True
        shader = material.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Base Color"].default_value = (*color, 1)
        shader.inputs["Roughness"].default_value = 0.38
        shader.inputs["Metallic"].default_value = metallic
        obj.data.materials.append(material)

    layer("board", (0.012,0.095,0.076), thick/2, thick)
    layer("traces", (0.018,0.145,0.106), thick+0.008)
    layer("contacts", (0.85,0.49,0.13), thick+0.02, metallic=0.65)
    layer("silk", (0.89,0.93,0.86), thick+0.035)
    bpy.ops.mesh.primitive_plane_add(size=span*200, location=(0,0,-0.06))
    floor = bpy.data.materials.new("Warm studio paper")
    floor.diffuse_color = (0.82,0.85,0.82,1)
    bpy.context.object.data.materials.append(floor)
    direction = Vector((0.46,-0.76,1.38) if width >= height else (0.76,-0.46,1.38))
    bpy.ops.object.camera_add(location=direction*span*2)
    cam = bpy.context.object
    cam.rotation_euler = (-cam.location).to_track_quat("-Z","Y").to_euler()
    cam.data.type = "ORTHO"
    cam.data.clip_end = span*12
    scene.camera = cam
    inverse = cam.rotation_euler.to_matrix().transposed()
    corners = [inverse @ Vector((x-cx,y-cy,z)) for x in (min(xs),max(xs))
               for y in (min(ys),max(ys)) for z in (0,thick)]
    cam.data.ortho_scale = 1.15*max(max(p.x for p in corners)-min(p.x for p in corners),
                                    (max(p.y for p in corners)-min(p.y for p in corners))*1.5)
    cam.location.z += thick/2
    scene.world = bpy.data.worlds.new("Studio")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes["Background"].inputs[1].default_value = 0.65
    for direction, energy in [((-0.7,-0.7,1.3),70), ((1,0.9,1.1),42)]:
        bpy.ops.object.light_add(type="AREA", location=Vector(direction)*span)
        lamp = bpy.context.object
        lamp.rotation_euler = (-lamp.location).to_track_quat("-Z","Y").to_euler()
        lamp.data.energy = energy * span**2
        lamp.data.shape = "DISK"
        lamp.data.size = span
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 8
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = 900,600
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "WEBP"
    scene.render.image_settings.quality = 88
    scene.render.filepath = str(output)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    render(*sys.argv[sys.argv.index("--")+1:])
