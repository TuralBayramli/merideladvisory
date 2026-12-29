"""Scenes for "Target in Canada" (true story 6). One set per shot: store aisle, warehouse, dock yard, packing bench.

python target.py OUTDIR START END --shot aisle [--size 720x1280] [--samples 32]     then grade.py --look indoor
Shots and their length in frames are in SHOTS. No text and no logos in the pictures: captions go on top later.
"""
import sys, os, math, random, argparse, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from kit import *

SHOTS = dict(aisle=150, shelf=140, racks=140, yard=190, screen=250, bench=190, belt=240, misfit=150, find=130, count=210, towels=210, closing=190, truck=150, ten=200, rule=190)   # a little longer than the voice needs: cut later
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


# ================= store aisle =================
def products():
    """Neutral packs without brands: bottles, tubs, packets."""
    out = []
    for i, (c, k) in enumerate([('#e6e2d6', '#7f9db0'), ('#c9d3cf', '#3f6f63'), ('#e8d9b8', '#b1602f'), ('#d7dbe2', '#445a86'), ('#efe6da', '#9a3f3f'), ('#dfe3da', '#6c7d3a')]):
        a, b = plain(f'pa{i}', c, .3), plain(f'pb{i}', k, .35); m = M()
        if i % 3 == 0: m.tube((0, 0, 0), (0, 0, .15), .038, 0, 24); m.tube((0, 0, .15), (0, 0, .185), .038, 0, 24, .014); m.tube((0, 0, .185), (0, 0, .215), .016, 1, 18); m.tube((0, 0, .035), (0, 0, .125), .0386, 1, 24)
        elif i % 3 == 1: m.box((0, 0, .11), (.13, .055, .22)); m.box((0, -.0282, .13), (.11, .001, .08), 1); m.box((0, -.0282, .05), (.09, .001, .012), 1)
        else: m.tube((0, 0, 0), (0, 0, .10), .05, 0, 28, .056); m.tube((0, 0, .10), (0, 0, .115), .059, 1, 28); m.tube((0, 0, .02), (0, 0, .08), .0525, 1, 28, .0555)
        out.append(m.mesh('prod', [a, b], i % 3 != 1))
    return out


def gondola(mats, W=1.25, H=2.15, D=.48, n=6):
    m = M(); m.box((0, 0, H / 2), (W, .03, H)); m.box((0, D / 2, .06), (W, D, .12), 0)
    for x in (-W / 2, W / 2): m.box((x, .03, H / 2), (.035, .05, H), 1); [m.box((x, .056, .2 + i * .05), (.008, .002, .022), 3) for i in range(int((H - .25) / .05))]
    for i in range(n):
        z = .14 + i * (H - .35) / (n - 1); d = D - (.0 if i == 0 else .06); m.box((0, d / 2 + .02, z), (W - .012, d, .022), 0); m.box((0, d + .024, z - .006), (W - .012, .012, .044), 2)
        for x in (-W / 2 + .02, W / 2 - .02): m.box((x, d / 2 + .02, z - .03), (.004, d * .9, .05), 1)
        for k in range(8):
            if (i * 7 + k * 5) % 9 < 6: m.box((-W / 2 + .1 + k * .15, d + .0312, z - .006), (.062, .001, .034), 4); m.box((-W / 2 + .095 + k * .15, d + .032, z - .002), (.036, .001, .012), 3)
    return m.mesh('gondola', mats)


def cart():
    """Wire shopping cart, about 1 m long, handle at -y."""
    m = M(); r = .0032
    P = lambda t, s, h: Vector((s * (.26 - .05 * t) * (.82 + .18 * h), -.45 + .92 * t - (.0 if t > .5 else .02 * h), .50 + .10 * t * (1 - h) + (.46 + .02 * t) * h))
    for h in [i / 9 for i in range(10)]:
        for s in (-1, 1): m.tube(P(0, s, h), P(1, s, h), r * (2 if h in (0, 1) else 1), 0, 6)
        m.tube(P(1, -1, h), P(1, 1, h), r * (2 if h in (0, 1) else 1), 0, 6); m.tube(P(0, -1, h), P(0, 1, h), r, 0, 6)
    for t in [i / 22 for i in range(23)]:
        for s in (-1, 1): m.tube(P(t, s, 0), P(t, s, 1), r, 0, 6)
        m.tube(P(t, -1, 0), P(t, 1, 0), r, 0, 6)
    for k in [i / 9 for i in range(1, 9)]:
        for t in (0, 1): a, b = P(t, -1, 0).lerp(P(t, 1, 0), k), P(t, -1, 1).lerp(P(t, 1, 1), k); m.tube(a, b, r, 0, 6)
    for s in (-1, 1):
        m.tube((s * .23, -.46, .96), (s * .23, -.60, 1.03), .011, 0, 10); m.tube((s * .22, -.44, .5), (s * .24, -.40, .16), .012, 0, 10); m.tube((s * .24, -.40, .16), (s * .17, .46, .16), .012, 0, 10); m.tube((s * .2, .40, .58), (s * .17, .30, .16), .012, 0, 10)
        for y, x in ((-.38, .24), (.42, .175)): m.box((s * x, y, .125), (.02, .04, .07), 1); m.tube((s * x - .013, y - .02, .062), (s * x + .013, y - .02, .062), .062, 1, 24)
    m.tube((-.25, -.60, 1.03), (.25, -.60, 1.03), .017, 2, 16)
    return m.obj('cart', [STEEL, RUB, plain('grip', '#8d2f2a', .4)], True)


