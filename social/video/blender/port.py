"""Test shot for the realistic look: a container port at night.

python port.py OUTDIR START END [--size 720x1280] [--samples 40]      frames as EXR (colour + depth), then grade.py
"""
import sys, os, math, random, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from kit import *

ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('a', type=int); ap.add_argument('b', type=int)
ap.add_argument('--size', default='720x1280'); ap.add_argument('--samples', type=int, default=40); ap.add_argument('--step', type=int, default=1); ap.add_argument('--look', default='night', choices=['night', 'morning'])
A = ap.parse_args(); DAY = A.look == 'morning'; FPS = 30; TOTAL = 180
sc = reset(); q = random.Random(4)
here = os.path.dirname(os.path.abspath(__file__))
font = bpy.data.fonts.load(os.path.join(here, 'hull-font.ttf'))

# materials
if DAY:                                                      # lamps are off by day
    _g, _l = glow, light
    def glow(name, color, power, vary=False): return plain(name, {'lamp': '#e8e6de', 'cool': '#e8e6de', 'win': '#1c2833', 'winb': '#1c2833', 'city': '#6d7c8a', 'txt': '#efe9dd'}[name], .12) if name in ('lamp', 'cool', 'win', 'winb', 'city', 'txt') else _g(name, color, power * (.25 if name == 'red' else 1), vary)
    def light(kind, *a, **k): o = _l(kind, *a, **k); o.data.energy = 0; o.hide_render = True; return o
CP = paint('cpaint', None, .5 if DAY else .36, .65, .55 if DAY else .42); FR = paint('cframe', '#3a3f45', .5, .6, .6); ST = plain('steel', '#6f7478' if DAY else '#9aa0a6', .62 if DAY else .35, .5 if DAY else .9); WH = plain('label', '#d9d6cc', .5)
HULL = paint('hull', '#1b3157' if DAY else '#2a4f92', .34, .55 if DAY else .45, .38 if DAY else .36, plates=(5.2, 1.7)); BOOT = paint('boot', '#7a1d16', .5, .6, .5); GOLD = paint('gold', '#c2a574', .4, .3, 0, streak=False)
WHITE = paint('white', '#d8d4c8', .4, .35, .25); CRANE = paint('crane', '#8a3524' if DAY else '#b8412a', .5 if DAY else .4, .55, .5 if DAY else .3); DARK = plain('dark', '#15181d', .5); RUB = plain('rubber', '#0b0b0c', .7); YEL = paint('yel', '#d9a21b', .45, .5, .3)
CONC = paint('conc', '#5c5b58', .7, .5, 0); WIN = glow('win', '#ffc070', 7); WINB = glow('winb', '#ffd9a0', 11); LAMP = glow('lamp', '#ffd2a0', 160); COOL = glow('cool', '#cfe2ff', 120); RED = glow('red', '#ff1a08', 26); CITY = glow('city', '#ffb765', 3.2, True)
TXT = glow('txt', '#ffcf80', .75); ROPE = plain('rope', '#8a7750', .9)
CM = container_mesh([CP, FR, ST, WH])
COLS = ['#8f2a1c', '#1f4f86', '#b06a1c', '#23685a', '#7d8288', '#a83a22', '#16355f', '#b9b2a0', '#54301f', '#2b7a8c']


def cont(x, y, z, c=None, rot=0, parent=None):
    o = link(bpy.data.objects.new('c', CM), parent); o.location = (x, y, z); o.rotation_euler.z = rot; o.color = lin(c or q.choice(COLS)); return o


day_sky() if DAY else night_sky(2.1)
m = M(); m.quad((-9, -40, 0), (90, -40, 0), (90, 420, 0), (-9, 420, 0)); m.obj('ground', [dry_ground() if DAY else wet_ground(FPS)])
m = M(); m.quad((-500, -60, -3.2), (-9, -60, -3.2), (-9, 900, -3.2), (-500, 900, -3.2)); m.obj('water', [water(FPS, DAY)])

