"""Blender kit for the realistic 3D look (night port, rain, wet ground). Everything is built in code, no outside models.

Needs: pip install bpy==5.3.1 OpenEXR opencv-python-headless pillow (Python 3.13). Units are metres, z up.
"""
import bpy, math, random
from mathutils import Vector

R = random.Random(7)
COL = bpy.data.collections


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bpy.context.scene


def link(o, parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent = parent
    return o


def lin(h, k=1):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x / 12.92) if x <= .04045 else ((x + .055) / 1.055) ** 2.4) * k for x in c) + (1,)


# ---------- meshes ----------
class M:
    """Collects boxes, tubes and quads into one mesh."""
    def __init__(s): s.v, s.f, s.m = [], [], []

    def quad(s, a, b, c, d, m=0):
        n = len(s.v); s.v += [a, b, c, d]; s.f.append((n, n + 1, n + 2, n + 3)); s.m.append(m); return s

    def box(s, c, d, m=0):
        x, y, z = c; a, b, e = d[0] / 2, d[1] / 2, d[2] / 2; n = len(s.v)
        s.v += [(x + i * a, y + j * b, z + k * e) for k in (-1, 1) for j in (-1, 1) for i in (-1, 1)]
        s.f += [tuple(n + i for i in q) for q in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5))]
        s.m += [m] * 6; return s

    def tube(s, a, b, r, m=0, n=8, r2=None):
        a, b = Vector(a), Vector(b); r2 = r if r2 is None else r2; d = (b - a).normalized()
        u = d.orthogonal().normalized(); w = d.cross(u); k = len(s.v)
        for p, q in ((a, r), (b, r2)):
            s.v += [tuple(p + (u * math.cos(t) + w * math.sin(t)) * q) for t in (2 * math.pi * i / n for i in range(n))]
        s.f += [(k + i, k + (i + 1) % n, k + n + (i + 1) % n, k + n + i) for i in range(n)]; s.m += [m] * n
        s.f += [tuple(k + i for i in reversed(range(n))), tuple(k + n + i for i in range(n))]; s.m += [m] * 2; return s

    def beam(s, a, b, w, m=0): return s.tube(a, b, w * .7071, m, 4)

    def mesh(s, name, mats, smooth=False):
        me = bpy.data.meshes.new(name); me.from_pydata(s.v, [], s.f)
        for t in mats: me.materials.append(t)
        me.polygons.foreach_set('material_index', s.m)
        if smooth: me.polygons.foreach_set('use_smooth', [True] * len(s.f))
        me.update(); return me

    def obj(s, name, mats, smooth=False, bevel=0, parent=None):
        o = link(bpy.data.objects.new(name, s.mesh(name, mats, smooth)), parent)
        if bevel:
            b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 2; b.limit_method = 'ANGLE'
        return o


# ---------- materials ----------
class N:
    """Short way to write shader nodes."""
    def __init__(s, name, world=False):
        s.t = bpy.data.worlds.new(name) if world else bpy.data.materials.new(name)
        try: s.t.use_nodes = True
        except Exception: pass
        s.n, s.l = s.t.node_tree.nodes, s.t.node_tree.links; s.n.clear()

    def __call__(s, kind, _out=0, _set=None, **k):
        x = s.n.new('ShaderNode' + kind)
        for a, b in (_set or {}).items(): setattr(x, a, b)
        for a, b in k.items():
            i = x.inputs[int(a[1:])] if a[0] == 'i' and a[1:].isdigit() else x.inputs[a.replace('_', ' ')]
            s.put(i, b)
        return x.outputs[_out]

    def put(s, i, b):
        if isinstance(b, bpy.types.NodeSocket): s.l.new(b, i)
        elif b is not None: i.default_value = b

    def math(s, op, a, b=None, c=None, clamp=False):
        x = s.n.new('ShaderNodeMath'); x.operation = op; x.use_clamp = clamp
        for i, q in enumerate((a, b, c)): s.put(x.inputs[i], q)
        return x.outputs[0]

    def ramp(s, f, *stops):
        x = s.n.new('ShaderNodeValToRGB'); s.put(x.inputs[0], f); e = x.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for q, (p, c) in zip(e, stops): q.position = p; q.color = c if isinstance(c, tuple) else (c, c, c, 1)
        return x.outputs[0]

    def mix(s, f, a, b, mode='MIX'):
        x = s.n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = mode
        s.put(x.inputs[0], f); s.put(x.inputs[6], a); s.put(x.inputs[7], b); return x.outputs[2]

    def noise(s, vec, scale, detail=5, rough=.55, scl=None):
        if scl: vec = s('Mapping', Vector=vec, Scale=scl)
        return s('TexNoise', Vector=vec, Scale=scale, Detail=detail, Roughness=rough)

    def bump(s, h, strength=.3, dist=.02, normal=None): return s('Bump', Height=h, Strength=strength, Distance=dist, Normal=normal)

    def out(s, surf): s.put(s.n.new('ShaderNodeOutputMaterial').inputs[0], surf); return s.t