def store(full=.05, lamps=True):
    world('#dfe6ee', .05); G = gondola([WHITE, plain('up', '#b9bab8', .4, .3), plain('rail', '#c9c7bf', .3), INK, PAPER]); PR = products(); L = 24
    m = M(); m.quad((-9, -8, 0), (9, -8, 0), (9, 60, 0), (-9, 60, 0)); m.obj('floor', [tiles()])
    cm = N('ceil'); p = pos(cm); br = cm.n.new('ShaderNodeTexBrick'); br.offset = 0; cm.put(br.inputs['Vector'], p); [setattr(br.inputs[k], 'default_value', v) for k, v in dict(Scale=1., Color1=(.6, .6, .58, 1), Color2=(.55, .55, .54, 1), Mortar=(.3, .3, .3, 1)).items()]; br.inputs['Mortar Size'].default_value = .012; br.inputs['Brick Width'].default_value = .6; br.inputs['Row Height'].default_value = .6
    cm = cm.out(cm('BsdfPrincipled', Base_Color=br.outputs[0], Roughness=.9)); m = M(); m.quad((-9, -8, 3.7), (-9, 60, 3.7), (9, 60, 3.7), (9, -8, 3.7)); m.obj('ceiling', [cm]); m = M(); m.box((0, 31, 1.85), (18, .2, 3.7)); m.obj('wall', [plain('wall', '#a3231d', .7)])
    for i in range(L):
        for s in (-1, 1):
            o = inst(G, (s * 1.72, -3 + i * 1.25, 0), s * math.pi / 2, bevel=.002); o2 = inst(G, (s * 5.3, -3 + i * 1.25, 0), s * math.pi / 2)
            for lv in range(6):
                if q.random() < full * (1.6 if lv in (0, 5) else 1):
                    pr = q.choice(PR); k = q.choice([1, 1, 2, 3]); z = .152 + lv * (2.15 - .35) / 5; y0 = -3 + i * 1.25 + q.uniform(-.45, .3)
                    for j in range(k): inst(pr, (s * (1.72 - .30 - q.uniform(0, .1)), y0 + j * .135, z), s * math.pi / 2 + q.uniform(-.25, .25) + math.pi)
    rows = []
    for i in range(9):
        y = -1.5 + i * 3.4; n = N(f'panel{i}'); e = n.n.new('ShaderNodeEmission'); e.inputs[0].default_value = lin('#f2f6ff'); e.inputs[1].default_value = 9; pm = n.out(e.outputs[0]); m = M()
        for x in (-3.5, 0, 3.5): m.box((x, y, 3.69), (.28 if x else .30, 2.4, .03))
        m.obj('panel', [pm]); l = light('AREA', (0, y, 3.62), '#f0f5ff', 95, 1.2, (0, y, 0), vis=False); l.data.shape = 'RECTANGLE'; l.data.size = .5; l.data.size_y = 2.4; l.visible_glossy = False; rows.append((e, l))
    return rows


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
    m = M(); [m.box((s * 1.62, 20, .002), (.10, 80, .003)) for s in (-1, 1)]; m.obj('lines', [YL]); m = M(); m.quad((-30, -20, 12), (-30, 70, 12), (30, 70, 12), (30, -20, 12)); [m.box((0, y, 11.4), (60, .25, .7), 1) for y in range(-16, 66, 6)]; [m.box((x, 25, 11.0), (.12, 90, .12), 1) for x in (-4, 4)]; m.obj('roof', [plain('roof', '#8f9499', .7), plain('truss', '#70757a', .5)]); m = M(); m.box((0, 34, 6), (60, .3, 12)); m.obj('back', [plain('back', '#9aa3aa', .7)])
    lm = glow('hb', '#fff1dc', 45)
    for i in range(9):
        y = -6 + i * 5; m = M(); m.tube((0, y, 10.2), (0, y, 10.5), .30, 1, 28, .12); m.tube((0, y, 10.5), (0, y, 11.6), .015, 1, 8); m.tube((0, y, 10.19), (0, y, 10.2), .27, 0, 28); m.obj('hbay', [lm, DARKM], True)
        l = light('AREA', (0, y, 10.1), '#ffe9cc', 620 * power, .6, (0, y, 0), vis=False); l.data.shape = 'DISK'; l.visible_glossy = False
    for x in (-9, 9): l = light('AREA', (x, 14, 11.2), '#cfe0ff', 1500 * power, 3, (0, 14, 1), vis=False); l.data.shape = 'RECTANGLE'; l.data.size_y = 26


