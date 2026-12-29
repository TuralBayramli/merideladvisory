// 3D kit for "True stories" videos: toys, sea, ship, containers, globe, beach. Drawn with three.js, no outside models.
// Every update takes the time t, so a frame always looks the same whenever it is drawn.
import * as THREE from '../../../node_modules/three/build/three.module.js';
import { RoundedBoxGeometry } from '../../../node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { mergeGeometries } from '../../../node_modules/three/examples/jsm/utils/BufferGeometryUtils.js';
import TOYS from './toys.js';
import EARTH from './earth.js';
export { THREE, RoundedBoxGeometry };
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const rng = (s = 7) => () => ((s = (s * 16807) % 2147483647) / 2147483647);

export const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('gl'), antialias: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(1080, 1920, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
renderer.toneMapping = THREE.NeutralToneMapping; renderer.toneMappingExposure = .82;

// Reflections: a small studio with soft boxes.
const envScene = new THREE.Scene();
{ const add = (c, i, x, y, z, w, h) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(i), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); envScene.add(m); };
  envScene.add(new THREE.Mesh(new THREE.SphereGeometry(40, 24, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, vertexShader: 'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec3 p;void main(){vec3 c=mix(vec3(.10,.12,.22),vec3(.55,.68,.95),smoothstep(-.2,.9,p.y));gl_FragColor=vec4(c,1.);}' })));
  add('#ffffff', 9, 0, 16, 4, 14, 8); add('#ffd9a0', 6, -16, 6, 6, 6, 14); add('#8fb8ff', 5, 16, 5, -6, 6, 14); }
const pm = new THREE.PMREMGenerator(renderer); export const ENV = pm.fromScene(envScene, .04).texture;

export const mat = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: .32, metalness: 0, envMapIntensity: .8, ...o });
const bytes = (b) => Uint8Array.from(atob(b), (c) => c.charCodeAt(0)).buffer;
const geoCache = {};
export function toyGeo(k) {
  if (geoCache[k]) return geoCache[k]; const m = TOYS[k], g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(Float32Array.from(new Int16Array(bytes(m.p)), (v) => v / 10000), 3));
  g.setAttribute('normal', new THREE.BufferAttribute(Float32Array.from(new Int16Array(bytes(m.n)), (v) => v / 32767), 3));
  g.setIndex(new THREE.BufferAttribute(new Uint32Array(bytes(m.i)), 1)); return (geoCache[k] = g);
}
export const TOY = { duck: '#ffc414', turtle: '#1f7bff', frog: '#35c24a', beaver: '#f0412e' };
const EYE = { duck: [1.0, 1.29, .33, .1], turtle: [1.42, .34, .2, .08], frog: [.76, .95, .42, .12], beaver: [.98, .86, .3, .085] };
export function toy(k = 'duck', cast = true) {
  const g = new THREE.Group(), add = (geo, m) => { const o = new THREE.Mesh(geo, m); o.castShadow = o.receiveShadow = cast; g.add(o); return o; };
  add(toyGeo(k), mat(TOY[k], { roughness: .26 })); if (k === 'duck') add(toyGeo('duckb'), mat('#ff8c0a', { roughness: .3 }));
  const [x, y, z, r] = EYE[k];
  for (const s of [-1, 1]) { const e = add(new THREE.SphereGeometry(r, 20, 14), mat('#120c08', { roughness: .12 })); e.position.set(x, y, z * s); const w = add(new THREE.SphereGeometry(r * .34, 10, 8), new THREE.MeshBasicMaterial({ color: '#fff' })); w.position.set(x + r * .62, y + r * .5, z * s + r * .45 * s); w.castShadow = false; }
  return g;
}
// Many toys at once: one draw per part. set(i, position, quaternion, scale)
export function toyCrowd(k, n, lo = true) {
  const grp = new THREE.Group(), parts = [new THREE.InstancedMesh(toyGeo(k + (lo ? 'Lo' : '')), mat(TOY[k]), n)];
  if (k === 'duck') parts.push(new THREE.InstancedMesh(toyGeo('duckb' + (lo ? 'Lo' : '')), mat('#ff8c0a'), n));
  const [x, y, z, r] = EYE[k], eg = new THREE.BufferGeometry(); { const s = new THREE.SphereGeometry(r, 8, 6), p = s.attributes.position, P = [], I = []; for (const q of [-1, 1]) { const b = P.length / 3; for (let i = 0; i < p.count; i++) P.push(p.getX(i) + x, p.getY(i) + y, p.getZ(i) + z * q); s.index.array.forEach((v) => I.push(v + b)); } eg.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); eg.setIndex(I); eg.computeVertexNormals(); }
  parts.push(new THREE.InstancedMesh(eg, mat('#120c08'), n)); parts.forEach((p) => { p.castShadow = p.receiveShadow = true; p.frustumCulled = false; grp.add(p); });
  const M = new THREE.Matrix4(), S = V(1, 1, 1);
  grp.put = (i, p, q, s) => { M.compose(p, q, S.setScalar(s)); parts.forEach((m) => m.setMatrixAt(i, M)); };
  grp.done = () => parts.forEach((m) => (m.instanceMatrix.needsUpdate = true)); return grp;
}