def pos(n): return n('NewGeometry')          # world position
def loc(n): return n('TexCoord', 3)          # object space


def paint(name, color=None, rough=.35, dirt=.5, rust=.35, metal=0, streak=True, plates=None):
    """Wet painted steel with dirt, rust and streaks. color None = the colour of each object."""
    n = N(name); p = loc(n); c = lin(color) if color else n('ObjectInfo', 1)
    rnd = n('ObjectInfo', 5); q = n('VectorMath', _set=dict(operation='ADD'), i0=p, i1=n('CombineXYZ', X=n.math('MULTIPLY', rnd, 90), Y=n.math('MULTIPLY', rnd, 37)))
    big = n.noise(q, .55, 6, .6); fine = n.noise(q, 9, 5, .6)
    c = n.mix(n.ramp(big, (.35, 0.), (.7, dirt)), c, n.mix(.78, c, (.012, .011, .010, 1)))
    h = fine
    if plates:
        w, hh = plates; v = n('CombineXYZ', X=n('SeparateXYZ', 1, Vector=p), Y=n('SeparateXYZ', 2, Vector=p))
        br = n.n.new('ShaderNodeTexBrick'); br.offset = .5; n.put(br.inputs['Vector'], v)
        for k, x in dict(Scale=1., Color1=(.55, .55, .55, 1), Color2=(1.35, 1.35, 1.35, 1), Mortar=(.35, .35, .35, 1)).items(): br.inputs[k].default_value = x
        br.inputs['Mortar Size'].default_value = .018; br.inputs['Brick Width'].default_value = w; br.inputs['Row Height'].default_value = hh
        c = n.mix(.75, c, br.outputs[0], 'MULTIPLY'); h = n.math('SUBTRACT', n.math('MULTIPLY', fine, .3), n.math('MULTIPLY', br.outputs[1], 1.5))
    if streak:
        st = n.noise(q, 1, 4, .6, (3.2, 3.2, .16)); c = n.mix(n.ramp(st, (.52, 0.), (.72, .55)), c, n.mix(.7, c, (.01, .01, .012, 1)))
    if rust:
        r = n.math('MULTIPLY', n.ramp(n.noise(q, 1.7, 9, .72), (.60 - rust * .12, 0.), (.70 - rust * .1, 1.)), n.ramp(n.noise(q, 1, 3, .5, (5, 5, .35)), (.42, 0.), (.62, 1.)))
        c = n.mix(r, c, n.mix(fine, (.055, .016, .006, 1), (.19, .062, .018, 1)))
    ro = n.math('ADD', n.math('MULTIPLY', n.noise(q, 3, 4), .35), rough - .17)
    return n.out(n('BsdfPrincipled', Base_Color=c, Roughness=ro, Metallic=metal, Normal=n.bump(h, .25, .02)))


def glow(name, color, power, vary=False):
    n = N(name); s = power
    if vary: s = n.math('MULTIPLY', power, n.ramp(n('ObjectInfo', 5), (0., .1), (.35, .5), (1., 1.)))
    return n.out(n('Emission', Color=lin(color), Strength=s))


