"""stage2d: stand painted art (svgkit PNGs) as cards at real depths in Blender; emission-heavy so the painted colours survive, plus a lit
part so figures still drop soft shadows. start(art_dir) -> scene; mat, quad, card, contact, lean, area, camera, render."""
import bpy, os, sys, math
from mathutils import Vector as V
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_gpu import gpu
ART = None; sc = None; col = None


def start(art):
    global ART, sc, col
    ART = art; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection; return sc


def mat(name, png, emit=0.72, lit=0.42, rep=None, tint=(1, 1, 1)):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links.new; N.clear()
    t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.join(ART, png + ".png"), check_existing=True); t.extension = "REPEAT" if rep else "CLIP"; t.interpolation = "Linear"
    if rep:
        u = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (rep[0], rep[1], 1); L(u.outputs["UV"], mp.inputs[0]); L(mp.outputs[0], t.inputs[0])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = 1; mx.inputs["B"].default_value = tuple(tint) + (1,); L(t.outputs["Color"], mx.inputs["A"])
    e = N.new("ShaderNodeEmission"); e.inputs["Strength"].default_value = emit; L(mx.outputs["Result"], e.inputs["Color"])
    d = N.new("ShaderNodeBsdfDiffuse"); L(mx.outputs["Result"], d.inputs["Color"])
    dm = N.new("ShaderNodeMixShader"); dm.inputs[0].default_value = lit; blk = N.new("ShaderNodeBsdfDiffuse"); blk.inputs["Color"].default_value = (0, 0, 0, 1); L(blk.outputs[0], dm.inputs[1]); L(d.outputs[0], dm.inputs[2])
    ad = N.new("ShaderNodeAddShader"); L(e.outputs[0], ad.inputs[0]); L(dm.outputs[0], ad.inputs[1])
    tr = N.new("ShaderNodeBsdfTransparent"); ms = N.new("ShaderNodeMixShader"); L(t.outputs["Alpha"], ms.inputs[0]); L(tr.outputs[0], ms.inputs[1]); L(ad.outputs[0], ms.inputs[2])
    o = N.new("ShaderNodeOutputMaterial"); L(ms.outputs[0], o.inputs["Surface"]); return m


def quad(name, pts, m, flip=False):
    me = bpy.data.meshes.new(name); me.from_pydata(pts, [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); q = [(0, 0), (1, 0), (1, 1), (0, 1)]
    if flip: q = [(1 - a, b) for a, b in q]
    for i, c in enumerate(q): uv.data[i].uv = c
    me.materials.append(m); o = bpy.data.objects.new(name, me); col.objects.link(o); return o


def card(name, png, x, y, s, z=0.0, foot=0, flip=False, tag="", **kw):
    """upright card: s = metres per art pixel, foot = art pixels below the floor contact"""
    m = mat(name + tag, png, **kw); im = [n for n in m.node_tree.nodes if n.type == "TEX_IMAGE"][0].image; w, h = im.size[0] * s, im.size[1] * s; z0 = z - foot * s
    return quad(name, [(x - w / 2, y, z0), (x + w / 2, y, z0), (x + w / 2, y, z0 + h), (x - w / 2, y, z0 + h)], m, flip)


def contact(name, x, y, rx, ry, k=0.62, up=False):
    """painted contact shadow: a soft dark pool under a figure (or on the set behind it, up=True)"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links.new; N.clear()
    u = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Location"].default_value = (-1, -1, 0); mp.inputs["Scale"].default_value = (2, 2, 0); L(u.outputs["UV"], mp.inputs[0])
    g = N.new("ShaderNodeTexGradient"); g.gradient_type = "SPHERICAL"; L(mp.outputs[0], g.inputs[0]); r = N.new("ShaderNodeMapRange"); r.interpolation_type = "SMOOTHSTEP"; r.inputs["To Max"].default_value = k; L(g.outputs["Fac"], r.inputs["Value"])
    e = N.new("ShaderNodeEmission"); e.inputs["Color"].default_value = (0.012, 0.004, 0.02, 1); t = N.new("ShaderNodeBsdfTransparent"); ms = N.new("ShaderNodeMixShader"); L(r.outputs["Result"], ms.inputs[0]); L(t.outputs[0], ms.inputs[1]); L(e.outputs[0], ms.inputs[2])
    o = N.new("ShaderNodeOutputMaterial"); L(ms.outputs[0], o.inputs["Surface"])
    p = [(x - rx, y, 1.5 - ry), (x + rx, y, 1.5 - ry), (x + rx, y, 1.5 + ry), (x - rx, y, 1.5 + ry)] if up else [(x - rx, y - ry, 0.03), (x + rx, y - ry, 0.03), (x + rx, y + ry, 0.03), (x - rx, y + ry, 0.03)]
    ob = quad(name, p, m); ob.visible_shadow = False


def lean(o, x, y, deg):
    """tip a standing card about its feet"""
    from mathutils import Matrix
    o.data.transform(Matrix.Translation((x, y, 0)) @ Matrix.Rotation(math.radians(deg), 4, "Y") @ Matrix.Translation((-x, -y, 0)))


def area(name, loc, at, size, power, colr):
    l = bpy.data.lights.new(name, "AREA"); l.size = size; l.energy = power; l.color = colr; o = bpy.data.objects.new(name, l); col.objects.link(o); o.location = loc
    o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (V(at) - V(loc)).to_track_quat("-Z", "Y"); return o
def world(c, k):
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = tuple(c) + (1,); b.inputs[1].default_value = k


def camera(loc, at, lens, fstop=0.0, focus=None):
    cd = bpy.data.cameras.new("cam"); c = bpy.data.objects.new("cam", cd); col.objects.link(c); c.location = loc; c.rotation_mode = "QUATERNION"; c.rotation_quaternion = (V(at) - V(loc)).to_track_quat("-Z", "Y")
    cd.lens = lens; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; sc.camera = c; cd.clip_end = 2000
    if fstop: cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop; cd.dof.focus_distance = focus or (V(at) - V(loc)).length
    return c


def render(out, pct=100, spp=32, denoise=False):
    sc.render.engine = "CYCLES"; gpu(sc); sc.cycles.samples = spp; sc.cycles.use_denoising = denoise; sc.cycles.max_bounces = 3; sc.cycles.transparent_max_bounces = 48
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, pct
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("OK", out)