def forklift():
    """Counterbalance truck, forks to +y."""
    g = link(bpy.data.objects.new('fork', None)); Y = paint('fy', '#d08a12', .35, .35, .1, streak=False); m = M()
    m.box((0, -.55, .62), (1.1, 1.5, .62)); m.box((0, -1.25, .72), (1.08, .42, .86)); m.box((0, -.55, .98), (.95, 1.1, .14), 1); m.box((0, -.78, 1.12), (.5, .5, .16), 1); m.box((0, -1.02, 1.38), (.5, .12, .55), 1); m.box((0, .22, .8), (.9, .22, .7), 1); m.tube((0, .12, 1.15), (0, -.1, 1.38), .02, 1, 10)
    for s in (-1, 1):
        m.beam((s * .48, .28, 1.0), (s * .46, .02, 2.12), .06, 1); m.beam((s * .48, -1.2, 1.1), (s * .46, -.98, 2.12), .06, 1); m.beam((s * .46, .02, 2.12), (s * .46, -.98, 2.12), .06, 1)
        for y, r in ((.05, .34), (-1.15, .27)): m.tube((s * .42, y, r), (s * .60, y, r), r, 2, 32); m.tube((s * .595, y, r), (s * .61, y, r), r * .5, 3, 20)
        m.box((s * .27, .50, 1.3), (.08, .12, 2.4), 1); m.box((s * .38, .46, 1.9), (.03, .03, .03), 1); m.box((s * .24, 1.10, .11), (.11, 1.05, .045), 3); m.box((s * .24, .59, .35), (.11, .05, .5), 3)
    [m.box((0, y, 2.13), (.92, .04, .03), 1) for y in (-.9, -.7, -.5, -.3, -.1)]; m.box((0, .56, .55), (.95, .04, .10), 1); m.box((0, .56, .30), (.95, .04, .10), 1); m.obj('fl', [Y, DARKM, RUB, STEEL], bevel=.02, parent=g)
    l = M(); [l.box((s * .36, .34, 1.96), (.13, .05, .09)) for s in (-1, 1)]; l.obj('fll', [glow('fll', '#fff3df', 25)], parent=g); return g


# ================= small props =================
def tape_measure(at, rz, length=.62):
    """Yellow steel rule with real tick marks, lying along +x."""
    g = link(bpy.data.objects.new('tm', None)); g.location = at; g.rotation_euler.z = rz; m = M(); m.box((-.035, 0, .034), (.075, .034, .066), 1); m.box((-.035, 0, .036), (.05, .036, .04), 2); m.box((length / 2, 0, .0035), (length, .025, .0008), 0); m.box((length, 0, .001), (.002, .026, .012), 3)
    for i in range(int(length * 100)):
        k = .016 if i % 10 == 0 else .011 if i % 5 == 0 else .006; m.box((.01 + i * .01, .0125 - k / 2, .0042), (.0009, k, .0003), 2)
    m.obj('tmm', [plain('yel', '#e0b020', .35), plain('case', '#c98d12', .4), DARKM, STEEL], bevel=.0006, parent=g)
    for i in range(1, int(length * 10)): text(str(i * 10), font, .0095, INK, (.01 + i * .1, -.0095, .0044), (0, 0, 0), .0001, g)
    return g


def bench(y=0):
    m = M()
    for i in range(6): m.box((0, y - .42 + i * .17, .88), (2.6, .165, .05))
    m.obj('top', [wood('bw', (.42, .27, .15, 1), (.25, .14, .07, 1), (.8, 8, 8), .42)], bevel=.004); m = M()
    for x in (-1.2, 1.2):
        for d in (-.4, .4): m.box((x, y + d, .43), (.07, .07, .86))
    m.obj('legs', [STEEL])
Z = .905                                       # bench surface


def soft(at, tgt, p, col='#fff0dc', s=.8): l = light('AREA', at, col, p, s, tgt, vis=False); return l


cam = link(bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))); sc.camera = cam; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36; cam.data.clip_end = 2000; cam.data.clip_start = .02; cam.data.dof.use_dof = True
def shoot(lens, f, p0, p1, t0, t1, focus=None):
    cam.data.lens = lens; cam.data.dof.aperture_fstop = f
    def go(t, k):
        e = .5 * k + .5 * sm(k); p = Vector(p0).lerp(Vector(p1), e); g = Vector(t0).lerp(Vector(t1), e); cam.location = p; cam.rotation_euler = (g - p).to_track_quat('-Z', 'Y').to_euler(); fo = Vector(focus) if focus else g; cam.data.dof.focus_distance = (fo - p).length
    updates.append(go)