# quay edge, rails, bollards
m = M(); m.box((-8.85, 190, -.02), (.7, 460, .5)); m.box((-9.3, 190, -2), (.4, 460, 4)); m.obj('kerb', [CONC], bevel=.05)
m = M(); [m.box((-8.45, y, .235), (.12, 1.2, .012)) for y in range(-8, 200, 3)]; m.obj('kerbpaint', [YEL])
m = M()
for x in (-6.6, 9.4):
    for d in (-.32, .32): m.box((x + d, 190, .004), (.05, 460, .02))
    m.box((x, 190, .012), (.075, 460, .03))
m.obj('rails', [ST])
for y in (3.5, 15, 27, 39, 51, 63):
    m = M(); m.tube((-7.75, y, 0), (-7.75, y, .08), .42, 0, 24); m.tube((-7.75, y, .08), (-7.75, y, .42), .2, 0, 24); m.tube((-7.75, y, .42), (-7.75, y, .60), .22, 0, 24, .36); m.tube((-7.75, y, .60), (-7.75, y, .68), .36, 0, 24, .27); m.obj('bollard', [YEL], True, .02)

# ---- ship: bow toward the camera, alongside the quay ----
ship = link(bpy.data.objects.new('ship', None)); ship.location = (-23.5, 41, -3.2)
L, B = 170, 13.
def half(y, z):                      # half width at y metres behind the stem, z above the water
    k = max(0, z) / 17; y = y + 6.5 * k - (0 if z > 1 else -1)       # raked stem
    if y <= 0: return 0
    f = min(1, y / (46 - 18 * k)); return B * (1 - (1 - f) ** (2.1 + .9 * k)) * (1 if y < L - 12 else .92)
ys = [-6.6 + i * .5 for i in range(24)] + [5.4 + i * 1.6 for i in range(30)] + [54 + i * 8 for i in range(15)]
stem = lambda z: -6.5 * max(0, z) / 17 + (0 if z > 1 else 1)
us = [60 * (i / 70) ** 2.2 for i in range(70)] + [60 + i * 8 for i in range(14)]
top = lambda y: 14.6 + 2.6 * (1 - min(1, max(0, y / 30))) ** 2
m = M(); Z = 26
def P(u, i, s):
    t = top(stem(17) + u); z = -1.5 + (t + 1.5) * i / Z; y = stem(z) + u; return (s * half(y, z), y, z)
for s in (-1, 1):
    n0 = len(m.v)
    for u in us: m.v += [P(u, i, s) for i in range(Z + 1)]
    for a in range(len(us) - 1):
        for i in range(Z):
            k = n0 + a * (Z + 1) + i; f = (k, k + Z + 1, k + Z + 2, k + 1); m.f.append(f if s > 0 else f[::-1]); m.m.append(1 if m.v[k][2] < 2 else 0)
hull = m.obj('hull', [HULL, BOOT], True, parent=ship)
m = M(); [m.quad((-half(a, 14), a, 13.6), (half(a, 14), a, 13.6), (half(b, 14), b, 13.6), (-half(b, 14), b, 13.6)) for a, b in zip(ys, ys[1:])]; m.obj('deck', [BOOT], parent=ship)
# gold sheer line, rail, draft marks, anchor
edge = [Vector((half(y, top(y)), y, top(y))) for y in ys if half(y, top(y)) > 0]
m = M()
for a, b in zip(edge, edge[1:]):
    for s in (-1, 1):
        k = Vector((s, 1, 1)); m.tube(Vector((a.x * s, a.y, a.z)), Vector((b.x * s, b.y, b.z)), .13, 0, 6)
m.obj('sheer', [GOLD], True, parent=ship)
m = M(); railing(m, [Vector((p.x - .15, p.y + .3, p.z)) for p in edge if p.y < 26], 1.15, 1.7, .03); railing(m, [Vector((-p.x + .15, p.y + .3, p.z)) for p in edge if p.y < 26], 1.15, 1.7, .03); m.obj('rail', [WHITE], parent=ship)
def on_hull(y, z, off=.05):
    p = Vector((half(y, z), y, z)); dy = Vector((half(y + .4, z) - half(y - .4, z), .8, 0)).normalized(); dz = Vector((half(y, z + .3) - half(y, z - .3), 0, .6)).normalized(); nn = dy.cross(dz).normalized()
    if nn.x < 0: nn = -nn
    return p + nn * off, dy, nn
