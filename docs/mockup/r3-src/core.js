// core.js — helper bersama 3 kandidat r3 (orbit drag, easing, kartu info, deteksi renderer)
import * as THREE from 'three';

export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (t) => t * t * (3 - 2 * t);
export const easeOut = (t) => 1 - Math.pow(1 - t, 3);
export const easeInOut = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
export const smoother = (t) => t * t * t * (t * (6 * t - 15) + 10);

/** Deteksi software rasterizer (SwiftShader/llvmpipe) supaya quality tier turun. */
export function detectRenderer(renderer) {
  try {
    const gl = renderer.getContext();
    const ext = gl.getExtension('WEBGL_debug_renderer_info');
    const name = ext ? gl.getParameter(ext.UNMASKED_RENDERER_WEBGL) : 'unknown';
    return { name: String(name), soft: /SwiftShader|Software|llvmpipe|Basic Render/i.test(String(name)) };
  } catch (e) {
    return { name: 'unknown', soft: false };
  }
}

/** Orbit drag sendiri (tanpa OrbitControls): yaw + pitch, tanpa wheel supaya scroll halaman tidak direbut. */
export class Orbit {
  constructor(el, opts = {}) {
    this.el = el;
    this.yaw = opts.yaw ?? 0;
    this.pitch = opts.pitch ?? 0;
    this.minPitch = opts.minPitch ?? -0.35;
    this.maxPitch = opts.maxPitch ?? 0.45;
    this.sx = opts.sens ?? 0.0055;
    this.sy = opts.sens ?? 0.0045;
    this.drag = false;
    this.moved = 0;
    this.vel = 0;
    this.damping = opts.damping ?? 0.9;
    this.enabled = true;
    this.px = 0;
    this.py = 0;
    this._down = (e) => {
      if (!this.enabled || (e.pointerType === 'mouse' && e.button !== 0)) return;
      this.drag = true;
      this.moved = 0;
      this.px = e.clientX;
      this.py = e.clientY;
      this.vel = 0;
      try { el.setPointerCapture(e.pointerId); } catch (err) { /* noop */ }
      el.classList.add('grabbing');
    };
    this._move = (e) => {
      if (!this.drag) return;
      const dx = e.clientX - this.px;
      const dy = e.clientY - this.py;
      this.px = e.clientX;
      this.py = e.clientY;
      this.yaw -= dx * this.sx;
      this.pitch = clamp(this.pitch + dy * this.sy, this.minPitch, this.maxPitch);
      this.vel = -dx * this.sx;
      this.moved += Math.abs(dx) + Math.abs(dy);
    };
    this._up = (e) => {
      if (!this.drag) return;
      this.drag = false;
      el.classList.remove('grabbing');
      try { el.releasePointerCapture(e.pointerId); } catch (err) { /* noop */ }
    };
    el.addEventListener('pointerdown', this._down);
    el.addEventListener('pointermove', this._move);
    el.addEventListener('pointerup', this._up);
    el.addEventListener('pointercancel', this._up);
  }
  step(dt) {
    if (!this.drag && Math.abs(this.vel) > 0.0002) {
      this.yaw += this.vel;
      this.vel *= Math.pow(this.damping, dt * 60);
    }
  }
  dispose() {
    this.el.removeEventListener('pointerdown', this._down);
    this.el.removeEventListener('pointermove', this._move);
    this.el.removeEventListener('pointerup', this._up);
    this.el.removeEventListener('pointercancel', this._up);
  }
}

/** Kartu info: default dari HTML, diisi scene saat hover/klik. Dua bahasa lewat document.documentElement.dataset.lang. */
export function makeInfo() {
  const box = document.getElementById('info');
  if (!box) return null;
  const def = box.innerHTML;
  const cur = () => (document.documentElement.dataset.lang === 'en' ? 'en' : 'id');
  const api = {
    show(item) {
      if (!item) { box.innerHTML = def; box.classList.remove('is-dev'); return; }
      const l = cur();
      box.classList.add('is-dev');
      box.dataset.dev = item.id;
      box.innerHTML =
        '<p class="mono info-k">' + item.k + ' / ' + item.total + '</p>' +
        '<h3 class="info-t">' + item.t[l] + '</h3>' +
        '<p class="info-b">' + item.b[l] + '</p>' +
        '<p class="mono info-m">' + item.m[l] + '</p>';
    },
    refresh() { if (box.dataset.dev && api.last) api.show(api.last); },
    last: null,
    set(item) { api.last = item; api.show(item); },
    clear() { api.last = null; api.show(null); },
  };
  new MutationObserver(() => api.refresh()).observe(document.documentElement, { attributes: true, attributeFilter: ['data-lang'] });
  return api;
}

/** Tween skalar sederhana. */
export class Tween {
  constructor(v = 0, dur = 0.4, ease = easeInOut) { this.v = v; this.from = v; this.to = v; this.t = 1; this.dur = dur; this.ease = ease; }
  set(to, dur = this.dur, from = this.v) { this.from = from; this.to = to; this.t = 0; this.dur = dur; return this; }
  step(dt) {
    if (this.t < 1) {
      this.t = Math.min(1, this.t + dt / this.dur);
      this.v = lerp(this.from, this.to, this.ease(this.t));
    }
    return this.v;
  }
  get done() { return this.t >= 1; }
}

export { THREE };