S = A.shot; LOOK = 'indoor'
if S in ('aisle', 'closing', 'misfit', 'shelf'):
    rows = store(.05 if S == 'aisle' else .03 if S == 'closing' else .02)
    if S == 'aisle': c = cart(); c.location = (.28, 5.2, 0); c.rotation_euler.z = .42; shoot(23, 4, (-.25, -.6, 1.05), (-.05, 1.5, 1.15), (.12, 8, 1.50), (.1, 9, 1.42), (.28, 5.2, .8))
    if S == 'shelf': shoot(30, 2.8, (.35, 1.0, 1.35), (.15, 3.0, 1.30), (1.6, 3.4, 1.12), (1.6, 5.2, 1.12), None)
    if S == 'closing':
        c = cart(); c.location = (-.35, 7.5, 0); c.rotation_euler.z = -.7; shoot(23, 4, (.15, .6, 1.5), (.05, -.6, 1.55), (0, 9, 1.6), (0, 9, 1.65), (-.35, 7.5, .8))
        def off(t, k):
            for i, (e, l) in enumerate(rows):
                on = 1. if t < 1.3 + (8 - i) * .42 else 0.; g = t - 1.3 - (8 - i) * .42
                if -.16 < g < 0 and int(g * 40) % 2: on = .25
                if i == 1: on = max(on, .10)
                e.inputs[1].default_value = 9 * on + .02; l.data.energy = 95 * on
        updates.append(off); sc.world.node_tree.nodes['Background'].inputs[1].default_value = .035
    if S == 'misfit':                          # the box is a hand too tall for the shelf
        me = carton_mesh(.52, .40, .47, seed=3); b = inst(me, (1.0, 1.9, 0), -math.pi / 2, bevel=.004); cam.data.dof.aperture_fstop = 3
        for y, z in ((.95, .872), (2.95, .872)): o = inst(carton_mesh(.34, .3, .27, seed=8), (1.43, y, z + .012), -math.pi / 2 + .08, bevel=.003)
        tr = link(bpy.data.objects.new('trolley', None)); m = M(); m.box((0, 0, .885), (.50, .80, .035)); m.box((0, 0, .30), (.50, .80, .03))
        for sx in (-1, 1):
            for sy in (-1, 1): m.tube((sx * .23, sy * .38, .10), (sx * .23, sy * .38, .90), .014, 1, 14); m.tube((sx * .23, sy * .38 - .014, .05), (sx * .23, sy * .38 + .014, .05), .05, 2, 24)
        m.tube((-.27, -.38, .88), (-.36, -.38, 1.06), .013, 1, 12); m.tube((-.27, .38, .88), (-.36, .38, 1.06), .013, 1, 12); m.tube((-.36, -.38, 1.06), (-.36, .38, 1.06), .015, 2, 14); m.obj('tro', [paint('trg', '#3f5f7f', .4, .35, .1, streak=False), STEEL, RUB], bevel=.004, parent=tr)
        inst(carton_mesh(.5, .4, .3, seed=9), (0, 0, .315), -math.pi / 2 + .05, tr, .004)
        def push(t, k):
            d = [sm((t - .5) / .6), sm((t - 1.7) / .4), sm((t - 2.6) / .4)]; back = sm((t - 1.15) / .35) + sm((t - 2.12) / .3) + .4 * sm((t - 3.1) / .5); x = .74 + .235 * d[0] + .115 * d[1] + .09 * d[2] - .10 * back
            bump_ = .03 * math.exp(-max(0, t - 1.1) * 14) * (t > 1.1) + .03 * math.exp(-max(0, t - 2.1) * 14) * (t > 2.1); tr.location = (min(x, .985) - .09, 1.9, 0); b.location = (min(x, .985), 1.9, .9035); b.rotation_euler = (0, 0, -math.pi / 2 + bump_ * 1.2)
        updates.append(push); shoot(30, 3.2, (-.95, .15, 1.45), (-.75, .35, 1.38), (1.15, 1.95, 1.08), (1.15, 1.95, 1.10), (.75, 1.8, 1.1)); soft((-.6, -.2, 2.6), (1.1, 1.9, 1), 22)
elif S in ('racks', 'find'):
    hall(); LO = racks()
    for i in range(22):
        me = q.choice(LO); x, y, a_ = q.choice([-1.05, .15, 1.15]) + q.uniform(-.1, .1), 5.5 + i * .95, q.uniform(-.15, .15) + (0 if i % 3 else math.pi / 2); inst(me, (x, y, 0), a_)
        if i % 3 == 1: inst(q.choice(LO), (x + .02, y, max(v.co.z for v in me.vertices)), a_ + .03)
    f = forklift(); f.rotation_euler.z = .5; f.location = (-.72, 3.2, 0); ld = inst(LO[0], (0, 1.12, .13), 0, f)
    def fk(t, k): f.location = (-.55 - .1 * k, 2.6 + .45 * sm(k), 0); ld.location.z = .12 + .35 * sm(t / 3.5)
    updates.append(fk)
    if S == 'find': shoot(20, 5.6, (.9, 1.5, 7.6), (-.5, 4.0, 7.9), (-.3, 11, 3.2), (.3, 13, 3.4), None)
    else: shoot(22, 5.6, (.95, -3.2, 1.5), (.75, -2.6, 4.2), (-.1, 9, 3.4), (0, 10, 3.6), (0, 6, 2))
