/* Skymning Kaffebar: 3D-scenen.
   Allt i scenen är path-tracat i Blender och sparat som bildrutor med genomskinlig bakgrund.
   Här väljs bara ruta och plats efter hur långt besökaren har scrollat. Metod: LAS-MIG.md */
(() => {
'use strict';
const $ = s => document.querySelector(s), duk = $('#scen'), c = duk.getContext('2d');
const lugn = matchMedia('(prefers-reduced-motion:reduce)').matches;
const FILM = new URLSearchParams(location.search).has('film');
const G = {"na": 48, "nb": 25, "topp": 15, "kopp": 0.3068, "x": 0.2821, "y": 0.3683, "w": 0.4358, "h": 0.482, "fot": [0.5, 0.7623]};
const NA = G.na, NB = G.nb, NBO = 32, NIS = 24;
let W, H, D, mob, L = {}, y = scrollY, yM = y, drag = 0, dragV = 0, haller = false, tid = 0;
const kl = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v, mix = (a, b, t) => a + (b - a) * t;
const mj = t => (t = kl(t), t * t * (3 - 2 * t)), del = (p, a, b) => kl((p - a) / (b - a));

/* ---------- laddning: första koppen direkt, sedan var fjärde ruta, sedan resten ---------- */
const A = [], B = []; let fat, bona, bonaM, is_;
const liten = Math.min(innerWidth, 1100) * Math.min(devicePixelRatio || 1, 2) < 900, mapp = liten ? '3d/m/' : '3d/d/';
const bild = async u => { const r = await fetch(u); if (!r.ok) throw Error(u); const b = await r.blob();
  return self.createImageBitmap ? createImageBitmap(b) : new Promise((ok, ej) => { const i = new Image; i.onload = () => ok(i); i.onerror = ej; i.src = URL.createObjectURL(b); }); };
const nr = i => String(i).padStart(2, '0');
async function ko(jobb, n = 6) { let i = 0; await Promise.all(Array.from({ length: n }, async () => { while (i < jobb.length) { const j = jobb[i++]; try { await j(); } catch (e) { console.warn('saknas', e.message); } smutsig = true; } })); }
const glest = n => { const o = [], s = new Set; for (const k of [8, 4, 2, 1]) for (let i = 0; i < n; i += k) if (!s.has(i)) { s.add(i); o.push(i); } return o; };
let smutsig = true;
(async () => {
  await ko([async () => A[0] = await bild(mapp + 'a00.webp')]);
  await ko([async () => bona = await bild('3d/bona.webp'), async () => bonaM = await bild('3d/bona-mjuk.webp'), async () => fat = await bild(mapp + 'fat.webp')]);
  if (lugn) { const i = G.topp; await ko([async () => B[i] = await bild(mapp + `b${nr(i)}.webp`)]); return; }
  await ko(glest(NA).slice(1).map(i => async () => A[i] = await bild(mapp + `a${nr(i)}.webp`)));
  await ko([...glest(NB).map(i => async () => B[i] = await bild(mapp + `b${nr(i)}.webp`)), async () => is_ = await bild('3d/is.webp')]);
  document.documentElement.dataset.klar = '1';
})();
const narmast = (f, i) => { for (let d = 0; d < 64; d++) { if (f[i - d]) return f[i - d]; if (f[i + d]) return f[i + d]; } };

/* ---------- mått ---------- */
function mat() {
  W = innerWidth; H = duk.clientHeight || innerHeight; mob = W <= 860; D = Math.min(devicePixelRatio || 1, mob ? 2 : 1.75);
  duk.width = Math.round(W * D); duk.height = Math.round(H * D);
  const top = e => { let v = 0; for (; e; e = e.offsetParent) v += e.offsetTop; return v; };
  const m = $('#mitt'), st = $('#stank'), hh = $('#start').offsetHeight, mr = m.getBoundingClientRect();
  L.hero = { x: mob ? W * .435 : W * .635, y: hh * (mob ? .875 : .872), S: Math.min(hh * (mob ? .40 : .50), W * (mob ? .82 : .42)) / G.kopp };
  L.mitt = { x: mr.left + mr.width / 2 - (mob ? 24 : W * .014), y: top(m) + (mob ? m.offsetHeight * .88 : H * .74), S: Math.min(H * (mob ? .36 : .48), W * (mob ? .78 : .29)) / G.kopp };
  L.st = top(st); L.sh = st.offsetHeight; L.pin = L.sh - H;
  L.fat = { x: W / 2, y: H * (mob ? .735 : .70), S: mob ? Math.min(W * 1.72, H * .98) : Math.min(H * 1.2, W * .8) };
  const g = $('#grepp').style, k = L.hero, kh = k.S * G.kopp; g.left = k.x - kh * .5 + 'px'; g.width = kh + 'px'; g.top = k.y - kh * 1.02 + 'px'; g.height = kh * 1.02 + 'px';
  smutsig = true;
}

/* ---------- bönor och is: sidkoordinater i vw/vh, djup styr parallax ---------- */
let s = 7; const slump = () => (s = (s * 16807) % 2147483647) / 2147483647;
const BO = [ // x(vw) y(vh från sidans topp) storlek(vmin) djup mjuk
  [.50,.30,5.2,1.10],[.83,.20,4.0,1.25],[.92,.52,6.0,1.05],[.545,.63,3.4,1.35],[.44,1.02,6.4,1.15],[.60,1.22,5.0,1.3],[.39,1.52,4.6,1.45],[.64,1.62,7.2,1.1],[.36,1.98,6.2,1.25],[.57,2.10,4.2,1.4],
  [.02,1.18,17,1.7,1],[.97,1.86,20,1.8,1],[.06,2.3,13,1.6,1]
].map(b => ({ x: b[0], y: b[1], z: b[2], d: b[3], m: b[4], f: slump() * 32, r: slump() * 6.28, v: .5 + slump() }));
const BS = [ // runt stänket: vinkelposition relativt koppen i andel av S
  [-.43,-.40,.052],[-.33,-.12,.044],[.41,-.46,.05],[.47,-.16,.058],[-.22,-.60,.036],[.23,-.63,.04],[-.52,.03,.05],[.36,.05,.036],[-.10,-.70,.03]
].map(b => ({ x: b[0], y: b[1], z: b[2], f: slump() * 32, r: slump() * 6.28, v: .5 + slump() }));
const IS = [[-.34,-.44,.115],[.33,-.52,.125],[.36,-.10,.105],[-.47,-.13,.10],[-.13,-.66,.085],[.15,-.69,.09],[.29,.055,.115],[-.30,.06,.095]]
  .map((b, i) => ({ x: b[0], y: b[1], z: b[2], f: slump() * 24, r: slump() * 6.28, v: .5 + slump(), t: i * .018 }));
function sprajt(ark, n, kol, i, x, yy, st, r, al = 1) {
  if (!ark || al <= 0 || yy < -st || yy > H + st || x < -st || x > W + st) return;
  const b = ark.width / kol; i = ((Math.floor(i) % n) + n) % n;
  c.globalAlpha = al; c.setTransform(D * Math.cos(r), D * Math.sin(r), -D * Math.sin(r), D * Math.cos(r), x * D, yy * D);
  c.drawImage(ark, (i % kol) * b, Math.floor(i / kol) * b, b, b, -st / 2, -st / 2, st, st); c.globalAlpha = 1;
}

/* ---------- ånga: liten shader, ritas in i duken ---------- */
const anga = (() => {
  const k = document.createElement('canvas'); k.width = 144; k.height = 224; const g = k.getContext('webgl', { premultipliedAlpha: true, alpha: true }); if (!g || lugn) return null;
  const sh = (t, s) => { const o = g.createShader(t); g.shaderSource(o, s); g.compileShader(o); return o; }, p = g.createProgram();
  g.attachShader(p, sh(g.VERTEX_SHADER, 'attribute vec2 a;varying vec2 u;void main(){u=a*.5+.5;gl_Position=vec4(a,0,1);}'));
  g.attachShader(p, sh(g.FRAGMENT_SHADER, `precision highp float;varying vec2 u;uniform float t;
    float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
    float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
    float b(vec2 p){float v=0.,a=.5;for(int i=0;i<4;i++){v+=a*n(p);p=p*2.03+7.1;a*=.5;}return v;}
    void main(){vec2 p=u;float w=(b(vec2(p.y*2.2-t*.35,t*.12))-.47)*p.y*1.5;float x=p.x-.5+w;
      float r=0.;for(int i=0;i<3;i++){float k=float(i);float o=(k-1.)*.10+(n(vec2(p.y*2.6-t*(.42+k*.11),k*17.3+t*.1))-.5)*.42*p.y;
        float d=abs(x-o)/(.022+.13*p.y*(.6+.8*n(vec2(p.y*3.-t*.5,k*5.))));float m=b(vec2(x*6.+k*9.,p.y*3.-t*.65));r+=exp(-d*d)*smoothstep(.22,.78,m)*(.85-.2*k);}
      r*=smoothstep(0.,.10,p.y)*pow(1.-p.y,1.35)*.62;gl_FragColor=vec4(vec3(1.,.97,.92)*r,r);}`));
  g.linkProgram(p); if (!g.getProgramParameter(p, g.LINK_STATUS)) return null; g.useProgram(p);
  g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.bindAttribLocation(p, 0, 'a'); g.vertexAttribPointer(g.getAttribLocation(p, 'a'), 2, g.FLOAT, false, 0, 0);
  const ut = g.getUniformLocation(p, 't'); return t => { g.uniform1f(ut, t); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT); g.drawArrays(g.TRIANGLES, 0, 3); return k; };
})();

/* ---------- rita ---------- */
const orda = $('#orda'), ordb = $('#ordb'), ordc = $('#ordc'), topp = $('#topp');
function ord(e, v, dy) { v = kl(v); e.style.opacity = v; e.style.visibility = v < .02 ? 'hidden' : 'visible'; e.style.transform = `translateY(${dy}px)`; }
function rita(nu) {
  const t = tid; c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, duk.width, duk.height);
  const yS = L.st - yM, p = lugn ? .5 : kl(-yS / L.pin), F = { ...L.fat }; // stänkets scen
  const yta = yS > 0 ? yS : yS < -L.pin ? yS + L.pin : 0; F.y += yta;
  if (!mob) F.x = lugn ? W * .6 : W * mix(.615, .385, mj(del(p, .42, .58))); // väj för texten
  // koppens resa: bordet -> rosteriet -> ovanför fatet -> landning
  const s1 = L.mitt.y - H * (mob ? .70 : .76), a = mj(yM / Math.max(1, s1)), b = mj(del(yM, s1 + H * .12, L.st));
  const h0 = { x: L.hero.x, y: L.hero.y - yM }, m0 = { x: L.mitt.x, y: L.mitt.y - yM };
  let x = mix(h0.x, m0.x, a), fy = mix(h0.y, m0.y, a), S = mix(L.hero.S, L.mitt.S, a);
  const fall = lugn ? 1 : del(p, 0, .085), lyft = H * (mob ? .16 : .20) * (1 - fall * fall);
  x = mix(x, F.x, b); fy = mix(fy, F.y - lyft, b); S = mix(S, F.S, b);
  const sv = lugn ? 0 : Math.sin(t * 1.1) * H * .006 * mj(yM / 200) * (1 - fall), landat = lugn ? yS < H * .55 : fall >= 1;
  // bönor längs sidan
  const vm = Math.min(W, H) / 100 * (mob ? 1.25 : 1);
  for (const o of BO) { if (o.m) continue; const yy = o.y * H - yM * o.d + (o.d - 1) * o.y * H + Math.sin(t * .7 * o.v + o.r) * 7, st = o.z * vm * 1.25;
    if (yy > yS + st * .3 && yS < H) continue; sprajt(bona, NBO, 8, o.f + t * 2.2 * o.v + yM * .014, mix(.5, o.x, mob ? 1.25 : 1) * W, yy, st, o.r + t * .12 * o.v); }
  // fatet innan koppen landat
  const fr = landat ? kl(Math.round(ram(p)), 0, NB - 1) : -1;
  if (yS < H && yta > -H) {
    const kx = mob ? .60 : 1, ky = v => mob && v < -.3 ? -.3 + (v + .3) * .38 : v, im = landat ? narmast(B, fr) : fat, bx = F.x - G.fot[0] * F.S, by = F.y - (G.fot[1] * .8 - .065) * F.S;
    const ut = lugn ? 1 : del(p, .10, .30), u = 1 - Math.pow(1 - ut, 3);
    if (u > 0) for (const o of BS) sprajt(bona, NBO, 8, o.f + t * 2 * o.v + p * 60, F.x + o.x * kx * F.S * u, F.y - F.S * .08 + (ky(o.y) + .08) * F.S * u + Math.sin(t * .8 * o.v + o.r) * 6 , o.z * F.S * 1.35, o.r + t * .15, kl(u * 5));
    if (im) { c.setTransform(D, 0, 0, D, 0, 0); c.drawImage(im, bx, by, F.S, F.S * .8); }
    if (is_ && !lugn) for (const o of IS) { const q = del(p, .50 + o.t, .66 + o.t); if (q <= 0) continue; const e = 1 - Math.pow(1 - q, 2.2);
      sprajt(is_, NIS, 6, o.f + t * 1.6 * o.v + p * 40, F.x + o.x * kx * F.S, mix(-H * .25 + yta, F.y + ky(o.y) * F.S, e) + Math.sin(t * .9 * o.v + o.r) * 7, o.z * F.S * 1.3, o.r * .15 + t * .08 * o.v); }
  }
  // koppen
  const tt = lugn ? 0 : Math.max(0, 1 - yM / (H * .22));
  if (tt > 0) { c.setTransform(D * S * .205, 0, 0, D * S * .046, h0.x * D, (h0.y - S * .010) * D); const g = c.createRadialGradient(0, 0, .35, 0, 0, 1); g.addColorStop(0, `rgba(10,4,1,${.78 * tt})`); g.addColorStop(1, 'rgba(10,4,1,0)'); c.fillStyle = g; c.beginPath(); c.arc(0, 0, 1, 0, 7); c.fill(); }
  if (!landat && fy > -H * .2 && fy < H * 1.7) {
    const varv = mix(0, 1, mj(yM / L.st)) * NA, dr = drag * (1 - mj(del(yM, H * .2, L.st))), i = ((Math.round(varv + dr) % NA) + NA) % NA, im = narmast(A, i);
    const lut = (Math.sin(mj(yM / s1) * Math.PI) * .13 - Math.sin(b * Math.PI) * .16) * (1 - fall);
    if (im) { const q = S, cy = fy + sv - S * G.kopp * .5; c.setTransform(D * Math.cos(lut), D * Math.sin(lut), -D * Math.sin(lut), D * Math.cos(lut), x * D, cy * D);
      c.drawImage(im, (G.x - G.fot[0]) * q, (G.y - G.fot[1]) * .8 * q + S * G.kopp * .5, G.w * q, G.h * .8 * q); }
  }
  if (anga && (landat ? yta > -H : true)) { const X = landat ? F.x : x, Y = landat ? F.y : fy + sv, q = landat ? F.S : S, k = 1 - .85 * del(p, .5, .62); if (Y > 0 && Y < H * 1.6) { c.setTransform(D, 0, 0, D, 0, 0); c.globalAlpha = k * .95; c.drawImage(anga(t), X - q * .125, Y - q * (G.kopp * .93 + .36), q * .25, q * .37); c.globalAlpha = 1; } }
  // stora mjuka bönor närmast kameran
  for (const o of BO) if (o.m) sprajt(bonaM, 8, 4, o.f / 4 + yM * .002, (mob ? o.x * 1.3 - .15 : o.x) * W, o.y * H - (yM - o.y * H + H * .5) * (o.d - 1) - yM + H * .2, o.z * vm * 1.7, o.r);
  if (yS < H * .9) { sprajt(bonaM, 8, 4, 2 + p * 3, W * (mob ? .02 : .055), H * .93 + yta - p * H * .10, 30 * vm, .5); sprajt(bonaM, 8, 4, 5 + p * 3, W * (mob ? 1.02 : .955), H * .97 + yta - p * H * .16, 34 * vm, 2.2); }
  // text i stänkets scen
  if (!lugn) { const va = mj(del(p, .10, .20)) * (1 - mj(del(p, .44, .50))), vb = mj(del(p, .56, .66)) * (1 - mj(del(p, 1.1, 1.2)));
    ord(orda, va, (1 - va) * (p < .3 ? 34 : -34)); ord(ordb, vb, (1 - vb) * 34); ord(ordc, mj(del(p, .74, .82)), (1 - mj(del(p, .74, .82))) * 24); }
}
// scroll -> ruta: snabbt upp, nästan stilla på toppen, lugnt ned
const ram = p => lugn ? G.topp : p < .34 ? mix(0, G.topp * .8, 1 - Math.pow(1 - del(p, .085, .34), 1.6)) : p < .74 ? mix(G.topp * .8, G.topp * 1.12, del(p, .34, .74)) : mix(G.topp * 1.12, NB - 1, del(p, .74, .98));

