// scene1.js — r3-1 "RAK": rak server 12U prosedural (Three.js r169), orbit drag, raycast hover/klik, scroll = kamera turun rak.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { Orbit, clamp, lerp, smooth, easeOut, easeInOut, detectRenderer, makeInfo, Tween } from './core.js';

const U = 0.04445, BASE = 0.070, INNER_W = 0.482, DEPTH = 0.40, FRONT_Z = 0.2305;
const unitY = (i) => BASE + i * U;

const TEAL = 0x1f6f6b, TEAL_HI = 0x3aa79e, AMBER = 0xd79a3c;
const TOTAL = 6;

// Metadata 6 perangkat. k = nomor di daftar "Perangkat di rak" (kiri bawah hero).
const DEV = {
  nvr: {
    id: 'nvr', k: '01',
    t: { id: 'NVR — 100+ titik CCTV', en: 'NVR — 100+ CCTV endpoints' },
    b: {
      id: 'Kamera, NVR, dan jalur jaringan untuk puluhan klien perusahaan dan retail. 100+ titik CCTV terpasang dan dirawat.',
      en: 'Cameras, NVRs and network runs for dozens of corporate and retail clients. 100+ CCTV endpoints installed and maintained.',
    },
    m: { id: '100+ titik · puluhan klien', en: '100+ endpoints · dozens of clients' },
  },
  proxmox: {
    id: 'proxmox', k: '02',
    t: { id: 'Proxmox VE — host homelab', en: 'Proxmox VE — homelab host' },
    b: {
      id: 'Tiga VM di satu host: VM101 app-server (nginx, situs ini), VM102 mon-server (Grafana, Prometheus, Loki), VM100 ai-server.',
      en: 'Three VMs on one host: VM101 app-server (nginx, this site), VM102 mon-server (Grafana, Prometheus, Loki), VM100 ai-server.',
    },
    m: { id: '3 VM · Linux · nginx', en: '3 VMs · Linux · nginx' },
  },
  router: {
    id: 'router', k: '03',
    t: { id: 'MikroTik Router', en: 'MikroTik Router' },
    b: {
      id: 'Sertifikasi MTCNA 2602NA6309 (Februari 2026 sampai Februari 2029). Konfigurasi routing dan jaringan klien.',
      en: 'MTCNA certified 2602NA6309 (February 2026 to February 2029). Routing and client network configuration.',
    },
    m: { id: 'MTCNA 2602NA6309', en: 'MTCNA 2602NA6309' },
  },
  switch: {
    id: 'switch', k: '04',
    t: { id: 'Switch 24 port', en: '24-port switch' },
    b: {
      id: 'LAN/WLAN klien dan homelab: penarikan kabel, penataan port, penanda titik.',
      en: 'Client LAN/WLAN and homelab: cable runs, port layout, endpoint labelling.',
    },
    m: { id: 'LAN/WLAN · kabel', en: 'LAN/WLAN · cabling' },
  },
  patch: {
    id: 'patch', k: '05',
    t: { id: 'Patch panel 24 port', en: '24-port patch panel' },
    b: {
      id: 'Titik terminasi kabel rak supaya tiap jalur gampang dilacak.',
      en: 'Termination point for rack cabling so every run is easy to trace.',
    },
    m: { id: 'terminasi · pelacakan', en: 'termination · tracing' },
  },
  pdu: {
    id: 'pdu', k: '06',
    t: { id: 'PDU — daya rak', en: 'PDU — rack power' },
    b: {
      id: 'Satu saluran daya untuk semua unit di rak.',
      en: 'One power feed for every unit in the rack.',
    },
    m: { id: 'daya', en: 'power' },
  },
};

const SLOTS = [
  { id: 'pdu', u: 0, h: 1 },
  { id: 'nvr', u: 1, h: 2 },
  { id: 'proxmox', u: 3, h: 2 },
  { id: 'switch', u: 6, h: 1 },
  { id: 'patch', u: 7, h: 1 },
  { id: 'router', u: 9, h: 1 },
];

let live = null;

