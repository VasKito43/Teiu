"""Foguete sozinho, em pe, fundo transparente, para comparar as pinturas: python3 estudio6.py -- ver=1 giro=0 out=..."""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'foguete6.py')).read())
FOG.matrix_world = Matrix.Translation((0, 0, -(B.X_SAIDA - 589) * mm)); az = math.radians(float(ARG.get('giro', 0)))
def V_(f, d, z): return Vector((f * math.cos(az) - d * math.sin(az), f * math.sin(az) + d * math.cos(az), z))          # f = para a camera, d = para a direita
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Color'].default_value = (.80, .82, .85, 1); w.node_tree.nodes['Background'].inputs['Strength'].default_value = .55
def luz(f, d, z, lx, ly, e, cor=(1, 1, 1)):
    l = bpy.data.lights.new('l', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y, l.energy, l.color = lx, ly, e, cor; o = bpy.data.objects.new('l', l); sc.collection.objects.link(o); p = V_(f, d, z); o.location = p; o.rotation_euler = (p - Vector((0, 0, 0))).to_track_quat('Z', 'Y').to_euler(); o.visible_camera = False
w.cycles_visibility.glossy = False
luz(-.25, -1.9, .1, .5, 2.6, 60, (1, .98, .95)); luz(-.35, 1.9, .1, .3, 2.6, 26, (.94, .97, 1)); luz(2.2, -1.1, 2.6, 1.6, 1.6, 88); luz(2.6, 1.0, -2.0, 1.6, 1.6, 26)
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co; cam.type = 'ORTHO'; cam.ortho_scale = 1.215; cam.sensor_fit = 'VERTICAL'
pos = V_(3, 0, 0); co.location = pos; co.rotation_euler = pos.to_track_quat('Z', 'Y').to_euler()
r = sc.render; r.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = AMOSTRAS; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 5; c.caustics_reflective = c.caustics_refractive = False
r.film_transparent = True; H_ = int(2400 * ESC); r.resolution_x, r.resolution_y = int(H_ * .235), H_; r.resolution_percentage = 100; r.filepath = SAIDA; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.threads_mode = 'FIXED'; r.threads = int(ARG.get('th', 4)); r.filter_size = 1.2
sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.view_settings.look = 'None'; sc.view_settings.exposure = float(ARG.get('ev', 0))
bpy.ops.render.render(write_still=True)