def plain(name, color, rough=.5, metal=0):
    n = N(name); return n.out(n('BsdfPrincipled', Base_Color=lin(color), Roughness=rough, Metallic=metal, Normal=n.bump(n.noise(loc(n), 14), .2, .01)))


def rings(n, vec, scale, t, seed):
    """Rain rings: one drop per cell, each on its own clock. t is a value node that runs in seconds."""
    v = n.n.new('ShaderNodeTexVoronoi'); v.voronoi_dimensions = '2D'; n.put(v.inputs['Vector'], n('VectorMath', _set=dict(operation='ADD'), i0=vec, i1=(seed, seed * 1.7, 0))); v.inputs['Scale'].default_value = scale
    ph = n.math('FRACT', n.math('ADD', n.math('MULTIPLY', t, 1.6), n('SeparateColor', 0, Color=v.outputs[1])))
    d = n.math('SUBTRACT', v.outputs[0], n.math('MULTIPLY', ph, .5))
    env = n.math('SUBTRACT', 1, n.math('MULTIPLY', n.math('ABSOLUTE', d), 11), clamp=True)
    return n.math('MULTIPLY', n.math('MULTIPLY', n.math('SINE', n.math('MULTIPLY', d, 75)), env), n.math('POWER', n.math('SUBTRACT', 1, ph), 1.5))


def clock(n, fps):
    v = n.n.new('ShaderNodeValue'); d = v.outputs[0].driver_add('default_value').driver; d.expression = f'frame/{fps}'; return v.outputs[0]


def wet_ground(fps=30, slab=(3.2, 2.2)):
    """Concrete slabs with puddles that mirror the lights; rain rings only in the puddles."""
    n = N('ground'); p = pos(n); t = clock(n, fps)
    br = n.n.new('ShaderNodeTexBrick'); br.offset = .5; n.put(br.inputs['Vector'], p)
    for k, x in dict(Scale=1., Color1=(.45, .45, .45, 1), Color2=(1.3, 1.3, 1.3, 1), Mortar=(.03, .03, .03, 1)).items(): br.inputs[k].default_value = x
    br.inputs['Mortar Size'].default_value = .045; br.inputs['Mortar Smooth'].default_value = .4; br.inputs['Brick Width'].default_value = slab[0]; br.inputs['Row Height'].default_value = slab[1]
    grit = n.noise(p, 24, 8, .8); mid = n.noise(p, 2.2, 8, .65); low = n.noise(p, .23, 5, .55)
    crack = n.n.new('ShaderNodeTexVoronoi'); crack.feature = 'DISTANCE_TO_EDGE'; crack.inputs['Scale'].default_value = .55
    n.put(crack.inputs['Vector'], n('VectorMath', _set=dict(operation='ADD'), i0=p, i1=n('VectorMath', _set=dict(operation='SCALE'), i0=n('TexNoise', 1, Vector=p, Scale=1.4, Detail=6.), Scale=1.1)))
    ck = n.math('MULTIPLY', n.ramp(crack.outputs[0], (0., 1.), (.012, 0.)), n.ramp(low, (.45, 0.), (.55, 1.)))
    c = n.mix(mid, (.010, .011, .013, 1), (.052, .053, .056, 1)); c = n.mix(.9, c, br.outputs[0], 'MULTIPLY'); c = n.mix(.6, c, n.ramp(grit, (.38, .12), (.62, 1.9)), 'MULTIPLY'); c = n.mix(n.math('MULTIPLY', ck, .8), c, (.006, .006, .006, 1))
    pud = n.ramp(n.math('ADD', n.math('MULTIPLY', low, .8), n.math('MULTIPLY', mid, .2)), (.485, 0.), (.525, 1.))
    c = n.mix(n.math('MULTIPLY', pud, .82), c, (.008, .009, .011, 1))
    ro = n.math('ADD', n.math('MULTIPLY', n.math('SUBTRACT', 1, pud), n.math('ADD', .22, n.math('MULTIPLY', n.math('MULTIPLY', mid, grit), 1.1))), .018)
    h = n.math('ADD', n.math('MULTIPLY', grit, .55), n.math('ADD', n.math('MULTIPLY', br.outputs[1], -3.), n.math('MULTIPLY', ck, -1.)))
    b1 = n.bump(n.math('MULTIPLY', h, n.math('SUBTRACT', 1, pud)), .8, .03)
    rr = n.math('ADD', rings(n, p, 3.6, t, 3), n.math('ADD', rings(n, p, 5.3, t, 11), rings(n, p, 2.6, t, 29)))
    b2 = n.bump(n.math('MULTIPLY', rr, n.math('ADD', .12, n.math('MULTIPLY', pud, .88))), .28, .006, b1)
    return n.out(n('BsdfPrincipled', Base_Color=c, Roughness=ro, Normal=b2, IOR=1.4))


