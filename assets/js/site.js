/* dasril.my.id · KONSTELASI HOP — interaksi halaman (situs tetap terbaca penuh tanpa JS) */
(function(){
'use strict';
var doc = document.documentElement;
var page = doc.dataset.page || 'home';
var RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
var FINE = matchMedia('(pointer:fine)').matches;
var gsap = window.gsap, ST = window.ScrollTrigger, Split = window.SplitText;
var $ = function(s, r){ return (r || document).querySelector(s); };
var $$ = function(s, r){ return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

if (gsap && ST) gsap.registerPlugin(ST);
if (gsap && Split) gsap.registerPlugin(Split);

/* jam WITA (teks awal "WITA" sudah ada di HTML) */
var clk = $('[data-clock]');
if (clk) { try { clk.textContent = new Date().toLocaleTimeString('id-ID', {timeZone:'Asia/Makassar', hour:'2-digit', minute:'2-digit'}) + ' WITA'; } catch(e){} }

/* kursor cincin — hanya pointer:fine, tanpa reduced motion */
var ring = $('#ring');
if (ring && FINE && !RM) {
  document.addEventListener('pointermove', function(e){
    ring.classList.add('on');
    ring.style.transform = 'translate3d(' + e.clientX + 'px,' + e.clientY + 'px,0)';
  });
  document.addEventListener('pointerover', function(e){
    ring.classList.toggle('big', !!(e.target.closest && e.target.closest('a,button')));
  });
  document.addEventListener('pointerdown', function(){ ring.classList.remove('on'); });
}

/* gulir halus + anchor */
var lenis = null;
function scrollToAnchor(hash){
  var el = hash && document.querySelector(hash);
  if (!el) return;
  var y = el.getBoundingClientRect().top + window.scrollY - 70;
  if (lenis) lenis.scrollTo(y); else window.scrollTo(0, y);
}

/* veil transisi antar halaman: keluar 0,28 dtk lalu pindah */
var veil = $('#veil');
document.addEventListener('click', function(e){
  if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
  var a = e.target.closest ? e.target.closest('a[href]') : null;
  if (!a || a.target === '_blank' || a.hasAttribute('download')) return;
  var href = a.getAttribute('href');
  if (!href || href.charAt(0) === '#') {
    if (href && href.length > 1) { e.preventDefault(); scrollToAnchor(href); }
    return;
  }
  var url;
  try { url = new URL(a.href, location.href); } catch(err){ return; }
  if (url.origin !== location.origin) return;
  if (url.pathname === location.pathname && url.search === location.search) {
    if (url.hash) { e.preventDefault(); scrollToAnchor(url.hash); }
    return;
  }
  if (!veil || RM || !gsap) return; /* tanpa JS/GSAP: navigasi biasa */
  e.preventDefault();
  gsap.to(veil, {scaleY:1, transformOrigin:'50% 100%', duration:0.28, ease:'expo.inOut', onComplete:function(){ location.href = url.href; }});
});
window.addEventListener('pageshow', function(e){
  if (e.persisted && veil) { gsap ? gsap.set(veil, {scaleY:0}) : (veil.style.transform = 'scaleY(0)'); }
});

/* ---------- kanvas topologi 3D (home, >=980px, tanpa reduced motion) ---------- */
function initGL(stage){
  var canvas = $('#gl');
  var dataEl = $('#hopdata');
  if (!canvas || !dataEl) return;
  var data;
  try { data = JSON.parse(dataEl.textContent); } catch(e){ return; }
  var load = function(src){
    return new Promise(function(res, rej){
      var s = document.createElement('script'); s.src = src; s.onload = res; s.onerror = rej;
      document.head.appendChild(s);
    });
  };
  load(data.three || '/assets/vendor/three.topo.min.js').then(function(){
    var THREE = window.THREE;
    if (!THREE) return;
    var renderer;
    try { renderer = new THREE.WebGLRenderer({canvas:canvas, alpha:true, antialias:true}); }
    catch(err){ return; } /* WebGL gagal: tetap SVG statis */
    stage.classList.add('is-gl');
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
    var scene = new THREE.Scene();
    var camera = new THREE.PerspectiveCamera(38, 1, 0.1, 100);
    camera.position.set(0, 0.4, 10.4);
    var group = new THREE.Group(); scene.add(group);

    var col = function(v){ return new THREE.Color(v); };
    var cs = getComputedStyle(doc);
    var cStroke = col(cs.getPropertyValue('--stroke').trim() || '#8C8371');
    var cAccent = col(cs.getPropertyValue('--accent').trim() || '#DCA96E');
    var cFill   = col(cs.getPropertyValue('--surface').trim() || '#16140F');

    var pos = [
      [1.15, 0.35, 0.4], [2.35, 0.35, 0], [3.35, 0.35, 0],
      [4.45, 1.55, 0.3], [4.45, 0.35, 0], [4.45, -0.95, 0.3]
    ];
    var nodes = [];
    var geos = [
      new THREE.SphereGeometry(0.2, 24, 18),
      new THREE.BoxGeometry(0.52, 0.3, 0.1),
      new THREE.BoxGeometry(0.42, 0.24, 0.1),
      new THREE.BoxGeometry(0.58, 0.28, 0.1),
      new THREE.BoxGeometry(0.6, 0.3, 0.1),
      new THREE.BoxGeometry(0.58, 0.28, 0.1)
    ];
    var ringGeo = new THREE.RingGeometry(0.36, 0.395, 48);
    pos.forEach(function(p, i){
      var mat = new THREE.MeshBasicMaterial({color: cStroke.clone()});
      var mesh = new THREE.Mesh(geos[i], mat);
      mesh.position.set(p[0], p[1], p[2]);
      var rg = new THREE.Mesh(ringGeo, new THREE.MeshBasicMaterial({color: cAccent.clone(), transparent:true, opacity:0, side:THREE.DoubleSide}));
      rg.position.copy(mesh.position); rg.position.z -= 0.02;
      group.add(mesh); group.add(rg);
      nodes.push({mesh:mesh, ring:rg, mat:mat});
    });
    var linkDef = [[0,1],[1,2],[2,3],[2,4],[2,5]];
    var links = linkDef.map(function(pair){
      var a = pair[0], b = pair[1];
      var va = new THREE.Vector3(pos[a][0], pos[a][1], pos[a][2]);
      var vb = new THREE.Vector3(pos[b][0], pos[b][1], pos[b][2]);
      var ctrl = va.clone().lerp(vb, .5);
      if (Math.abs(pos[a][1] - pos[b][1]) > 0.2) ctrl.x = Math.max(va.x, vb.x) + 0.55;
      var curve = new THREE.QuadraticBezierCurve3(va, ctrl, vb);
      var geo = new THREE.BufferGeometry().setFromPoints(curve.getPoints(28));
      var mat = new THREE.LineBasicMaterial({color: cStroke.clone(), transparent:true, opacity:.5});
      group.add(new THREE.Line(geo, mat));
      return {mat:mat, a:a, b:b};
    });
    /* debu: 300 titik */
    var dustGeo = new THREE.BufferGeometry();
    var dp = new Float32Array(300 * 3);
    for (var di = 0; di < 300; di++){ dp[di*3] = (Math.random()-.5)*18; dp[di*3+1] = (Math.random()-.5)*9; dp[di*3+2] = -1 - Math.random()*7; }
    dustGeo.setAttribute('position', new THREE.BufferAttribute(dp, 3));
    var dust = new THREE.Points(dustGeo, new THREE.PointsMaterial({color: cStroke.clone(), size:.03, transparent:true, opacity:.45}));
    group.add(dust);

    /* label node (tombol DOM di atas kanvas) */
    var lbox = $('#labels');
    lbox.innerHTML = data.nodes.map(function(n, i){
      return '<button type="button" data-i="' + i + '" aria-label="' + n.label + '">' + n.label + (n.sub ? '<small>' + n.sub + '</small>' : '') + '</button>';
    }).join('');
    var labBtns = $$('button', lbox);
    var GL = {hover:null, focus:null, st:{p:0}, px:0, py:0};
    labBtns.forEach(function(b){
      var i = +b.dataset.i;
      b.addEventListener('pointerenter', function(){ GL.hover = i; });
      b.addEventListener('pointerleave', function(){ if (GL.hover === i) GL.hover = null; });
      b.addEventListener('focus', function(){ GL.hover = i; });
      b.addEventListener('blur', function(){ if (GL.hover === i) GL.hover = null; });
      b.addEventListener('click', function(){ GL.focus = (GL.focus === i) ? null : i; setHop(); });
    });

    var resize = function(){
      var r = stage.getBoundingClientRect();
      renderer.setSize(r.width, r.height, false);
      camera.aspect = r.width / Math.max(1, r.height);
      camera.updateProjectionMatrix();
    };
    resize();
    window.addEventListener('resize', resize);

    var tmp = new THREE.Vector3();
    var lerp = THREE.MathUtils.lerp;
    var smooth = function(t){ return 1 - Math.pow(1 - t, 3); };
    function litCount(){ return 1 + Math.floor(smooth(Math.max(0, Math.min(1, GL.st.p))) * 5); }
    function setHop(){
      var lit = litCount(), focus = GL.focus;
      var idx = focus === null ? lit - 1 : focus;
      var hn = $('#hopN'), ht = $('#hopT');
      if (hn) hn.textContent = 'hop ' + Math.min(lit, 6) + '/6' + (focus !== null ? ' · ' + data.nodes[focus].label : '');
      if (ht) ht.textContent = data.nodes[idx].label + ' · ' + data.facts[idx];
      labBtns.forEach(function(b){
        var i = +b.dataset.i;
        b.classList.toggle('is-lit', i < lit);
        b.classList.toggle('is-hover', i === GL.hover || i === focus);
      });
    }
    GL.setHop = setHop;

    function loop(t){
      requestAnimationFrame(loop);
      var time = t / 1000;
      var targetZ = lerp(10.4, 8.0, GL.st.p);
      var tx = 0.3 + GL.px * 0.85 + GL.st.p * 0.7, ty = 0.3 - GL.py * 0.5;
      camera.position.x += (tx - camera.position.x) * 0.055;
      camera.position.y += (ty - camera.position.y) * 0.055;
      camera.position.z += (targetZ - camera.position.z) * 0.08;
      camera.lookAt(0.2 + GL.st.p * 0.9, 0.1, 0);
      group.rotation.y = -0.05 + GL.px * 0.045 + GL.st.p * 0.06;
      group.rotation.x = GL.py * 0.02;

      var lit = litCount();
      nodes.forEach(function(n, i){
        var on = i < lit;
        var hot = GL.hover === i || GL.focus === i;
        n.mat.color.lerp(hot || on ? cAccent : cStroke, 0.12);
        var pulse = on ? 0.5 + 0.5 * Math.sin(time * 2.2 - i * 0.7) : 0;
        n.ring.material.opacity += ((on ? (hot ? 0.95 : 0.35 + 0.25 * pulse) : 0) - n.ring.material.opacity) * 0.12;
        var sc = on ? 1.42 + (hot ? 0.25 : 0.06 * pulse) : 1;
        n.ring.scale.x += (sc - n.ring.scale.x) * 0.12;
        n.ring.scale.y = n.ring.scale.x;
        var ms = hot ? 1.3 : 1;
        n.mesh.scale.x += (ms - n.mesh.scale.x) * 0.15;
        n.mesh.scale.y = n.mesh.scale.x; n.mesh.scale.z = n.mesh.scale.x;
      });
      links.forEach(function(l){
        var act = lit > Math.max(l.a, l.b);
        l.mat.color.lerp(act ? cAccent : cStroke, 0.1);
        l.mat.opacity += ((act ? 0.85 : 0.45) - l.mat.opacity) * 0.1;
      });
      dust.rotation.y = time * 0.008;
      renderer.render(scene, camera);

      /* label mengikuti proyeksi node */
      var w = stage.clientWidth, h = stage.clientHeight;
      var pxPerUnit = h / (2 * Math.tan(Math.PI * 19 / 180));
      nodes.forEach(function(n, i){
        var world = tmp.copy(n.mesh.position).applyMatrix4(group.matrixWorld);
        var dist = Math.max(1, camera.position.distanceTo(world.clone()));
        var cx = world.clone().project(camera);
        var x = (cx.x * .5 + .5) * w, y = (-cx.y * .5 + .5) * h;
        var vis = cx.z < 1 && x > -60 && x < w + 60 && y > 0 && y < h;
        var b = labBtns[i];
        b.classList.toggle('on', vis);
        var up = (0.40 * pxPerUnit / dist) + 6;
        b.style.transform = 'translate3d(' + x.toFixed(1) + 'px,' + (y - up).toFixed(1) + 'px,0) translate(-50%,-100%)';
      });
    }
    requestAnimationFrame(loop);
    setHop();

    /* kursor mengarahkan kamera */
    document.addEventListener('pointermove', function(e){
      GL.px = (e.clientX / innerWidth) * 2 - 1;
      GL.py = (e.clientY / innerHeight) * 2 - 1;
    });

    /* gulir: pin hero 140% + dolly kamera + hop 1/6 -> 6/6 */
    if (gsap && ST) {
      var hero = $('.hero');
      gsap.to(GL.st, {
        p: 1, ease: 'none', onUpdate: function(){ setHop(); },
        scrollTrigger: {trigger: hero, start: 'top top', end: '+=140%', pin: stage, scrub: true, anticipatePin: 1, invalidateOnRefresh: true}
      });
    }
  }).catch(function(){ /* three gagal dimuat: tetap SVG statis */ });
}

/* ---------- init ---------- */
function initReveals(){
  if (!gsap || RM) return;
  $$('[data-reveal]').forEach(function(el){
    gsap.fromTo(el, {y:18, opacity:0}, {y:0, opacity:1, duration:0.9, ease:'expo.out', scrollTrigger:{trigger:el, start:'top 92%'}});
  });
}

function initHome(){
  var stage = $('#stage');
  if (stage && matchMedia('(min-width:980px)').matches && !RM) initGL(stage);
  if (!gsap || RM) return;

  gsap.from('.hero .wi', {yPercent:112, duration:1.05, ease:'expo.out', stagger:0.08, delay:0.1});
  gsap.from('.hero .meta, .hero .role, .hero .acts, .hero .hop, .hero .hint', {y:14, opacity:0, duration:0.8, ease:'expo.out', stagger:0.06, delay:0.42});

  var h2 = $('#topologi h2');
  if (h2 && Split) {
    var sp = new Split(h2, {type:'words'});
    gsap.from(sp.words, {yPercent:60, opacity:0, duration:0.8, ease:'expo.out', stagger:0.03, scrollTrigger:{trigger:h2, start:'top 84%'}});
  }
  initReveals();

  if (FINE) $$('[data-tilt]').forEach(function(card){
    var qx = gsap.quickTo(card, 'rotationX', {duration:0.6, ease:'expo.out'});
    var qy = gsap.quickTo(card, 'rotationY', {duration:0.6, ease:'expo.out'});
    card.style.transformPerspective = '900px';
    card.addEventListener('pointermove', function(e){
      var r = card.getBoundingClientRect();
      qy(((e.clientX - r.left) / r.width - .5) * 10);
      qx(-((e.clientY - r.top) / r.height - .5) * 8);
    });
    card.addEventListener('pointerleave', function(){ qx(0); qy(0); });
  });
}

if (page === 'home') initHome(); else initReveals();

if (gsap && !RM) {
  if (window.Lenis) {
    lenis = new window.Lenis({lerp:0.09, wheelMultiplier:0.95, smoothWheel:true, autoRaf:false});
    if (ST) lenis.on('scroll', ST.update);
    gsap.ticker.add(function(t){ if (lenis) lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
  }
  if (ST) ST.refresh();
}
})();
