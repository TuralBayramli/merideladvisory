"""Scenes for the IKEA flat-pack story, realistic remake (true story 4): a round table in a sunny room, the inside of a truck, two sofa boxes.

python flat.py OUTDIR START END --shot legs [--size 720x1280] [--samples 32]     then grade.py --look indoor
Same helpers as target.py. render.json for GitHub: {"scene":"flat.py","size":"720x1280","samples":24,"look":"indoor","name":"flat","shots":{"hero":90,"legs":130,"air":210,"flat":160,"half":115},"looks":{}} (about 1 hour; finished clips are in the project files, videos/2027-01-03-flat-pack-real/3d-scenes/). No text and no logos in the pictures. The rest of the video is real footage (see story_flat.py).
"""
import sys, os, math, random, argparse, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from kit import *

SHOTS = dict(hero=90, legs=130, air=210, flat=160, half=115)
ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('a', type=int); ap.add_argument('b', type=int); ap.add_argument('--shot', required=True)
ap.add_argument('--size', default='720x1280'); ap.add_argument('--samples', type=int, default=32); ap.add_argument('--look', default='')
A = ap.parse_args(); FPS = 30; TOTAL = SHOTS[A.shot]; sc = reset(); q = random.Random(5)
here = os.path.dirname(os.path.abspath(__file__)); font = bpy.data.fonts.load(os.path.join(here, 'hull-font.ttf'))
sm = lambda x: (lambda k: k * k * (3 - 2 * k))(max(0, min(1, x)))
updates = []


def card(name='card', c1=(.40, .245, .125, 1), c2=(.25, .145, .072, 1)):
    """Corrugated cardboard: fibres, faint ribs, scuffs, every box a little different."""
    n = N(name); p = loc(n); rnd = n('ObjectInfo', 5); s = n('VectorMath', _set=dict(operation='ADD'), i0=p, i1=n('CombineXYZ', X=n.math('MULTIPLY', rnd, 31), Z=n.math('MULTIPLY', rnd, 17)))
    big = n.noise(s, 2.2, 7, .62); fib = n.noise(s, 55, 6, .7, (1, 1, .22)); rib = n('TexWave', 1, _set=dict(bands_direction='X'), Vector=p, Scale=38., Distortion=.4)
    c = n.mix(n.ramp(big, (.3, 0.), (.72, 1.)), c1, c2); c = n.mix(.35, c, n.ramp(fib, (.3, .6), (.7, 1.35)), 'MULTIPLY'); c = n.mix(.10, c, n.ramp(rib, (0., .7), (1., 1.2)), 'MULTIPLY')
    c = n.mix(1., c, n.ramp(rnd, (0., .72), (1., 1.18)), 'MULTIPLY'); scuff = n.ramp(n.noise(s, 6, 9, .75), (.62, 0.), (.72, .5)); c = n.mix(scuff, c, (.52, .38, .24, 1))
    return n.out(n('BsdfPrincipled', Base_Color=c, Roughness=.78, Normal=n.bump(n.math('ADD', n.math('MULTIPLY', fib, .5), n.math('MULTIPLY', rib, .25)), .22, .004)))


KR = card(); KR2 = card('card2', (.48, .32, .18, 1), (.32, .20, .10, 1))
def tape_mat():
    n = N('tape'); return n.out(n('BsdfPrincipled', Base_Color=(.36, .20, .085, 1), Roughness=n.math('ADD', .16, n.math('MULTIPLY', n.noise(loc(n), 9), .2)), Coat_Weight=.6, Normal=n.bump(n.noise(loc(n), 22, 4, .6, (1, .3, 1)), .25, .004)))
TAPE = tape_mat(); PAPER = plain('paper', '#e9e6dc', .6); INK = plain('ink', '#111111', .6); STEEL = plain('steel', '#8e9296', .34, .95); DARKM = plain('darkm', '#17191c', .45); WHITE = paint('white', '#d9d8d2', .42, .22, .05); RUB = plain('rubber', '#0c0c0d', .75)
WOOD = None


