// SveBlush 3D-motor för exempelsidor: ett objekt per bransch, dra, scroll och tomgång.
import * as THREE from 'three';
import { RoomEnvironment } from './RoomEnvironment.js';

const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const lerp = (a, b, t) => a + (b - a) * t;

function bun(c) {
  const g = new THREE.Group();
  class Spiral extends THREE.Curve {
    getPoint(t, o = new THREE.Vector3()) {
      const a = t * Math.PI * 2 * 2.6, r = 0.12 + t * 1.0;
      return o.set(Math.cos(a) * r, 0.42 * (1 - t) * (1 - t) + 0.05, Math.sin(a) * r);
    }
  }
  const curve = new Spiral();
  const dough = new THREE.MeshPhysicalMaterial({ color: c.a, roughness: 0.48, clearcoat: 0.7, clearcoatRoughness: 0.28, sheen: 0.6, sheenColor: new THREE.Color(c.b) });
  const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 520, 0.27, 28, false), dough);
  tube.scale.set(1, 0.78, 1); g.add(tube);
  const cap = new THREE.Mesh(new THREE.SphereGeometry(0.27, 24, 16), dough); cap.position.copy(curve.getPoint(1)); cap.scale.set(1, .78, 1); g.add(cap);
  class Groove extends THREE.Curve {
    getPoint(t, o = new THREE.Vector3()) {
      const tt = 0.06 + t * 0.9, a = tt * Math.PI * 2 * 2.6, r = 0.12 + tt * 1.0 - 0.19;
      return o.set(Math.cos(a) * r, (0.42 * (1 - tt) * (1 - tt) + 0.05) * .78 + 0.13, Math.sin(a) * r);
    }
  }
  const fill = new THREE.Mesh(new THREE.TubeGeometry(new Groove(), 420, 0.1, 14, false), new THREE.MeshPhysicalMaterial({ color: c.f || 0x6b3414, roughness: 0.45, clearcoat: 0.9, clearcoatRoughness: 0.2 }));
  g.add(fill);
  const sugar = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.038, 0), new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.25, clearcoat: 1 }), 170);
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3();
  for (let i = 0; i < 170; i++) {
    const t = Math.random() * 0.97, p = curve.getPoint(t);
    p.x += (Math.random() - .5) * .22; p.z += (Math.random() - .5) * .22; p.y = p.y * .78 + .2;
    q.setFromEuler(new THREE.Euler(Math.random() * 3, Math.random() * 3, 0)); const k = .7 + Math.random() * .8; s.set(k, k, k);
    sugar.setMatrixAt(i, m.compose(p, q, s));
  }
  g.add(sugar);
  g.rotation.x = 0.55;
  return { g, tick() {} };
}