// ---- Sea ----
const W = [[.42, .10, .035, .9, 0], [.27, -.06, .11, 1.25, 1.3], [.18, .17, -.12, 1.7, 2.1], [.10, .31, .22, 2.3, .4], [.06, -.42, .38, 3.1, 4.2]];
export const seaH = (x, z, t, a = 1) => { let h = 0; for (const [A, kx, kz, w, p] of W) h += A * Math.sin(kx * x + kz * z + w * t + p); return h * a; };
export const seaN = (x, z, t, a = 1, out = V(0, 1, 0)) => { let dx = 0, dz = 0; for (const [A, kx, kz, w, p] of W) { const c = A * Math.cos(kx * x + kz * z + w * t + p); dx += c * kx; dz += c * kz; } return out.set(-dx * a, 1, -dz * a).normalize(); };
export function sea({ size = 220, seg = 150, deep = '#06263f', light = '#0f6f86', foam = '#d9f3f2', amp = 1, foamAt = .62 } = {}) {
  const g = new THREE.PlaneGeometry(size, size, seg, seg); g.rotateX(-Math.PI / 2);
  const u = { uT: { value: 0 }, uA: { value: amp }, uD: { value: new THREE.Color(deep) }, uL: { value: new THREE.Color(light) }, uF: { value: new THREE.Color(foam) }, uFa: { value: foamAt } };
  const m = mat('#fff', { roughness: .16, envMapIntensity: .75 });
  const ws = W.map(([A, kx, kz, w, p]) => `{float q=${kx.toFixed(3)}*wp.x+${kz.toFixed(3)}*wp.y+${w.toFixed(3)}*uT+${p.toFixed(3)};h+=${A.toFixed(3)}*sin(q);d+=${A.toFixed(3)}*cos(q)*vec2(${kx.toFixed(3)},${kz.toFixed(3)});}`).join('');
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\nuniform float uT,uA;varying vec3 vS;void wv(vec2 wp,out float h,out vec2 d){h=0.;d=vec2(0.);${ws}h*=uA;d*=uA;}`)
      .replace('#include <beginnormal_vertex>', 'float hh;vec2 dd;vec4 ww=modelMatrix*vec4(position,1.);wv(ww.xz,hh,dd);vec3 objectNormal=normalize(vec3(-dd.x,1.,-dd.y));vS=vec3(ww.x,hh,ww.z);')
      .replace('#include <begin_vertex>', 'vec3 transformed=vec3(position.x,position.y+hh,position.z);');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nuniform float uT,uA,uFa;uniform vec3 uD,uL,uF;varying vec3 vS;float hs(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}`)
      .replace('#include <color_fragment>', 'float hn=vS.y/max(uA,.2);float nn=ns(vS.xz*1.3+uT*.25)*.6+ns(vS.xz*3.7-uT*.3)*.4;diffuseColor.rgb=mix(uD,uL,smoothstep(-.7,.8,hn));float fo=smoothstep(uFa,uFa+.28,hn+nn*.42-.12);diffuseColor.rgb=mix(diffuseColor.rgb,uF,fo*.85);')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nfloat fd=1./(1.+length(vViewPosition)*.03);vec2 rp=vec2(ns(vS.xz*2.1+vec2(uT*.6,0.))-.5+.5*(ns(vS.xz*5.3-vec2(0.,uT*.9))-.5),ns(vS.zx*2.3-vec2(uT*.5,0.))-.5+.5*(ns(vS.zx*5.1+vec2(uT*.8,3.))-.5));normal=normalize(normal+(viewMatrix*vec4(rp.x,0.,rp.y,0.)).xyz*.34*fd);')
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor=mix(roughnessFactor,.8,fo);');
  };
  const o = new THREE.Mesh(g, m); o.receiveShadow = true; o.at = (t, a) => { u.uT.value = t; if (a !== undefined) u.uA.value = a; }; return o;
}
const Y = V(0, 1, 0), qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), nv = V(0, 1, 0);
// Put an object on the water at x,z, turned by yaw
export function float(o, x, z, t, { a = 1, yaw = 0, sink = 0, tilt = 1 } = {}) { seaN(x, z, t, a, nv); nv.lerp(Y, 1 - tilt).normalize(); qa.setFromUnitVectors(Y, nv); qb.setFromAxisAngle(Y, yaw); o.quaternion.copy(qa).multiply(qb); o.position.set(x, seaH(x, z, t, a) - sink, z); return o; }