from mathutils import Matrix
def put(o, y, z, off=.05):
    p, dy, nn = on_hull(y, z, off); up = nn.cross(dy).normalized()
    if up.z < 0: up = -up
    o.parent = ship; r = Matrix((dy, up, dy.cross(up))).transposed(); o.matrix_local = Matrix.Translation(p) @ r.to_4x4()
y = 6.4
for ch in 'MERIDEL':                                     # letters one by one so they follow the curve
    o = text(ch, font, 2.5, TXT, (0, 0, 0), (0, 0, 0), .12); put(o, y, 11.6, .30); y += {'M': 3.0, 'I': 1.75}.get(ch, 2.45)
for i in range(11):
    o = text(str(12 - i) if i < 10 else '2', font, .42, WH, (0, 0, 0), (0, 0, 0), .01); put(o, 3.4 - .35 * (12 - i) * .5 + 1.2, 1.4 + (11 - i) * .75, .05)
a = M(); a.tube((0, 0, -.1), (0, 0, .25), 1.15, 0, 28); a.tube((0, 0, .1), (0, 0, .34), .85, 1, 28); a.box((0, -.6, .5), (.34, 2.7, .3), 1)
for s in (-1, 1): a.beam((0, -1.8, .5), (s * 1.15, -1.0, .6), .34, 1); a.tube((s * 1.15, -1.1, .6), (s * 1.3, -.35, .6), .3, 1, 4, .04)
put(a.obj('anchor', [HULL, FR], bevel=.03), 8.2, 7.4, .05)
# foremast and deck house
m = M(); m.tube((0, 9, 14), (0, 9, 27), .38, 0, 16, .2); m.box((0, 9, 23), (3.4, .3, .2)); m.beam((0, 9, 25), (0, 15, 15), .12); m.box((0, 9, 26), (.9, .9, .12)); m.box((0, 13.5, 15.2), (15, .25, 3.2)); m.box((3, 7, 14.6), (1.6, 1.6, 1.4)); m.box((-3, 7, 14.6), (1.6, 1.6, 1.4)); m.obj('mast', [WHITE], bevel=.03, parent=ship)
m = M(); m.box((0, 8.7, 26.5), (.3, .3, .3)); m.obj('mastlamp', [LAMP], parent=ship)
for bay in range(8):                                       # containers on deck
    by = 24 + bay * 13.4 + (18 if bay > 4 else 0); w = 9 if bay else 8
    for r in range(w):
        h = q.choice([5, 6, 6, 7]) - (2 if bay == 0 else 0) - (1 if bay == 1 else 0)
        for t in range(h): cont((r - (w - 1) / 2) * 2.56, by, 15.2 + t * 2.62, parent=ship)
    m = M()
    for r in range(w + 1): m.beam(((r - w / 2) * 2.56, by - 6.35, 14.5), ((r - w / 2) * 2.56, by - 6.35, 21), .1)
    [m.beam(((r - w / 2) * 2.56, by - 6.4, 15.2), ((r + 1 - w / 2) * 2.56, by - 6.4, 20.4), .05) for r in range(w)]; m.box((0, by, 14.9), (w * 2.6, 12.6, .5)); m.obj('lash', [FR], parent=ship)
m = M(); W2 = M(); y0 = 86.                               # bridge house
m.box((0, y0, 28), (20, 9, 27)); m.box((0, y0 - .5, 42.5), (27, 7.5, 2.9)); m.box((0, y0, 44.2), (28, 9, .35)); m.tube((0, y0 + 1, 44), (0, y0 + 1, 52), .4, 0, 12, .2); m.box((0, y0 + 1, 49), (6, .3, .3))
for z in range(9): m.box((0, y0 - 4.7, 16 + z * 2.9), (20.6, 1.2, .18))
for z in range(8):
    for x in range(9):
        if q.random() < .72: W2.box((-8 + x * 2, y0 - 4.52, 17.8 + z * 2.9), (.85, .08, 1.0))