elif S in ('yard', 'truck'):
    LOOK = 'morning'; day_sky(14, 128, 8.); m = M(); m.quad((-80, -60, 0), (80, -60, 0), (80, 300, 0), (-80, 300, 0)); m.obj('ground', [dry_ground()])
    CP = paint('cp', None, .42, .6, .25); FR = paint('cf', '#3a3f45', .5, .6, .4); CM = container_mesh([CP, FR, STEEL, PAPER], 12.2, 2.5, 2.85); RED = glow('red', '#ff2a10', 9)
    WALL = paint('wall', '#c9ccca', .5, .35, .10); DOOR = paint('door', '#7d8a93', .45, .4, .1); m = M(); m.box((-19, 60, 6), (16, 190, 12)); [m.box((-10.96, -34 + i * .45, 6.6), (.05, .22, 10.6)) for i in range(420)]; m.obj('hall', [WALL]); m = M()
    for i in range(24):
        y = -14 + i * 5.2
        m.box((-10.9, y, 2.6), (.3, 3.2, 3.2), 0); [m.box((-10.72, y, 1.2 + k * .52), (.05, 3.0, .03), 2) for k in range(6)]; m.box((-10.6, y - 1.75, 2.7), (.7, .35, 3.5), 1); m.box((-10.6, y + 1.75, 2.7), (.7, .35, 3.5), 1); m.box((-10.6, y, 4.45), (.7, 3.85, .4), 1); m.box((-10.7, y - 1.2, .75), (.3, .3, .5), 1); m.box((-10.7, y + 1.2, .75), (.3, .3, .5), 1)
    m.obj('doors', [DOOR, RUB, FR], bevel=.01); WC = [paint(f'cab{i}', c, .3, .25, .05) for i, c in enumerate(['#d9d8d2', '#8c2b22', '#24486f', '#d9d8d2'])]
    def lorry(x, y, rz, col, cab):
        t = link(bpy.data.objects.new('truck', None)); t.location = (x, y, 0); t.rotation_euler.z = rz; m = M()
        for s in (-1, 1): m.box((s * .45, 0, 1.12), (.16, 12.4, .3)); m.box((s * 1.0, -5.75, .6), (.62, .03, .6), 1); m.box((s * 1.18, 1.0, .85), (.04, 4.6, .5))
        for k in (-6, -3, 0, 3, 6): m.box((0, k, 1.12), (2.4, .22, .2))
        m.box((0, -6.2, 1.1), (2.46, .14, .32)); m.box((0, -6.25, .62), (2.3, .1, .12)); [m.box((s * .8, -6.2, .85), (.08, .08, .5)) for s in (-1, 1)]
        for yy in (-4.9, -3.6, -2.3, 5.4, 9.4):
            for s in (-1, 1): o = 1.08; m.tube((s * o - .17, yy, .52), (s * o + .17, yy, .52), .52, 1, 32); m.tube((s * (o + .172) - .01, yy, .52), (s * (o + .172) + .01, yy, .52), .29, 2, 24); m.tube((s * (o + .18), yy, .52), (s * (o + .23), yy, .52), .1, 2, 16)
            m.box((0, yy, .52), (2, .14, .14))
        m.obj('ch', [DARKM, RUB, STEEL], bevel=.012, parent=t); c = M(); c.box((0, 8.7, 2.05), (2.45, 2.1, 2.5)); c.box((0, 8.4, 3.55), (2.3, 1.5, .62)); c.box((0, 7.0, 1.0), (2.3, 1.6, .25), 1); c.box((0, 9.77, 2.65), (2.15, .04, .95), 2); c.box((0, 9.8, 1.2), (2.3, .06, .8), 1); [c.box((s * 1.24, 9.0, 2.65), (.03, .9, .8), 2) for s in (-1, 1)]; [c.box((s * 1.45, 9.5, 2.6), (.2, .14, .85), 1) for s in (-1, 1)]; c.obj('cab', [cab, DARKM, plain('glass', '#0d1418', .06)], bevel=.07, parent=t)
        r_ = M(); [r_.box((s * .95, -6.3, 1.1), (.42, .05, .15)) for s in (-1, 1)]; r_.obj('tail', [RED], parent=t); o = link(bpy.data.objects.new('c', CM), t); o.location = (0, 0, 1.28); o.color = lin(col); return t
    cols = ['#c9c8c1', '#8f2a1c', '#1f4f86', '#b9b2a0', '#23685a', '#c9c8c1', '#a86a20']
    for i in range(6): lorry(-1.2 + (i % 2) * .15, 8 + i * 18.6, .015 * (-1) ** i, cols[i], WC[i % 4])
    for i in range(6): lorry(3.4 + .1 * (i % 2), 15 + i * 19.2, -.01, cols[(i + 2) % 7], WC[(i + 1) % 4])
    for i in (1, 3, 4, 6, 8, 9, 11): t = lorry(-4.2 + 0, -14 + i * 5.2, math.pi / 2, cols[i % 7], WC[i % 4]) if i > 7 else None
    if S == 'truck': shoot(34, 4, (-4.6, -5.6, 1.0), (-4.1, -4.2, 1.0), (-.9, 4, 1.75), (-1.0, 4, 1.75), (-1.2, 1.7, 1.5))
    else: shoot(24, 8, (-3.6, -11, 6.2), (-3.2, -9, 9.6), (.6, 14, 1.9), (.6, 17, 1.2), (0, 8, 2))