// ---- Container: 6 x 2.6 x 2.4, ribbed sides, two doors at +x ----
export function container(color = '#ff3d2e') {
  const g = new THREE.Group(), m = mat(color, { roughness: .45 }), dk = mat(new THREE.Color(color).multiplyScalar(.6), { roughness: .5 }), add = (geo, mm, x, y, z, p = g) => { const o = new THREE.Mesh(geo, mm); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; p.add(o); return o; };
  const wall = (len, h) => { const s = new THREE.Shape(), n = Math.round(len / .4); s.moveTo(-len / 2, 0); for (let i = 0; i < n; i++) { const x = -len / 2 + i * len / n, d = len / n; s.lineTo(x + d * .15, .07); s.lineTo(x + d * .5, .07); s.lineTo(x + d * .65, 0); s.lineTo(x + d, 0); } s.lineTo(len / 2, -.05); s.lineTo(-len / 2, -.05); return new THREE.ExtrudeGeometry(s, { depth: h, bevelEnabled: false }); };
  const w = wall(5.8, 2.4); for (const s of [1, -1]) { const o = add(w, m, 0, 1.2, 1.15 * s); o.rotation.x = Math.PI / 2; if (s < 0) o.rotation.z = Math.PI; }
  const e = wall(2.25, 2.4), b = add(e, m, -2.92, 1.2, 0); b.rotation.set(Math.PI / 2, 0, Math.PI / 2);
  add(new THREE.BoxGeometry(5.9, .08, 2.3), m, 0, 1.24, 0); add(new THREE.BoxGeometry(5.9, .1, 2.3), dk, 0, -1.24, 0);
  for (const y of [-1.24, 1.24]) for (const z of [-1.17, 1.17]) add(new THREE.BoxGeometry(6, .15, .13), dk, 0, y, z);
  for (const x of [-2.95, 2.95]) for (const z of [-1.17, 1.17]) add(new THREE.BoxGeometry(.15, 2.6, .15), dk, x, 0, z);
  for (const y of [-1.24, 1.24]) for (const x of [-2.95, 2.95]) add(new THREE.BoxGeometry(.13, .15, 2.4), dk, x, y, 0);
  g.doors = [1, -1].map((s) => { const p = new THREE.Group(); p.position.set(2.98, 0, 1.13 * s); g.add(p); add(new THREE.BoxGeometry(.08, 2.36, 1.1), m, 0, 0, -.56 * s, p); for (const q of [.35, .8]) add(new THREE.CylinderGeometry(.03, .03, 2.3, 8), mat('#d8d8d8', { metalness: .6 }), .07, 0, -q * s, p); return p; });
  g.open = (k) => g.doors.forEach((d, i) => (d.rotation.y = (i ? -1 : 1) * k)); return g;
}
export const BOXC = ['#ff3d2e', '#ffb21a', '#2d6bff', '#f4ead6', '#12a5a0', '#7a4fe0', '#ff7a1a'];
// ---- Ship, bow to +x, about 60 long ----
export function ship() {
  const g = new THREE.Group(), add = (geo, m, x, y, z) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; g.add(o); return o; };
  const s = new THREE.Shape(); s.moveTo(-29, -4.2); s.lineTo(20, -4.2); s.quadraticCurveTo(29, -3.4, 33, 0); s.quadraticCurveTo(29, 3.4, 20, 4.2); s.lineTo(-29, 4.2); s.quadraticCurveTo(-30.5, 0, -29, -4.2);
  const hull = (d, c, y, k) => { const h = new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: false, curveSegments: 14 }); const p = h.attributes.position; for (let i = 0; i < p.count; i++) { const f = p.getZ(i) / d; p.setX(i, p.getX(i) * (1 - (1 - f) * k * (p.getX(i) > 0 ? .13 : .03))); p.setY(i, p.getY(i) * (1 - (1 - f) * k * .12)); } h.computeVertexNormals(); const o = add(h, mat(c, { roughness: .4 }), 0, y, 0); o.rotation.x = -Math.PI / 2; };
  hull(2.2, '#8a1f17', -2.6, 1.6); hull(3.6, '#1c2b52', -.4, 1); add(new THREE.BoxGeometry(6, 9.5, 7), mat('#f7f1e4'), -22, 7.6, 0); add(new THREE.BoxGeometry(3, 1.8, 10), mat('#f7f1e4'), -21, 12.6, 0); add(new THREE.BoxGeometry(3.05, .7, 9.4), mat('#17264a', { roughness: .1 }), -20.95, 12.8, 0); add(new THREE.CylinderGeometry(.9, 1.1, 5, 16), mat('#ff3d2e'), -25.5, 13, 0);
  const R = rng(5), boxes = [], geo = new RoundedBoxGeometry(5.7, 2.4, 2.2, 1, .06);
  for (let c = 0; c < 6; c++) for (let r = 0; r < 3; r++) { const top = 3 + (R() > .5 ? 1 : 0) - (c === 5 ? 1 : 0); for (let y = 0; y < top; y++) { const o = add(geo, mat(BOXC[Math.floor(R() * 7)], { roughness: .5 }), -14 + c * 6, 4.5 + y * 2.5, (r - 1) * 2.4); boxes.push(o); o.home = o.position.clone(); } }
  g.boxes = boxes; return g;
}
// ---- Globe, radius 1 ----
export const onGlobe = (lat, lon, r = 1) => { const a = lat * Math.PI / 180, b = lon * Math.PI / 180; return V(r * Math.cos(a) * Math.cos(b), r * Math.sin(a), -r * Math.cos(a) * Math.sin(b)); };
export function globe({ water = '#0a3d6b', land = '#e9b45c' } = {}) {
  const w = 3072, h = 1536, c = document.createElement('canvas'), b = document.createElement('canvas'); c.width = b.width = w; c.height = b.height = h;
  const x = c.getContext('2d'), y = b.getContext('2d'); x.fillStyle = water; x.fillRect(0, 0, w, h); y.fillStyle = '#000'; y.fillRect(0, 0, w, h);
  x.strokeStyle = 'rgba(255,255,255,.10)'; x.lineWidth = 2; for (let i = 0; i <= 24; i++) { x.beginPath(); x.moveTo(i * w / 24, 0); x.lineTo(i * w / 24, h); x.stroke(); } for (let i = 1; i < 12; i++) { x.beginPath(); x.moveTo(0, i * h / 12); x.lineTo(w, i * h / 12); x.stroke(); }
  for (const g of [x, y]) { g.beginPath(); for (const sh of [-360, 0, 360]) EARTH.forEach((r) => { let p = null, o = 0, first = 0; r.forEach(([lo, la], i) => { if (p !== null && lo - p > 180) o -= 360; if (p !== null && lo - p < -180) o += 360; p = lo; const X = lo + o + sh; if (!i) first = X; g[i ? 'lineTo' : 'moveTo']((X + 180) / 360 * w, (90 - la) / 180 * h); if (i === r.length - 1 && Math.abs(X - first) > 180) { g.lineTo((X + 180) / 360 * w, h + 9); g.lineTo((first + 180) / 360 * w, h + 9); } }); g.closePath(); }); g.fillStyle = g === x ? land : '#fff'; g.shadowColor = g === y ? '#fff' : 'transparent'; g.shadowBlur = g === y ? 6 : 0; g.fill(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; const d = new THREE.CanvasTexture(b);
  const o = new THREE.Mesh(new THREE.SphereGeometry(1, 128, 96), mat('#fff', { map: t, bumpMap: d, bumpScale: 3, roughness: .62, envMapIntensity: .4 })); o.receiveShadow = true; return o;
}
// ---- Stage: scene, camera, light, sky ----
export function stage({ top = '#1a2f6b', mid = '#4a62a8', low = '#0c1430', fog, fogD = [40, 150], fov = 40, sun = '#fff1d6', sunI = 3.2, sunP = [8, 14, 9], amb = .55, shadow = 14, env = 1 } = {}) {
  if (fog) low = fog; const s = new THREE.Scene(); s.environment = ENV; s.environmentIntensity = env; if (fog) s.fog = new THREE.Fog(fog, ...fogD);
  const sky = new THREE.Mesh(new THREE.SphereGeometry(400, 24, 24), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { a: { value: new THREE.Color(top) }, b: { value: new THREE.Color(mid) }, c: { value: new THREE.Color(low) }, f: { value: 0 } }, vertexShader: 'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform vec3 a,b,c;uniform float f;varying vec3 p;void main(){vec3 k=mix(b,a,smoothstep(0.,.55,p.y));k=mix(c,k,smoothstep(-.02,.03,p.y));gl_FragColor=vec4(k+f*vec3(.75,.8,1.),1.);\n#include <colorspace_fragment>\n}' })); s.add(sky); s.sky = sky.material.uniforms;
  const l = new THREE.DirectionalLight(sun, sunI); l.position.set(...sunP); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); Object.assign(l.shadow.camera, { left: -shadow, right: shadow, top: shadow, bottom: -shadow, near: 1, far: 90 }); l.shadow.bias = -.0006; l.shadow.normalBias = .03; l.shadow.radius = 4; s.add(l, l.target); s.sun = l;
  s.hemi = new THREE.HemisphereLight('#cfe0ff', '#3a2c20', amb); s.add(s.hemi);
  const c = new THREE.PerspectiveCamera(fov, 1080 / 1920, .1, 900); s.cam = c; s.look = (p, q) => { c.position.set(...p); c.lookAt(...q); }; s.show = () => renderer.render(s, c); return s;
}