for x in range(17): W2.box((-12.6 + x * 1.58, y0 - 4.27, 42.7), (1.3, .08, 1.3))
m.obj('house', [WHITE], bevel=.05, parent=ship); W2.obj('housewin', [WIN], parent=ship)

# ---- gantry cranes over the ship ----
CY = 86
def crane(y, boom=True):
    m = M(); lamps = M(); s = 1.15
    for x in (-6.6, 9.4):
        for d in (-8, 8):
            m.box((x, y + d, 16.4), (1.3, 1.1, 30)); m.box((x, y + d, .85), (1.1, 4.2, .9))
            for w in (-1.5, -.5, .5, 1.5): m.tube((x - .22, y + d + w, .38), (x + .22, y + d + w, .38), .36, 1, 18)
        m.box((x, y, 31), (1.5, 17, 1.7)); m.box((x, y, 2.6), (1.2, 17, 1.3)); 
    for d in (-8, 8):
        m.box((1.4, y + d, 14), (16, 1., 1.3)); m.box((1.4, y + d, 31), (16, 1., 1.3)); m.beam((-6.6, y + d, 14.5), (9.4, y + d, 30.5), .55)
    for d in (-2.6, 2.6): lattice(m, (-50, y + d, 34), (26, y + d, 34), 1.3, 2.3, 2.6, .12)
    for x in range(-48, 26, 6): m.box((x, y, 35), (.3, 5.2, .3))
    for d in (-3, 3): m.beam((-6.6, y + d * 2.6, 32), (-4.5, y + d, 54), .6); m.beam((9.4, y + d * 2.6, 32), (-4.5, y + d, 54), .45); m.tube((-4.5, y + d, 53.6), (-46, y + d, 35.4), .11); m.tube((-4.5, y + d, 53.6), (-24, y + d, 35.4), .11); m.tube((-4.5, y + d, 53.6), (24, y + d, 35.4), .11)
    m.box((-4.5, y, 54), (1, 7, .8)); m.box((17, y, 37), (10, 6, 4))                  # machine house
    railing(m, [(-49, y - 3.9, 33), (25, y - 3.9, 33)], 1.1, 2, .035); m.box((-12, y - 3.6, 32.9), (75, .9, .08))
    for i in range(10):                                   # stairs on the near leg
        z = 3 + i * 2.8; f = 1 if i % 2 else -1; m.beam((9.4 + 1.4, y - 8 + f * 1.5, z), (9.4 + 1.4, y - 8 - f * 1.5, z + 2.8), .14); m.box((10.8, y - 8 - f * 1.6, z + 2.8), (1.3, 1.1, .07)); railing(m, [(11.4, y - 8 + f * 1.5, z), (11.4, y - 8 - f * 1.5, z + 2.8)], 1., 1.2, .025)
    m.obj('crane', [CRANE, RUB])
    for x in (-40, -30, -18, -8, 2, 14): lamps.box((x, y - 4.2, 32.6), (.9, .35, .35))
    lamps.box((-6.6, y - 8.7, 15.2), (.7, .3, .3)); lamps.box((9.4, y - 8.7, 15.2), (.7, .3, .3)); lamps.obj('clamps', [LAMP])
    r = M(); r.box((-50.3, y, 35.6), (.4, .4, .4)); r.box((-4.5, y, 54.8), (.4, .4, .4)); r.obj('beacon', [RED])
crane(CY); crane(CY + 54)
light('SPOT', (-2, CY - 5, 32.4), '#ffb46a', 90000, .5, (0, CY - 26, 0), 100); light('SPOT', (-18, CY - 5, 32.4), '#ffb46a', 110000, .5, (-20, CY - 28, 12), 110); light('SPOT', (2, CY + 49, 32.4), '#ffb46a', 90000, .5, (0, CY + 34, 0), 110)