else:
    hall(.75); racks(gap=2.6, y0=2.2, bays=9)
    if S != 'belt': bench()
    soft((-1.6, -1.5, 2.6), (0, 0, 1), 55, '#fff2e2', 1.0); soft((1.9, .6, 2.2), (0, 0, 1), 28, '#cfe0ff', .8)
    if S == 'bench':                           # one box and a steel rule
        inst(carton_mesh(.46, .34, .30, seed=2), (.02, .06, Z), .30, bevel=.0035); g = tape_measure((-.33, -.30, Z), .06, .72)
        inst(carton_mesh(.30, .24, .16, seed=5, mat=KR2), (.62, .30, Z), -.25, bevel=.003); inst(carton_mesh(.26, .22, .20, seed=6), (-.62, .28, Z), .5, bevel=.003); shoot(48, 2.8, (-.62, -1.32, 1.52), (.10, -1.22, 1.40), (.0, -.05, 1.02), (.06, -.05, 1.0), (.05, -.16, .98))
    if S == 'screen':                          # sizes in the system: units do not match
        m = M(); m.box((0, .16, 1.30), (.78, .035, .48)); m.box((0, .2, 1.0), (.07, .04, .26)); m.box((0, .18, Z + .008), (.30, .22, .014)); m.obj('mon', [DARKM], bevel=.006); SCR = N('scr'); SCR = SCR.out(SCR('BsdfPrincipled', Base_Color=(.004, .007, .012, 1), Roughness=.16, Emission_Color=lin('#0e2036'), Emission_Strength=.55)); m = M(); m.box((0, .1405, 1.305), (.745, .002, .435)); m.obj('scr', [SCR])
        tx = glow('tw', '#dfeaff', 1.8); rd = glow('tr', '#ff5038', 3.4); dim = glow('td', '#6f8fb8', 1.0); vals = [('L', '30 CM', '30 CM'), ('W', '20 IN', '20 IN'), ('H', '15 CM', '15 CM')]
        m = M(); [m.box((0, .1385, 1.395 - i * .115), (.68, .0006, .0012)) for i in range(3)]; m.obj('ln', [dim])
        rowsT = []
        for i, (a, b, _) in enumerate(vals): text(a, font, .062, dim, (-.20, .138, 1.425 - i * .115), (math.pi / 2, 0, 0), .0004); rowsT.append([text(b[:k], font, .068, rd if i == 1 else tx, (-.09, .137, 1.425 - i * .115), (math.pi / 2, 0, 0), .0004, align='LEFT') for k in range(1, 6)])
        m = M(); m.box((0, -.17, Z + .010), (.44, .15, .016)); [m.box((-.198 + c * .0304 + (r % 2) * .004, -.228 + r * .0285, Z + .0225), (.0255, .0235, .009), 1) for r in range(5) for c in range(14)]; m.obj('kb', [DARKM, plain('key', '#26292e', .5)], bevel=.0018); inst(carton_mesh(.30, .24, .20, seed=4), (.62, .18, Z), -.35, bevel=.003); m = M(); m.tube((-.52, -.02, Z), (-.52, -.02, Z + .095), .04, 0, 32, .043); m.obj('cup', [plain('cup', '#d8d4c8', .25)], True)
        def ty(t, k):
            for i, r in enumerate(rowsT):
                n = int((t - .4 - i * 1.0) / .13) + 1; n = max(0, min(5, n))
                for j, o in enumerate(r): on = j == n - 1; o.hide_render = not on
        updates.append(ty); shoot(37, 2.8, (-.42, -1.35, 1.42), (-.10, -1.02, 1.36), (.0, .14, 1.22), (.0, .14, 1.27), (0, .14, 1.3))
    if S == 'belt':                            # ten boxes, three are right
        m = M(); [m.tube((-.36, -3 + i * .085, .80), (.36, -3 + i * .085, .80), .030, 0, 18) for i in range(130)]; m.obj('rol', [STEEL], True); m = M(); [m.box((s * .40, 2.5, .80), (.05, 11, .13)) for s in (-1, 1)]; [m.box((s * .40, -2.6 + i * 1.6, .38), (.06, .06, .76)) for s in (-1, 1) for i in range(8)]; m.obj('fr', [paint('bf', '#2c5a8c', .4, .3, .1, streak=False)], bevel=.005)
        m = M(); [m.box((s * .56, 1.0, .95), (.09, .16, 1.75)) for s in (-1, 1)]; m.box((0, 1.0, 1.78), (1.22, .18, .16)); m.box((0, .93, 1.69), (.34, .1, .05), 1); m.obj('gate', [WHITE, DARKM], bevel=.01)
        LG, LR = [], []
        for nm, col, li in (('lg', '#1fe06a', LG), ('lr', '#ff2412', LR)):
            n = N(nm); e = n.n.new('ShaderNodeEmission'); e.inputs[0].default_value = lin(col); mm = n.out(e.outputs[0]); m = M(); z = 1.98 if nm == 'lr' else 2.10; m.tube((.0, 1.0, z - .055), (.0, 1.0, z + .055), .055, 0, 28); m.obj('lamp', [mm], True); li += [e, light('POINT', (0, .55, 1.75), col, 0, .12, vis=False)]
        m = M(); m.tube((0, 1, 1.86), (0, 1, 1.925), .05, 0, 24); m.tube((0, 1, 2.155), (0, 1, 2.18), .056, 0, 24); m.obj('cap', [DARKM], True)
        ok = [0, 0, 1, 0, 0, 0, 1, 0, 0, 1]; bx = [inst(carton_mesh(*d, seed=20 + i, mat=KR2 if i % 3 == 1 else KR), (0, 0, .832), (.0 + q.uniform(-.09, .09)) + math.pi * 0, bevel=.0035) for i, d in enumerate([(.44, .34, .30), (.36, .30, .20), (.48, .36, .36), (.40, .32, .24), (.34, .30, .34), (.46, .36, .22), (.40, .34, .30), (.50, .36, .28), (.36, .30, .26), (.44, .34, .32)])]
        def mv(t, k):
            lit = -1; amt = 0
            for i, o in enumerate(bx):
                y = 1.75 + i * .60 - t * 1.0; o.location.y = y; g = 1.05 - y
                if 0 < g < .56: lit = ok[i]; amt = min(1, g / .06) * (1 if g < .46 else max(0, (.56 - g) / .10))
            for li, w, p in ((LG, 1, 9), (LR, 0, 11)): on = amt if lit == w else 0; li[0].inputs[1].default_value = .15 + 22 * on; li[1].data.energy = p * on
        updates.append(mv); shoot(30, 3.2, (-1.15, -1.55, 1.62), (-.95, -1.35, 1.55), (.02, .95, 1.28), (.02, .9, 1.30), (0, .55, 1.05))
    if S in ('towels', 'count'):              # open box, ten rolls, two more go in
        W_, D_, H_ = .60, .45, .30; m = M(); w = .005; m.box((0, 0, w / 2), (W_, D_, w)); [m.box((s * W_ / 2, 0, H_ / 2), (w, D_, H_)) for s in (-1, 1)]; [m.box((0, s * D_ / 2, H_ / 2), (W_, w, H_)) for s in (-1, 1)]; bo = m.obj('open', [KR], bevel=.0015); bo.location = (0, 0, Z); bo.rotation_euler.z = .10
        fl = []
        for ax, s in (('x', 1), ('x', -1), ('y', 1), ('y', -1)):
            m = M(); L_ = D_ if ax == 'x' else W_; dp = D_ / 2
            if ax == 'x': m.box((s * dp / 2, 0, 0), (dp, L_ - .006, w)); m.box((s * dp * .5, 0, s * 0), (dp * .98, .004, w + .0006))
            else: m.box((0, s * dp / 2, 0), (L_, dp, w))
            o = m.obj('flap', [KR], bevel=.001, parent=bo); o.location = (s * W_ / 2, 0, H_) if ax == 'x' else (0, s * D_ / 2, H_); o.location.z += 0 if ax == 'x' else .0075; fl.append((o, ax, s))
        n = N('tissue'); p = loc(n); h = n('TexVoronoi', 0, Vector=p, Scale=95.); TIS = n.out(n('BsdfPrincipled', Base_Color=(.80, .79, .76, 1), Roughness=.95, Sheen_Weight=.3, Normal=n.bump(h, .5, .003))); CORE = card('core', (.36, .25, .15, 1), (.28, .18, .10, 1))
        m = M(); R_, r_, hh, k = .069, .021, .235, 40; ring = lambda r, z: [(r * math.cos(2 * math.pi * i / k), r * math.sin(2 * math.pi * i / k), z) for i in range(k)]
        a, b, c, d = ring(R_, 0), ring(R_, hh), ring(r_, 0), ring(r_, hh)
        for i in range(k): j = (i + 1) % k; m.quad(a[i], a[j], b[j], b[i], 0); m.quad(b[i], b[j], d[j], d[i], 0); m.quad(d[i], d[j], c[j], c[i], 1); m.quad(c[i], c[j], a[j], a[i], 0)
        ro = m.mesh('roll', [TIS, CORE]); [setattr(p_, 'use_smooth', p_.normal.z < .5) for p_ in ro.polygons]; rl = []
        for j in range(3):
            for i in range(4): o = inst(ro, (-.219 + i * .146, -.146 + j * .146, .008), q.uniform(0, 6), bo, .003); rl.append(o)
        late = [rl[6], rl[5]]
        spare = inst(ro, (.60, -.16, Z), .3, bevel=.003); m = M(); m.tube((0, 0, 0), (0, 0, .05), .055, 0, 32); m.tube((0, 0, -.0005), (0, 0, .0505), .038, 1, 32); o = m.obj('troll', [TAPE, CORE], True); o.location = (-.56, -.26, Z)
        m = M(); m.box((W_ / 2, 0, 0), (W_ + .002, .055, .0014)); tp = m.obj('strip', [TAPE], parent=bo); tp.location = (-W_ / 2, 0, H_ + .0118); m = M(); m.box((0, 0, -.035), (.0014, .055, .07)); tp2 = m.obj('strip2', [TAPE], parent=bo); tp2.location = (W_ / 2 + .0035, 0, H_ + .012)
        def dr(t, k):
            if S == 'count': t = -9
            g_ = sm((t - 4.1) / .7); tp.hide_render = g_ <= .01; tp.scale.x = max(.01, g_); tp2.hide_render = t < 4.8
            for i, o in enumerate(late):
                u = (t - .5 - i * .85) / .6; e = max(0, min(1, u)); b_ = .02 * abs(math.sin((u - 1) * 9)) * math.exp(-(u - 1) * 7) if u > 1 else 0
                o.location.z = .008 + .75 * (1 - e * e) + b_; o.location.y = (0) + .10 * (1 - sm(e)); o.rotation_euler.x = .35 * (1 - sm(e)); o.hide_render = u < -.05
            c_ = sm((t - 2.4) / .7); c2 = sm((t - 3.0) / .8)
            for o, ax, s in fl:
                an = (1.9 if ax == 'x' else 2.05) * (1 - (c_ if ax == 'x' else c2)); 
                if ax == 'x': o.rotation_euler.y = s * (an if False else 0) ; o.rotation_euler = (0, s * an + math.pi, 0) if False else (0, s * (an - math.pi) + 0, 0)
                else: o.rotation_euler = (-s * (an - math.pi), 0, 0)
        updates.append(dr)
        if S == 'count': shoot(31, 4, (-.30, -.62, 2.05), (-.12, -.50, 1.98), (.0, .0, 1.12), (.0, .0, 1.12), (0, 0, 1.14))
        else: shoot(36, 3.5, (-.55, -1.05, 1.98), (-.30, -.98, 1.92), (.0, .0, 1.10), (.0, .02, 1.12), (0, -.05, 1.16))
    if S in ('ten', 'rule'):                             # ten products and a rule: measure them yourself
        PR = products(); xs = [(-.62, .20), (-.36, .27), (-.10, .22), (.20, .26), (.50, .20), (-.52, -.02), (-.24, .02), (.06, -.01), (.34, .02), (.58, -.03)]; dims = [(.24, .18, .30), (.20, .16, .16), (.22, .18, .24), (.26, .20, .18), (.20, .16, .32)]
        for i, (x, y) in enumerate(xs):
            x *= .84
            if i < 5: inst(carton_mesh(*dims[i], seed=40 + i, mat=KR2 if i % 2 else KR), (x, y, Z), q.uniform(-.2, .2), bevel=.003)
            elif i % 2: inst(carton_mesh(.17, .13, .12, seed=50 + i), (x, y - .05, Z), q.uniform(-.3, .3), bevel=.0025)
            else: o = inst(PR[i % 6], (x, y - .04, Z), q.uniform(-.2, .2))
        g = tape_measure((-.36, -.30, Z), .03, .78)
        if S == 'rule': shoot(45, 2.8, (-.30, -.78, 1.16), (.22, -.74, 1.15), (-.10, -.16, .955), (.34, -.14, .955), None)
        else: shoot(26, 3.2, (.50, -1.75, 1.62), (-.22, -1.45, 1.46), (.0, .02, 1.12), (.0, .02, 1.10), (0, -.12, 1.0))

def at_frame(s, *_):
    t = s.frame_current_final / FPS; [u(t, t / (TOTAL / FPS)) for u in updates]
w, h = map(int, A.size.split('x')); r = sc.render; r.fps = FPS; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; r.use_persistent_data = True; r.use_motion_blur = S != 'screen'; r.motion_blur_shutter = .5
c = sc.cycles; c.device = 'CPU'; c.samples = A.samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'; c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 30; c.caustics_reflective = c.caustics_refractive = False
sc.view_layers[0].use_pass_z = True; im = r.image_settings; im.media_type = 'MULTI_LAYER_IMAGE'; im.file_format = 'OPEN_EXR_MULTILAYER'; im.color_depth = '16'; im.exr_codec = 'DWAA'; os.makedirs(A.out, exist_ok=True); bpy.app.handlers.frame_change_pre.append(at_frame)
for fr_ in range(A.a, A.b):
    t0 = time.time(); sc.frame_set(fr_); r.filepath = os.path.join(A.out, f'{fr_:04d}.exr'); bpy.ops.render.render(write_still=True); print('frame', fr_, round(time.time() - t0, 1), 's', flush=True)
