// "True stories" 4: the table that lost its legs (flat packs). 3D shots, see kit.js.
const { THREE, V, rng } = K;
const lerp = (a, b, k) => a + (b - a) * k, AX = V(0, 1, 0), q4 = new THREE.Quaternion(), e3 = new THREE.Euler(), v3 = V(0, 0, 0), s3 = V(1, 1, 1), I4 = new THREE.Quaternion();
const eul = (x, y, z) => q4.setFromEuler(e3.set(x, y, z));
const hit = (t, q, d = .4) => Math.sin(clamp((t - q) / d) * Math.PI), pop = (t, q, d = .34) => Math.max(.0001, back(prog(t, q, d)));
const studio = (c, o = {}) => { const s = K.stage({ top: c, mid: c, low: c, sunI: 2.6, sunP: [5, 10, 8], shadow: 10, amb: 1.1, fov: 34, ...o }), f = new THREE.Mesh(new THREE.PlaneGeometry(120, 120), new THREE.ShadowMaterial({ opacity: .26 })); f.rotation.x = -Math.PI / 2; f.receiveShadow = true; s.add(f); return s; };
const AIRM = () => K.mat('#dff4ff', { transparent: true, opacity: .55, roughness: .05, envMapIntensity: 1.6, depthWrite: false });
// Bubbles that show the air inside a box: b = [x0, x1, y0, y1, z0, z1]
function air(s, n, b, r0 = .16, seed = 5) { const c = K.crowd([[new THREE.SphereGeometry(1, 14, 10), AIRM()]], n), r = rng(seed), D = Array.from({ length: n }, () => [r(), r(), r(), r() * 6.28, r0 * (.45 + r())]); s.add(c); return (t, k = 1) => { D.forEach(([x, y, z, p, d], i) => c.put(i, v3.set(lerp(b[0], b[1], x) + Math.sin(t * .9 + p) * .12, lerp(b[2], b[3], (y + t * .05) % 1), lerp(b[4], b[5], z) + Math.cos(t * .8 + p) * .1), I4, Math.max(.0001, d * back(clamp(k * 1.6 - i / n * .6))))); c.done(); }; }
const glassBox = (w, h, d, c = '#ffffff') => { const g = new THREE.Group(), m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshStandardMaterial({ color: c, transparent: true, opacity: .13, roughness: .05, depthWrite: false })); g.add(m); const e = K.mat(c, { roughness: .4 }), t = .045; for (const a of [-1, 1]) for (const b of [-1, 1]) { [[w, t, t, 0, a * h / 2, b * d / 2], [t, h, t, a * w / 2, 0, b * d / 2], [t, t, d, a * w / 2, b * h / 2, 0]].forEach(([x, y, z, X, Y, Z]) => { const o = new THREE.Mesh(new THREE.BoxGeometry(x, y, z), e); o.position.set(X, Y, Z); g.add(o); }); } return g; };
// A road through green hills
function road(o = {}) {
  const s = K.stage({ top: '#3f8fe8', mid: '#cfeaf8', low: '#bfe0c8', fog: '#cfe8ee', fogD: [45, 170], sun: '#fff1cf', sunI: 3.1, sunP: [-9, 16, 14], shadow: 24, fov: 40, ...o }), g = new THREE.Mesh(new THREE.PlaneGeometry(500, 500), K.mat(o.grass || '#6fbf4b', { roughness: .95, envMapIntensity: .3 })); g.rotation.x = -Math.PI / 2; g.receiveShadow = true; s.add(g);
  const r = new THREE.Mesh(new THREE.PlaneGeometry(500, 11), K.mat(o.tar || '#59606e', { roughness: .9, envMapIntensity: .3 })); r.rotation.x = -Math.PI / 2; r.position.set(0, .02, 0); r.receiveShadow = true; s.add(r);
  const d = K.crowd([[new THREE.BoxGeometry(2.4, .02, .22), K.mat('#fff3dc', { roughness: .8 })]], 60), R = rng(14), trees = K.crowd([[new THREE.ConeGeometry(1.5, 4.4, 9).translate(0, 3.4, 0), K.mat(o.tree || '#1f7a4d', { roughness: .85 })], [new THREE.ConeGeometry(1.15, 3, 9).translate(0, 5.2, 0), K.mat(o.tree || '#27915b', { roughness: .85 })], [new THREE.CylinderGeometry(.25, .3, 1.6, 8).translate(0, .8, 0), K.mat('#6b3a1d')]], 70), T = Array.from({ length: 70 }, () => [R() * 160 - 80, R() < .16 ? 1 : 0, R(), .7 + R() * .9].map((v, i) => (i === 3 ? v * (o.tk || 1) : v)));
  for (let i = 0; i < 9; i++) { const h = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 18), K.mat(o.hill || '#5aa845', { roughness: .95, envMapIntensity: .3 })); h.scale.set(20 + R() * 14, 6 + R() * 7, 14); h.position.set(-95 + i * 24, -1.5, -52 - R() * 20); s.add(h); } s.add(d, trees);
  s.move = (x) => { for (let i = 0; i < 60; i++) d.put(i, v3.set(((i * 5 - x) % 300 + 300) % 300 - 150, .035, 0), I4, 1); d.done(); T.forEach(([a, near, z, k], i) => trees.put(i, v3.set(((a - x) % 160 + 240) % 160 - 80, 0, near ? 14 + z * 5 : -10 - z * 24), I4, near ? .0001 : k)); trees.done(); }; s.move(0); return s;
}
const headline = (L0, y, x = 58) => L0.map(([h, z, c]) => { y += z * 1.04; return txt(x, y, h, z, c || CR, 'start'); }).join('');
const push = (m, a) => m.arms.forEach((o) => (o.rotation.z = a));