function build(canvas, info) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  const { name: rname, soft } = detectRenderer(renderer);
  const dpr = Math.min(window.devicePixelRatio || 1, soft ? 1 : 1.75);
  renderer.setPixelRatio(dpr);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.06;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(32, 1, 0.05, 30);

  const pmrem = new THREE.PMREMGenerator(renderer);
  const envTex = pmrem.fromScene(new RoomEnvironment(), 0.05).texture;
  pmrem.dispose();
  scene.environment = envTex;
  scene.environmentIntensity = 0.5;

  // ---- lampu ----
  const hemi = new THREE.HemisphereLight(0xfff6e4, 0xb9ad94, 0.5);
  scene.add(hemi);
  const key = new THREE.DirectionalLight(0xfff0d2, 2.3);
  key.position.set(1.5, 2.3, 1.8);
  key.castShadow = true;
  key.shadow.mapSize.set(soft ? 1024 : 2048, soft ? 1024 : 2048);
  key.shadow.camera.left = -1.1; key.shadow.camera.right = 1.1;
  key.shadow.camera.top = 1.3; key.shadow.camera.bottom = -0.4;
  key.shadow.camera.near = 0.5; key.shadow.camera.far = 6;
  key.shadow.normalBias = 0.012;
  key.shadow.radius = 3;
  scene.add(key);
  const fill = new THREE.DirectionalLight(0xd6e9e5, 0.55);
  fill.position.set(-1.8, 0.9, 1.1);
  scene.add(fill);
  const rim = new THREE.PointLight(0x2fb3a8, 3.2, 4.5, 2);
  rim.position.set(-0.9, 0.55, -0.9);
  scene.add(rim);

  // ---- material ----
  const matRack = new THREE.MeshStandardMaterial({ color: 0x9a9486, roughness: 0.52, metalness: 0.42 });
  const matRackDark = new THREE.MeshStandardMaterial({ color: 0x5c574c, roughness: 0.5, metalness: 0.45 });
  const matBody = new THREE.MeshStandardMaterial({ color: 0x1d1b18, roughness: 0.55, metalness: 0.35 });
  const matFront = new THREE.MeshStandardMaterial({ color: 0x2b2823, roughness: 0.5, metalness: 0.4 });
  const matPlate = new THREE.MeshStandardMaterial({ color: 0x35312b, roughness: 0.62, metalness: 0.25 });
  const matBlack = new THREE.MeshStandardMaterial({ color: 0x0d0c0b, roughness: 0.7, metalness: 0.1 });
  const matChain = new THREE.MeshStandardMaterial({ color: 0x8b8578, roughness: 0.45, metalness: 0.6 });
  const mkLed = (hex) => new THREE.MeshStandardMaterial({ color: hex, emissive: hex, emissiveIntensity: 2.2, roughness: 0.35, metalness: 0 });
  const matLedTeal = mkLed(TEAL_HI);
  const matLedAmber = mkLed(AMBER);
  const matLedDim = new THREE.MeshStandardMaterial({ color: 0x18211f, roughness: 0.5, metalness: 0.2 });

  const leds = [];
  const addLed = (parent, mat, x, y, z, w = 0.006, h = 0.006) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, 0.004), mat);
    m.position.set(x, y, z);
    parent.add(m);
    leds.push({ mat: mat.clone ? mat : mat, base: 2.2, ph: Math.random() * 6.28, sp: 1.2 + Math.random() * 2.4 });
    return m;
  };

  // ---- lantai / pedestal ----
  const disc = new THREE.Mesh(new THREE.CircleGeometry(1.35, 64), new THREE.MeshStandardMaterial({ color: 0xede9dd, roughness: 0.95, metalness: 0 }));
  disc.rotation.x = -Math.PI / 2;
  disc.position.y = -0.001;
  disc.receiveShadow = true;
  scene.add(disc);
  const shadowCatcher = new THREE.Mesh(new THREE.CircleGeometry(1.8, 48), new THREE.ShadowMaterial({ opacity: 0.26 }));
  shadowCatcher.rotation.x = -Math.PI / 2;
  shadowCatcher.position.y = 0.0005;
  shadowCatcher.receiveShadow = true;
  scene.add(shadowCatcher);

  // ---- kabinet 12U ----
  const H = unitY(12) - BASE;
  const topY = unitY(12);
  const rack = new THREE.Group();
  scene.add(rack);

  const addM = (mesh, x, y, z) => { mesh.position.set(x, y, z); mesh.castShadow = true; mesh.receiveShadow = true; rack.add(mesh); return mesh; };

  // kaki
  const feetGeo = new THREE.CylinderGeometry(0.016, 0.018, 0.04, 16);
  [[-0.26, -0.22], [0.26, -0.22], [-0.26, 0.22], [0.26, 0.22]].forEach(([x, z]) => addM(new THREE.Mesh(feetGeo, matRackDark), x, 0.02, z));

  // pelat bawah & atas
  addM(new THREE.Mesh(new RoundedBoxGeometry(0.62, 0.03, 0.56, 2, 0.008), matRack), 0, BASE - 0.015, 0);
  addM(new THREE.Mesh(new RoundedBoxGeometry(0.62, 0.03, 0.56, 2, 0.008), matRack), 0, topY + 0.015, 0);

  // tiang
  const postH = topY - BASE + 0.03;
  const postY = (topY + BASE) / 2;
  [[-0.285, 0.245], [0.285, 0.245], [-0.285, -0.245], [0.285, -0.245]].forEach(([x, z]) => addM(new THREE.Mesh(new RoundedBoxGeometry(0.032, postH, 0.032, 2, 0.005), matRack), x, postY, z));

  // dinding samping & belakang
  addM(new THREE.Mesh(new THREE.BoxGeometry(0.008, postH - 0.04, 0.50), matRackDark), -0.288, postY, 0);
  addM(new THREE.Mesh(new THREE.BoxGeometry(0.008, postH - 0.04, 0.50), matRackDark), 0.288, postY, 0);
  addM(new THREE.Mesh(new THREE.BoxGeometry(0.56, postH - 0.04, 0.008), matRackDark), 0, postY, -0.262);

  // rel cage + mur kandang (instanced)
  [-0.247, 0.247].forEach((x) => {
    addM(new THREE.Mesh(new THREE.BoxGeometry(0.022, H + 0.01, 0.012), matChain), x, BASE + H / 2, 0.212);
  });
  const nutGeo = new THREE.CircleGeometry(0.0042, 10);
  const nutMat = new THREE.MeshBasicMaterial({ color: 0x14120f });
  const nuts = new THREE.InstancedMesh(nutGeo, nutMat, 12 * 2 * 2);
  const m4 = new THREE.Matrix4();
  let ni = 0;
  for (let i = 0; i < 12; i++) {
    [-0.247, 0.247].forEach((x) => {
      [0.28, 0.72].forEach((f) => {
        m4.makeTranslation(x, unitY(i) + U * f, 0.2185);
        nuts.setMatrixAt(ni++, m4);
      });
    });
  }
  nuts.instanceMatrix.needsUpdate = true;
  rack.add(nuts);

  // ---- perangkat ----
  const hits = [];
  const groupOf = {};
  const hlTarget = {};
  const cableAnchors = { patch: [], switch: [] };
  const portX = (j) => -0.1875 + j * 0.0341;

  const frontPlateMats = new Map();

  for (const slot of SLOTS) {
    const g = new THREE.Group();
    const yb = unitY(slot.u);
    const yc = yb + (slot.h * U) / 2;
    const hh = slot.h * U - 0.005;
    rack.add(g);
    groupOf[slot.id] = g;
    hlTarget[slot.id] = 0;

    const body = new THREE.Mesh(new RoundedBoxGeometry(INNER_W, hh, DEPTH, 2, 0.006), matBody);
    body.position.set(0, yc, FRONT_Z - DEPTH / 2 - 0.006);
    body.castShadow = true;
    body.receiveShadow = true;
    g.add(body);

    const front = new THREE.Mesh(new RoundedBoxGeometry(INNER_W, hh, 0.014, 2, 0.004), matFront);
    front.position.set(0, yc, FRONT_Z - 0.007);
    front.castShadow = true;
    front.receiveShadow = true;
    g.add(front);

    // sorotan hover/klik
    const veil = new THREE.Mesh(
      new THREE.PlaneGeometry(INNER_W + 0.004, hh),
      new THREE.MeshBasicMaterial({ color: 0x2f8f88, transparent: true, opacity: 0, depthWrite: false })
    );
    veil.position.set(0, yc, FRONT_Z + 0.0009);
    veil.renderOrder = 2;
    g.add(veil);
    const edge = new THREE.LineSegments(
      new THREE.EdgesGeometry(new THREE.BoxGeometry(INNER_W + 0.006, hh + 0.002, 0.02)),
      new THREE.LineBasicMaterial({ color: TEAL, transparent: true, opacity: 0, depthTest: false })
    );
    edge.position.set(0, yc, FRONT_Z);
    edge.renderOrder = 3;
    g.add(edge);
    const hl = { veil, edge };

    const reg = (mesh) => { mesh.userData.dev = slot.id; hits.push(mesh); return mesh; };
    reg(body); reg(front);

    const add = (mesh, x, y, z) => { mesh.position.set(x, y, z); mesh.castShadow = true; g.add(mesh); reg(mesh); return mesh; };

    if (slot.id === 'pdu') {
      for (let i = 0; i < 7; i++) {
        add(new THREE.Mesh(new RoundedBoxGeometry(0.044, 0.026, 0.008, 2, 0.004), matBlack), -0.186 + i * 0.062, yc, FRONT_Z + 0.003);
      }
      const led = addLed(g, matLedAmber, 0.215, yc + 0.012, FRONT_Z + 0.004);
      reg(led);
    }

    if (slot.id === 'nvr') {
      for (let i = 0; i < 8; i++) {
        const bay = add(new THREE.Mesh(new RoundedBoxGeometry(0.045, 0.038, 0.012, 2, 0.004), matPlate), -0.195 + i * 0.052, yc, FRONT_Z + 0.004);
        add(new THREE.Mesh(new THREE.BoxGeometry(0.004, 0.03, 0.004), matBlack), -0.195 + i * 0.052, yc, FRONT_Z + 0.011);
        void bay;
      }
      const l1 = addLed(g, matLedTeal, 0.215, yc + 0.014, FRONT_Z + 0.004);
      const l2 = addLed(g, matLedAmber, 0.215, yc - 0.006, FRONT_Z + 0.004);
      reg(l1); reg(l2);
    }

    if (slot.id === 'proxmox') {
      for (let i = 0; i < 4; i++) {
        add(new THREE.Mesh(new RoundedBoxGeometry(0.098, 0.034, 0.014, 2, 0.004), matPlate), -0.18 + i * 0.106, yc, FRONT_Z + 0.005);
        add(new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.005, 0.004), matBlack), -0.18 + i * 0.106, yc, FRONT_Z + 0.013);
      }
      const strip = add(new THREE.Mesh(new THREE.BoxGeometry(0.108, 0.006, 0.004), matLedTeal), 0.176, yc + 0.013, FRONT_Z + 0.004);
      void strip;
      const l1 = addLed(g, matLedAmber, 0.176, yc - 0.01, FRONT_Z + 0.004);
      reg(l1);
      // buka celah ventilasi halus
      for (let i = 0; i < 10; i++) add(new THREE.Mesh(new THREE.BoxGeometry(0.004, 0.02, 0.002), matBlack), 0.128 + (i % 5) * 0.008, yc + (i < 5 ? 0.008 : -0.014), FRONT_Z + 0.004);
    }

    if (slot.id === 'switch') {
      for (let r = 0; r < 2; r++) {
        for (let j = 0; j < 12; j++) {
          const px = portX(j), py = yc + (r === 0 ? 0.011 : -0.012);
          add(new THREE.Mesh(new THREE.BoxGeometry(0.026, 0.014, 0.006), matBlack), px, py, FRONT_Z + 0.004);
          const led = addLed(g, matLedTeal, px, py + (r === 0 ? 0.0115 : -0.0115) * 1.0, FRONT_Z + 0.004, 0.004, 0.004);
          led.material = r === 0 ? matLedTeal : matLedAmber;
          reg(led);
        }
      }
      cableAnchors.switch.push(new THREE.Vector3(portX(2), yc + 0.011, FRONT_Z + 0.012), new THREE.Vector3(portX(3), yc + 0.011, FRONT_Z + 0.012), new THREE.Vector3(portX(4), yc - 0.012, FRONT_Z + 0.012), new THREE.Vector3(portX(5), yc - 0.012, FRONT_Z + 0.012), new THREE.Vector3(portX(6), yc + 0.011, FRONT_Z + 0.012), new THREE.Vector3(portX(7), yc - 0.012, FRONT_Z + 0.012));
    }

    if (slot.id === 'patch') {
      for (let r = 0; r < 2; r++) {
        for (let j = 0; j < 12; j++) {
          const px = portX(j), py = yc + (r === 0 ? 0.011 : -0.012);
          add(new THREE.Mesh(new THREE.BoxGeometry(0.026, 0.014, 0.006), matPlate), px, py, FRONT_Z + 0.004);
          add(new THREE.Mesh(new THREE.BoxGeometry(0.016, 0.008, 0.004), matBlack), px, py, FRONT_Z + 0.006);
        }
      }
      cableAnchors.patch.push(new THREE.Vector3(portX(2), yc - 0.012, FRONT_Z + 0.012), new THREE.Vector3(portX(3), yc + 0.011, FRONT_Z + 0.012), new THREE.Vector3(portX(4), yc + 0.011, FRONT_Z + 0.012), new THREE.Vector3(portX(5), yc + 0.011, FRONT_Z + 0.012), new THREE.Vector3(portX(6), yc - 0.012, FRONT_Z + 0.012), new THREE.Vector3(portX(7), yc + 0.011, FRONT_Z + 0.012));
    }

    if (slot.id === 'router') {
      for (let j = 0; j < 8; j++) add(new THREE.Mesh(new THREE.BoxGeometry(0.026, 0.014, 0.006), matBlack), portX(j) - 0.03, yc - 0.004, FRONT_Z + 0.004);
      const l1 = addLed(g, matLedTeal, 0.115, yc + 0.01, FRONT_Z + 0.004);
      const l2 = addLed(g, matLedAmber, 0.14, yc + 0.01, FRONT_Z + 0.004);
      reg(l1); reg(l2);
      // 2 antena condong ke depan
      const antMat = matBlack;
      [-0.2, 0.2].forEach((x) => {
        const a = new THREE.Mesh(new THREE.CylinderGeometry(0.0045, 0.006, 0.13, 10), antMat);
        a.position.set(x, yc + 0.05, FRONT_Z + 0.038);
        a.rotation.x = 0.42;
        a.castShadow = true;
        g.add(a);
        reg(a);
        const base = new THREE.Mesh(new THREE.CylinderGeometry(0.007, 0.007, 0.012, 10), matChain);
        base.position.set(x, yc + 0.004, FRONT_Z + 0.012);
        base.rotation.x = 0.42;
        g.add(base);
        reg(base);
      });
    }

    // pelat kosong (vent) di sisa U
    frontPlateMats.set(slot.id, front);
    groupOf[slot.id].userData.hl = hl;
  }

  // U kosong: pelat ventilasi
  const blanks = [5, 8, 10, 11];
  blanks.forEach((i) => {
    const yc = unitY(i) + U / 2;
    const p = new THREE.Mesh(new RoundedBoxGeometry(INNER_W, U - 0.005, 0.014, 2, 0.004), matPlate);
    p.position.set(0, yc, FRONT_Z - 0.007);
    p.castShadow = true; p.receiveShadow = true;
    rack.add(p);
    for (let j = 0; j < 9; j++) {
      const v = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.004, 0.002), matBlack);
      v.position.set(-0.2 + j * 0.05, yc, FRONT_Z + 0.002);
      rack.add(v);
    }
  });

  // ---- kabel patch → switch ----
  const cableMats = [new THREE.MeshStandardMaterial({ color: TEAL, roughness: 0.62, metalness: 0.05 }), new THREE.MeshStandardMaterial({ color: AMBER, roughness: 0.62, metalness: 0.05 })];
  for (let i = 0; i < 6; i++) {
    const a = cableAnchors.patch[i], b = cableAnchors.switch[i];
    if (!a || !b) continue;
    const out = 0.085 + i * 0.012;
    const mid = new THREE.Vector3(a.x + (i - 2.5) * 0.012, (a.y + b.y) / 2, 0.30 + out);
    const curve = new THREE.CatmullRomCurve3([
      a.clone(),
      new THREE.Vector3(a.x, a.y - 0.005, 0.265 + out * 0.4),
      mid,
      new THREE.Vector3(b.x, b.y + 0.008, 0.265 + out * 0.4),
      b.clone(),
    ]);
    const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 24, 0.0032, 6, false), cableMats[i % 2]);
    tube.castShadow = true;
    scene.add(tube);
  }

  // ---- kontrol kamera ----
  const orbit = new Orbit(canvas, { minPitch: -0.32, maxPitch: 0.5, yaw: 0, pitch: 0 });
  canvas.addEventListener('pointerdown', onDown);
  canvas.addEventListener('pointermove', onMove);
  canvas.addEventListener('pointerup', onUp);
  canvas.addEventListener('pointerleave', onLeave);

  const raycaster = new THREE.Raycaster();
  const ndc = new THREE.Vector2();
  let pointerDirty = false, pointerIn = false;
  let hovered = null, selected = null;
  let downX = 0, downY = 0, downT = 0;

  function onDown(e) { downX = e.clientX; downY = e.clientY; downT = performance.now(); }
  function onMove(e) {
    const r = canvas.getBoundingClientRect();
    ndc.x = ((e.clientX - r.left) / r.width) * 2 - 1;
    ndc.y = -((e.clientY - r.top) / r.height) * 2 + 1;
    pointerIn = true;
    pointerDirty = true;
  }
  function onLeave() { pointerIn = false; pointerDirty = true; }
  function onUp(e) {
    const moved = Math.abs(e.clientX - downX) + Math.abs(e.clientY - downY);
    if (moved < 8 && performance.now() - downT < 500) {
      if (hovered) pick(hovered);
      else if (selected) pick(null);
    }
  }

  const focus = new Tween(0, 0.55, easeInOut);
  let focusDev = null;

  function pick(id) {
    selected = id;
    if (id) { focusDev = id; focus.set(1, 0.55); info && info.set(itemFor(id)); }
    else { focus.set(0, 0.5); info && info.clear(); }
    syncIdx();
  }
  function itemFor(id) {
    const d = DEV[id];
    return { id: d.id, k: d.k, total: '0' + TOTAL, t: d.t, b: d.b, m: d.m };
  }
  function syncIdx() {
    document.querySelectorAll('.idx-item[data-dev]').forEach((b) => {
      const on = b.dataset.dev === selected;
      b.classList.toggle('is-on', on);
      b.setAttribute('aria-pressed', String(on));
    });
  }
  document.querySelectorAll('.idx-item[data-dev]').forEach((b) => {
    b.addEventListener('click', () => pick(b.dataset.dev === selected ? null : b.dataset.dev));
    b.addEventListener('pointerenter', () => { hovered = b.dataset.dev; hoverFromDom = true; });
    b.addEventListener('pointerleave', () => { if (hoverFromDom) { hovered = null; hoverFromDom = false; } });
    b.addEventListener('focus', () => { hovered = b.dataset.dev; hoverFromDom = true; });
    b.addEventListener('blur', () => { if (hoverFromDom) { hovered = null; hoverFromDom = false; } });
  });
  let hoverFromDom = false;

  // ---- scroll → kamera ----
  const grid = document.querySelector('.home-grid');
  let scrollP = 0;
  function readScroll() {
    if (!grid || grid.offsetParent === null) return;
    const top = grid.getBoundingClientRect().top + window.scrollY;
    const span = Math.max(1, grid.offsetHeight - window.innerHeight);
    scrollP = clamp((window.scrollY - top) / span);
  }
  window.addEventListener('scroll', readScroll, { passive: true });
  window.addEventListener('resize', resize);

  // ---- resize ----
  const stage = canvas.parentElement;
  let W = 1, H2 = 1;
  function resize() {
    const r = stage.getBoundingClientRect();
    W = Math.max(1, Math.round(r.width));
    H2 = Math.max(1, Math.round(r.height));
    renderer.setSize(W, H2, false);
    camera.aspect = W / H2;
    // layar tinggi: lebarkan fov vertikal supaya lebar objek tetap masuk
    camera.fov = camera.aspect < 0.9 ? 32 + (0.9 - camera.aspect) * 14 : 32;
    camera.updateProjectionMatrix();
  }
  resize();
  const ro = new ResizeObserver(resize);
  ro.observe(stage);

  // ---- loop ----
  let raf = 0, t0 = performance.now(), t = 0, running = true, visible = true;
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

    // kamera dasar dari scroll
    const sp = smooth(scrollP);
    let ty = lerp(0.555, 0.24, sp);
    let rr = lerp(1.92, 1.48, sp);
    let az = lerp(-0.32, 0.42, sp) + Math.sin(t * 0.22) * 0.012;
    let pol = lerp(1.30, 1.38, sp);

    // fokus ke perangkat
    const fv = focus.step(dt);
    if (fv > 0.001 && focusDev) {
      const s = SLOTS.find((x) => x.id === focusDev);
      const fy = unitY(s.u) + (s.h * U) / 2;
      ty = lerp(ty, fy, fv);
      rr = lerp(rr, 1.02, fv);
      pol = lerp(pol, 1.44, fv);
    }

    const az2 = az + orbit.yaw;
    const pol2 = clamp(pol + orbit.pitch, 0.4, 1.5);
    camera.position.set(Math.sin(az2) * Math.sin(pol2) * rr, ty + Math.cos(pol2) * rr, Math.sin(pol2) * Math.cos(az2) * rr);
    camera.lookAt(0, ty, 0.06);

    // raycast (hanya saat pointer bergerak)
    if (pointerDirty) {
      pointerDirty = false;
      if (pointerIn && !orbit.drag) {
        raycaster.setFromCamera(ndc, camera);
        const hit = raycaster.intersectObjects(hits, false)[0];
        const id = hit ? hit.object.userData.dev : null;
        hovered = id || (hoverFromDom ? hovered : null);
        canvas.style.cursor = id ? 'pointer' : 'grab';
        if (id && !selected && info) info.set(itemFor(id));
        else if (!id && !selected && info) info.clear();
      }
    }

    // sorotan
    for (const id in hlTarget) {
      const target = id === selected ? 1 : id === hovered ? 0.75 : 0;
      hlTarget[id] += (target - hlTarget[id]) * Math.min(1, dt * 10);
      const hl = groupOf[id]?.userData.hl;
      if (hl) {
        hl.veil.material.opacity = hlTarget[id] * 0.2;
        hl.edge.material.opacity = hlTarget[id] * 0.9;
      }
    }
    // LED berkedip
    for (let i = 0; i < leds.length; i++) {
      const L = leds[i];
      L.mat.emissiveIntensity = L.base * (0.62 + 0.38 * Math.sin(t * L.sp + L.ph));
    }
    renderer.render(scene, camera);
  }
  raf = requestAnimationFrame(frame);

  live = {
    stats: () => ({ calls: renderer.info.render.calls, tris: renderer.info.render.triangles, dpr: renderer.getPixelRatio(), renderer: rname, soft, webgl: 2 }),
    dispose: () => {
      running = false;
      cancelAnimationFrame(raf);
      ro.disconnect(); io.disconnect();
      window.removeEventListener('scroll', readScroll);
      window.removeEventListener('resize', resize);
      canvas.removeEventListener('pointerdown', onDown);
      canvas.removeEventListener('pointermove', onMove);
      canvas.removeEventListener('pointerup', onUp);
      canvas.removeEventListener('pointerleave', onLeave);
      orbit.dispose();
      scene.traverse((o) => { if (o.geometry) o.geometry.dispose(); if (o.material) { (Array.isArray(o.material) ? o.material : [o.material]).forEach((m) => m.dispose()); } });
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
    console.error('[r3-1] gagal inisialisasi WebGL', err);
    return false;
  }
}

export function disposeScene() {
  if (live) { const d = live.dispose; d(); window.__r3Stats = null; window.__r3Pick = null; }
}