def wood(name='wood', a=(.30, .185, .095, 1), b=(.16, .088, .042, 1), sc_=(1, 9, 9), rough=.55):
    n = N(name); p = loc(n); rnd = n('ObjectInfo', 5); s = n('VectorMath', _set=dict(operation='ADD'), i0=p, i1=n('CombineXYZ', X=n.math('MULTIPLY', rnd, 9), Y=n.math('MULTIPLY', rnd, 5)))
    g = n.noise(s, 2.6, 9, .66, sc_); f = n.noise(s, 30, 5, .7, sc_); c = n.mix(n.ramp(g, (.32, 0.), (.68, 1.)), a, b); c = n.mix(.4, c, n.ramp(f, (.3, .6), (.7, 1.3)), 'MULTIPLY')
    return n.out(n('BsdfPrincipled', Base_Color=c, Roughness=n.math('ADD', rough - .1, n.math('MULTIPLY', f, .25)), Normal=n.bump(n.math('ADD', g, n.math('MULTIPLY', f, .4)), .3, .006)))


WOOD = wood()


def carton_mesh(w, d, h, label=True, tall=False, mat=None, seed=0):
    """Closed box, bottom at z 0, front at -y. Seam, tape, printed marks and a shipping label."""
    m = M(); r = random.Random(seed); e = .0015
    m.box((0, 0, h / 2), (w, d, h)); m.box((0, 0, h + .0006), (w * .998, .004, .0012), 3)                       # flap gap
    m.box((0, 0, h + e), (w + .002, .052, .0012), 1); m.box((0, 0, h - .03), (w + .004, .052, .062), 1)
    y = -d / 2 - e
    if label:
        lw, lh = min(.15, w * .4), min(.11, h * .42); lx, lz = w / 2 - lw / 2 - .035, h * .55; m.box((lx, y, lz), (lw, .001, lh), 2); x = lx - lw * .42
        while x < lx + lw * .3: b = r.choice([.0012, .002, .0032]); m.box((x, y - .0008, lz - lh * .22), (b, .0004, lh * .36), 3); x += b + r.choice([.0014, .0022])
        for i in range(4): m.box((lx - lw * .12 + r.uniform(-.004, .004), y - .0008, lz + lh * (.36 - i * .11)), (lw * r.uniform(.42, .62), .0004, lh * .045), 3)
    for i in range(2):                                                                                           # this-way-up arrows
        x = -w / 2 + .05 + i * .045; s = min(1, h / .3)
        if w > .22: m.box((x, y, h * .30), (.008, .0006, .035 * s), 3); m.quad((x - .015, y - .0004, h * .30 + .017 * s), (x + .015, y - .0004, h * .30 + .017 * s), (x + .0008, y - .0004, h * .30 + .042 * s), (x - .0008, y - .0004, h * .30 + .042 * s), 3)
    if w > .22: m.box((-w / 2 + .072, y, h * .30 - .026), (.085, .0006, .004), 3)
    return m.mesh('carton', [mat or KR, TAPE, PAPER, INK])


def inst(me, at=(0, 0, 0), rz=0, parent=None, bevel=0, scale=None):
    o = link(bpy.data.objects.new('i', me), parent); o.location = at; o.rotation_euler.z = rz
    if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 2; b.limit_method = 'ANGLE'; b.angle_limit = 1.2
    if scale: o.scale = scale
    return o


def pallet_load(seed, h=1.35, wrap=False):
    """One pallet with stacked cartons as one mesh, 1.2 wide, 1.0 deep."""
    r = random.Random(seed); m = M()
    for i in range(6): m.box((0, -.43 + i * .172, .133), (1.2, .12, .022), 4)
    for x in (-.55, 0, .55): m.box((x, 0, .06), (.1, 1., .10), 4)
    w, d, k = r.choice([(.4, .33, .3), (.3, .33, .24), (.6, .5, .34), (.4, .5, .27)]); z = .146
    while z + k < h:
        for i in range(round(1.2 / w)):
            for j in range(round(1. / d)):
                x, y = -.6 + w / 2 + i * w + r.uniform(-.006, .006), -.5 + d / 2 + j * d + r.uniform(-.006, .006); m.box((x, y, z + k / 2), (w - .006, d - .006, k - .004), 0 if r.random() < .8 else 1); f = y - d / 2 + .002
                m.box((x, y, z + k - .002), (.05, d - .004, .003), 2)
                if j == 0: m.box((x, f - .001, z + k - .03), (.05, .002, .055), 2); m.box((x + w * .24, f - .001, z + k * .5), (w * .28, .002, k * .3), 3); m.box((x + w * .24, f - .002, z + k * .44), (w * .2, .002, k * .08), 5)
                if i in (0, round(1.2 / w) - 1): s = -1 if i == 0 else 1; m.box((x + s * (w / 2 - .003), y, z + k - .03), (.002, .05, .055), 2)
        z += k
    return m.mesh('load', [KR, KR2, TAPE, PAPER, WOOD, INK])