// ===== S1a: a table, a small car =====
const S1stage = () => { const s = road({ grass: '#7cc655', tk: .62 }), c = K.car(), tb = K.table(), m = K.person(); s.add(c, tb, m); tb.scale.setScalar(1.12); return { s, c, tb, m }; };
shot3('S1', 0, Q.studio - EARLY, () => {
  const { s, c, tb, m } = S1stage(); s.move(12); c.position.set(2.2, 0, 1.5);
  return (t) => { const w = t * 5.5, x = -5.9 + .67 * Math.min(t, 3) + .06 * Math.sin(w * 2); c.position.y = .02 * Math.sin(t * 7); tb.position.set(x + 1.15, 1.55 + .07 * Math.sin(w * 2), 1.5); tb.rotation.set(.1 * Math.sin(w), 0, .06); m.position.set(x - .75, 0, 1.5); m.leg.forEach((l, i) => (l.rotation.z = .55 * Math.sin(w + i * Math.PI) * (t < 3 ? 1 : 0))); push(m, 1.45); m.body.rotation.z = -.05; m.head.rotation.y = .5 * Math.sin(t * 1.3); s.look([-2.4 + t * .1, 4.6, 27.5 - t * .5], [-2.0 + t * .08, 5.0, 0]); s.show(); };
}, `${txt(64, 292, L.place, 58, INK, 'start', 'Barlow')}${headline(L.head, 300)}`, true);
// ===== S1b: driving plan: the photo studio =====
shot3('S1', Q.studio - EARLY, Q.nofit - EARLY, () => {
  const s = studio('#7a4fe0', { shadow: 12 }), tb = K.table(), cam = new THREE.Group(), a = Q.studio - EARLY, dk = K.mat('#17131f', { roughness: .35 }), add = (g, m, x, y, z, p = cam) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = true; p.add(o); return o; };
  add(new K.RoundedBoxGeometry(1.1, .9, .8, 3, .1), dk, 0, 3.2, 0); add(new THREE.CylinderGeometry(.32, .36, .5, 28), K.mat('#c9ced8', { metalness: .6 }), .7, 3.2, 0).rotation.z = Math.PI / 2; add(new THREE.CylinderGeometry(.24, .24, .52, 28), K.mat('#274a86', { roughness: .05 }), .72, 3.2, 0).rotation.z = Math.PI / 2; for (const q of [0, 2.1, 4.2]) { const l = add(new THREE.CylinderGeometry(.05, .05, 3.1, 8), K.mat('#d8a05a'), Math.cos(q) * .55, 1.4, Math.sin(q) * .55); l.rotation.set(-Math.sin(q) * .36, 0, Math.cos(q) * .36); }
  const lamp = add(new THREE.SphereGeometry(.55, 24, 14, 0, 6.28, 0, 1.6), K.mat('#ffb21a', { side: THREE.DoubleSide }), -.3, 4.7, -1.4); lamp.rotation.z = -.9; add(new THREE.CylinderGeometry(.05, .05, 4.6, 8), dk, -.3, 2.3, -1.4); s.add(tb, cam); cam.position.set(-2.1, 0, .3); tb.position.set(1.5, 0, .2); tb.scale.setScalar(1.15);
  return (t) => { const f = Math.max(...[.55, 1.25].map((c) => (t > a + c ? Math.exp(-(t - a - c) * 9) : 0))); s.sky.f.value = f * .5; s.sun.intensity = 2.6 + f * 4; tb.rotation.y = .5 + (t - a) * .35; cam.rotation.y = -.08; cam.scale.setScalar(pop(t, a - .15, .35)); s.look([.4, 4.0, 19.8 - (t - a) * .4], [.15, 2.9, 0]); s.show(); };
});
// ===== S1c: it does not fit =====
shot3('S1', Q.nofit - EARLY, Q.idea - EARLY, () => {
  const { s, c, tb, m } = S1stage(), a = Q.nofit - EARLY; s.move(12);
  return (t) => { const g = t - a, ph = (g % .85) / .85, bump = ph < .45 ? ease.inOut(ph / .45) : 1 - ease.inOut((ph - .45) / .55), n = Math.floor(g / .85), sh = Math.exp(-Math.max(0, ph - .42) * 14) * (ph > .42 ? 1 : 0), x = -4.55 + bump * .62; c.position.set(1.6 + sh * .12, sh * .1, 1.5); c.rotation.z = -.03 * sh; tb.position.set(x, 1.35 + (n % 2) * .22, 1.5); tb.rotation.set(n % 2 ? .5 : -.12, n % 3 ? .1 : -.25, .1 - .2 * sh); m.position.set(x - 2.05, 0, 1.5); m.leg[0].rotation.z = -.5; m.leg[1].rotation.z = .35; push(m, 1.5); m.body.rotation.z = -.22 - .1 * bump; m.smile(-1); m.head.rotation.z = .1 * Math.sin(g * 9); s.look([-5.4 + g * .15, 4.2, 21.5 - g * .3], [-2.75, 2.7, .8]); s.show(); };
}, '', true);
// ===== S1d: the idea =====
shot3('S1', Q.idea - EARLY, Q.legs - EARLY, () => {
  const s = studio('#12a5a0'), m = K.person(), a = Q.idea - EARLY, b = new THREE.Group(); s.add(m, b); m.rotation.y = -1.15; m.scale.setScalar(1.25); const gm = K.mat('#ffd23a', { emissive: '#ffb21a', emissiveIntensity: .9, roughness: .15 }), bulb = new THREE.Mesh(new THREE.SphereGeometry(.62, 32, 22), gm), nk = new THREE.Mesh(new THREE.CylinderGeometry(.34, .26, .55, 20), K.mat('#c9ced8', { metalness: .6 })); nk.position.y = -.75; b.add(bulb, nk);
  for (let i = 0; i < 9; i++) { const q = -.5 + i / 8 * 4.14, l = new THREE.Mesh(new THREE.CapsuleGeometry(.05, .3, 6, 10), gm); l.position.set(Math.cos(q) * 1.08, Math.sin(q) * 1.08, 0); l.rotation.z = q - Math.PI / 2; b.add(l); }
  return (t) => { const k = pop(t, a + .5, .3), up = t > a + .45; b.scale.setScalar(k); b.position.set(.1, 5.55 + .06 * Math.sin(t * 4), 0); gm.emissiveIntensity = .7 + .4 * Math.sin(t * 9); m.smile(up ? 1 : -1); m.arms[1].rotation.set(up ? -2.55 * back(prog(t, a + .45, .3)) : 0, 0, up ? 0 : 1.9); m.arms[0].rotation.z = .1; m.position.y = .35 * Math.max(0, hit(t, a + .5, .35)); m.head.rotation.z = up ? .15 : -.2; s.look([0, 3.2, 14.6 - (t - a) * .5], [0, 3.05, 0]); s.show(); };
});
// ===== S1e: take off the legs =====
shot3('S1', Q.legs - EARLY, S(1)[1], () => {
  const s = studio('#ff7a1a'), tb = K.table('#a44f1f'), a = Q.legs - EARLY, o0 = Q.off - .12; s.add(tb); tb.scale.setScalar(1.45);
  const to = [[-.95, .06, 1.35], [.15, .06, 1.6], [1.1, .06, 1.3]];
  return (t) => { tb.legs.forEach((l, i) => { const p = ease.inOut(prog(t, o0 + i * .13, .42)), h = l.home; l.position.set(lerp(h.x, to[i][0], p), lerp(h.y, to[i][1], p) + Math.sin(p * Math.PI) * .9, lerp(h.z, to[i][2], p)); l.rotation.set(l.homeR[0] * (1 - p), p * (.12 * (i - 1)), lerp(l.homeR[2], Math.PI / 2, p)); }); const d = clamp((t - o0 - .48) / .26), y = lerp(1.17, .08, d * d) + .16 * Math.abs(Math.sin(clamp((t - o0 - .74) / .3) * Math.PI)); tb.top.position.y = y; tb.rotation.y = .25 + (t - a) * .12; tb.position.y = .12 * hit(t, a + .1, .3); s.look([0, 6.2, 15.6 - (t - a) * .2], [0, 1.0, .3]); s.show(); };
});

