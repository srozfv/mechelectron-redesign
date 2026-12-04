"""Generate site-ready GLB files and matching posters with Blender 4.x."""
import math
from pathlib import Path
import bpy
from mathutils import Vector

OUT = Path(__file__).resolve().parents[1] / 'public' / 'assets' / 'models'
OUT.mkdir(parents=True, exist_ok=True)

def material(name, color, metallic=0, roughness=.34, emission=0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    pbr = mat.node_tree.nodes.get('Principled BSDF')
    pbr.inputs['Base Color'].default_value = (*color, 1)
    pbr.inputs['Metallic'].default_value = metallic
    pbr.inputs['Roughness'].default_value = roughness
    pbr.inputs['Emission Color'].default_value = (*color, 1)
    pbr.inputs['Emission Strength'].default_value = emission
    return mat

def finish(obj, name, mat):
    obj.name = name
    obj.data.materials.append(mat)
    return obj

def block(name, location, size, mat, radius=.025, rotation=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.rotation_euler.x = rotation
    if radius:
        bevel = obj.modifiers.new('Rounded edges', 'BEVEL')
        bevel.width = radius
        bevel.segments = 4
        obj.modifiers.new('Weighted normals', 'WEIGHTED_NORMAL')
    return finish(obj, name, mat)

def shaft(name, location, radius, length, mat, front=False):
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=radius, depth=length, location=location)
    obj = bpy.context.object
    if front:
        obj.rotation_euler.x = math.pi / 2
    for polygon in obj.data.polygons:
        polygon.use_smooth = len(polygon.vertices) == 4
    return finish(obj, name, mat)

def tubing(name, points, radii, width, mat, closed=False):
    curve = bpy.data.curves.new(name, 'CURVE')
    curve.dimensions = '3D'
    curve.resolution_u = 14
    curve.bevel_depth = width
    curve.bevel_resolution = 5
    curve.use_fill_caps = True
    spline = curve.splines.new('BEZIER')
    spline.bezier_points.add(len(points)-1)
    for vertex, point, radius in zip(spline.bezier_points, points, radii):
        vertex.co = point
        vertex.handle_left_type = 'AUTO'
        vertex.handle_right_type = 'AUTO'
        vertex.radius = radius
    spline.use_cyclic_u = closed
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(mat)

def label(name, value, location, size, mat, rotation=math.pi/2):
    curve = bpy.data.curves.new(name, 'FONT')
    curve.body = value
    curve.align_x = 'CENTER'
    curve.align_y = 'CENTER'
    curve.size = size
    curve.extrude = .00025
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler.x = rotation
    curve.materials.append(mat)

def crane(m):
    dark, steel, rubber, orange, cyan, led, white = m
    block('Main cast aluminium case', (0,0,0), (1.72,.69,1.05), orange, .145)
    block('Machined front lip', (0,-.337,0), (1.65,.105,.94), orange, .106)
    block('Seal', (0,-.396,0), (1.49,.044,.79), rubber, .105)
    block('Control panel', (0,-.427,0), (1.37,.04,.69), dark, .08)
    block('Display bezel', (0,-.45,.052), (1.17,.026,.338), steel, .045)
    block('Display glass', (0,-.47,.052), (1.11,.023,.276), rubber, .032)
    label('LED digits','0.000',(-.02,-.485,.065),.215,led)
    label('Unit','kg',(.43,-.485,-.015),.055,white)
    label('Series','MECHELECTRON  /  VKM-X',(0,-.454,.268),.052,white)
    for x, color, name in [(-.45,cyan,'Zero'),(0,steel,'Tare'),(.45,led,'Power')]:
        block(name,(x,-.456,-.211),(.218,.033,.091),color,.018)
        label(name+' mark', {'Zero':'ZERO','Tare':'TARE','Power':'ON/OFF'}[name],(x,-.474,-.211),.035,white)
    for x in [-.722,.722]:
        for z in [-.335,.335]:
            shaft('Face bolt',(x,-.409,z),.026,.018,steel,True)
            block('Bolt slot',(x,-.421,z),(.031,.004,.006),dark,.001)
    block('Rear access panel',(0,.346,.012),(1.095,.045,.62),dark,.065)
    for x in [-.42,.42]:
        for z in [-.21,.23]:
            shaft('Access panel screw',(x,.375,z),.022,.025,steel,True)
    shaft('Upper mount',(0,0,.532),.187,.175,steel)
    shaft('Upper pin',(0,0,.661),.109,.32,steel,True)
    tubing('Forged shackle',[(-.18,0,.66),(-.25,0,.95),(-.17,0,1.25),(0,0,1.35),(.17,0,1.25),(.25,0,.95),(.18,0,.66)],
           [1,1,1,.95,1,1,1],.064,steel)
    shaft('Swivel base',(0,0,-.564),.21,.17,steel)
    shaft('Swivel neck',(0,0,-.709),.112,.17,steel)
    tubing('Forged load hook',[(0,0,-.77),(.014,0,-.93),(-.19,0,-1.05),(-.218,0,-1.28),(-.03,0,-1.431),(.21,0,-1.355),(.275,0,-1.17),(.21,0,-1.063)],
           [1.32,1.38,1.31,1.18,1,.77,.48,.12],.095,steel)
    latch = block('Safety latch',(.075,-.025,-1.035),(.34,.075,.039),steel,.015)
    latch.rotation_euler.y = .28

def platform(m):
    dark, steel, rubber, orange, cyan, led, white = m
    block('Structural base',(-.41,.2,-.12),(2.38,2.1,.145),dark,.053)
    block('Weighing deck',(-.41,.2,.025),(2.51,2.22,.16),steel,.038)
    for x in [-1.40,.56]:
        for y in [-.62,1.02]:
            shaft('Adjustable rubber foot',(x,y,-.235),.134,.15,rubber)
    for row in range(13):
        for col in range(15):
            x=-1.52+col*.156+(row%2)*.056
            y=-.82+row*.162
            lug=block('Tread', (x,y,.11),(.099,.024,.016),steel,.007)
            lug.rotation_euler.z = math.radians(42 if (row+col)%2 else -42)
    block('Terminal housing',(1.18,-.97,-.067),(.73,.40,.122),dark,.05)
    block('Terminal face',(1.18,-.984,.011),(.657,.332,.033),rubber,.041)
    block('Display glass',(1.093,-1.009,.03),(.402,.16,.012),dark,.022)
    label('Display digits','0.000',(1.09,-1.015,.038),.106,led,0)
    for y, color in [(-1.074,led),(-.973,cyan),(-.87,white)]:
        block('Terminal button',(1.392,y,.034),(.123,.071,.022),color,.015)
    tubing('Signal cable',[(.67,-.69,-.172),(.91,-.77,-.229),(1.28,-.61,-.23),(1.40,-.73,-.17)],
           [1,1,1,1],.021,rubber)

def retail(m):
    dark, steel, rubber, orange, cyan, led, white = m
    block('Lower housing',(0,.025,-.199),(1.94,1.49,.252),cyan,.099)
    block('Upper housing',(0,.12,-.025),(1.95,1.35,.265),cyan,.09)
    block('Display and keypad deck',(0,-.596,-.032),(1.885,.58,.24),cyan,.062,.61)
    block('Stainless weighing tray',(0,.21,.188),(2.08,1.31,.102),steel,.063)
    block('Tray lip',(0,.21,.239),(2.04,1.27,.033),steel,.048)
    for x in [-.76,.76]:
        for y in [-.56,.62]:
            shaft('Rubber foot',(x,y,-.358),.095,.119,rubber)
    block('Screen insert',(-.49,-.668,.04),(.735,.477,.051),dark,.036,.61)
    block('Keypad insert',(.45,-.668,.04),(.813,.477,.051),dark,.036,.61)
    for i, text in enumerate(['0.000','0.00','0.00']):
        y=-.79+i*.115
        z=.001+i*.081
        block('LCD screen',(-.49,y,z),(.612,.094,.035),rubber,.018,.61)
        label('LCD digits',text,(-.49,y-.01,z+.02),.085,led,.61)
    for r in range(4):
        for c in range(6):
            x=.134+c*.124
            y=-.807+r*.092
            z=-.004+r*.064
            mat = white if c<4 else (orange if c==5 else cyan)
            block('Membrane key',(x,y,z),(.102,.078,.024),mat,.012,.61)
            label('Key legend',str((r*4+c+1)%10) if c<4 else ('M' if c==4 else 'T'),
                  (x,y-.007,z+.015),.041,dark,.61)

def aim(obj, point):
    obj.rotation_euler = (Vector(point)-obj.location).to_track_quat('-Z','Y').to_euler()

def render(name, camera, target, size):
    scene = bpy.context.scene
    bpy.ops.object.camera_add(location=camera)
    scene.camera = bpy.context.object
    aim(scene.camera,target)
    scene.camera.data.type = 'ORTHO'
    scene.camera.data.ortho_scale = size
    for location, power, color, width in [
        ((-3,-4,5),575,(.79,.88,1),4.0), ((3,-4,2),345,(1,.81,.65),3.0),
        ((2,2,4),720,(.49,.72,1),3.4), ((0,3,-2),135,(.44,.63,1),2.5)]:
        bpy.ops.object.light_add(type='AREA',location=location)
        light=bpy.context.object
        aim(light,target)
        light.data.energy=power
        light.data.color=color
        light.data.shape='DISK'
        light.data.size=width
    scene.render.engine='CYCLES'
    scene.cycles.samples=24
    scene.cycles.use_denoising=False
    scene.render.threads_mode='FIXED'
    scene.render.threads=6
    scene.render.film_transparent=True
    scene.render.resolution_x=1000
    scene.render.resolution_y=1000
    scene.render.resolution_percentage=100
    scene.render.image_settings.color_mode='RGBA'
    scene.render.filepath=str(OUT/(name+'.png'))
    bpy.ops.render.render(write_still=True)

    # The same geometry supplies the 360° viewer on browsers without WebGL.
    scene.cycles.samples=18
    scene.render.resolution_x=420
    scene.render.resolution_y=420
    offset = Vector(camera) - Vector(target)
    for frame in range(12):
        angle = math.tau * frame / 12
        x = offset.x * math.cos(angle) - offset.y * math.sin(angle)
        y = offset.x * math.sin(angle) + offset.y * math.cos(angle)
        scene.camera.location = Vector(target) + Vector((x,y,offset.z))
        aim(scene.camera,target)
        scene.render.filepath = str(OUT / f'{name}-spin-{frame:02d}.png')
        bpy.ops.render.render(write_still=True)

for name, builder, camera, target, size in [
        ('crane',crane,(3.4,-7.4,2.55),(0,0,-.03),3.38),
        ('platform',platform,(4,-6,4.3),(-.14,.0,-.02),4.27),
        ('retail',retail,(3.3,-4.8,3.8),(0,0,-.03),3.12)]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    mats = [
        material('Charcoal enamel',(.020,.030,.044),.24,.32),
        material('Machined steel',(.37,.43,.50),.82,.29),
        material('Graphite polymer',(.008,.013,.021),.08,.46),
        material('Safety orange',(.91,.34,.038),.36,.27),
        material('Blue polymer',(.034,.49,.68),.19,.28),
        material('Red display',(.95,.11,.041),.08,.30,1.65),
        material('Ivory markings',(.78,.83,.88),.12,.34),
    ]
    builder(mats)
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.convert(target='MESH')
    bpy.ops.export_scene.gltf(filepath=str(OUT/(name+'.glb')),export_format='GLB',use_selection=True)
    render(name,camera,target,size)
