/* Halaman error TERANG CAIR+ — ganti bahasa (ID/EN, satu berkas) + traceroute 5 hop
   yang bisa diputar ulang + label per hop (hover/fokus). Kode tetap per berkas
   (<html data-code="404">); shader medan beku: fl.js (window.__cair.freeze). */
(function(){
  var root = document.documentElement;
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var HOPS = {id: ['peramban', 'edge Cloudflare', 'tunnel cloudflared', 'nginx (VM101)', 'berkas statis'],
              en: ['browser', 'Cloudflare edge', 'cloudflared tunnel', 'nginx (VM101)', 'static file']};
  var MS = [0, 12, 21, 24, 26];
  var ORDER = ['403', '404', '410', '500', '502', '503'];
  var STOPS = {'403': 2, '404': 4, '410': 4, '500': 5, '502': 3, '503': 5};
  var code = root.getAttribute('data-code') || '404';
  if (ORDER.indexOf(code) < 0) code = '404';
  var state = {code: code, lang: root.getAttribute('data-lang') === 'en' ? 'en' : 'id'};
  var timers = [];

  function clearT(){ timers.forEach(clearTimeout); timers = []; }
  function tipFor(lang){ return document.querySelector('.l-' + lang + ' .tr-tip'); }
  function tipText(lang, hop){
    var stop = STOPS[state.code] || 4, name = HOPS[lang][hop - 1];
    if (hop < stop) return 'hop ' + hop + ' · ' + name + ' · ' + MS[hop - 1] + ' ms · ok';
    if (hop === stop) return 'hop ' + hop + ' · ' + name + ' · ' + state.code + ' · ' + (lang === 'id' ? 'rute berhenti di sini' : 'route stops here');
    return 'hop ' + hop + ' · ' + name + ' · ' + (lang === 'id' ? 'belum dicoba' : 'not reached');
  }
  function setTip(lang, hop){ var tip = tipFor(lang); if (tip) tip.textContent = tipText(lang, hop); }
  function resetTip(lang){ var tip = tipFor(lang); if (tip) tip.textContent = lang === 'id' ? 'klik hop untuk label' : 'click a hop for its label'; }
  function settle(lis, stop){
    lis.forEach(function(li, i){ var h = i + 1; li.classList.remove('on', 'fail', 'pend'); li.classList.add(h < stop ? 'on' : (h === stop ? 'fail' : 'pend')); });
  }
  function run(lang, animate){
    var box = document.querySelector('.l-' + lang + ' .trace'); if (!box) return;
    var lis = Array.prototype.slice.call(box.children), stop = STOPS[state.code] || 4;
    resetTip(lang);
    clearT();
    if (!animate || RM) { settle(lis, stop); return; }
    lis.forEach(function(li){ li.classList.remove('on', 'fail'); li.classList.add('pend'); });
    for (var i = 0; i < stop; i++) (function(i){
      timers.push(setTimeout(function(){
        var li = lis[i]; li.classList.remove('pend'); li.classList.add(i < stop - 1 ? 'on' : 'fail');
      }, 80 + i * 170));
    })(i);
  }
  function redraw(animate){
    ['id', 'en'].forEach(function(lg){
      if (lg === state.lang) run(lg, animate);
      else { var box = document.querySelector('.l-' + lg + ' .trace'); if (box) settle(Array.prototype.slice.call(box.children), STOPS[state.code] || 4); }
    });
  }
  function setLang(l){
    state.lang = l === 'en' ? 'en' : 'id';
    root.setAttribute('data-lang', state.lang);
    root.lang = state.lang;
    var btns = document.querySelectorAll('.lang [data-lang]');
    for (var i = 0; i < btns.length; i++) btns[i].setAttribute('aria-pressed', String(btns[i].getAttribute('data-lang') === state.lang));
    var t = root.getAttribute('data-title-' + state.lang);
    if (t) document.title = t;
    redraw(true);
  }
  document.addEventListener('click', function(e){
    var lb = e.target.closest ? e.target.closest('.lang [data-lang]') : null;
    if (lb) { setLang(lb.getAttribute('data-lang')); return; }
    var rb = e.target.closest ? e.target.closest('[data-replay]') : null;
    if (rb) { redraw(true); }
  });
  function hopOf(e){ return e.target.closest ? e.target.closest('.trace .hop') : null; }
  function hopLang(h){ return h.closest('.l-en') ? 'en' : 'id'; }
  function hopN(h){ return parseInt(h.getAttribute('data-hop'), 10); }
  document.addEventListener('pointerover', function(e){ var h = hopOf(e); if (h) setTip(hopLang(h), hopN(h)); });
  document.addEventListener('pointerout', function(e){ var h = hopOf(e); if (h) resetTip(hopLang(h)); });
  document.addEventListener('focusin', function(e){ var h = hopOf(e); if (h) setTip(hopLang(h), hopN(h)); });
  document.addEventListener('focusout', function(e){ var h = hopOf(e); if (h) resetTip(hopLang(h)); });

  redraw(true);
  if (window.__cair) window.__cair.freeze((ORDER.indexOf(state.code) + 1) / 7);
  window.__plusErr = {run: function(){ redraw(true); }, state: state};
})();