def water(fps=30, day=False):
    n = N('water'); p = pos(n); t = clock(n, fps); mv = n('CombineXYZ', X=n.math('MULTIPLY', t, .35), Y=n.math('MULTIPLY', t, -.5), Z=n.math('MULTIPLY', t, .3))
    q = n('VectorMath', _set=dict(operation='ADD'), i0=p, i1=mv)
    h = n.math('ADD', n.noise(q, .35, 3), n.math('MULTIPLY', n.noise(q, 1.6, 5), .35))
    return n.out(n('BsdfPrincipled', Base_Color=(.018, .050, .055, 1) if day else (.004, .010, .016, 1), Roughness=.06, IOR=1.33, Normal=n.bump(h, .9, .35)))


def night_sky(strength=1., glow_dir=(0, 1, 0)):
    """Dusk clouds: blue-violet above, warm glow low over the city."""
    n = N('sky', True); g = n('TexCoord'); s = n.n.new('ShaderNodeSeparateXYZ'); n.put(s.inputs[0], g); z = s.outputs[2]
    flat = n('VectorMath', _set=dict(operation='DIVIDE'), i0=g, i1=n('CombineXYZ', X=n.math('ADD', n.math('ABSOLUTE', z), .22), Y=n.math('ADD', n.math('ABSOLUTE', z), .22), Z=1.))
    cl = n.ramp(n.noise(flat, 1.5, 9, .58), (.34, 0.), (.68, 1.))
    base = n.ramp(z, (0., (.34, .16, .10, 1)), (.10, (.17, .10, .12, 1)), (.28, (.052, .056, .095, 1)), (.8, (.014, .020, .042, 1)))
    c = n.mix(cl, n.mix(.62, base, (.004, .006, .014, 1)), n.mix(.4, base, (.12, .11, .15, 1)))
    o = n.n.new('ShaderNodeOutputWorld'); n.put(o.inputs[0], n('Background', Color=c, Strength=strength)); bpy.context.scene.world = n.t