def tiles(name='tiles', size=.6, a=(.62, .61, .58, 1), b=(.54, .53, .50, 1), rough=.12, joint=.0025):
    n = N(name); p = pos(n); br = n.n.new('ShaderNodeTexBrick'); br.offset = 0; n.put(br.inputs['Vector'], p)
    for k, x in dict(Scale=1., Color1=a, Color2=b, Mortar=(.20, .195, .185, 1)).items(): br.inputs[k].default_value = x
    br.inputs['Mortar Size'].default_value = joint; br.inputs['Brick Width'].default_value = size; br.inputs['Row Height'].default_value = size
    sp = n.noise(p, 90, 5, .75); wear = n.noise(p, .8, 8, .65); c = n.mix(.25, br.outputs[0], n.ramp(sp, (.38, .55), (.62, 1.3)), 'MULTIPLY'); c = n.mix(n.ramp(wear, (.5, 0.), (.75, .35)), c, (.30, .28, .25, 1))
    sc1 = n.noise(p, 1, 6, .7, (7, .5, 1)); ro = n.math('ADD', rough, n.math('ADD', n.math('MULTIPLY', n.ramp(wear, (.4, 0.), (.7, 1.)), .22), n.math('MULTIPLY', n.ramp(sc1, (.5, 0.), (.7, 1.)), .08)))
    return n.out(n('BsdfPrincipled', Base_Color=c, Roughness=ro, Normal=n.bump(n.math('SUBTRACT', n.math('MULTIPLY', n.noise(p, 1.7, 2), .15), br.outputs[1]), .25, .004)))


def slab_floor():
    """Sealed warehouse concrete: soft shine, fork-truck marks, yellow lines are separate."""
    n = N('slab'); p = pos(n); mid = n.noise(p, 1.1, 9, .66); fine = n.noise(p, 26, 7, .75); c = n.mix(n.ramp(mid, (.3, 0.), (.72, 1.)), (.24, .235, .22, 1), (.105, .102, .097, 1)); c = n.mix(.45, c, n.ramp(fine, (.36, .55), (.64, 1.35)), 'MULTIPLY')
    tr = n.ramp(n.noise(p, 1, 7, .72, (2.6, .18, 1)), (.50, 0.), (.66, .8)); c = n.mix(tr, c, (.035, .034, .033, 1)); ro = n.math('ADD', .20, n.math('MULTIPLY', n.math('ADD', mid, fine), .20))
    return n.out(n('BsdfPrincipled', Base_Color=c, Roughness=ro, Normal=n.bump(n.math('ADD', fine, mid), .12, .006)))


def world(col, k):
    n = N('w', True); o = n.n.new('ShaderNodeOutputWorld'); n.put(o.inputs[0], n('Background', Color=lin(col), Strength=k)); sc.world = n.t


# ================= warehouse =================
def racks(sides=(-1, 1), y0=-4, bays=12, levels=5, gap=2.05, dense=.97):
    BL = paint('blue', '#1d3f78', .4, .35, .18, streak=False); OR = paint('orange', '#c65a17', .4, .35, .15, streak=False); LO = [pallet_load(i, h) for i, h in enumerate([1.35, 1.2, 1.4, 1.05, 1.38, 1.25])]; B, H = 2.75, 1.75
    for s in sides:
        for row, x in enumerate((gap + .55, gap + 1.75)):
            m = M()
            for b in range(bays + 1):
                y = y0 + b * B
                for d in (-.5, .5):
                    m.box((s * (x + d), y, levels * H / 2 + .4), (.09, .10, levels * H + .8)); m.box((s * (x + d), y, .01), (.16, .18, .02))
                for k in range(levels * 2): m.beam((s * (x - .5), y, .3 + k * H / 2), (s * (x + .5), y, .3 + (k + 1) * H / 2), .035) if k % 2 else m.beam((s * (x + .5), y, .3 + k * H / 2), (s * (x - .5), y, .3 + (k + 1) * H / 2), .035)
            for b in range(bays):
                for l in range(1, levels + 1):
                    for d in (-.5, .5): m.box((s * (x + d), y0 + (b + .5) * B, l * H), (.05, B - .1, .12), 1)
            m.obj('rack', [BL, OR], bevel=.004)
            for b in range(bays):
                for l in range(levels + 1):
                    for k in (-1, 1):
                        if q.random() < dense: inst(q.choice(LO), (s * (x + q.uniform(-.03, .03)), y0 + (b + .5) * B + k * .66 + q.uniform(-.03, .03), l * H + (.062 if l else 0)), -s * math.pi / 2 + q.uniform(-.02, .02) + math.pi)
    return LO


