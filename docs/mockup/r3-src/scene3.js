// scene3.js — r3-3 "CETAK BIRU": tumpukan homelab explodable (axonometric), scroll = merakit tumpukan, klik = mengisolasi lapisan.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { Orbit, clamp, lerp, smooth, smoother, easeInOut, detectRenderer, makeInfo, Tween } from './core.js';

const INK = 0x173f3b, INK2 = 0x2f4f4b, TEAL = 0x2c6e68, AMBER = 0xd79a3c, CREAM = 0xf7f3e7;
const TOTAL = 4;

const DEV = {
  host: {
    id: 'host', k: '01',
    t: { id: 'L0 · Proxmox VE · DasrilServer', en: 'L0 · Proxmox VE · DasrilServer' },
    b: { id: 'Host fisik: satu mesin (Acer Veriton N4680G, i3-10105, 16 GB RAM). Semua lapisan di atasnya berdiri di sini.', en: 'Physical host: one machine (Acer Veriton N4680G, i3-10105, 16 GB RAM). Every layer above stands on this.' },
    m: { id: '1 host · Linux', en: '1 host · Linux' },
  },
  vms: {
    id: 'vms', k: '02',
    t: { id: 'L1 · Tiga VM', en: 'L1 · Three VMs' },
    b: { id: 'VM101 app-server (nginx), VM102 mon-server (Grafana, Prometheus, Loki), VM100 ai-server (LLM, agent).', en: 'VM101 app-server (nginx), VM102 mon-server (Grafana, Prometheus, Loki), VM100 ai-server (LLMs, agents).' },
    m: { id: 'VM100 · VM101 · VM102', en: 'VM100 · VM101 · VM102' },
  },
  svc: {
    id: 'svc', k: '03',
    t: { id: 'L2 · Layanan', en: 'L2 · Services' },
    b: { id: 'Nginx untuk situs ini, container monitoring, dan alur kerja agent — dijalankan sebagai unit systemd dan Docker.', en: 'Nginx for this site, monitoring containers, and agent workflows — run as systemd units and Docker containers.' },
    m: { id: 'nginx · Docker · systemd', en: 'nginx · Docker · systemd' },
  },
  edge: {
    id: 'edge', k: '04',
    t: { id: 'L3 · Cloudflare edge', en: 'L3 · Cloudflare edge' },
    b: { id: 'dasril.my.id: DNS apex/www di Cloudflare, TLS di edge, lalu tunnel ke VM101. Tanpa port forward router.', en: 'dasril.my.id: apex/www DNS on Cloudflare, TLS at the edge, then a tunnel to VM101. No router port forwarding.' },
    m: { id: 'DNS · TLS · tunnel', en: 'DNS · TLS · tunnel' },
  },
};

let live = null;

function paperTex() {
  const c = document.createElement('canvas');
  c.width = c.height = 512;
  const g = c.getContext('2d');
  g.fillStyle = '#efebdf';
  g.fillRect(0, 0, 512, 512);
  // serat halus
  let seed = 7;
  const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
  for (let i = 0; i < 900; i++) {
    g.fillStyle = 'rgba(23,63,59,' + (0.02 + rnd() * 0.035).toFixed(3) + ')';
    g.fillRect(Math.floor(rnd() * 512), Math.floor(rnd() * 512), 1 + Math.floor(rnd() * 2), 1);
  }
  // grid 0.5 unit = 64 px (tile 4 unit)
  for (let i = 0; i <= 8; i++) {
    const p = i * 64;
    g.strokeStyle = i % 4 === 0 ? 'rgba(23,63,59,.16)' : 'rgba(23,63,59,.085)';
    g.lineWidth = i % 4 === 0 ? 2 : 1;
    g.beginPath(); g.moveTo(p + 0.5, 0); g.lineTo(p + 0.5, 512); g.stroke();
    g.beginPath(); g.moveTo(0, p + 0.5); g.lineTo(512, p + 0.5); g.stroke();
  }
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(4, 4);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
}