# hanging container under the first crane, coming down to the truck
hang = link(bpy.data.objects.new('hang', None)); hc = cont(0, 0, -2.62, '#b06a1c', 0, hang)
m = M(); m.box((0, 0, .18), (2.3, 12, .34)); m.box((0, 0, .7), (1.8, 3.2, .7)); m.obj('spreader', [YEL], bevel=.03, parent=hang)
cables = M(); [cables.tube((x, y, 1), (x, y, 30), .03, 0, 6) for x in (-.8, .8) for y in (-1.3, 1.3)]; cables.obj('cables', [DARK], parent=hang)
m = M(); m.box((0, 0, 0), (4, 5.6, 1.4)); trolley = m.obj('trolley', [YEL]); trolley.location = (1.2, CY, 33.2)

# truck with an empty chassis, waiting under the crane; tail lights to the camera
def truck(x, y, load=None):
    t = link(bpy.data.objects.new('truck', None)); t.location = (x, y, 0); m = M()
    for s in (-1, 1): m.box((s * .45, 0, 1.12), (.16, 12.4, .3))
    for k in (-6, -3, 0, 3, 6): m.box((0, k, 1.12), (2.4, .22, .2))
    m.box((0, -6.2, 1.1), (2.46, .14, .32)); m.box((0, -6.25, .62), (2.3, .1, .12)); [m.box((s * .8, -6.2, .85), (.08, .08, .5)) for s in (-1, 1)]
    for yy in (-4.8, -3.5, 5.4, 9.6):
        for s in (-1, 1):
            for o in ((.98, 1.28) if yy < 9 else (1.1,)): m.tube((s * o - .13, yy, .52), (s * o + .13, yy, .52), .52, 1, 28); m.tube((s * (o + .135) - .01, yy, .52), (s * (o + .135) + .01, yy, .52), .27, 2, 20)
        m.box((0, yy, .52), (2, .14, .14))
    for s in (-1, 1): m.box((s * 1.0, -5.75, .6), (.62, .03, .6), 1); m.box((s * 1.13, -3.9, 1.12), (.3, 2.6, .04))
    m.obj('chassis', [DARK, RUB, ST], bevel=.012, parent=t)
    c = M(); c.box((0, 8.6, 2.15), (2.45, 2.2, 2.7)); c.box((0, 8.2, 3.7), (2.3, 1.6, .5)); c.box((1.4, 9.4, 2.7), (.2, .3, .8)); c.box((-1.4, 9.4, 2.7), (.2, .3, .8)); c.obj('cab', [WHITE], bevel=.1, parent=t)
    r = M(); [r.box((s * .95, -6.3, 1.1), (.42, .05, .15)) for s in (-1, 1)]; r.obj('tail', [RED], parent=t)
    [setattr(light('AREA', (s * .95, -6.6, 1.1), '#ff2010', 14, .4, (s * .95, -20, .2), vis=False), 'parent', t) for s in (-1, 1)]
    if load: cont(0, 0, 1.28, load, 0, t)
    return t
trA = truck(3.6, 20, '#1f4f86'); trB = truck(1.2, CY)
light('SPOT', (1.2, CY + 14, 1.2), '#fff0d8', 9000, .2, (1.2, CY + 48, 0), 60)

# ---- container yard on the right, near and dark, frames the picture ----
for r, (x, n) in enumerate([(14.4, 4), (17.1, 5), (19.8, 5)]):
    for k in range(9):
        if k in (3, 6): continue
        for t in range(max(2, n - (k % 3 == 1) - (k == 0) * 1)): cont(x + q.uniform(-.04, .04), 14 + k * 12.7 + q.uniform(-.06, .06), t * 2.62)