// ===== S2a: a small company, flat boxes =====
shot3('S2', S(2)[0], Q.prob - EARLY, () => {
  const s = studio('#2d6bff', { shadow: 12 }), n = 21, c = K.crowd(K.cartonParts(2.9, .36, 1.9), n), a = S(2)[0], r = rng(3), J = Array.from({ length: n }, () => [(r() - .5) * .12, (r() - .5) * .1, (r() - .5) * .09]); s.add(c);
  return (t) => { for (let i = 0; i < n; i++) { const col = i % 3, lv = Math.floor(i / 3), t0 = a - .25 + i * .115, k = clamp((t - t0) / .24), sc = t > t0 ? 1 : .0001; c.put(i, v3.set((col - 1) * 1.15 * (col === 1 ? 0 : 2.65) + J[i][0], .18 + (lv) * .365 + (1 - k * k) * 8, (col === 1 ? 1.1 : -.6) + J[i][1]), eul(0, J[i][2] + (col - 1) * -.12, (1 - k) * .3), sc); } c.done(); const g = t - a; s.look([-2 + g * .3, 5.6, 24 - g * .3], [0, 2.7, 0]); s.show(); };
}, `<g id="k1">${txt(540, 500, 'IKEA', 300, CR)}</g><g id="k2">${txt(540, 640, L.noinv, L.noinvz, AM)}</g>`);
// ===== S2b: mostly air =====
shot3('S2', Q.prob - EARLY, Q.pay - EARLY, () => {
  const s = studio('#0f8f8a', { sunP: [5, 11, 7] }), tb = K.table('#d9702f'), g0 = glassBox(4.3, 2.35, 2.9), ai = air(s, 70, [-1.9, 1.9, .3, 2.2, -1.25, 1.25], .2), a = Q.prob - EARLY; tb.scale.setScalar(1.42); g0.position.y = 1.2; s.add(tb, g0);
  return (t) => { const g = t - a, k = pop(t, Q.legson - .1, .4); s.rotation.y = -.55 + g * .11; g0.scale.setScalar(k); ai(t, prog(t, Q.air - .35, .7)); tb.position.y = .3 * hit(t, a + .05, .35); s.look([0, 5.4, 18.2 - g * .2], [0, 1.7, 0]); s.show(); };
}, `<g id="a1">${txt(540, 560, L.air, L.airz, CR)}</g>`);
// ===== Truck with a glass side =====
const inTruck = (s, o = {}) => { const g = new THREE.Group(), tr0 = K.solid(K.truckParts({ open: true, ...o })); g.add(tr0); s.add(g); const f = new THREE.Mesh(new THREE.BoxGeometry(12, 4.2, .05), new THREE.MeshStandardMaterial({ color: '#dff4ff', transparent: true, opacity: .1, roughness: .05, depthWrite: false })); f.position.set(-1, 3.45, 1.95); g.add(f); return g; };
// ===== S2c: in a truck you pay for the air =====
shot3('S2', Q.pay - EARLY, Q.flat - EARLY, () => {
  const s = road({ shadow: 15 }), g = inTruck(s), tbs = K.crowd(K.tableParts('#d9702f'), 8), a = Q.pay - EARLY; g.add(tbs); const ai = air(g, 130, [-6.6, 4.6, 1.6, 5.3, -1.5, 1.6], .2, 8);
  return (t) => { const k = t - a; s.move(k * 9); g.position.y = .04 * Math.sin(t * 13); for (let i = 0; i < 8; i++) tbs.put(i, v3.set(-5.3 + (i % 4) * 2.95, 1.32 + (i > 3 ? 2.12 : 0) + .02 * Math.sin(t * 15 + i), 0), eul(0, 0, 0), 1.06); tbs.done(); ai(t, prog(t, a + .1, .8)); s.look([-5 + k * .6, 6.4, 39 - k * .4], [.5, 4.9, 0]); s.show(); };
}, `<g id="a2">${txt(540, 420, L.youpay, 130, INK)}${txt(540, 600, L.forair, L.forairz, RED)}</g>`, true);
// ===== S2d: flat boxes stack =====
shot3('S2', Q.flat - EARLY, Q.hate0 - EARLY, () => {
  const s = road({ shadow: 15 }), g = inTruck(s), N = 4 * 10 * 2, c = K.crowd(K.cartonParts(2.85, .4, 1.75), N), a = Q.flat - EARLY, r = rng(8), J = Array.from({ length: N }, () => (r() - .5) * .05); g.add(c);
  return (t) => { const k = t - a; s.move(k * 2.2); for (let i = 0; i < N; i++) { const lv = Math.floor(i / 8), col = i % 4, z = i % 8 > 3 ? -.92 : .92, t0 = a - .1 + i * .017, p = ease.out(clamp((t - t0) / .4)); c.put(i, v3.set(-5.45 + col * 2.95 - (1 - p) * 15, 1.52 + lv * .41, z), eul(0, J[i], 0), p > 0 ? 1 : .0001); } c.done(); s.look([-3 + k * .5, 6.4, 39 - k * .4], [.5, 4.9, 0]); s.show(); };
}, `<g id="b1">${txt(540, 520, L.stack, L.stackz, INK)}</g>`, true);
// ===== S2e: we hate air =====
shot3('S2', Q.hate0 - EARLY, S(2)[1], () => {
  const s = studio('#7a4fe0', { shadow: 11 }), b = K.balloon('#ff3d2e'), a = Q.hate0 - EARLY, P = Q.hate + .42, pin = new THREE.Mesh(new THREE.ConeGeometry(.07, 1.7, 12), K.mat('#eef2f7', { metalness: .85, roughness: .15 })), n = 46, sh = K.crowd([[new THREE.SphereGeometry(.42, 6, 4, 0, .9, .9, .8).translate(-.2, -.2, 0), K.mat('#ff3d2e', { side: THREE.DoubleSide, roughness: .2 })]], n), r = rng(9), D = Array.from({ length: n }, () => [r() * 6.28, Math.acos(2 * r() - 1), 5 + r() * 7, (r() - .5) * 16]); s.add(b, pin, sh); pin.rotation.z = Math.PI / 2;
  return (t) => { const on = t < P, k = t - P, sw = 1.35 * pop(t, a - .1, .4) * (1 + .22 * ease.out(prog(t, a + .2, P - a))); b.visible = on; b.scale.setScalar(sw); b.position.set(-.3 + .06 * Math.sin(t * 3), 3.4 + .08 * Math.sin(t * 2.3), 0); pin.position.set(lerp(6.5, 2.2, ease.inOut(prog(t, P - .75, .75))), 3.4, 0); for (let i = 0; i < n; i++) { const [q, f, v, w] = D[i], d = 1.3 + v * (1 - Math.exp(-Math.max(0, k) * 3.5)) / 3.5; sh.put(i, v3.set(-.3 + Math.sin(f) * Math.cos(q) * d, Math.max(.06, 3.4 + Math.cos(f) * d - 5 * k * k), Math.sin(f) * Math.sin(q) * d), eul(k * w, q + k * w, f), on ? .0001 : 1); } sh.done(); s.look([0, 3.6, 15.4], [0, 3.35, 0]); s.show(); };
}, `<g id="h1">${txt(540, 470, L.hate[0], L.hate[2], CR)}${txt(540, 470 + L.hate[3], L.hate[1], L.hate[3], AM)}</g>`);