def hall(power=1.):
    world('#a9bdd6', .10); m = M(); m.quad((-30, -20, 0), (30, -20, 0), (30, 70, 0), (-30, 70, 0)); m.obj('floor', [slab_floor()]); YL = paint('yl', '#d3a01c', .5, .75, 0, streak=False)
    m = M(); [m.box((s * 1.62, 20, .002), (.10, 80, .003)) for s in (-1, 1)]; m.obj('lines', [YL]); m = M(); m.quad((-30, -20, 12), (-30, 70, 12), (30, 70, 12), (30, -20, 12)); [m.box((0, y, 11.4), (60, .25, .7), 1) for y in range(-16, 66, 6)]; [m.box((x, 25, 11.0), (.12, 90, .12), 1) for x in (-4, 4)]; m.obj('roof', [plain('roof', '#8f9499', .7), plain('truss', '#70757a', .5)]); m = M(); m.box((0, 34, 6), (60, .3, 12)); [m.box((s * 11.6, 20, 6), (.3, 90, 12)) for s in (-1, 1)]; m.obj('back', [plain('back', '#9aa3aa', .7)])
    lm = glow('hb', '#fff1dc', 45)
    for i in range(9):
        y = -6 + i * 5; m = M(); m.tube((0, y, 10.2), (0, y, 10.5), .30, 1, 28, .12); m.tube((0, y, 10.5), (0, y, 11.6), .015, 1, 8); m.tube((0, y, 10.19), (0, y, 10.2), .27, 0, 28); m.obj('hbay', [lm, DARKM], True)
        l = light('AREA', (0, y, 10.1), '#ffe9cc', 620 * power, .6, (0, y, 0), vis=False); l.data.shape = 'DISK'; l.visible_glossy = False
    for x in (-9, 9): l = light('AREA', (x, 14, 11.2), '#cfe0ff', 1500 * power, 3, (0, 14, 1), vis=False); l.data.shape = 'RECTANGLE'; l.data.size_y = 26


def soft(at, tgt, p, col='#fff0dc', s=.8): l = light('AREA', at, col, p, s, tgt, vis=False); return l


cam = link(bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))); sc.camera = cam; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36; cam.data.clip_end = 2000; cam.data.clip_start = .02; cam.data.dof.use_dof = True
def shoot(lens, f, p0, p1, t0, t1, focus=None):
    cam.data.lens = lens; cam.data.dof.aperture_fstop = f
    def go(t, k):
        e = .5 * k + .5 * sm(k); p = Vector(p0).lerp(Vector(p1), e); g = Vector(t0).lerp(Vector(t1), e); cam.location = p; cam.rotation_euler = (g - p).to_track_quat('-Z', 'Y').to_euler(); fo = Vector(focus) if focus else g; cam.data.dof.focus_distance = (fo - p).length
    updates.append(go)



# ================= the table =================
TOP = wood('walnut', (.30, .135, .055, 1), (.125, .050, .020, 1), (1, 7, 7), .34); LEG = wood('legw', (.33, .16, .07, 1), (.17, .075, .03, 1), (7, 7, 1), .38); BRASS = plain('brass', '#b8925a', .28, .95)
TH, TR = .50, .46


def top_mesh(r=TR, th=.028, n=96):
    """Round top with a softly rounded edge, centre at the origin."""
    m = M(); prof = [(r - .012, -th / 2), (r - .003, -th * .32), (r, 0), (r - .003, th * .32), (r - .012, th / 2)]; rings_ = [[(a * math.cos(2 * math.pi * i / n), a * math.sin(2 * math.pi * i / n), z) for i in range(n)] for a, z in prof]
    for a, b in zip(rings_, rings_[1:]): [m.quad(a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]) for i in range(n)]
    for rg, rev in ((rings_[0], True), (rings_[-1], False)): k = len(m.v); m.v += rg; f = tuple(k + i for i in range(n)); m.f.append(f[::-1] if rev else f); m.m.append(0)
    me = m.mesh('top', [TOP], True)
    for p in me.polygons: p.use_smooth = abs(p.normal.z) < .99
    return me