m = M(); m.tube((12.2, 33, 0), (12.2, 33, 24), .22, 0, 14, .12); m.box((12.2, 33, 24), (3.2, .4, .3)); m.obj('mast2', [ST], True); m = M(); [m.box((12.2 + d, 32.8, 23.7), (.8, .4, .16)) for d in (-1.2, 0, 1.2)]; m.obj('mast2l', [COOL])
light('SPOT', (12.0, 32.4, 23.5), '#bcd6ff', 11000, .5, (3, 16, 0), 95)
# near left lamp that lights the hull and foreground, warm
m = M(); m.tube((-7.9, 9.5, 0), (-7.9, 9.5, 8.6), .11, 0, 14, .07); rr = [Vector((-7.9 + .9 * (1 - math.cos(a)), 9.5, 8.6 + .9 * math.sin(a))) for a in [i * math.pi / 2 / 8 for i in range(9)]]; [m.tube(a, b, .07, 0, 10) for a, b in zip(rr, rr[1:])]; m.tube((-7, 9.5, 9.5), (-6.4, 9.5, 9.5), .07, 0, 10); m.tube((-6.1, 9.5, 9.55), (-6.1, 9.5, 9.25), .12, 0, 20, .5); m.tube((-7.9, 9.5, 0), (-7.9, 9.5, .9), .2, 0, 14, .16); m.obj('post', [DARK], True)
m = M(); m.tube((-6.1, 9.5, 9.25), (-6.1, 9.5, 9.2), .42, 0, 24); m.obj('postl', [LAMP]); light('SPOT', (-6.1, 9.5, 9.1), '#ffbd80', 1900, .4, (-6.1, 9.5, 0), 150, .5); light('SPOT', (-2, 12, 5), '#ffc896', 85000, 1.5, (-17, 52, 10.5), 52, 1., vis=False)
light('AREA', (-46, 8, 26), '#a9bde6', 7000, 14, (-22, 44, 8), vis=False)
# mooring lines, cones, pallets
for a, b, s in [((-20.6, 37.6, 12.2), (-7.75, 15, .5), 1.2), ((-19.9, 38.2, 12.2), (-7.75, 15.1, .5), 1.7), ((-16.6, 42, 11.8), (-7.75, 27, .5), .7)]: rope(a, b, s, .055, ROPE)
CO = plain('cone', '#d2491a', .5)
for x, y in ((7.9, 9.5), (8.3, 13.4), (7.6, 17.6)):
    m = M(); m.box((x, y, .03), (.44, .44, .06), 1); m.tube((x, y, .06), (x, y, .34), .16, 0, 20, .105); m.tube((x, y, .34), (x, y, .48), .105, 1, 20, .078); m.tube((x, y, .48), (x, y, .74), .078, 0, 20, .03); m.obj('cone', [CO, WH], True)
WD = plain('wood', '#6b4a2a', .7); m = M()
for k in range(5):
    z = .0 + k * .15
    for i in range(7): m.box((11.1 - .5 + i * .167, 8.6 + (k % 2) * .05, z + .135), (.12, 1.2, .022))
    for i in (-.55, 0, .55): m.box((11.1, 8.6 + i + (k % 2) * .05, z + .065), (1.1, .1, .11))
m.obj('pallets', [WD])

# ---- far shore: city lights ----
CB = plain('citywall', '#0c0f18', .9); wins = []
for i in range(46):
    x = -420 + i * 12.5 + q.uniform(-4, 4); w, h, y = q.uniform(9, 20), q.choice([14, 20, 28, 40, 60]) * q.uniform(.7, 1.2) * (.38 if DAY else 1), 560 + q.uniform(0, 70)
    m = M(); m.box((x, y, h / 2 - 3), (w, 12, h)); m.obj('b', [CB]); m = M()
    for a in range(int(w / 2.6)):
        for b in range(int(h / 3.4)):
            if q.random() < .33: m.box((x - w / 2 + 1.6 + a * 2.6, y - 6.1, b * 3.4), (1.5, .1, 1.7))
    if m.v: m.obj('bw', [CITY])