def dry_ground(slab=(6., 5.)):
    """Old concrete by day: slabs, joints, oil stains, tyre marks, small damp patches."""
    n = N('ground'); p = pos(n)
    br = n.n.new('ShaderNodeTexBrick'); br.offset = 0; n.put(br.inputs['Vector'], p)
    for k, x in dict(Scale=1., Color1=(.82, .82, .82, 1), Color2=(1.12, 1.12, 1.12, 1), Mortar=(.22, .21, .20, 1)).items(): br.inputs[k].default_value = x
    br.inputs['Mortar Size'].default_value = .018; br.inputs['Mortar Smooth'].default_value = .3; br.inputs['Brick Width'].default_value = slab[0]; br.inputs['Row Height'].default_value = slab[1]
    grit = n.noise(p, 30, 9, .8); peb = n.noise(p, 130, 3, .7); mid = n.noise(p, 1.6, 9, .68); low = n.noise(p, .19, 6, .6)
    c = n.mix(mid, (.115, .110, .100, 1), (.30, .29, .27, 1)); c = n.mix(.95, c, br.outputs[0], 'MULTIPLY'); c = n.mix(.75, c, n.ramp(grit, (.36, .45), (.64, 1.45)), 'MULTIPLY'); c = n.mix(.5, c, n.ramp(peb, (.35, .5), (.65, 1.4)), 'MULTIPLY')
    crack = n.n.new('ShaderNodeTexVoronoi'); crack.feature = 'DISTANCE_TO_EDGE'; crack.inputs['Scale'].default_value = .33
    n.put(crack.inputs['Vector'], n('VectorMath', _set=dict(operation='ADD'), i0=p, i1=n('VectorMath', _set=dict(operation='SCALE'), i0=n('TexNoise', 1, Vector=p, Scale=1.3, Detail=8.), Scale=1.3)))
    ck = n.math('MULTIPLY', n.ramp(crack.outputs[0], (0., 1.), (.007, 0.)), n.ramp(low, (.48, 0.), (.56, 1.))); c = n.mix(n.math('MULTIPLY', ck, .85), c, (.02, .018, .016, 1))
    oil = n.math('MULTIPLY', n.ramp(n.noise(p, .55, 7, .62), (.56, 0.), (.70, .75)), n.ramp(mid, (.3, .4), (.6, 1.))); c = n.mix(oil, c, (.030, .028, .026, 1))
    x = n('SeparateXYZ', 0, Vector=p); tr = None                                       # tyre marks along the quay
    for x0 in (.2, 2.2, 2.65, 4.6, 5.0):
        d = n.math('ABSOLUTE', n.math('SUBTRACT', n.math('ADD', x, n.math('MULTIPLY', n.noise(p, .05, 1), 1.6)), x0 + .8)); k = n.ramp(d, (.10, 1.), (.30, 0.)); tr = k if tr is None else n.math('MAXIMUM', tr, k)
    c = n.mix(n.math('MULTIPLY', tr, n.math('MULTIPLY', n.noise(p, 1, 6, .7, (3, .25, 1)), .85)), c, (.035, .034, .033, 1))
    damp = n.ramp(n.math('ADD', n.math('MULTIPLY', low, .75), n.math('MULTIPLY', mid, .25)), (.565, 0.), (.60, 1.)); c = n.mix(n.math('MULTIPLY', damp, .62), c, (.030, .030, .030, 1))
    ro = n.math('SUBTRACT', n.math('ADD', .62, n.math('MULTIPLY', grit, .3)), n.math('MULTIPLY', damp, .62), clamp=True)
    h = n.math('ADD', n.math('ADD', n.math('MULTIPLY', grit, .5), n.math('MULTIPLY', peb, .2)), n.math('ADD', n.math('MULTIPLY', br.outputs[1], -1.6), n.math('MULTIPLY', ck, -1.4)))
    return n.out(n('BsdfPrincipled', Base_Color=c, Roughness=n.math('MAXIMUM', ro, .05), Normal=n.bump(n.math('MULTIPLY', h, n.math('SUBTRACT', 1, n.math('MULTIPLY', damp, .85))), .7, .02)))


def day_sky(elev=17, az=146, sun=9.):
    """Early morning: physical sky, thin high clouds and a low warm sun. az: degrees from +y towards +x."""
    n = N('sky', True); g = n('TexCoord'); sk = n.n.new('ShaderNodeTexSky'); sk.sky_type = 'MULTIPLE_SCATTERING'; sk.sun_disc = False; sk.sun_elevation = math.radians(elev); sk.sun_rotation = math.radians(az); sk.aerosol_density = 1.6
    z = n('SeparateXYZ', 2, Vector=g); k = n.math('ADD', n.math('ABSOLUTE', z), .16); flat = n('VectorMath', _set=dict(operation='DIVIDE'), i0=g, i1=n('CombineXYZ', X=k, Y=k, Z=1.))
    a = n.noise(flat, 1.1, 10, .60, (1, .55, 1)); b = n.noise(flat, 3.4, 8, .62, (1.6, .5, 1)); d = n.ramp(n.math('ADD', n.math('MULTIPLY', a, .7), n.math('MULTIPLY', b, .3)), (.47, 0.), (.70, .85))
    base = n.mix(1., sk.outputs[0], (.115, .115, .115, 1), 'MULTIPLY'); c = n.mix(d, base, n.mix(n.ramp(z, (0., 0.), (.45, 1.)), (1.15, .80, .58, 1), (.86, .84, .86, 1)))
    o = n.n.new('ShaderNodeOutputWorld'); n.put(o.inputs[0], n('Background', Color=c, Strength=.85)); bpy.context.scene.world = n.t
    d = bpy.data.lights.new('sun', 'SUN'); d.energy = sun; d.angle = math.radians(.6); d.color = (1., .76, .52); o = link(bpy.data.objects.new('sun', d)); e, t = math.radians(elev), math.radians(az)
    o.rotation_euler = Vector((-math.sin(t) * math.cos(e), -math.cos(t) * math.cos(e), -math.sin(e))).to_track_quat('-Z', 'Y').to_euler()