def leg_mesh(L=TH - .045):
    """Tapered round leg with a brass foot, hanging down from the origin, screw at the top."""
    m = M(); m.tube((0, 0, 0), (0, 0, -L + .035), .021, 0, 28, .0125); m.tube((0, 0, -L + .035), (0, 0, -L), .0127, 1, 28, .0105); m.tube((0, 0, 0), (0, 0, .028), .0045, 2, 12)
    me = m.mesh('leg', [LEG, BRASS, STEEL], True)
    for p in me.polygons: p.use_smooth = abs(p.normal.z) < .9
    return me


TOPM, LEGM = top_mesh(), leg_mesh(); BLOCK = M().tube((0, 0, 0), (0, 0, -.018), .036, 0, 32).mesh('block', [LEG])
def table(at=(0, 0, 0), rz=0, parent=None):
    g = link(bpy.data.objects.new('table', None), parent); g.location = at; g.rotation_euler.z = rz; inst(TOPM, (0, 0, TH - .014), 0, g); legs = []
    for i in range(4):
        a = math.pi / 4 + i * math.pi / 2; u = Vector((math.cos(a), math.sin(a), 0)); inst(BLOCK, u * .27 + Vector((0, 0, TH - .028)), 0, g); o = inst(LEGM, u * .27 + Vector((0, 0, TH - .046)), 0, g); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, -1)).rotation_difference(Vector((u.x * .20, u.y * .20, -1))); legs.append((o, u))
    return g, legs


def room():
    """Old wooden floor, chalk wall, low sun through a window on the left."""
    world('#c9d8ea', .55); m = M(); x = -5.; r = random.Random(3); FL = [wood(f'fl{i}', a, b, (9, 1, 9), .42) for i, (a, b) in enumerate([((.36, .22, .12, 1), (.22, .125, .062, 1)), ((.40, .255, .145, 1), (.26, .15, .08, 1)), ((.32, .19, .10, 1), (.19, .105, .052, 1))])]
    while x < 5.:
        y = -6 + r.uniform(-2, 0)
        while y < 3.2: L = r.uniform(1.6, 3.0); m.box((x + .07, y + L / 2, -.0125), (.1385, L - .003, .025), r.randrange(3)); y += L
        x += .14
    m.obj('floor', FL, bevel=.0014); m = M(); m.quad((-5, -6, -.02), (5, -6, -.02), (5, 4, -.02), (-5, 4, -.02)); m.obj('under', [plain('gap', '#1a120c', .9)])
    n = N('plaster'); p = pos(n); a = n.noise(p, 1.3, 9, .62); f = n.noise(p, 40, 6, .7); c = n.mix(n.ramp(a, (.3, 0.), (.7, 1.)), (.60, .58, .52, 1), (.50, .48, .43, 1)); PL = n.out(n('BsdfPrincipled', Base_Color=c, Roughness=.9, Normal=n.bump(n.math('ADD', a, n.math('MULTIPLY', f, .35)), .25, .012)))
    WT = paint('wt', '#d9d6cb', .45, .15, .02, streak=False); m = M(); m.box((0, 2.35, 1.6), (10, .2, 3.4)); m.obj('wall', [PL]); m = M(); m.box((0, 2.235, .075), (10, .03, .15)); m.box((0, 2.228, .158), (10, .022, .018)); m.obj('skirt', [WT], bevel=.004)
    m = M(); X = -2.9                                                            # window wall: opening y -1.6..0.4, z .7..2.6
    m.box((X, 1.4, 1.6), (.25, 2.0, 3.4)); m.box((X, -4.0, 1.6), (.25, 4.8, 3.4)); m.box((X, -.6, .32), (.25, 2.0, .76)); m.box((X, -.6, 2.95), (.25, 2.0, .7)); m.obj('wwall', [PL]); m = M()
    for y in (-1.58, -.93, -.27, .38): m.box((X, y, 1.65), (.07, .05, 1.95))
    for z in (.72, 1.35, 1.98, 2.58): m.box((X, -.6, z), (.07, 2.0, .045))
    m.obj('win', [WT], bevel=.004); m = M(); m.quad((-3, -6, 3.3), (-3, 4, 3.3), (5, 4, 3.3), (5, -6, 3.3)); m.obj('ceil', [PL])
    s = light('SUN', (-6, -2.6, 4), '#ffdcae', 9.5, .3, (0, -.15 + .2, .25)); s.data.angle = .012; l = light('AREA', (-2.6, -.6, 1.65), '#d6e4f6', 130, 1.9, (0, -.3, .8), vis=False); light('AREA', (2.4, -3.2, 2.6), '#fff0dc', 75, 2.4, (0, 0, .3), vis=False)