// ===== S3a: 2010, a sofa =====
shot3('S3', S(3)[0], Q.box - EARLY, () => {
  const s = studio('#ffb21a', { shadow: 11 }), f = K.sofa(), a = S(3)[0], h = Q.sofa - .3; s.add(f);
  return (t) => { const k = clamp((t - h) / .34), y = (1 - k * k) * 9, sq = 1 - .16 * hit(t, h + .34, .28); f.position.y = y; f.scale.set(1.2 * (2 - sq), 1.2 * sq, 1.2); f.rotation.y = -.5 + (t - a) * .16; f.visible = t > h; s.look([0, 5.4, 22 - (t - a) * .3], [0, 2.7, 0]); s.show(); };
}, `<g id="y0">${txt(540, 640, '2010', 380, INK)}</g>`, true);
// ===== S3b: half the size =====
shot3('S3', Q.box - EARLY, Q.num - EARLY, () => {
  const s = studio('#12a5a0', { shadow: 11 }), a = Q.box - EARLY, ink = '#b87a3a', b1 = K.solid(K.cartonParts(4.8, 2.6, 2.3, ink)), gh = glassBox(4.8, 2.6, 2.3); s.add(b1, gh); gh.position.y = 1.32;
  return (t) => { const p = prog(t, Q.half - .15, .45), k = lerp(1, .5, ease.inOut(p)) - .07 * hit(t, Q.half + .3, .25); b1.scale.set(1, k, 1); b1.position.y = 1.31 * k; gh.visible = p > 0; s.rotation.y = -.55 + (t - a) * .14; const o = .4 * hit(t, a + .02, .35); b1.position.y += o; s.look([0, 6, 20 - (t - a) * .2], [0, 2.1, 0]); s.show(); };
}, `<g id="p1">${txt(540, 610, L.halfn, L.halfz, CR)}</g>`);
// ===== S3c: 7,477 fewer trucks a year =====
shot3('S3', Q.num - EARLY, Q.price - EARLY, () => {
  const s = K.stage({ top: '#0d1550', mid: '#e0567a', low: '#5b3a7a', fog: '#a8527f', fogD: [70, 190], sun: '#ffc79a', sunI: 3, sunP: [-20, 26, 16], shadow: 46, fov: 42 }), G = new THREE.Mesh(new THREE.PlaneGeometry(600, 600), K.mat('#4b3a78', { roughness: .95, envMapIntensity: .25 })); G.rotation.x = -Math.PI / 2; G.receiveShadow = true; s.add(G);
  const cols = ['#ff3d2e', '#ffb21a', '#2d6bff', '#12a5a0'], per = 36, cr = cols.map((c) => { const g = K.crowd(K.truckParts({ cab: c }), per); s.add(g); return g; }), a = Q.num - EARLY, r = rng(23), D = Array.from({ length: per * 4 }, (_, i) => { const row = Math.floor(i / 9), cc = i % 9; return [(cc - 4) * 7.2, 4 - row * 21, r()]; });
  return (t) => { const g = t - a, st = a + .9, sp = Math.max(1.4, Q.price - a - 2); D.forEach(([x, z, o], i) => { const go = st + o * sp, k = Math.max(0, t - go), up = 26 * k * k, sc = k > 0 ? Math.max(.0001, 1 - k / .75) : 1; cr[i % 4].put(i >> 2, v3.set(x, up, z + g * .5), eul(k * .5, -Math.PI / 2, 0), sc); }); cr.forEach((c) => c.done()); s.look([0, 21 - g * .5, 46 - g * .6], [0, 13, 0]); s.show(); };
}, `<text id="n1" x="540" y="560" font-family="Anton" font-size="330" fill="${AM}" text-anchor="middle">0</text>${txt(540, 672, L.trucks, L.trucksz, CR)}`);
// ===== S3d: the price =====
shot3('S3', Q.price - EARLY, S(3)[1], () => {
  const s = studio('#1257d8', { shadow: 11 }), f = K.sofa(), a = Q.price - EARLY, tag = new THREE.Group(), cv = [0, 1].map((i) => { const c = document.createElement('canvas'); c.width = 512; c.height = 300; const x = c.getContext('2d'); x.fillStyle = '#ffb21a'; x.fillRect(0, 0, 512, 300); x.fillStyle = '#1d1206'; x.font = '190px Anton'; x.textAlign = 'center'; x.fillText(['€349', '€299'][i], 262, 222); const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; return tx; });
  const plate = new THREE.Mesh(new K.RoundedBoxGeometry(3.5, 2.05, .12, 3, .06), K.mat('#ffb21a')), face = [0, 1].map((i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(3.3, 1.9), new THREE.MeshBasicMaterial({ map: cv[i], toneMapped: false })); m.position.z = i ? -.065 : .065; m.rotation.y = i ? Math.PI : 0; return m; }); plate.castShadow = true; tag.add(plate, ...face); s.add(f, tag); f.position.set(0, 0, -.6); f.scale.setScalar(1.12); f.rotation.y = -.3;
  return (t) => { const p = ease.inOut(prog(t, Q.pct - .25, .5)); tag.position.set(.1, 5.0 + .05 * Math.sin(t * 3) + .5 * Math.sin(p * Math.PI), .9); tag.rotation.set(0, p * Math.PI, .05 * Math.sin(t * 2.4)); tag.scale.setScalar(1.05 * pop(t, a + .1, .35)); f.rotation.y = -.3 + (t - a) * .1; s.look([0, 5, 21.5 - (t - a) * .3], [0, 3.7, 0]); s.show(); };
}, `<g id="p2">${txt(540, 540, L.pct, 290, CR)}</g>`);