# ---------- models ----------
def container_mesh(mats, L=12.2, W=2.44, H=2.6):
    """Ribbed container. Length along y, doors at -y, bottom at z 0. mats: paint, frame, steel."""
    m = M(); n = int(L / .29); yy = []
    for i in range(n):
        y0 = -L / 2 + .12 + i * (L - .24) / n; d = (L - .24) / n
        yy += [(y0 + d * .08, 0), (y0 + d * .30, .045), (y0 + d * .62, .045), (y0 + d * .84, 0)]
    for s in (-1, 1):
        for (a, da), (b, db) in zip(yy, yy[1:]):
            x1, x2 = s * (W / 2 - .02 - da), s * (W / 2 - .02 - db)
            q = [(x1, a, .16), (x2, b, .16), (x2, b, H - .12), (x1, a, H - .12)]; m.quad(*(q if s > 0 else q[::-1]))
    m.box((0, 0, H - .06), (W - .06, L - .1, .05)); m.box((0, 0, .12), (W - .06, L - .1, .06), 1)
    for x in (-1, 1):
        for z, t in ((.08, .16), (H - .06, .12)): m.box((x * (W / 2 - .05), 0, z), (.1, L - .3, t))
        for y in (-1, 1):
            m.box((x * (W / 2 - .08), y * (L / 2 - .08), H / 2), (.16, .16, H - .3))
            for z in (.06, H - .06): m.box((x * (W / 2 - .09), y * (L / 2 - .09), z), (.19, .2, .13), 1)
    for y in (-1, 1):
        for z in (.09, H - .08): m.box((0, y * (L / 2 - .06), z), (W - .3, .12, .16))
    k = int((W - .3) / .25)                                                            # far end
    for i in range(k): m.box((-W / 2 + .28 + i * .25, L / 2 - .07 - (i % 2) * .04, H / 2), (.25, .03, H - .3))
    y = -L / 2 + .06                                                                    # doors
    for s in (-1, 1):
        m.box((s * W / 4 * .93, y, H / 2), (W / 2 - .19, .05, H - .32))
        for z in (.55, 1.1, 1.65, 2.2): m.box((s * W / 4 * .93, y - .03, z), (W / 2 - .3, .03, .20))
        for x in (.28, .78):
            m.tube((s * x, y - .10, .12), (s * x, y - .10, H - .10), .022, 2)
            for z in (.18, .8, 1.75, H - .18): m.box((s * x, y - .08, z), (.12, .08, .07), 2)
            m.box((s * (x - .13), y - .12, .98), (.30, .025, .05), 2); m.box((s * (x - .24), y - .10, .98), (.05, .06, .16), 2)
        for z in (.35, .95, 1.6, 2.25): m.box((s * (W / 2 - .15), y - .03, z), (.09, .06, .14), 1)
    m.box((.56, y - .06, 1.42), (.3, .01, .22), 3); m.box((-.55, y - .06, 1.95), (.34, .01, .10), 3)
    return m.mesh('container', mats)