def truck_inside(L=8.2, W=2.46, H=2.62):
    """Box body seen from the open back doors: ply walls with rails, worn floor, light roof."""
    world('#dfe8f2', .5); PLY = wood('ply', (.50, .40, .28, 1), (.38, .29, .19, 1), (.7, 1.2, 9), .55); FLO = wood('tfl', (.20, .145, .10, 1), (.10, .07, .048, 1), (9, .8, 9), .5); AL = paint('al', '#a9adb0', .35, .5, .05, .75, streak=False); n = N('roof'); RO = n.out(n('BsdfPrincipled', Base_Color=(.78, .79, .78, 1), Roughness=.6, Emission_Color=lin('#eef4ff'), Emission_Strength=2.6))
    m = M(); m.box((0, L / 2, -.03), (W, L, .06)); m.obj('tfloor', [FLO]); m = M(); [m.box((s * (W / 2 + .02), L / 2, H / 2), (.04, L, H)) for s in (-1, 1)]; m.box((0, L + .02, H / 2), (W + .08, .04, H)); m.obj('tw', [PLY]); m = M(); m.box((0, L / 2, H + .02), (W, L, .04)); m.obj('troof', [RO]); m = M()
    for s in (-1, 1):
        for z in (.12, .95, 1.75): m.box((s * (W / 2 - .008), L / 2, z), (.018, L, .11 if z > .5 else .24))
        for i in range(8): m.box((s * (W / 2 - .006), .55 + i * 1.02, H / 2), (.012, .035, H))
        m.box((s * (W / 2 - .0), .03, H / 2), (.09, .08, H)); [m.box((s * (W / 2 - .019), .3 + i * .16, z), (.006, .05, .022), 1) for z in (.95, 1.75) for i in range(50)]
    for i in range(9): m.box((0, .5 + i * .92, H - .02), (W, .05, .04))
    m.box((0, .02, -.03), (W + .1, .08, .1)); m.obj('rails', [AL, DARKM], bevel=.003); light('AREA', (.5, -3.4, 3.0), '#fff3e2', 260, 2.6, (0, 3, .6), vis=False); light('SUN', (1.8, -5, 5.5), '#ffe6c4', 3.2, .3, (0, 1.5, 0)).data.angle = .02


BOXM = [carton_mesh(1.10, .98, .155, seed=60 + i, mat=KR2 if i == 1 else KR) for i in range(4)]
S = A.shot; LOOK = 'indoor'
if S in ('hero', 'legs'):
    room()
    if S == 'hero': table((0, 0, 0), .35); shoot(40, 3.2, (.55, -2.75, .92), (.25, -2.30, .80), (.0, .1, .40), (.0, .05, .34), (0, -.12, .42))
    else:                                      # upside down on the floor: four legs come off and lie down in a row
        g, legs = table((0, 0, 0), .2); g.rotation_euler = (math.pi, 0, .2); g.location = (-.10, .10, TH); inv = g.matrix_basis.inverted(); start = []
        bpy.context.view_layer.update()
        for o, u in legs: start.append((o.matrix_world.to_translation().copy(), o.matrix_world.to_quaternion().copy())); o.parent = None; o.rotation_mode = 'QUATERNION'
        order = sorted(range(4), key=lambda i: start[i][0].y)
        def off(t, k):
            for n_, i in enumerate(order):
                o = legs[i][0]; p0, q0 = start[i]; ax = q0 @ Vector((0, 0, -1)); u = max(0, t - .35 - n_ * .52); a = min(1, u / .55); b = sm((u - .50) / .62)
                up = p0 + ax * (.055 * a * a + .10 * sm((u - .42) / .3)); spin = Vector((0, 0, 1)); from mathutils import Quaternion as Q
                q1 = q0 @ Q(spin, -11 * a); end = Vector((-.06 + n_ * .085, -.60, .0215)) + Vector((0, 0, 0)); q2 = Vector((0, 0, -1)).rotation_difference(Vector((.03 * (n_ - 1.5), -1, .018)).normalized())
                o.location = up.lerp(end + Vector((0, .20, 0)), b) + Vector((0, 0, .16 * math.sin(math.pi * b) * (1 - .4 * b))); o.rotation_quaternion = q1.slerp(q2, b)
        updates.append(off); shoot(36, 4, (.85, -2.05, 1.50), (.50, -2.0, 1.62), (.0, -.05, .22), (.0, -.20, .06), (0, -.2, .15))
