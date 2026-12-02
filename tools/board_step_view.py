"""Render the supplier's STEP solid, passing display triangles to Blender in memory."""
from pathlib import Path
import sys


def display_geometry(step):
    import numpy as np
    from OCP.BRep import BRep_Tool
    from OCP.BRepMesh import BRepMesh_IncrementalMesh
    from OCP.IFSelect import IFSelect_RetDone
    from OCP.STEPControl import STEPControl_Reader
    from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopLoc import TopLoc_Location
    from OCP.TopoDS import TopoDS
    reader = STEPControl_Reader()
    if reader.ReadFile(str(step)) != IFSelect_RetDone or not reader.TransferRoots():
        raise ValueError(f"Unable to open STEP model {step}")
    shape = reader.OneShape()
    BRepMesh_IncrementalMesh(shape, 0.08, False, 0.35, True)
    faces = TopExp_Explorer(shape, TopAbs_FACE)
    vertices, indices = [], []
    while faces.More():
        face = TopoDS.Face_s(faces.Current())
        loc = TopLoc_Location()
        tri = BRep_Tool.Triangulation_s(face, loc)
        if tri:
            offset = len(vertices)-1
            transform = loc.Transformation()
            vertices.extend(tri.Node(i).Transformed(transform).Coord() for i in range(1,tri.NbNodes()+1))
            for i in range(1,tri.NbTriangles()+1):
                a,b,c = tri.Triangle(i).Get()
                if face.Orientation() == TopAbs_REVERSED:
                    b,c = c,b
                indices.append((offset+a,offset+b,offset+c))
        faces.Next()
    import io
    packed = io.BytesIO()
    np.savez_compressed(packed, points=np.asarray(vertices, dtype="float32"),
                        faces=np.asarray(indices, dtype="int32"))
    sys.stdout.buffer.write(packed.getvalue())


def render(step, output, python, orientation):
    import bpy
    import io
    import numpy as np
    import subprocess
    from mathutils import Vector
    import os
    env = os.environ.copy()
    # Blender's private Python environment must not leak into the CAD reader.
    for key in ("PYTHONPATH","PYTHONHOME"):
        env.pop(key,None)
    buffer = subprocess.check_output([python, __file__, "--geometry", step], env=env)
    geo = np.load(io.BytesIO(buffer))
    points = geo["points"]
    signs = np.array([int(n) for n in orientation.split(",")])
    points = points[:,np.abs(signs)-1]*np.sign(signs)
    low, high = points.min(axis=0),points.max(axis=0)
    points -= (low+high)/2
    width, height, depth = high-low
    span = max(width,height)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    mesh = bpy.data.meshes.new("STEP display")
    mesh.from_pydata(points.tolist(), [], geo["faces"].tolist())
    mesh.update()
    obj = bpy.data.objects.new("Manufacturer assembly", mesh)
    scene.collection.objects.link(obj)
    mat = bpy.data.materials.new("Neutral CAD finish")
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (0.14,0.23,0.24,1)
    shader.inputs["Metallic"].default_value = 0.25
    shader.inputs["Roughness"].default_value = 0.4
    obj.data.materials.append(mat)
    bpy.ops.mesh.primitive_plane_add(size=span*100,location=(0,0,-depth/2-0.05))
    floor=bpy.data.materials.new("Paper")
    floor.diffuse_color=(0.85,0.86,0.83,1)
    bpy.context.object.data.materials.append(floor)
    direction=Vector((0.5,-0.65,1.15) if width>=height else (0.72,-0.43,1.15))
    bpy.ops.object.camera_add(location=direction*span*2)
    cam=bpy.context.object
    cam.rotation_euler=(-cam.location).to_track_quat("-Z","Y").to_euler()
    cam.data.type="ORTHO"
    cam.data.clip_end=span*10
    projected=points@np.asarray(cam.rotation_euler.to_matrix())
    bounds=projected.max(axis=0)-projected.min(axis=0)
    cam.data.ortho_scale=max(bounds[0],1.5*bounds[1])*1.16
    scene.camera=cam
    scene.world=bpy.data.worlds.new("Studio")
    scene.world.color=(0.35,0.35,0.35)
    for pos,energy in [((-1,-1,1.8),55),((1.3,0.7,1),26)]:
        bpy.ops.object.light_add(type="AREA",location=Vector(pos)*span)
        lamp=bpy.context.object
        lamp.rotation_euler=(-lamp.location).to_track_quat("-Z","Y").to_euler()
        lamp.data.energy=energy*span**2
        lamp.data.size=span
    scene.render.engine="CYCLES"
    scene.cycles.samples=10
    scene.cycles.use_denoising=True
    scene.render.resolution_x,scene.render.resolution_y=900,600
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="WEBP"
    scene.render.image_settings.quality=88
    scene.render.filepath=output
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    if "--geometry" in sys.argv:
        display_geometry(Path(sys.argv[-1]))
    else:
        render(*sys.argv[sys.argv.index("--")+1:])