function wheel(c) {
  const g = new THREE.Group(), spin = new THREE.Group(); g.add(spin);
  const rubber = new THREE.MeshPhysicalMaterial({ color: 0x15171b, roughness: 0.82 });
  spin.add(new THREE.Mesh(new THREE.TorusGeometry(1.15, 0.38, 48, 180), rubber));
  const tread = new THREE.InstancedMesh(new THREE.BoxGeometry(0.12, 0.08, 0.62), rubber, 72);
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), one = new THREE.Vector3(1, 1, 1);
  for (let i = 0; i < 72; i++) { const a = i / 72 * Math.PI * 2; q.setFromAxisAngle(new THREE.Vector3(0, 0, 1), a); tread.setMatrixAt(i, m.compose(new THREE.Vector3(Math.cos(a) * 1.5, Math.sin(a) * 1.5, 0), q, one)); }
  spin.add(tread);
  const metal = new THREE.MeshPhysicalMaterial({ color: 0xd9e1ea, metalness: 1, roughness: 0.18, clearcoat: 1 });
  const rim = new THREE.Mesh(new THREE.CylinderGeometry(0.8, 0.8, 0.3, 72, 1, true), metal); rim.rotation.x = Math.PI / 2; spin.add(rim);
  const lip = new THREE.Mesh(new THREE.TorusGeometry(0.8, 0.045, 16, 96), metal); lip.position.z = 0.16; spin.add(lip);
  const dark = new THREE.MeshPhysicalMaterial({ color: 0x1c232c, metalness: 0.6, roughness: 0.4 });
  dark.side = THREE.DoubleSide;
  const dish = new THREE.Mesh(new THREE.CircleGeometry(0.79, 64), dark); dish.position.z = -0.14; spin.add(dish);
  const discM = new THREE.MeshPhysicalMaterial({ color: 0x8a939e, metalness: 0.9, roughness: 0.35 });
  const disc = new THREE.Mesh(new THREE.CylinderGeometry(0.66, 0.66, 0.05, 72), discM); disc.rotation.x = Math.PI / 2; disc.position.z = -0.06; g.add(disc);
  const wall = new THREE.MeshPhysicalMaterial({ color: 0x23262c, roughness: 0.6 });
  [1.0, 1.32].forEach(r => { const ring = new THREE.Mesh(new THREE.TorusGeometry(r, 0.012, 8, 160), wall); ring.position.z = 0.33; spin.add(ring); });
  const nutM = new THREE.MeshPhysicalMaterial({ color: 0xbfc8d2, metalness: 1, roughness: 0.25 });
  for (let i = 0; i < 5; i++) { const a = (i + .5) / 5 * Math.PI * 2, n = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.045, 0.1, 6), nutM); n.rotation.x = Math.PI / 2; n.position.set(Math.sin(a) * 0.25, Math.cos(a) * 0.25, 0.2); spin.add(n); }
  for (let i = 0; i < 5; i++) {
    const a = i / 5 * Math.PI * 2, sp = new THREE.Mesh(new THREE.BoxGeometry(0.15, 0.68, 0.1), metal);
    sp.position.set(Math.sin(a) * 0.43, Math.cos(a) * 0.43, 0.08); sp.rotation.z = -a; spin.add(sp);
  }
  const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.22, 0.2, 40), metal); hub.rotation.x = Math.PI / 2; hub.position.z = 0.12; spin.add(hub);
  const calM = new THREE.MeshPhysicalMaterial({ color: c.cal || c.acc, roughness: 0.28, clearcoat: 1 });
  const cal = new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.7, 0.16, 32, 1, false, 0, 0.75), calM);
  const inner = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.161, 32, 1, false, 0, 0.75), dark);
  const calG = new THREE.Group(); calG.add(cal); calG.add(inner); calG.rotation.x = Math.PI / 2; calG.rotation.y = 0.5; calG.position.z = 0.02; g.add(calG);
  return { g, tick(t, v) { spin.rotation.z -= 0.004 + v * 0.02; } };
}

function silk(c) {
  const g = new THREE.Group(), ribbons = [];
  (Array.from({ length: 9 }, (_, i) => [[c.a, c.b, c.c || 0xffffff][i % 3], i * 0.42, 0.2 + (i % 2) * 0.06])).forEach(([col, ph, w], i) => {
    const geo = new THREE.PlaneGeometry(4.2, w, 200, 4);
    const mat = new THREE.MeshPhysicalMaterial({ color: col, roughness: 0.32, sheen: 1, sheenColor: new THREE.Color(0xffffff), sheenRoughness: 0.4, iridescence: 0.5, side: THREE.DoubleSide, clearcoat: 0.5 });
    const mesh = new THREE.Mesh(geo, mat); mesh.position.y = (4 - i) * 0.17; mesh.position.z = Math.sin(i * 1.7) * 0.12;
    mesh.userData = { base: geo.attributes.position.array.slice(), ph }; g.add(mesh); ribbons.push(mesh);
  });
  g.rotation.z = -0.3; g.scale.setScalar(0.9);
  return { g, tick(t) {
    for (const r of ribbons) {
      const p = r.geometry.attributes.position, b = r.userData.base, ph = r.userData.ph;
      for (let i = 0; i < p.count; i++) {
        const x = b[i * 3], y = b[i * 3 + 1];
        p.array[i * 3 + 1] = y + Math.sin(x * 1.3 + t * 1.1 + ph * .35) * 0.34 + Math.sin(x * 2.6 + t * .7 + ph) * 0.05;
        p.array[i * 3 + 2] = Math.sin(x * 1.6 + t * 1.3 + ph * .5) * 0.3 + y * Math.sin(x * 2 + t + ph) * 0.9;
      }
      p.needsUpdate = true; r.geometry.computeVertexNormals();
    }
  } };
}