elif S in ('air', 'flat'):
    truck_inside()
    if S == 'air':                             # tables with their legs on, two high: the truck is full, and mostly empty
        for r_ in range(8):
            for c_ in (-1, 1):
                for lv in range(4):
                    if r_ == 0 and lv == 3: continue
                    table((c_ * .60 + q.uniform(-.02, .02), .75 + r_ * .96 + q.uniform(-.02, .02), lv * (TH + .002)), q.uniform(-.25, .25) + math.pi / 4 * 0)
        shoot(24, 5, (.45, -1.62, 1.36), (.12, -.75, 1.30), (0, 2, 1.27), (0, 2, 1.22), (0, .7, 1.1))
    else:                                      # flat boxes fill it to the roof
        bx = []
        for r_ in range(8):
            for lv in range(15):
                for c_ in (-1, 1): o = inst(BOXM[q.randrange(4)], (0, 0, 0), q.uniform(-.012, .012) + (math.pi if q.random() < .3 else 0) * 0, bevel=.003); bx.append((o, Vector((c_ * .565 + q.uniform(-.008, .008), .62 + r_ * 1.0 + q.uniform(-.012, .012), lv * .1572)), r_, lv, c_))
        def fill(t, k):
            for o, p, r_, lv, c_ in bx:
                t0 = .25 + (7 - r_) * .40 + lv * .034 + (c_ + 1) * .008; e = (t - t0) / .20; o.hide_render = e < 0; e = max(0, min(1, e)); o.location = p + Vector((0, -.55 * (1 - sm(e)), .28 * (1 - e * e)))
        updates.append(fill); shoot(24, 5, (.30, -1.45, 1.36), (.05, -1.66, 1.31), (0, 2, 1.27), (0, 2, 1.27), (0, 1.0, 1.1))
elif S == 'half':                              # the sofa box, and the same sofa in half the space
    hall(.9); racks(gap=2.6, y0=2.4, bays=9); big = inst(carton_mesh(1.9, .92, .92, seed=71), (0, .75, .0), .16, bevel=.006); sml = inst(carton_mesh(1.9, .92, .46, seed=72, mat=KR2), (.10, -.85, .0), .10, bevel=.006)
    def slide(t, k): e = sm((t - .55) / .7); sml.location = (.10 + 2.6 * (1 - e), -.85, 0); sml.rotation_euler.z = .10 + .10 * (1 - e)
    updates.append(slide); soft((-2.2, -3.0, 3.2), (0, 0, .4), 130, '#fff0dc', 1.4); shoot(30, 4, (-1.15, -4.7, 1.75), (-.75, -4.45, 1.62), (.02, 0, .62), (.05, 0, .60), (0, -.8, .4))

def at_frame(s, *_):
    t = s.frame_current_final / FPS; [u(t, t / (TOTAL / FPS)) for u in updates]
w, h = map(int, A.size.split('x')); r = sc.render; r.fps = FPS; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; r.use_persistent_data = True; r.use_motion_blur = S != 'none'; r.motion_blur_shutter = .5
c = sc.cycles; c.device = 'CPU'; c.samples = A.samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'; c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 30; c.caustics_reflective = c.caustics_refractive = False
sc.view_layers[0].use_pass_z = True; im = r.image_settings; im.media_type = 'MULTI_LAYER_IMAGE'; im.file_format = 'OPEN_EXR_MULTILAYER'; im.color_depth = '16'; im.exr_codec = 'DWAA'; os.makedirs(A.out, exist_ok=True); bpy.app.handlers.frame_change_pre.append(at_frame)
for fr_ in range(A.a, A.b):
    t0 = time.time(); sc.frame_set(fr_); r.filepath = os.path.join(A.out, f'{fr_:04d}.exr'); bpy.ops.render.render(write_still=True); print('frame', fr_, round(time.time() - t0, 1), 's', flush=True)