/* ---------- loop ---------- */
let sist = 0;
function steg(nu) {
  const dt = Math.min(.05, (nu - sist) / 1000 || 0); sist = nu; y = scrollY;
  const f = Math.abs(y - yM) > .2; yM = f && !lugn ? yM + (y - yM) * (1 - Math.exp(-dt * 14)) : y;
  if (!haller && Math.abs(dragV) > .01) { drag += dragV * dt; dragV *= Math.exp(-dt * 2.6); }
  tid += lugn ? 0 : dt;
  if (yM < L.st + L.sh + H * .1 && (!lugn || smutsig || f)) { rita(nu); smutsig = false; duk.style.visibility = 'visible'; } else if (!lugn) duk.style.visibility = 'hidden';
  topp.classList.toggle('fast', y > H * .1);
  if (!FILM) requestAnimationFrame(steg);
}
addEventListener('resize', () => { if (innerWidth !== W || Math.abs(innerHeight - H) > 130) mat(); });
addEventListener('load', mat); document.fonts && document.fonts.ready.then(mat); mat();
if (FILM) window.film = (t, sc) => { tid = t; scrollTo(0, sc); y = yM = sc; topp.classList.toggle('fast', y > H * .1); rita(); }; else requestAnimationFrame(steg);

/* ---------- vrid koppen ---------- */
{ const g = $('#grepp'); let px = 0, pt = 0;
  g.addEventListener('pointerdown', e => { haller = true; px = e.clientX; pt = e.timeStamp; dragV = 0; g.setPointerCapture(e.pointerId); });
  g.addEventListener('pointermove', e => { if (!haller) return; const d = (e.clientX - px) / (g.offsetWidth * 1.6) * NA, ms = Math.max(8, e.timeStamp - pt); drag -= d; dragV = -d / ms * 1000; px = e.clientX; pt = e.timeStamp; smutsig = true; });
  for (const n of ['pointerup', 'pointercancel']) g.addEventListener(n, () => haller = false); }

/* ---------- beställning ---------- */
{ const f = $('#form'), su = $('#summa'), sv = $('#svar');
  const rakna = () => { let v = 0; f.querySelectorAll('input:checked').forEach(i => v += +(i.dataset.p || 0)); su.textContent = v + ' kr'; return v; };
  f.addEventListener('change', e => { rakna(); sv.textContent = ''; const b = e.target.dataset.b; if (b) document.querySelectorAll('#bilder img').forEach(i => i.classList.toggle('pa', i.dataset.b === b)); });
  f.addEventListener('submit', e => { e.preventDefault(); const d = new FormData(f), t = d.getAll('till'); const kl_ = new Date(Date.now() + d.get('tid') * 6e4).toLocaleTimeString('sv-SE', { hour: '2-digit', minute: '2-digit' });
    sv.textContent = `${d.get('dryck')} med ${d.get('mjolk')}${t.length ? ', ' + t.join(' och ') : ''}. ${rakna()} kr, klart ${kl_}. Det här är en exempelsida, så ingen beställning skickas.`; }); }
})();