// ---- Added for the flat pack story: many copies of any parts, a table, a small car, a person, a truck, cartons, a sofa, a balloon ----
const at = (g, x, y, z, rx = 0, ry = 0, rz = 0) => { g = g.clone(); if (rx) g.rotateX(rx); if (rz) g.rotateZ(rz); if (ry) g.rotateY(ry); return g.translate(x, y, z); };
const rbox = (w, h, d, r = .08) => new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.01, h / 2.01, d / 2.01));
export const solid = (parts) => { const g = new THREE.Group(); parts.forEach(([geo, m]) => { const o = new THREE.Mesh(geo, m); o.castShadow = o.receiveShadow = !m.transparent; g.add(o); }); return g; };
// parts: [[geometry, material], ...]; put(i, position, quaternion, scale)
export function crowd(parts, n) {
  const grp = new THREE.Group(), ms = parts.map(([g, m]) => { const o = new THREE.InstancedMesh(g, m, n); o.castShadow = o.receiveShadow = !m.transparent; o.frustumCulled = false; grp.add(o); return o; }), M = new THREE.Matrix4(), S = V(1, 1, 1);
  grp.put = (i, p, q, s) => { if (typeof s === 'number') S.setScalar(s); else S.copy(s); M.compose(p, q, S); ms.forEach((m) => m.setMatrixAt(i, M)); };
  grp.done = () => ms.forEach((m) => (m.instanceMatrix.needsUpdate = true)); return grp;
}
// Low table with a leaf-shaped top, 2.6 x 1.6, feet at y = 0, top at y = 1.25; legs are separate so they can come off
const leaf = () => { const s = new THREE.Shape(); s.moveTo(-1.3, 0); s.bezierCurveTo(-1.3, .75, -.55, .88, .05, .8); s.bezierCurveTo(.75, .7, 1.1, .4, 1.32, 0); s.bezierCurveTo(1.1, -.42, .75, -.72, .05, -.8); s.bezierCurveTo(-.55, -.88, -1.3, -.75, -1.3, 0); return s; };
export const LEGS = [[-.75, .42], [-.75, -.42], [.72, 0]];
const topGeo = () => new THREE.ExtrudeGeometry(leaf(), { depth: .07, bevelEnabled: true, bevelSize: .035, bevelThickness: .035, bevelSegments: 3, curveSegments: 20 }).rotateX(-Math.PI / 2);
const legGeo = () => new THREE.CylinderGeometry(.075, .045, 1.15, 14);
export const WOOD = '#b5612a';
export function tableParts(c = WOOD) { const m = mat(c, { roughness: .38 }), d = mat('#4a2412', { roughness: .4 }); return [[topGeo().translate(0, 1.17, 0), m], ...LEGS.map(([x, z]) => [at(legGeo(), x * 1.09, .585, z * 1.12, z * -.22, 0, x > 0 ? .13 : -.13), d])]; }
export function table(c = WOOD) {
  const g = new THREE.Group(), p = tableParts(c); g.top = new THREE.Mesh(p[0][0].clone().translate(0, -1.17, 0), p[0][1]); g.top.position.y = 1.17; g.add(g.top);
  g.legs = LEGS.map(([x, z]) => { const o = new THREE.Mesh(legGeo(), p[1][1]); o.home = V(x * 1.09, .585, z * 1.12); o.homeR = [z * -.22, 0, x > 0 ? .13 : -.13]; o.position.copy(o.home); o.rotation.set(...o.homeR); g.add(o); return o; });
  g.children.forEach((o) => (o.castShadow = o.receiveShadow = true)); return g;
}
// Small round car, front to +x, about 5.4 long; lid = the boot door at the back
export function car(c = '#19b5a5') {
  const g = new THREE.Group(), paint = mat(c, { roughness: .2, envMapIntensity: 1.1 }), cream = mat('#fff1d8', { roughness: .25 }), chrome = mat('#dfe5ea', { metalness: .8, roughness: .2 }), dark = mat('#141821', { roughness: .25 }), glass = mat('#20344f', { roughness: .08, envMapIntensity: 1.5 });
  const add = (geo, m, x, y, z, p = g) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; p.add(o); return o; };
  const ex = (pts, w, b) => { const s = new THREE.Shape(); s.moveTo(...pts[0]); pts.slice(1).forEach((q) => (q.length === 2 ? s.lineTo(...q) : s.bezierCurveTo(...q))); return new THREE.ExtrudeGeometry(s, { depth: w - 2 * b, bevelEnabled: true, bevelSize: b, bevelThickness: b, bevelSegments: 5, curveSegments: 16 }).translate(0, 0, -(w - 2 * b) / 2); };
  add(ex([[-2.4, .55], [-2.4, 1.35], [-2.3, 1.5, -2.1, 1.5, -1.9, 1.5], [1.2, 1.5], [1.9, 1.5, 2.4, 1.25, 2.45, .95], [2.45, .55]], 2.3, .2), paint, 0, 0, 0);
  add(ex([[-1.85, 1.5], [-1.85, 2.2], [-1.8, 2.5, -1.6, 2.6, -1.2, 2.62], [-.1, 2.62], [.4, 2.6, .6, 2.4, 1.05, 1.5]], 1.95, .16), cream, 0, 0, 0);
  add(ex([[-1.45, 1.72], [-1.45, 2.32], [-1.35, 2.42, -1.3, 2.42, -1.2, 2.42], [-.62, 2.42], [-.62, 1.72]], 2.02, .05), glass, 0, 0, 0); add(ex([[-.42, 1.72], [-.42, 2.42], [-.1, 2.42], [.2, 2.4, .35, 2.2, .62, 1.72]], 2.02, .05), glass, 0, 0, 0);
  const ws = add(rbox(.06, .92, 1.6, .03), glass, .98, 2.12, 0); ws.rotation.z = .5;
  g.wheels = [[-1.5, 1], [-1.5, -1], [1.5, 1], [1.5, -1]].map(([x, z]) => { const w = new THREE.Group(); w.position.set(x, .55, z); g.add(w); add(new THREE.TorusGeometry(.4, .16, 12, 28), dark, 0, 0, 0, w); const h = add(new THREE.CylinderGeometry(.33, .33, .14, 24), chrome, 0, 0, 0, w); h.rotation.x = Math.PI / 2; const f = add(new THREE.SphereGeometry(.72, 24, 14, 0, 6.2832, 0, Math.PI / 2), paint, x, .62, z * .9); f.scale.set(1.1, .95, .5); return w; });
  for (const z of [-.72, .72]) { const l = add(new THREE.SphereGeometry(.24, 20, 14), mat('#fff6cf', { emissive: '#ffdf8a', emissiveIntensity: .5 }), 2.5, 1.2, z); l.scale.x = .6; add(new THREE.TorusGeometry(.24, .04, 8, 24), chrome, 2.52, 1.2, z).rotation.y = Math.PI / 2; add(new THREE.SphereGeometry(.13, 14, 10), mat('#ff3d2e'), -2.62, 1.1, z * 1.2); }
  for (const x of [-2.72, 2.75]) add(rbox(.16, .18, 2.3, .08), chrome, x, .62, 0);
  add(rbox(.1, .95, 1.5, .05), dark, -2.58, 1.12, 0); add(rbox(.8, .06, 1.5, .03), dark, -1.9, 1.62, 0);
  g.lid = new THREE.Group(); g.lid.position.set(-1.95, 2.45, 0); g.add(g.lid); add(rbox(.1, 1.35, 1.7, .05), paint, -.05, -.65, 0, g.lid); g.lid.rotation.z = -2.0; return g;
}
// A person, about 3 tall, facing +x. arms[i].rotation.z: 0 hangs down, 1.57 points forward
export function person({ top = '#ff7a1a', legs = '#22335f', skin = '#f3bd92', hair = '#6b3a1d' } = {}) {
  const g = new THREE.Group(), add = (geo, m, x, y, z, p = g) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; p.add(o); return o; }, cap = (r, l) => new THREE.CapsuleGeometry(r, l, 8, 18), sk = mat(skin, { roughness: .5 }), tm = mat(top, { roughness: .6 }), hm = mat(hair, { roughness: .6 }), ink = mat('#1a1210', { roughness: .15 });
  g.leg = [-1, 1].map((s) => { const p = new THREE.Group(); p.position.set(0, 1.15, .2 * s); g.add(p); add(cap(.17, .75), mat(legs, { roughness: .6 }), 0, -.5, 0, p); const sh = add(new THREE.SphereGeometry(.2, 16, 12), ink, .09, -1.02, 0, p); sh.scale.set(1.35, .62, .85); return p; });
  g.body = new THREE.Group(); g.body.position.y = 1.15; g.add(g.body); add(cap(.38, .55), tm, 0, .45, 0, g.body).scale.set(.85, 1, 1);
  g.arms = [-1, 1].map((s) => { const p = new THREE.Group(); p.position.set(0, .85, .44 * s); g.body.add(p); add(cap(.12, .6), tm, 0, -.36, 0, p); add(new THREE.SphereGeometry(.145, 14, 10), sk, 0, -.8, 0, p); return p; });
  g.head = new THREE.Group(); g.head.position.y = 1.5; g.body.add(g.head); add(new THREE.SphereGeometry(.42, 28, 20), sk, 0, 0, 0, g.head); const h = add(new THREE.SphereGeometry(.45, 28, 16, 0, 6.2832, 0, 1.45), hm, -.05, .04, 0, g.head); h.rotation.z = .42; add(new THREE.SphereGeometry(.08, 12, 10), sk, .43, -.04, 0, g.head);
  for (const s of [-1, 1]) { add(new THREE.SphereGeometry(.055, 12, 10), ink, .385, .08, .15 * s, g.head); add(rbox(.04, .035, .16, .015), hm, .4, .2, .16 * s, g.head); }
  g.mouth = add(new THREE.TorusGeometry(.1, .022, 8, 18, Math.PI), ink, .385, -.14, 0, g.head); g.mouth.rotation.set(0, Math.PI / 2, 0); g.smile = (k) => { g.mouth.rotation.x = k > 0 ? Math.PI : 0; g.mouth.position.y = k > 0 ? -.13 : -.2; }; g.smile(1); return g;
}
// Truck, front to +x: trailer inside x -7..5, y 1.3..5.5, z -1.9..1.9. open: the near side and roof are glass
export function truckParts({ cab = '#ff3d2e', box = '#fff3dc', open = false } = {}) {
  const cm = mat(cab, { roughness: .22 }), bm = mat(box, { roughness: .5 }), dk = mat('#1b2030', { roughness: .5 }), gl = mat('#17263f', { roughness: .08 }), wh = mat('#c9ced8', { metalness: .5 }), P = [[at(rbox(12.2, .3, 4, .06), -1, 1.15, 0), dk], [at(rbox(2.6, 3, 3.6, .35), 6.9, 2.5, 0), cm], [at(rbox(2.9, .7, 3.7, .15), 6.95, 1.05, 0), dk], [at(rbox(.12, 1.1, 3.1, .05), 8.2, 3.05, 0), gl], [at(rbox(1.1, 1, 3.66, .05), 7.2, 3.05, 0), gl], [at(rbox(1.8, .8, 3.2, .3), 6.5, 4.3, 0), cm]];
  if (open) P.push([at(rbox(12.2, 4.3, .12, .04), -1, 3.45, -1.95), bm], [at(rbox(.12, 4.3, 4, .04), 5.05, 3.45, 0), bm], ...[[-7.05, 1.95], [5.05, 1.95], [-7.05, -1.95]].map(([x, z]) => [at(rbox(.16, 4.4, .16, .04), x, 3.45, z), cm]), [at(rbox(12.2, .16, .16, .04), -1, 5.6, 1.95), cm], [at(rbox(12.2, .16, .16, .04), -1, 5.6, -1.95), cm], [at(rbox(.16, .16, 4, .04), -7.05, 5.6, 0), cm]);
  else P.push([at(rbox(12.2, 4.3, 4, .12), -1, 3.45, 0), bm]);
  for (const x of [-5.6, -4, -2.4, 6.9]) for (const z of [-1.6, 1.6]) P.push([at(new THREE.CylinderGeometry(.72, .72, .55, 24), x, .72, z, Math.PI / 2), dk], [at(new THREE.CylinderGeometry(.36, .36, .6, 18), x, .72, z, Math.PI / 2), wh]);
  return P;
}
// A flat carton w x h x d with a strip of tape
export const cartonParts = (w = 2.8, h = .34, d = 1.8, c = '#c98f4e') => [[rbox(w, h, d, .03), mat(c, { roughness: .75 })], [rbox(w + .012, h + .012, .2, .02), mat('#ecd2a0', { roughness: .4 })]];
export function sofa(c = '#ff5a4a') { const m = mat(c, { roughness: .75, envMapIntensity: .4 }), l = mat(new THREE.Color(c).lerp(new THREE.Color('#fff'), .16), { roughness: .8, envMapIntensity: .4 }); return solid([[at(rbox(4.6, .75, 1.9, .16), 0, .6, 0), m], [at(rbox(4.4, 1.5, .6, .26), 0, 1.35, -.78), m], ...[-1, 1].map((s) => [at(rbox(.62, 1.35, 2, .28), 2.25 * s, .95, 0), m]), ...[-1, 1].map((s) => [at(rbox(1.92, .42, 1.45, .18), .97 * s, 1.12, .18), l]), ...[-1, 1].map((s) => [at(rbox(1.86, 1.05, .42, .2), .96 * s, 1.75, -.38, -.18), l]), ...[[-2, .7], [2, .7], [-2, -.7], [2, -.7]].map(([x, z]) => [at(new THREE.CylinderGeometry(.09, .07, .3, 12), x, .12, z), mat('#4a2412')])]); }
export function balloon(c = '#ff3d2e') { const p = []; for (let i = 0; i <= 28; i++) { const a = i / 28 * Math.PI, r = Math.sin(a) * (1 - .16 * (1 - Math.cos(a)) * .5); p.push(new THREE.Vector2(Math.max(.0001, r), Math.cos(a) * 1.18)); } const g = solid([[new THREE.LatheGeometry(p.reverse(), 48), mat(c, { roughness: .12, envMapIntensity: 1.3, side: THREE.DoubleSide })], [at(new THREE.ConeGeometry(.12, .18, 14), 0, -1.24, 0), mat(c)], [at(new THREE.CylinderGeometry(.012, .012, 2.6, 6), 0, -2.6, 0), mat('#fff3dc')]]); return g; }