const KINDS = { bun, wheel, silk };

export function mount(canvas, kind, c, o = {}) {
  let r;
  try { r = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' }); }
  catch (e) { canvas.style.display = 'none'; return null; }
  r.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = c.exp || 1.05;
  const scene = new THREE.Scene(), pm = new THREE.PMREMGenerator(r);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
  const key = new THREE.DirectionalLight(c.key || 0xffffff, 2.2); key.position.set(3, 4, 5); scene.add(key);
  const rim = new THREE.DirectionalLight(c.rim || 0xffffff, 2.5); rim.position.set(-4, 2, -3); scene.add(rim);
  const cam = new THREE.PerspectiveCamera(32, 1, 0.1, 50); cam.position.set(0, 0.2, o.dist || 6.2);
  const obj = KINDS[kind](c); scene.add(obj.g);
  const S = { rx: 0, ry: o.y0 || 0, tx: 0, ty: o.y0 || 0, drag: null, vis: true, t: 0, hx: 0, hy: 0, vy: 0, last: 0 };
  const size = () => { const w = canvas.clientWidth, h = canvas.clientHeight; if (!w || !h) return; r.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); };
  new ResizeObserver(size).observe(canvas); size();
  new IntersectionObserver(e => { S.vis = e[0].isIntersecting; }).observe(canvas);
  canvas.addEventListener('pointerdown', e => { S.drag = { x: e.clientX, y: e.clientY, ty: S.ty, tx: S.tx }; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', e => {
    if (S.drag) { S.ty = S.drag.ty + (e.clientX - S.drag.x) * 0.012; S.tx = Math.max(-.6, Math.min(.6, S.drag.tx + (e.clientY - S.drag.y) * 0.006)); }
    else { const b = canvas.getBoundingClientRect(); S.hx = (e.clientX - b.left) / b.width - .5; S.hy = (e.clientY - b.top) / b.height - .5; }
  });
  canvas.addEventListener('pointerup', () => { S.drag = null; });
  canvas.addEventListener('pointercancel', () => { S.drag = null; });
  canvas.addEventListener('pointerleave', () => { S.hx = S.hy = 0; });
  let lastY = scrollY;
  (function f(now) {
    requestAnimationFrame(f);
    if (!S.vis) return;
    S.t += 1 / 60;
    const p = o.progress ? o.progress() : 0;
    const v = Math.min(1, Math.abs(scrollY - lastY) / 40); lastY = scrollY;
    if (!S.drag && !RM) S.ty += o.auto ?? 0.004;
    S.rx = lerp(S.rx, S.tx + S.hy * 0.3 + p * (o.tilt || 0.6), 0.08);
    S.ry = lerp(S.ry, S.ty + S.hx * 0.5 + p * Math.PI * (o.turns || 2), 0.08);
    obj.g.rotation.y = S.ry; obj.g.rotation.x = (obj.g.userData.bx ??= obj.g.rotation.x) + S.rx;
    obj.g.position.y = RM ? 0 : Math.sin(S.t * 1.2) * 0.06;
    const sc = (o.scale ? o.scale(p) : 1) * (obj.g.userData.bs ??= obj.g.scale.x); obj.g.scale.setScalar(sc);
    obj.tick(RM ? 0 : S.t, RM ? 0 : v);
    r.render(scene, cam);
  })();
  window.__sb3d = (window.__sb3d || 0) + 1;
  return { S };
}