function build(canvas, info) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  const { name: rname, soft } = detectRenderer(renderer);
  const dpr = Math.min(window.devicePixelRatio || 1, soft ? 1 : 1.75);
  renderer.setPixelRatio(dpr);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.0;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(26, 1, 0.1, 60);

  scene.add(new THREE.HemisphereLight(0xfffaf0, 0xcfc7b2, 1.15));
  const sun = new THREE.DirectionalLight(0xfff3de, 1.55);
  sun.position.set(3.2, 6.2, 3.0);
  sun.castShadow = true;
  sun.shadow.mapSize.set(soft ? 1024 : 2048, soft ? 1024 : 2048);
  sun.shadow.camera.left = -3; sun.shadow.camera.right = 3;
  sun.shadow.camera.top = 4; sun.shadow.camera.bottom = -2;
  sun.shadow.camera.near = 0.5; sun.shadow.camera.far = 16;
  sun.shadow.normalBias = 0.02;
  scene.add(sun);

  // alas kertas
  const paper = paperTex();
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(18, 18), new THREE.MeshStandardMaterial({ map: paper, roughness: 1, metalness: 0 }));
  ground.rotation.x = -Math.PI / 2;
  ground.position.y = -0.021;
  ground.receiveShadow = true;
  scene.add(ground);

  // ---- helper ----
  const matOf = (hex, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: hex, roughness: 0.92, metalness: 0 }, o));
  const inkMat = (op = 0.8) => new THREE.LineBasicMaterial({ color: INK, transparent: true, opacity: op });

  const layers = {};       // id → { g, mats, lines, k }
  const hits = [];
  const HL = {};

  function layer(id, k, restY) {
    const g = new THREE.Group();
    g.userData.restY = restY;
    scene.add(g);
    const rec = { g, k, restY, mats: [], lines: [], lift: 0, active: 0 };
    layers[id] = rec;
    HL[id] = rec;
    return rec;
  }
  function addPart(rec, id, mesh, isHit = true) {
    mesh.castShadow = true;
    mesh.receiveShadow = true;
    rec.g.add(mesh);
    if (mesh.material) rec.mats.push(mesh.material);
    if (isHit) { mesh.userData.dev = id; hits.push(mesh); }
    // garis tinta
    const eg = new THREE.EdgesGeometry(mesh.geometry, 28);
    const ln = new THREE.LineSegments(eg, inkMat(0.85));
    ln.position.copy(mesh.position);
    ln.rotation.copy(mesh.rotation);
    ln.scale.copy(mesh.scale);
    rec.g.add(ln);
    rec.lines.push(ln);
    return mesh;
  }

  const rbox = (w, h, d, r) => new RoundedBoxGeometry(w, h, d, 3, r);

  // ---- L0 host ----
  const L0 = layer('host', 0, 0.10);
  addPart(L0, 'host', new THREE.Mesh(rbox(2.8, 0.16, 1.9, 0.05), matOf(TEAL)));
  // soket VM di atas host
  [-0.88, 0, 0.88].forEach((x) => {
    const s = new THREE.Mesh(new THREE.BoxGeometry(0.78, 0.016, 1.16), matOf(0x245650));
    s.position.set(x, 0.085, 0);
    addPart(L0, 'host', s, false);
  });
  // takik ventilasi depan host
  for (let i = 0; i < 6; i++) {
    const v = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.02, 0.012), matOf(0x1b4a46));
    v.position.set(-1.1 + i * 0.44, 0.02, 0.952);
    addPart(L0, 'host', v, false);
  }

  // ---- L1 tiga VM ----
  const L1 = layer('vms', 1, 0.345);
  const vms = [
    { id: 'vms', x: -0.88, strip: TEAL, name: 'vm101' },
    { id: 'vms', x: 0, strip: INK, name: 'vm102' },
    { id: 'vms', x: 0.88, strip: AMBER, name: 'vm100' },
  ];
  vms.forEach((v) => {
    const tile = new THREE.Mesh(rbox(0.72, 0.13, 1.08, 0.03), matOf(CREAM));
    tile.position.set(v.x, 0, 0);
    addPart(L1, 'vms', tile);
    const strip = new THREE.Mesh(new THREE.BoxGeometry(0.56, 0.012, 0.035), matOf(v.strip));
    strip.position.set(v.x, 0.072, 0.5);
    addPart(L1, 'vms', strip, false);
    // 8 pin (core) di sisi atas
    for (let i = 0; i < 6; i++) {
      const pin = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.012, 0.03), matOf(INK2));
      pin.position.set(v.x - 0.2 + i * 0.08, 0.072, -0.38);
      addPart(L1, 'vms', pin, false);
    }
  });

  // ---- L2 layanan ----
  const L2 = layer('svc', 2, 0.535);
  [
    { x: -0.88, hex: TEAL },
    { x: 0, hex: INK2 },
    { x: 0.88, hex: AMBER },
  ].forEach((s) => {
    const tag = new THREE.Mesh(rbox(0.56, 0.07, 0.6, 0.025), matOf(s.hex));
    tag.position.set(s.x, 0, 0);
    addPart(L2, 'svc', tag);
    const slot = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.012, 0.05), matOf(CREAM));
    slot.position.set(s.x, 0.04, 0.2);
    addPart(L2, 'svc', slot, false);
  });

  // ---- L3 edge ----
  const L3 = layer('edge', 3, 0.86);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.34, 0.06, 12, 56), matOf(INK));
  ring.rotation.x = Math.PI / 2;
  addPart(L3, 'edge', ring);
  const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 0.06, 24), matOf(AMBER));
  addPart(L3, 'edge', hub);

  // ---- paket turun di kolom nginx (x = -0.88) ----
  const DOTN = 18;
  const dotGeo = new THREE.BoxGeometry(0.045, 0.045, 0.045);
  const dots = new THREE.InstancedMesh(dotGeo, new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false }), DOTN);
  dots.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  const dcol = new Float32Array(DOTN * 3);
  const cTmp = new THREE.Color();
  for (let i = 0; i < DOTN; i++) {
    cTmp.set(i % 3 === 0 ? AMBER : TEAL);
    dcol[i * 3] = cTmp.r; dcol[i * 3 + 1] = cTmp.g; dcol[i * 3 + 2] = cTmp.b;
  }
  dots.instanceColor = new THREE.InstancedBufferAttribute(dcol, 3);
  scene.add(dots);
  const m4 = new THREE.Matrix4();

  // ---- interaksi ----
  const orbit = new Orbit(canvas, { minPitch: -0.2, maxPitch: 0.38, sens: 0.005, yaw: 0, pitch: 0 });
  const raycaster = new THREE.Raycaster();
  const ndc = new THREE.Vector2();
  let hovered = null, selected = null, pointerIn = false, pointerDirty = false;
  let downX = 0, downY = 0, downT = 0;

  canvas.addEventListener('pointerdown', (e) => { downX = e.clientX; downY = e.clientY; downT = performance.now(); });
  canvas.addEventListener('pointermove', (e) => {
    const r = canvas.getBoundingClientRect();
    ndc.x = ((e.clientX - r.left) / r.width) * 2 - 1;
    ndc.y = -((e.clientY - r.top) / r.height) * 2 + 1;
    pointerIn = true; pointerDirty = true;
  });
  canvas.addEventListener('pointerleave', () => { pointerIn = false; pointerDirty = true; });
  canvas.addEventListener('pointerup', (e) => {
    const moved = Math.abs(e.clientX - downX) + Math.abs(e.clientY - downY);
    if (moved < 8 && performance.now() - downT < 500) {
      if (hovered) pick(hovered);
      else if (selected) pick(null);
    }
  });

  function itemFor(id) {
    const d = DEV[id];
    return { id: d.id, k: d.k, total: '0' + TOTAL, t: d.t, b: d.b, m: d.m };
  }
  function pick(id) {
    selected = id;
    if (id) info && info.set(itemFor(id));
    else info && info.clear();
    document.querySelectorAll('.idx-item[data-dev]').forEach((b) => {
      const on = b.dataset.dev === selected;
      b.classList.toggle('is-on', on);
      b.setAttribute('aria-pressed', String(on));
    });
  }
  document.querySelectorAll('.idx-item[data-dev]').forEach((b) => {
    b.addEventListener('click', () => pick(b.dataset.dev === selected ? null : b.dataset.dev));
    b.addEventListener('pointerenter', () => { hovered = b.dataset.dev; });
    b.addEventListener('pointerleave', () => { if (hovered === b.dataset.dev) hovered = null; });
    b.addEventListener('focus', () => { hovered = b.dataset.dev; });
    b.addEventListener('blur', () => { if (hovered === b.dataset.dev) hovered = null; });
  });

  // ---- scroll ----
  const grid = document.querySelector('.home-grid');
  let scrollP = 0;
  function readScroll() {
    if (!grid || grid.offsetParent === null) return;
    const top = grid.getBoundingClientRect().top + window.scrollY;
    const span = Math.max(1, grid.offsetHeight - window.innerHeight);
    scrollP = clamp((window.scrollY - top) / span);
  }
  window.addEventListener('scroll', readScroll, { passive: true });

  const stage = canvas.parentElement;
  let W = 1, H2 = 1;
  function resize() {
    const r = stage.getBoundingClientRect();
    W = Math.max(1, Math.round(r.width));
    H2 = Math.max(1, Math.round(r.height));
    renderer.setSize(W, H2, false);
    camera.aspect = W / H2;
    camera.fov = camera.aspect < 0.9 ? 26 + (0.9 - camera.aspect) * 18 : 26;
    camera.updateProjectionMatrix();
  }
  resize();
  const ro = new ResizeObserver(resize);
  ro.observe(stage);

  let raf = 0, t0 = performance.now(), t = 0, visible = true;
  let gap = 0.7, gapV = 0.7;
  const dir = new THREE.Vector3(3.35, 2.9, 4.35).normalize();
  const tgt = new THREE.Vector3(-0.3, 1.5, 0);
  const camPos = new THREE.Vector3();
  const io = new IntersectionObserver((es) => { visible = es[0].isIntersecting; }, { threshold: 0.02 });
  io.observe(stage);

  function frame(now) {
    raf = requestAnimationFrame(frame);
    const dt = Math.min(0.05, (now - t0) / 1000);
    t0 = now;
    if (!visible) return;
    t += dt;
    orbit.step(dt);
    readScroll();

    // gap: exploded (scroll 0) → rakit (scroll 1)
    const k = smoother(scrollP);
    gapV = lerp(0.7, 0.055, k);
    gap += (gapV - gap) * Math.min(1, dt * 6);

    // posisi lapisan
    Object.keys(layers).forEach((id) => {
      const L = layers[id];
      const on = id === selected ? 1 : id === hovered ? 0.6 : 0;
      L.active += (on - L.active) * Math.min(1, dt * 9);
      const lift = id === selected ? 0.26 : id === hovered ? 0.1 : 0;
      L.lift += (lift - L.lift) * Math.min(1, dt * 8);
      L.g.position.y = L.restY + gap * L.k + L.lift;
      // redupkan lapisan lain saat ada yang dipilih
      const dim = selected && selected !== id ? 0.26 : 1;
      L.mats.forEach((m) => {
        m.opacity += (dim - m.opacity) * Math.min(1, dt * 8);
        const tr = m.opacity < 0.99;
        if (m.transparent !== tr) { m.transparent = tr; m.needsUpdate = true; } // toggle blended/opaque butuh recompile program
      });
      L.lines.forEach((l) => { l.material.opacity = 0.2 + 0.65 * (selected && selected !== id ? 0.3 : 1) * (1 + L.active * 0.35); });
    });

    // kamera
    const dist = lerp(10.2, 7.4, k);
    tgt.y = lerp(1.5, 0.48, k);
    camPos.copy(tgt).addScaledVector(dir, dist);
    // orbit pengguna mengelilingi target
    const off = camPos.clone().sub(tgt);
    const rad = off.length();
    const az = Math.atan2(off.x, off.z) + orbit.yaw;
    const el = Math.asin(clamp(off.y / rad, -1, 1)) + orbit.pitch;
    const elc = clamp(el, 0.18, 1.25);
    camera.position.set(tgt.x + Math.sin(az) * Math.cos(elc) * rad, tgt.y + Math.sin(elc) * rad, tgt.z + Math.cos(az) * Math.cos(elc) * rad);
    camera.lookAt(tgt);

    // paket turun di kolom nginx
    const yTop = layers.edge.g.position.y - 0.05;
    const yBot = layers.host.g.position.y + 0.1;
    for (let i = 0; i < DOTN; i++) {
      const u = ((t * 0.1 + i / DOTN) % 1 + 1) % 1;
      const y = lerp(yTop, yBot, u);
      m4.makeTranslation(-0.88, y, 0.62);
      dots.setMatrixAt(i, m4);
    }
    dots.instanceMatrix.needsUpdate = true;

    // raycast
    if (pointerDirty) {
      pointerDirty = false;
      if (pointerIn && !orbit.drag) {
        raycaster.setFromCamera(ndc, camera);
        const hit = raycaster.intersectObjects(hits, false)[0];
        const id = hit ? hit.object.userData.dev : null;
        hovered = id;
        canvas.style.cursor = id ? 'pointer' : 'grab';
        if (!selected && info) { if (id) info.set(itemFor(id)); else info.clear(); }
      }
    }
    renderer.render(scene, camera);
  }
  raf = requestAnimationFrame(frame);

  live = {
    stats: () => ({ calls: renderer.info.render.calls, tris: renderer.info.render.triangles, dpr: renderer.getPixelRatio(), renderer: rname, soft, webgl: 2, gap: +gap.toFixed(3) }),
    dispose: () => {
      cancelAnimationFrame(raf); ro.disconnect(); io.disconnect();
      window.removeEventListener('scroll', readScroll);
      window.removeEventListener('resize', resize);
      orbit.dispose();
      scene.traverse((o) => { if (o.geometry) o.geometry.dispose(); if (o.material) (Array.isArray(o.material) ? o.material : [o.material]).forEach((m) => m.dispose()); });
      paper.dispose();
      renderer.dispose();
      live = null;
    },
    pick: (id) => pick(id),
  };
  return live;
}

export function bootScene() {
  if (live) return true;
  const canvas = document.getElementById('gl');
  if (!canvas) return false;
  const info = makeInfo();
  try {
    build(canvas, info);
    window.__r3Stats = live.stats;
    window.__r3Pick = (id) => live && live.pick(id);
    return true;
  } catch (err) {
    console.error('[r3-3] gagal inisialisasi WebGL', err);
    return false;
  }
}
export function disposeScene() { if (live) { live.dispose(); window.__r3Stats = null; window.__r3Pick = null; } }