# ---- people-size hint: two workers in safety vests ----
SK = plain('skin', '#a8744e', .6); TR = plain('trouser', '#1a2233', .8); VS = glow('vest', '#c8e020', .16); HM = plain('helmet', '#e8e4d8', .3)
def worker(x, y, a):
    m = M(); 
    for s in (-1, 1): m.tube((s * .1, 0, .06), (s * .1, 0, .86), .075, 0, 12, .1); m.box((s * .1, .06, .05), (.11, .3, .1), 3); m.tube((s * .27, .02, .92), (s * .22, 0, 1.42), .05, 1, 10, .068)
    m.tube((0, 0, .84), (0, 0, 1.46), .17, 1, 16, .2); m.tube((0, 0, 1.46), (0, 0, 1.52), .2, 1, 16, .08); m.tube((0, 0, 1.52), (0, 0, 1.72), .095, 2, 16, .1); m.tube((0, 0, 1.69), (0, 0, 1.76), .15, 4, 18, .14); m.tube((0, 0, 1.76), (0, 0, 1.85), .14, 4, 18, .05)
    for z in (1.02, 1.25): m.tube((0, 0, z), (0, 0, z + .06), .195, 4, 16, .2)
    o = m.obj('worker', [TR, VS, SK, RUB, HM], True, .01); o.location = (x, y, 0); o.rotation_euler.z = a
worker(-2.6, 27, 2.4); worker(-3.7, 27.5, -1.2)

RM = N('rainm'); RM = RM.out(RM('MixShader', i0=.75, i1=RM('Emission', Color=(.55, .62, .75, 1), Strength=.30), i2=RM('BsdfTransparent')))
move_rain = (lambda *a: None) if DAY else rain(((-22, 14), (1.5, 36), (0, 28)), 5400, RM, FPS)

# ---- camera and motion ----
cam = link(bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))); sc.camera = cam; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36; cam.data.lens = 24; cam.data.clip_end = 2000
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = 22; cam.data.dof.aperture_fstop = 8 if DAY else 5.6
def at_frame(s, *_):
    t = s.frame_current_final / FPS; k = t / (TOTAL / FPS); e = k * k * (3 - 2 * k)
    cam.location = (3.6 - 1.6 * e, -9 + 6 * e, 1.3 + .8 * e); tgt = Vector((-9.0 + .6 * e, 38, 12.2 + .9 * e)); cam.rotation_euler = (tgt - cam.location).to_track_quat('-Z', 'Y').to_euler()
    hang.location = (1.2 + .10 * math.sin(t * 1.3), CY + .08 * math.sin(t * 1.0 + 1), 21 - 1.5 * t); hang.rotation_euler = (.006 * math.sin(t), .012 * math.sin(t * 1.3), .02 * math.sin(t * .7))
    trA.location.y = 25 + .9 * t + .25 * t * t; ship.location.z = -3.2 + .05 * math.sin(t * .9); ship.rotation_euler.y = .0012 * math.sin(t * .8); move_rain(s)

sc.render.fps = FPS; sc.frame_start, sc.frame_end = 0, TOTAL
w, h = map(int, A.size.split('x')); r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100
r.use_persistent_data = True; r.use_motion_blur = True; r.motion_blur_shutter = .5
c = sc.cycles; c.device = 'CPU'; c.samples = A.samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transparent_max_bounces = 12; c.sample_clamp_indirect = 4; c.sample_clamp_direct = 40; c.caustics_reflective = c.caustics_refractive = False
vl = sc.view_layers[0]; vl.use_pass_z = True
im = r.image_settings
try: im.media_type = 'MULTI_LAYER_IMAGE'
except Exception: pass
im.file_format = 'OPEN_EXR_MULTILAYER'; im.color_depth = '16'; im.exr_codec = 'DWAA'
os.makedirs(A.out, exist_ok=True)
import time
bpy.app.handlers.frame_change_pre.append(at_frame)
for f in range(A.a, A.b, A.step):
    p = os.path.join(A.out, f'{f:04d}.exr')
    if os.path.exists(p): continue
    t0 = time.time(); sc.frame_set(f); r.filepath = p; bpy.ops.render.render(write_still=True); print('frame', f, round(time.time() - t0, 1), 's', flush=True)
