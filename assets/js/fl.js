/* medan cair TERANG CAIR+ — satu kanvas WebGL penuh (raw, ~4 KB).
   Uniform: uP (scroll 0..1 atau nilai beku per kode error), uPtr (pointer 2-4 px),
   uRip (ripple klik: x, y, umur detik). Mati di <768 px, reduced-motion, atau tanpa WebGL
   -> html.no-gl + kanvas disembunyikan CSS, latar gradien CSS tetap ada. */
(function(){
  var cv = document.getElementById('fl');
  if (!cv) return;
  var root = document.documentElement;
  var rm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var small = window.matchMedia('(max-width: 767px)').matches;
  var gl = null;
  try { gl = cv.getContext('webgl', {antialias: false, alpha: false, depth: false, stencil: false}); } catch (e) {}
  if (rm || small || !gl) { root.classList.add('no-gl'); return; }
  var VS = 'attribute vec2 p;void main(){gl_Position=vec4(p,0.0,1.0);}';
  var FS = 'precision highp float;uniform vec2 uRes;uniform float uTime;uniform float uP;uniform vec2 uPtr;uniform vec3 uRip;' +
    'float hash(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453123);}' +
    'float noise(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.0-2.0*f);' +
    'float a=hash(i),b=hash(i+vec2(1.0,0.0)),c=hash(i+vec2(0.0,1.0)),d=hash(i+vec2(1.0,1.0));' +
    'return mix(mix(a,b,f.x),mix(c,d,f.x),f.y);}' +
    'float fbm(vec2 p){float v=0.0,a=0.5;for(int i=0;i<4;i++){v+=a*noise(p);p=p*2.03+vec2(1.7,9.2);a*=0.5;}return v;}' +
    'void main(){vec2 uv=gl_FragCoord.xy/uRes;float ar=uRes.x/uRes.y;' +
    'vec2 rd=vec2(uv.x*ar,uv.y)-vec2(uRip.x*ar,uRip.y);float dl=length(rd);float rg=uRip.z*0.55;float w=exp(-((dl-rg)*(dl-rg))*60.0)*exp(-uRip.z*1.4);' +
    'vec2 p=vec2(uv.x*ar,uv.y)*1.55+uPtr*0.10+rd/(dl+0.0001)*w*0.55;float t=uTime*0.04;' +
    'vec2 q=vec2(fbm(p+vec2(0.0,t)),fbm(p+vec2(5.2,1.3-t)));' +
    'vec2 r=vec2(fbm(p+2.6*q+vec2(1.7,9.2)+t*0.6),fbm(p+2.6*q+vec2(8.3,2.8)-t*0.4));' +
    'float f=fbm(p+2.2*r);' +
    'vec3 ivory=vec3(0.965,0.957,0.933);vec3 teal=vec3(0.122,0.435,0.420);vec3 amber=vec3(0.843,0.604,0.235);' +
    'float strength=mix(0.52,0.96,uP)+0.05*sin(uTime*0.33);' +
    'float mt=smoothstep(0.30,0.78,q.y+0.30*r.x);' +
    'float ma=smoothstep(0.32,0.80,r.y+0.26*q.x);' +
    'vec3 col=ivory;col=mix(col,teal,mt*strength*0.60);col=mix(col,amber,ma*strength*0.50);col=mix(col,teal,w*0.16);col=mix(col,ivory,w*0.34);' +
    'float vig=smoothstep(0.24,1.02,length(uv-vec2(0.5,0.42))*1.10);' +
    'col=mix(col,ivory,0.06+0.24*vig);' +
    'gl_FragColor=vec4(col,1.0);}';
  function sh(type, src){ var s=gl.createShader(type); gl.shaderSource(s,src); gl.compileShader(s);
    if(!gl.getShaderParameter(s,gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; }
  var prog = gl.createProgram();
  gl.attachShader(prog, sh(gl.VERTEX_SHADER, VS));
  gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FS));
  gl.linkProgram(prog);
  if(!gl.getProgramParameter(prog, gl.LINK_STATUS)){ root.classList.add('no-gl'); return; }
  gl.useProgram(prog);
  var buf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1, 3,-1, -1,3]), gl.STATIC_DRAW);
  var loc = gl.getAttribLocation(prog, 'p');
  gl.enableVertexAttribArray(loc);
  gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  var U = {res: gl.getUniformLocation(prog,'uRes'), time: gl.getUniformLocation(prog,'uTime'),
           p: gl.getUniformLocation(prog,'uP'), ptr: gl.getUniformLocation(prog,'uPtr'), rip: gl.getUniformLocation(prog,'uRip')};
  var P = 0, Pt = 0, px = 0, py = 0, tx = 0, ty = 0;
  var RIP = {x: 0.5, y: 0.5, t0: -1e9};
  var FR = null; /* nilai beku (halaman error): menang atas scroll */
  var ORD = ['403','404','410','500','502','503'], dc = root.getAttribute('data-code');
  if (dc && ORD.indexOf(dc) >= 0) FR = (ORD.indexOf(dc) + 1) / 7;
  function resize(){ var dpr = Math.min(window.devicePixelRatio || 1, 1.5);
    cv.width = Math.round(window.innerWidth * dpr); cv.height = Math.round(window.innerHeight * dpr);
    gl.viewport(0, 0, cv.width, cv.height); }
  function scrollP(){ if (FR !== null) { Pt = FR; return; }
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var v = max > 0 ? window.scrollY / max : 0; Pt = v < 0 ? 0 : (v > 1 ? 1 : v); }
  window.addEventListener('resize', resize);
  window.addEventListener('scroll', scrollP, {passive: true});
  window.addEventListener('pointermove', function(e){
    if (e.pointerType === 'touch') return;
    tx = (e.clientX / window.innerWidth - 0.5) * 2; ty = (e.clientY / window.innerHeight - 0.5) * 2;
  }, {passive: true});
  window.addEventListener('pointerdown', function(e){
    RIP.x = e.clientX / window.innerWidth; RIP.y = 1 - e.clientY / window.innerHeight; RIP.t0 = performance.now();
  }, {passive: true});
  resize(); scrollP(); P = Pt;
  var start = performance.now();
  function frame(now){
    P += (Pt - P) * 0.06; px += (tx - px) * 0.05; py += (ty - py) * 0.05;
    gl.uniform2f(U.res, cv.width, cv.height);
    gl.uniform1f(U.time, (now - start) / 1000);
    gl.uniform1f(U.p, P);
    gl.uniform2f(U.ptr, px, py);
    gl.uniform3f(U.rip, RIP.x, RIP.y, Math.min(9, (now - RIP.t0) / 1000));
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    requestAnimationFrame(frame);
  }
  window.__cair = {
    set: function(v){ FR = null; Pt = v; P = v; },
    freeze: function(v){ FR = v; Pt = v; P = v; },
    ripple: function(x, y){ RIP.x = x; RIP.y = y; RIP.t0 = performance.now(); },
    rip: RIP
  };
  requestAnimationFrame(frame);
})();
