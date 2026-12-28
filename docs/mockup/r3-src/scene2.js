// scene2.js — r3-2 "TITIK": topologi ruang (homelab + lapangan) gelap, paket berjalan di kabel, scroll = kamera ikut alur paket.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { Orbit, clamp, lerp, smooth, easeInOut, detectRenderer, makeInfo, Tween } from './core.js';

const TEAL = 0x37b3a6, TEAL_HI = 0x7fe0d6, AMBER = 0xe0a94a, DARK = 0x1b2725, EDGE = 0x0e1615;
const TOTAL = 7;

const DEV = {
  viewer: {
    id: 'viewer', k: '01',
    t: { id: 'Pengunjung', en: 'Visitor' },
    b: { id: 'Membuka dasril.my.id dari HP atau laptop. Perjalanan satu paket dimulai di sini.', en: 'Opens dasril.my.id from a phone or laptop. One packet’s journey starts here.' },
    m: { id: 'satu request', en: 'one request' },
  },
  edge: {
    id: 'edge', k: '02',
    t: { id: 'Cloudflare edge · dasril.my.id', en: 'Cloudflare edge · dasril.my.id' },
    b: { id: 'DNS apex/www di Cloudflare, TLS di edge, lalu diteruskan lewat tunnel. Tanpa port forward di router.', en: 'Apex/www DNS on Cloudflare, TLS at the edge, then forwarded through the tunnel. No router port forwarding.' },
    m: { id: 'DNS · TLS · tunnel', en: 'DNS · TLS · tunnel' },
  },
  vm101: {
    id: 'vm101', k: '03',
    t: { id: 'VM101 · app-server (nginx)', en: 'VM101 · app-server (nginx)' },
    b: { id: 'VM Ubuntu di Proxmox VE. Nginx menyajikan berkas statis situs ini; dijalankan sebagai unit systemd.', en: 'Ubuntu VM on Proxmox VE. Nginx serves this static site; runs as a systemd unit.' },
    m: { id: 'nginx · systemd', en: 'nginx · systemd' },
  },
  vm102: {
    id: 'vm102', k: '04',
    t: { id: 'VM102 · mon-server', en: 'VM102 · mon-server' },
    b: { id: 'Grafana, Prometheus, Loki — pemantauan homelab jalan di container Docker.', en: 'Grafana, Prometheus, Loki — homelab monitoring runs in Docker containers.' },
    m: { id: 'Grafana · Prometheus · Loki', en: 'Grafana · Prometheus · Loki' },
  },
  vm100: {
    id: 'vm100', k: '05',
    t: { id: 'VM100 · ai-server', en: 'VM100 · ai-server' },
    b: { id: 'LLM dan alur kerja agent; sesi ini sendiri disiapkan dari sini.', en: 'LLMs and agent workflows; this very session is staged from here.' },
    m: { id: 'LLM · agent', en: 'LLM · agents' },
  },
  host: {
    id: 'host', k: '06',
    t: { id: 'Proxmox VE · DasrilServer', en: 'Proxmox VE · DasrilServer' },
    b: { id: 'Satu host (Acer Veriton N4680G, i3-10105, 16 GB RAM): VM100, VM101, VM102.', en: 'One host (Acer Veriton N4680G, i3-10105, 16 GB RAM): VM100, VM101, VM102.' },
    m: { id: '1 host · 3 VM', en: '1 host · 3 VMs' },
  },
  field: {
    id: 'field', k: '07',
    t: { id: 'Lapangan · Prima Karya', en: 'Field · Prima Karya' },
    b: { id: 'Terpisah dari homelab: 100+ titik CCTV, 20-40 kasus perbaikan PC, LAN/WLAN — sejak Desember 2025, Makassar.', en: 'Separate from the homelab: 100+ CCTV endpoints, 20-40 PC repair cases, LAN/WLAN — since December 2025, Makassar.' },
    m: { id: '100+ CCTV · 20-40 PC', en: '100+ CCTV · 20-40 PC' },
  },
};

let live = null;