// ===== S4a: the truck on the road =====
shot3('S4', S(4)[0], Q.look - EARLY, () => {
  const s = road({ top: '#5b4fc0', mid: '#ffb07a', low: '#d99a7a', fog: '#ffb98a', sun: '#ffc27a', sunI: 3.4, sunP: [-14, 9, 14], grass: '#a9a04a', hill: '#8f8a4a', tree: '#3f6b4a', tar: '#544f63', shadow: 18 }), g = K.solid(K.truckParts()), a = S(4)[0]; s.add(g);
  return (t) => { const k = t - a; s.move(k * 16); g.position.set(0, .05 * Math.sin(t * 14), 0); s.look([21 - k * 1.3, 4 + k * .3, 32], [1, 4.4, 0]); s.show(); };
});
// ===== S4b: look inside: half of it is air =====
shot3('S4', Q.look - EARLY, Q.small - EARLY, () => {
  const s = studio('#1d2a5c', { fov: 46, shadow: 12, sunP: [-9, 12, 9], amb: 1.3 }), g = K.solid(K.truckParts({ open: true, box: '#e8dcc4' })), roof = new THREE.Mesh(new THREE.BoxGeometry(12.2, .1, 4), K.mat('#e8dcc4', { side: THREE.DoubleSide })), wall = new THREE.Mesh(new THREE.BoxGeometry(12.2, 4.3, .1), K.mat('#e8dcc4')), a = Q.look - EARLY, c = K.crowd(K.cartonParts(1.7, 1.4, 1.5), 7), drs = [-1, 1].map((z) => { const p = new THREE.Group(), m = new THREE.Mesh(new K.RoundedBoxGeometry(.1, 4.2, 1.95, 2, .04), K.mat('#ff3d2e')); m.position.z = -z * .98; m.castShadow = true; p.add(m); p.position.set(-7.12, 3.45, 1.95 * z); s.add(p); return p; }); roof.position.set(-1, 5.6, 0); wall.position.set(-1, 3.45, 1.95); s.add(g, roof, wall, c);
  [[1, 2, .9], [1.2, 2, -.8], [3.6, 2, .8], [3.7, 2, -.9], [3.6, 3.42, .1], [-1.6, 2, -.9], [1.1, 3.42, -.6]].forEach(([x, y, z], i) => c.put(i, v3.set(x, y, z), eul(0, (i % 3 - 1) * .13, 0), 1)); c.done(); const ai = air(s, 90, [-6.4, 4, 1.8, 5.2, -1.6, 1.6], .2, 4), lt = new THREE.PointLight('#fff0d0', 60, 20); lt.position.set(-3, 5, 0); s.add(lt);
  return (t) => { const k = t - a, o = 2.2 * ease.out(prog(t, a + .1, .5)); drs.forEach((d, i) => (d.rotation.y = (i ? -1 : 1) * o)); ai(t, prog(t, a + .4, .7)); s.look([-19.5 + k * 1.5, 4.4, 1.2], [0, 3.6, 0]); s.show(); };
});
// ===== S4c: a smaller box, a better stack =====
shot3('S4', Q.small - EARLY, Q.ask - EARLY, () => {
  const s = studio('#2d6bff', { shadow: 11 }), a = Q.small - EARLY, W = K.mat('#d8a05a', { roughness: .8 }), pal = K.solid([-.9, 0, .9].map((z) => [new THREE.BoxGeometry(3.7, .14, .5).translate(0, .5, z * 1.15), W]).concat([-1.5, 0, 1.5].map((x) => [new THREE.BoxGeometry(.3, .42, 2.7).translate(x, .21, 0), W]))), n = 24, c = K.crowd(K.cartonParts(1, 1, 1), n), r = rng(12), L0 = Array.from({ length: n }, (_, i) => [(i % 3 - 1) * 1.3 + (r() - .5) * .3, .57 + .62 + Math.floor(i / 6) * 1.26, (Math.floor(i / 3) % 2 - .5) * 1.4 + (r() - .5) * .2, (r() - .5) * .8]); s.add(pal, c);
  return (t) => { const m = ease.inOut(prog(t, a + .45, .5)), st = Q.stack; for (let i = 0; i < n; i++) { const x = (i % 3 - 1) * 1.21, z = (Math.floor(i / 3) % 2 - .5) * 1.31, lv = Math.floor(i / 6), p = ease.inOut(prog(t, st - .1 + (i % 6) * .03 + lv * .09, .4)), h = lerp(1.18, .72, m), q = L0[i]; c.put(i, v3.set(lerp(q[0], x, p), lerp(.57 + h / 2 + lv * 1.24, .57 + h / 2 + lv * (h + .01), p) + Math.sin(p * Math.PI) * .25, lerp(q[2], z, p)), eul(0, q[3] * (1 - p), 0), s3.set(lerp(1.12, 1.2, p), h, lerp(1.1, 1.3, p))); } c.done(); s.rotation.y = -.6 + (t - a) * .13; s.look([0, 5.6, 18.6], [0, 2.8, 0]); s.show(); };
});
// ===== S4d: goods or air? =====
shot3('S4', Q.ask - EARLY, S(4)[1], () => {
  const s = studio('#ff3d2e', { sunI: 2.4 }), f = K.table('#ffd9a0'), b = K.balloon('#7fd0ff'), t0 = Q.ask - EARLY; s.add(f, b);
  return (t) => { const j = (q) => Math.max(0, hit(t, q)) * .6; f.position.set(-1.6, .1 + j(Q.goods), 0); f.rotation.y = -.5 + Math.sin(t * 2) * .08; f.scale.setScalar(.98 * pop(t, t0 + .08)); b.position.set(1.75, 2.75 + .1 * Math.sin(t * 2.4) + j(Q.airq), 0); b.scale.setScalar(.95 * pop(t, t0 + .2)); s.look([0, 3.8, 18], [0, 2.6, 0]); s.show(); };
}, `${(() => { let y = 250; return L.ask.map(([h, z]) => { y += z * 1.12; return txt(540, y, h, z, CR); }).join(''); })()}<g id="g1">${txt(286, 1545, L.goods, L.goodsz, CR)}</g><g id="g2">${txt(796, 1545, L.airq, L.goodsz, CR)}</g>`);
// SVG parts that follow the voice
const inn = (id, q, d = .12) => (t) => op($(id), prog(t, q, d));
const FX = [inn('k1', Q.ikea - .05), inn('k2', Q.noinv), inn('a1', Q.air - .1), inn('a2', Q.payw), inn('b1', Q.flat + .1), inn('h1', Q.hate - .05), inn('y0', S(3)[0] + .05), inn('p1', Q.half), inn('p2', Q.pct), inn('g1', Q.goods - .05), inn('g2', Q.airq - .05)];
onSeek((t) => {
  FX.forEach((f) => f(t));
  $('n1').textContent = Math.round(7477 * ease.inOut(prog(t, Q.num - .05, Math.max(1.2, Q.year - Q.num - .2)))).toLocaleString('en-US').replace(',', L.lang === 'az' ? ' ' : ',');
});
const SFX_CUES = { crash: [Q.nofit + .3, Q.nofit + 1.15, Q.hate + .42], pop: [Q.idea + .45, Q.off, Q.off + .13, Q.off + .26, Q.half, Q.pct, Q.goods, Q.airq] };