def text(s, font, size, mat, at, rot, depth=.01, parent=None, align='CENTER', sp=1.):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.font = font; c.size = size; c.extrude = depth; c.align_x = align; c.space_character = sp; c.materials.append(mat)
    o = link(bpy.data.objects.new('t', c), parent); o.location = at; o.rotation_euler = rot; return o


def light(kind, at, color, power, size=.3, target=None, angle=70, blend=.6, vis=True):
    d = bpy.data.lights.new('l', kind); d.color = lin(color)[:3]; d.energy = power
    if kind == 'SPOT': d.spot_size = math.radians(angle); d.spot_blend = blend; d.shadow_soft_size = size
    elif kind == 'AREA': d.size = size
    else: d.shadow_soft_size = size
    o = link(bpy.data.objects.new('l', d)); o.location = at
    if target is not None: o.rotation_euler = (Vector(target) - Vector(at)).to_track_quat('-Z', 'Y').to_euler()
    o.visible_camera = vis; return o


def lattice(m, a, b, w, h, step, r=.09, mat=0):
    """Truss with four chords from a to b."""
    a, b = Vector(a), Vector(b); d = b - a; L = d.length; d.normalize(); up = Vector((0, 0, 1)) if abs(d.z) < .8 else Vector((0, 1, 0)); s = d.cross(up).normalized(); up = s.cross(d); k = max(1, round(L / step))
    P = lambda i, x, z: a + d * (L * i / k) + s * (x * w / 2) + up * (z * h / 2)
    for x in (-1, 1):
        for z in (-1, 1): m.beam(P(0, x, z), P(k, x, z), r * 1.7, mat)
    for i in range(k + 1):
        for x in (-1, 1): m.beam(P(i, x, -1), P(i, x, 1), r, mat)
        for z in (-1, 1): m.beam(P(i, -1, z), P(i, 1, z), r, mat)
        if i < k:
            f = 1 if i % 2 else -1
            for x in (-1, 1): m.beam(P(i, x, -f), P(i + 1, x, f), r, mat)
            m.beam(P(i, -f, 1), P(i + 1, f, 1), r, mat)


def railing(m, pts, h=1.05, step=1.6, r=.022, mat=0):
    for a, b in zip(pts, pts[1:]):
        a, b = Vector(a), Vector(b); k = max(1, round((b - a).length / step))
        for z in (.38, .72, h): m.tube(a + Vector((0, 0, z)), b + Vector((0, 0, z)), r, mat, 5)
        for i in range(k + 1): p = a.lerp(b, i / k); m.tube(p, p + Vector((0, 0, h)), r * 1.2, mat, 5)


def rope(a, b, sag, r, mat, n=24):
    a, b = Vector(a), Vector(b); c = bpy.data.curves.new('rope', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 2; s = c.splines.new('POLY'); s.points.add(n)
    for i in range(n + 1): t = i / n; p = a.lerp(b, t); s.points[i].co = (p.x, p.y, p.z - sag * 4 * t * (1 - t), 1)
    c.materials.append(mat); return link(bpy.data.objects.new('rope', c))


def rain(box, count, mat, fps, speed=11., length=.55, r=.0032, wind=.06, seed=3):
    """Falling streaks, moved by a handler so every frame is the same whenever it is drawn."""
    q = random.Random(seed); (x0, x1), (y0, y1), (z0, z1) = box; H = z1 - z0; layers = []
    for k in range(6):
        m = M(); sp = speed * (.85 + .08 * k)
        for _ in range(count // 6):
            x, y, z = q.uniform(x0, x1), q.uniform(y0, y1), q.uniform(0, H); l = length * q.uniform(.6, 1.3)
            for dz in (0, H): m.tube((x + (z + dz) * wind, y, z + dz), (x + (z + dz + l) * wind, y, z + dz + l), r * q.uniform(.7, 1.3), 0, 3)
        o = m.obj('rain', [mat]); o.visible_shadow = False; layers.append((o, sp))
    def move(sc, *_):
        t = sc.frame_current_final / fps
        for o, sp in layers: d = (t * sp) % H; o.location = (-d * wind, 0, z0 - d)
    return move