function glowTex() {
  const c = document.createElement('canvas');
  c.width = c.height = 128;
  const g = c.getContext('2d');
  const grd = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  grd.addColorStop(0, 'rgba(255,255,255,1)');
  grd.addColorStop(0.25, 'rgba(255,255,255,.55)');
  grd.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = grd;
  g.fillRect(0, 0, 128, 128);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

function build(canvas, info) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  const { name: rname, soft } = detectRenderer(renderer);
  const dpr = Math.min(window.devicePixelRatio || 1, soft ? 1 : 1.75);
  renderer.setPixelRatio(dpr);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.1;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;

  const scene = new THREE.Scene();
  scene.fog = new THREE.Fog(0x0a1312, 8.0, 22);
  const camera = new THREE.PerspectiveCamera(36, 1, 0.05, 40);

  const pmrem = new THREE.PMREMGenerator(renderer);
  const envTex = pmrem.fromScene(new RoomEnvironment(), 0.05).texture;
  pmrem.dispose();
  scene.environment = envTex;
  scene.environmentIntensity = 0.22;

  scene.add(new THREE.HemisphereLight(0x86cfc7, 0x030807, 0.34));
  const key = new THREE.DirectionalLight(0xdff3ef, 2.1);
  key.position.set(3.4, 5.4, 2.8);
  key.castShadow = true;
  key.shadow.mapSize.set(soft ? 1024 : 2048, soft ? 1024 : 2048);
  key.shadow.camera.left = -4; key.shadow.camera.right = 4;
  key.shadow.camera.top = 3.5; key.shadow.camera.bottom = -2;
  key.shadow.camera.near = 0.5; key.shadow.camera.far = 14;
  key.shadow.normalBias = 0.02;
  scene.add(key);
  const tealLight = new THREE.PointLight(TEAL, 5.5, 11, 2);
  tealLight.position.set(-1.3, 1.2, -1.4);
  scene.add(tealLight);
  const amberLight = new THREE.PointLight(AMBER, 3.2, 9, 2);
  amberLight.position.set(2.1, 0.75, 1.3);
  scene.add(amberLight);

  // lantai: grid redup + penadah bayangan
  const gridHelper = new THREE.GridHelper(16, 32, 0x24403c, 0x16292a);
  gridHelper.material.transparent = true;
  gridHelper.material.opacity = 0.55;
  gridHelper.position.y = -0.002;
  scene.add(gridHelper);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(18, 18), new THREE.ShadowMaterial({ opacity: 0.35 }));
  floor.rotation.x = -Math.PI / 2;
  floor.receiveShadow = true;
  scene.add(floor);

  const gtex = glowTex();
  const glow = (hex, size, op = 0.55) => {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: gtex, color: hex, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false }));
    s.scale.setScalar(size);
    return s;
  };

  const matBody = new THREE.MeshStandardMaterial({ color: DARK, roughness: 0.5, metalness: 0.55 });
  const matBody2 = new THREE.MeshStandardMaterial({ color: 0x243531, roughness: 0.55, metalness: 0.45 });
  const matPlate = new THREE.MeshStandardMaterial({ color: 0x121c1b, roughness: 0.6, metalness: 0.4 });
  const mkEm = (hex, k = 2.4) => new THREE.MeshStandardMaterial({ color: hex, emissive: hex, emissiveIntensity: k, roughness: 0.4, metalness: 0 });
  const matTeal = mkEm(TEAL_HI, 2.2), matAmber = mkEm(AMBER, 2.2), matTeal2 = mkEm(TEAL, 1.8);

  const hits = [];
  const nodeRoots = {};
  const hl = {};
  const reg = (id, mesh) => { mesh.userData.dev = id; hits.push(mesh); return mesh; };

  // ---------- viewer ----------
  (function () {
    const g = new THREE.Group();
    g.position.set(-2.45, 0.86, 1.05);
    g.rotation.y = 0.55;
    const slab = new THREE.Mesh(new RoundedBoxGeometry(0.42, 0.62, 0.05, 3, 0.02), matBody);
    slab.rotation.x = -0.16;
    slab.castShadow = true;
    g.add(slab); reg('viewer', slab);
    const scr = new THREE.Mesh(new THREE.PlaneGeometry(0.33, 0.5), matTeal2);
    scr.position.set(0, 0, 0.027);
    scr.rotation.x = -0.16;
    g.add(scr); reg('viewer', scr);
    const sp = glow(TEAL, 0.9, 0.35); sp.position.set(0, 0, 0.12); g.add(sp);
    const stand = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.05, 0.55, 12), matPlate);
    stand.position.set(0, -0.58, 0); stand.castShadow = true; g.add(stand);
    scene.add(g);
    nodeRoots.viewer = g;
    hl.viewer = [scr];
  })();

  // ---------- edge ----------
  (function () {
    const g = new THREE.Group();
    g.position.set(-1.2, 1.12, 0.42);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(0.17, 0.036, 16, 48), matBody2);
    ring.rotation.y = -0.5; ring.castShadow = true;
    g.add(ring); reg('edge', ring);
    const core = new THREE.Mesh(new THREE.SphereGeometry(0.06, 24, 16), matAmber);
    g.add(core); reg('edge', core);
    const sp = glow(AMBER, 0.75, 0.6); g.add(sp);
    const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.55, 8), matPlate);
    stem.position.set(0, -0.45, 0); g.add(stem);
    scene.add(g);
    nodeRoots.edge = g;
    hl.edge = [core];
  })();

  // ---------- host + 3 VM ----------
  const hostG = new THREE.Group();
  hostG.position.set(0.42, 0, -0.12);
  scene.add(hostG);
  (function () {
    const base = new THREE.Mesh(new RoundedBoxGeometry(1.9, 0.2, 1.38, 3, 0.03), matBody);
    base.position.y = 0.1; base.castShadow = true; base.receiveShadow = true;
    hostG.add(base); reg('host', base);
    const strip = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.012, 0.012), matTeal);
    strip.position.set(0, 0.115, 0.7);
    hostG.add(strip); reg('host', strip);
    const sp = glow(TEAL, 1.6, 0.25); sp.position.set(0, 0.15, 0); hostG.add(sp);
    // kaki
    [[-0.82, -0.58], [0.82, -0.58], [-0.82, 0.58], [0.82, 0.58]].forEach(([x, z]) => {
      const f = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.06, 0.08, 12), matPlate);
      f.position.set(x, 0.04, z); f.castShadow = true; hostG.add(f);
    });
    nodeRoots.host = hostG;
    hl.host = [strip];
  })();

  const vmDefs = [
    { id: 'vm101', x: -0.56, z: 0.1, em: matTeal, label: 'VM101' },
    { id: 'vm102', x: 0.02, z: -0.2, em: matAmber, label: 'VM102' },
    { id: 'vm100', x: 0.6, z: 0.12, em: matTeal, label: 'VM100' },
  ];
  vmDefs.forEach((v) => {
    const g = new THREE.Group();
    g.position.set(v.x, 0.2, v.z);
    const cube = new THREE.Mesh(new RoundedBoxGeometry(0.5, 0.26, 0.5, 3, 0.03), matBody2);
    cube.position.y = 0.13; cube.castShadow = true;
    g.add(cube); reg(v.id, cube);
    const band = new THREE.Mesh(new THREE.BoxGeometry(0.4, 0.018, 0.018), v.em);
    band.position.set(0, 0.2, 0.255); g.add(band);
    const led = new THREE.Mesh(new THREE.SphereGeometry(0.016, 12, 8), v.em);
    led.position.set(0.17, 0.07, 0.255); g.add(led);
    hostG.add(g);
    nodeRoots[v.id] = g;
    hl[v.id] = [band, led];
    v.group = g;
  });
  const vmWorld = (id) => {
    const v = vmDefs.find((x) => x.id === id);
    return new THREE.Vector3(hostG.position.x + v.x, 0.33, hostG.position.z + v.z);
  };

  // ---------- lapangan (Prima Karya) ----------
  const fieldG = new THREE.Group();
  fieldG.position.set(2.12, 0, 1.08);
  scene.add(fieldG);
  (function () {
    const plate = new THREE.Mesh(new RoundedBoxGeometry(1.25, 0.12, 1.0, 3, 0.04), matBody);
    plate.position.y = 0.06; plate.castShadow = true; plate.receiveShadow = true;
    fieldG.add(plate); reg('field', plate);
    // NVR
    const nvr = new THREE.Mesh(new RoundedBoxGeometry(0.38, 0.14, 0.32, 2, 0.02), matBody2);
    nvr.position.set(-0.24, 0.19, -0.2); nvr.castShadow = true;
    fieldG.add(nvr); reg('field', nvr);
    for (let i = 0; i < 4; i++) {
      const l = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.012, 0.012), i < 2 ? matTeal : matAmber);
      l.position.set(-0.36 + i * 0.06, 0.19, -0.045); fieldG.add(l);
    }
    // 3 kamera CCTV
    [[0.22, 0.2, -0.28], [0.42, 0.2, -0.1], [0.3, 0.2, 0.14]].forEach(([x, y, z]) => {
      const c = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.2, 14), matBody2);
      c.rotation.x = Math.PI / 2; c.rotation.z = 0.4;
      c.position.set(x, y + 0.02, z); c.castShadow = true;
      fieldG.add(c); reg('field', c);
      const lens = new THREE.Mesh(new THREE.CylinderGeometry(0.028, 0.028, 0.012, 14), matTeal);
      lens.rotation.x = Math.PI / 2;
      lens.position.set(x, y + 0.02, z + 0.1); fieldG.add(lens);
      const post = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.16, 8), matPlate);
      post.position.set(x, y - 0.08, z); fieldG.add(post);
    });
    // PC klien
    const pc = new THREE.Mesh(new RoundedBoxGeometry(0.34, 0.2, 0.26, 2, 0.02), matBody2);
    pc.position.set(-0.28, 0.22, 0.3); pc.castShadow = true;
    fieldG.add(pc); reg('field', pc);
    const pcLed = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.014, 0.014), matTeal);
    pcLed.position.set(-0.28, 0.26, 0.43); fieldG.add(pcLed);
    const sp = glow(AMBER, 1.3, 0.22); sp.position.set(0.1, 0.3, 0); fieldG.add(sp);
    nodeRoots.field = fieldG;
    hl.field = [];
  })();

  // ---------- kabel + paket ----------
  const cableMat = new THREE.MeshStandardMaterial({ color: 0x2c6f68, roughness: 0.6, metalness: 0.1 });
  const cableMat2 = new THREE.MeshStandardMaterial({ color: 0x6b5a34, roughness: 0.6, metalness: 0.1 });
  function addCable(pts, mat = cableMat, r = 0.012) {
    const curve = new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)));
    const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 40, r, 6, false), mat);
    tube.castShadow = true;
    scene.add(tube);
    return curve;
  }
  const v101 = vmWorld('vm101'), v102 = vmWorld('vm102'), v100 = vmWorld('vm100');

  const flows = [];
  // pengunjung → edge
  flows.push({ curve: addCable([[-2.45, 0.92, 0.92], [-2.1, 1.45, 0.78], [-1.62, 1.42, 0.62], [-1.2, 1.14, 0.44]]), n: 5, speed: 0.16, hex: AMBER });
  // edge → VM101 (tunnel)
  flows.push({ curve: addCable([[-1.26, 1.0, 0.42], [-1.0, 0.78, 0.34], [-0.56, 0.95, 0.22], [v101.x - 0.02, 0.62, v101.z + 0.06]]), n: 7, speed: 0.14, hex: AMBER });
  // VM101 → VM102 (dalam host)
  flows.push({ curve: addCable([[v101.x + 0.12, 0.55, v101.z], [v101.x + 0.3, 0.68, v101.z - 0.16], [v102.x, 0.68, v102.z], [v102.x - 0.04, 0.56, v102.z + 0.02]], cableMat, 0.008), n: 4, speed: 0.22, hex: TEAL });
  // VM101 → VM100
  flows.push({ curve: addCable([[v101.x + 0.1, 0.52, v101.z + 0.1], [0.0, 0.86, 0.34], [0.42, 0.86, 0.3], [v100.x - 0.06, 0.56, v100.z + 0.08]], cableMat, 0.008), n: 4, speed: 0.2, hex: TEAL });
  // lapangan: CCTV → NVR
  flows.push({ curve: addCable([[2.34, 0.3, 0.8], [2.22, 0.44, 0.72], [2.02, 0.4, 0.82], [1.93, 0.3, 0.92]], cableMat, 0.008), n: 3, speed: 0.3, hex: TEAL });
  flows.push({ curve: addCable([[2.54, 0.3, 0.98], [2.38, 0.5, 0.86], [2.12, 0.42, 0.84], [1.96, 0.3, 0.88]], cableMat, 0.008), n: 3, speed: 0.26, hex: TEAL });
  flows.push({ curve: addCable([[2.42, 0.3, 1.22], [2.22, 0.46, 1.02], [2.02, 0.4, 0.94], [1.94, 0.3, 0.9]], cableMat, 0.008), n: 3, speed: 0.28, hex: TEAL });
  flows.push({ curve: addCable([[1.88, 0.26, 0.88], [1.8, 0.42, 1.0], [1.8, 0.42, 1.2], [1.84, 0.3, 1.38]], cableMat2, 0.008), n: 3, speed: 0.3, hex: AMBER });

  let totalPk = 0;
  flows.forEach((f) => { totalPk += f.n; });
  const pkGeo = new THREE.SphereGeometry(0.024, 10, 8);
  const pkMat = new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false });
  const pk = new THREE.InstancedMesh(pkGeo, pkMat, totalPk);
  pk.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  const pkColor = new Float32Array(totalPk * 3);
  const cTmp = new THREE.Color();
  let pi0 = 0;
  flows.forEach((f) => {
    f.offset = pi0;
    cTmp.set(f.hex);
    for (let i = 0; i < f.n; i++) {
      const idx = pi0 + i;
      cTmp.set(f.hex);
      cTmp.multiplyScalar(0.85);
      pkColor[idx * 3] = cTmp.r; pkColor[idx * 3 + 1] = cTmp.g; pkColor[idx * 3 + 2] = cTmp.b;
    }
    pi0 += f.n;
  });
  pk.instanceColor = new THREE.InstancedBufferAttribute(pkColor, 3);
  scene.add(pk);
  const m4 = new THREE.Matrix4();

  // ---------- label HTML + orbit ----------
  const orbit = new Orbit(canvas, { minPitch: -0.28, maxPitch: 0.42, sens: 0.005, yaw: 0, pitch: 0 });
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

  const focus = new Tween(0, 0.7, easeInOut);
  let focusDev = null;

  function itemFor(id) {
    const d = DEV[id];
    return { id: d.id, k: d.k, total: '0' + TOTAL, t: d.t, b: d.b, m: d.m };
  }
  function pick(id) {
    selected = id;
    if (id) { focusDev = id; focus.set(1, 0.75); info && info.set(itemFor(id)); }
    else { focus.set(0, 0.6); focusDev = null; info && info.clear(); }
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

  // label chip HTML
  const labelBox = document.getElementById('labels');
  const labels = [];
  if (labelBox) {
    Object.keys(DEV).forEach((id) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'node-label mono';
      b.dataset.node = id;
      b.textContent = DEV[id].t.id.split(' · ')[0].split(' — ')[0];
      b.addEventListener('click', () => pick(id === selected ? null : id));
      labelBox.appendChild(b);
      labels.push({ id, el: b });
    });
  }
  function langRefresh() {
    const en = document.documentElement.dataset.lang === 'en';
    labels.forEach((L) => { L.el.textContent = (en ? DEV[L.id].t.en : DEV[L.id].t.id).split(' · ')[0].split(' — ')[0]; });
  }
  new MutationObserver(langRefresh).observe(document.documentElement, { attributes: true, attributeFilter: ['data-lang'] });

  // ---------- scroll vantage ----------
  const grid = document.querySelector('.home-grid');
  let scrollP = 0;
  function readScroll() {
    if (!grid || grid.offsetParent === null) return;
    const top = grid.getBoundingClientRect().top + window.scrollY;
    const span = Math.max(1, grid.offsetHeight - window.innerHeight);
    scrollP = clamp((window.scrollY - top) / span);
  }
  window.addEventListener('scroll', readScroll, { passive: true });

  const V = [
    { p: new THREE.Vector3(1.9, 4.0, 9.9), t: new THREE.Vector3(-0.12, 0.35, 0.5) },
    { p: new THREE.Vector3(0.52, 1.05, 2.15), t: new THREE.Vector3(0.16, 0.42, -0.02) },
    { p: new THREE.Vector3(2.0, 0.95, 2.5), t: new THREE.Vector3(2.05, 0.26, 1.02) },
  ];
  const baseP = new THREE.Vector3().copy(V[0].p);
  const baseT = new THREE.Vector3().copy(V[0].t);
  const scrollPv = new THREE.Vector3(), scrollTv = new THREE.Vector3();
  function scrollVantage(outP, outT) {
    const p = scrollP;
    if (p < 0.5) {
      const k = smooth(p * 2);
      outP.lerpVectors(V[0].p, V[1].p, k);
      outT.lerpVectors(V[0].t, V[1].t, k);
    } else {
      const k = smooth((p - 0.5) * 2);
      outP.lerpVectors(V[1].p, V[2].p, k);
      outT.lerpVectors(V[1].t, V[2].t, k);
    }
  }
  function nodeVantage(id) {
    const c = new THREE.Vector3();
    nodeRoots[id].getWorldPosition(c);
    const dir = new THREE.Vector3().subVectors(camera.position, c).setY(0).normalize();
    if (!isFinite(dir.x)) dir.set(0, 0, 1);
    return { p: c.clone().addScaledVector(dir, 1.25).setY(c.y + 0.55), t: c.clone() };
  }

  const stage = canvas.parentElement;
  let W = 1, H2 = 1;
  function resize() {
    const r = stage.getBoundingClientRect();
    W = Math.max(1, Math.round(r.width));
    H2 = Math.max(1, Math.round(r.height));
    renderer.setSize(W, H2, false);
    camera.aspect = W / H2;
    camera.fov = camera.aspect < 0.9 ? 36 + (0.9 - camera.aspect) * 16 : 36;
    camera.updateProjectionMatrix();
  }
  resize();
  const ro = new ResizeObserver(resize);
  ro.observe(stage);

  const v3 = new THREE.Vector3();
  let raf = 0, t0 = performance.now(), t = 0, visible = true;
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

    // kamera: scroll vantage → fokus node → offset orbit pengguna
    scrollVantage(scrollPv, scrollTv);
    const fv = focus.step(dt);
    if (focusDev) {
      const nv = nodeVantage(focusDev);
      scrollPv.lerp(nv.p, fv);
      scrollTv.lerp(nv.t, fv);
    }
    baseP.copy(scrollPv);
    baseT.copy(scrollTv);
    // orbit: putar posisi kamera mengelilingi target (yaw di sumbu Y, pitch kecil)
    const off = v3.subVectors(baseP, baseT);
    const rad = off.length();
    const az = Math.atan2(off.x, off.z) + orbit.yaw;
    const el = Math.asin(clamp(off.y / rad, -1, 1)) + orbit.pitch;
    const elc = clamp(el, -0.15, 1.25);
    camera.position.set(baseT.x + Math.sin(az) * Math.cos(elc) * rad, baseT.y + Math.sin(elc) * rad, baseT.z + Math.cos(az) * Math.cos(elc) * rad);
    camera.lookAt(baseT);

    // paket
    let idx = 0;
    for (let fi = 0; fi < flows.length; fi++) {
      const f = flows[fi];
      for (let i = 0; i < f.n; i++) {
        const u = ((t * f.speed + i / f.n) % 1 + 1) % 1;
        const p = f.curve.getPointAt(u);
        m4.makeTranslation(p.x, p.y, p.z);
        pk.setMatrixAt(idx++, m4);
      }
    }
    pk.instanceMatrix.needsUpdate = true;

    // raycast
    if (pointerDirty) {
      pointerDirty = false;
      if (pointerIn && !orbit.drag) {
        raycaster.setFromCamera(ndc, camera);
        const hit = raycaster.intersectObjects(hits, false)[0];
        const id = hit ? hit.object.userData.dev : null;
        if (id !== hovered) hovered = id;
        canvas.style.cursor = id ? 'pointer' : 'grab';
        if (!selected && info) { if (id) info.set(itemFor(id)); else info.clear(); }
      }
    }

    // highlight (emissive node naik, glow halus)
    Object.keys(hl).forEach((id) => {
      const on = id === selected ? 1 : id === hovered ? 0.75 : 0;
      hl[id].forEach((m) => {
        if (!m.userData.base) m.userData.base = m.material.emissiveIntensity || 1;
        m.material.emissiveIntensity = m.userData.base * (1 + on * 1.6 + 0.12 * Math.sin(t * 3 + m.id));
      });
      const root = nodeRoots[id];
      if (root) {
        const targetScale = 1 + on * 0.035;
        root.scale.x += (targetScale - root.scale.x) * Math.min(1, dt * 9);
        root.scale.y = root.scale.x;
        root.scale.z = root.scale.x;
      }
    });

    renderer.render(scene, camera);

    // label chip: proyeksikan, sembunyikan kalau bertumpuk
    if (labels.length) {
      const placed = [];
      const order = [];
      labels.forEach((L) => order.push(L));
      order.sort((a, b) => {
        const pa = nodeRoots[a.id].getWorldPosition(new THREE.Vector3());
        const pb = nodeRoots[b.id].getWorldPosition(new THREE.Vector3());
        return pa.distanceTo(camera.position) - pb.distanceTo(camera.position);
      });
      order.forEach((L) => {
        const root = nodeRoots[L.id];
        root.getWorldPosition(v3);
        v3.y += 0.24;
        const pp = v3.clone().project(camera);
        const x = (pp.x * 0.5 + 0.5) * W;
        const y = (-pp.y * 0.5 + 0.5) * H2;
        const vis = pp.z < 1 && x > 8 && x < W - 8 && y > 8 && y < H2 - 8;
        if (!vis) { L.el.style.opacity = '0'; L.el.style.pointerEvents = 'none'; L.el.dataset.hid = '1'; return; }
        const bw = L.el.offsetWidth || 90, bh = L.el.offsetHeight || 26;
        const rect = { x: x - bw / 2, y: y - bh - 10, w: bw, h: bh };
        const clash = placed.some((r) => !(rect.x + rect.w < r.x || rect.x > r.x + r.w || rect.y + rect.h < r.y || rect.y > r.y + r.h));
        if (clash) { L.el.style.opacity = '0'; L.el.style.pointerEvents = 'none'; L.el.dataset.hid = '1'; return; }
        placed.push(rect);
        L.el.dataset.hid = '0';
        L.el.style.opacity = '1';
        L.el.style.pointerEvents = 'auto';
        L.el.style.transform = 'translate(' + Math.round(rect.x) + 'px,' + Math.round(rect.y) + 'px)';
        L.el.classList.toggle('is-on', L.id === selected || L.id === hovered);
      });
    }
  }
  raf = requestAnimationFrame(frame);

  live = {
    stats: () => ({ calls: renderer.info.render.calls, tris: renderer.info.render.triangles, dpr: renderer.getPixelRatio(), renderer: rname, soft, webgl: 2, labels: labels.map((L) => ({ id: L.id, hid: L.el.dataset.hid })) }),
    dispose: () => {
      cancelAnimationFrame(raf); ro.disconnect(); io.disconnect();
      window.removeEventListener('scroll', readScroll);
      window.removeEventListener('resize', resize);
      orbit.dispose();
      scene.traverse((o) => { if (o.geometry) o.geometry.dispose(); if (o.material) (Array.isArray(o.material) ? o.material : [o.material]).forEach((m) => m.dispose()); });
      envTex.dispose();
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
    console.error('[r3-2] gagal inisialisasi WebGL', err);
    return false;
  }
}
export function disposeScene() { if (live) { live.dispose(); window.__r3Stats = null; window.__r3Pick = null; } }