// ---- Added for the fries story: a pack of fries, a cargo plane, a small shop, a harbour crane, coins ----
// Our own striped pack, not a real brand's. Base at y = 0, about 2.2 wide and 4 tall
export function friesParts({ c = '#2d6bff', n = 30, seed = 4, full = true } = {}) {
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 64; const x = cv.getContext('2d'); x.fillStyle = '#fff3dc'; x.fillRect(0, 0, 256, 64); x.fillStyle = c; for (let i = 0; i < 5; i++) x.fillRect(i * 56, 0, 32, 64);
  const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 4;
  const taper = (g, h) => { const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const f = clampK(p.getY(i) / h), a = p.getX(i) / 1.1; p.setX(i, p.getX(i) * (.7 + .3 * f)); p.setZ(i, p.getZ(i) * (.72 + .28 * f)); if (f > .9 && p.getZ(i) > 0) p.setY(i, p.getY(i) - .42 * (1 - a * a)); } g.computeVertexNormals(); return g; };
  const pack = taper(new THREE.BoxGeometry(2.2, 2.3, 1, 20, 8, 1).translate(0, 1.15, 0), 2.3), s = new THREE.Shape(); s.moveTo(-.77, .02); s.lineTo(-1.1, 2.3); s.quadraticCurveTo(0, 3.35, 1.1, 2.3); s.lineTo(.77, .02);
  const back = new THREE.ExtrudeGeometry(s, { depth: .05, bevelEnabled: false, curveSegments: 20 }).translate(0, 0, -.55), P = [[pack, [0, 1, 2, 3, 4, 5].map((i) => (i === 2 ? mat('#33100a', { roughness: .9, envMapIntensity: .1 }) : mat('#fff', { map: tx, roughness: .5 })))], [back, mat(c, { roughness: .5 })]];
  if (full) { const r = rng(seed), G = []; for (let i = 0; i < n; i++) { const u = (i % 8) / 7 - .5, w = Math.floor(i / 8) / 3.4 - .42, h = 2.1 + r() * 1.1; const g = new RoundedBoxGeometry(.21, h, .21, 1, .03); g.rotateZ(-u * .42 + (r() - .5) * .16); g.rotateX((r() - .5) * .08 + w * .1); g.translate(u * 1.85, 1.2 + h / 2 + (.5 - Math.abs(u)) * .55 - w * .3, w * .55); G.push(g); } P.push([mergeGeometries(G), mat('#ffc62e', { roughness: .55, envMapIntensity: .5 })]); }
  return P;
}
const clampK = (v) => Math.max(0, Math.min(1, v));
// Cargo plane, nose to +x, about 15 long, wings 15 wide, middle of the body at y = 0
export function plane(c = '#ff3d2e') {
  const w = mat('#fff6e8', { roughness: .22 }), m = mat(c, { roughness: .25 }), dk = mat('#17263f', { roughness: .1 }), gr = mat('#c9d2de', { roughness: .3, metalness: .3 }), wing = (pts, d) => { const s = new THREE.Shape(); s.moveTo(...pts[0]); pts.slice(1).forEach((p) => s.lineTo(...p)); return new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: true, bevelSize: .05, bevelThickness: .05, bevelSegments: 2 }); };
  const prof = [[0, -7.4], [.25, -7.3], [.55, -6], [.95, -3.6], [1.1, -2], [1.1, 4.4], [1.02, 5.6], [.8, 6.5], [.45, 7.1], [0, 7.35]].map(([r, y]) => new THREE.Vector2(r, y)), body = new THREE.LatheGeometry(new THREE.SplineCurve(prof).getPoints(60).map((p) => new THREE.Vector2(Math.max(0, p.x), p.y)), 40).rotateZ(-Math.PI / 2), P = [[body, w]];
  const W = wing([[1.9, 0], [-.6, 7.4], [-1.6, 7.4], [-1.5, 0]], .12).rotateX(-Math.PI / 2); P.push([W.clone().translate(0, -.45, -.6), gr], [wing([[1.9, 0], [-.6, -7.4], [-1.6, -7.4], [-1.5, 0]], .12).rotateX(-Math.PI / 2).translate(0, -.45, .6), gr]);
  P.push([wing([[-5.2, .5], [-6.6, 3.3], [-7.5, 3.3], [-7, .4]], .14).translate(0, 0, -.07), m]); for (const s of [1, -1]) P.push([wing([[-5.6, 0], [-6.8, 2.8 * s], [-7.4, 2.8 * s], [-7, 0]], .08).rotateX(-Math.PI / 2).translate(0, .25, 0), m]);
  for (const [x, z] of [[1.1, 2.6], [.1, 4.9], [1.1, -2.6], [.1, -4.9]]) { P.push([new THREE.CylinderGeometry(.42, .34, 1.5, 24).rotateZ(-Math.PI / 2).translate(x, -.95, z), m], [new THREE.CylinderGeometry(.33, .33, .06, 24).rotateZ(-Math.PI / 2).translate(x + .75, -.95, z), dk]); }
  P.push([new RoundedBoxGeometry(.5, .32, 1.25, 2, .08).rotateZ(-.45).translate(6.35, .52, 0), dk], [new THREE.CylinderGeometry(1.115, 1.115, 6.6, 40, 1, true, -.12, .24).rotateZ(-Math.PI / 2).translate(1, 0, 0), m]);
  return solid(P);
}
// Small shop, front to +z, 4 wide; the window has its own material so it can go dark
export function shopParts(c = '#ff3d2e') { const lit = mat('#ffe9a8', { emissive: '#ffc85a', emissiveIntensity: .9 }); return [[new RoundedBoxGeometry(4, 2.4, 3, 2, .08).translate(0, 1.2, 0), mat('#fff3dc', { roughness: .6 })], [new RoundedBoxGeometry(4.4, .7, 3.4, 2, .1).translate(0, 2.6, 0), mat(c, { roughness: .4 })], [new THREE.BoxGeometry(2.2, 1.2, .06).translate(-.6, 1.25, 1.52), lit], [new THREE.BoxGeometry(.85, 1.6, .06).translate(1.3, .8, 1.52), lit]]; }
// Harbour crane, about 26 tall, its arm out to +z over the water
export function crane(c = '#ffb21a') { const m = mat(c, { roughness: .4 }), d = mat('#33405e'), b = (w, h, e, x, y, z, rx = 0) => [new THREE.BoxGeometry(w, h, e).rotateX(rx).translate(x, y, z), m], P = []; for (const x of [-4, 4]) { for (const z of [-5, 5]) P.push(b(.9, 18, .9, x, 9, z)); P.push(b(.7, .8, 10, x, 6, 0), b(.7, .8, 40, x * .45, 18.4, 8), b(.6, 8, .6, x * .5, 22, 0), b(.35, .35, 25, x * .45, 22.2, 12.4, .3)); } P.push(b(8.6, .9, .9, 0, 17.6, -5), b(8.6, .9, .9, 0, 17.6, 5), b(8.6, .8, .8, 0, 6, 5), [new THREE.BoxGeometry(4, 3, 5).translate(0, 20.4, -7), d], [new THREE.BoxGeometry(2, 2, 2).translate(0, 17, 12), d]); return solid(P); }
export const coinParts = () => { const g = mat('#ffb91f', { metalness: .55, roughness: .28, envMapIntensity: 1.3 }); return [[new THREE.CylinderGeometry(1, 1, .24, 48), g], [new THREE.TorusGeometry(.8, .045, 8, 40).rotateX(Math.PI / 2).translate(0, .12, 0), g]]; };
