/* r2-3+ error: traceroute 5 hop yang bisa diputar ulang + label per hop (rupa · t_19551498) */
(function(){
  var root = document.documentElement;
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var HOPS = {id: ['peramban', 'edge Cloudflare', 'tunnel cloudflared', 'nginx (VM app)', 'berkas statis'],
              en: ['browser', 'Cloudflare edge', 'cloudflared tunnel', 'nginx (VM app)', 'static file']};
  var MS = [0, 12, 21, 24, 26];
  var STOPS = {'403': 2, '404': 4, '410': 4, '500': 5, '502': 3, '503': 5};
  var state = {code: '404', lang: 'id'};
  var timers = [];
  function clearT(){ timers.forEach(clearTimeout); timers = []; }
  function tipText(lang, hop){
    var stop = STOPS[state.code] || 4, name = HOPS[lang][hop - 1];
    if (hop < stop) return 'hop ' + hop + ' · ' + name + ' · ' + MS[hop - 1] + ' ms · ok';
    if (hop === stop) return 'hop ' + hop + ' · ' + name + ' · ' + state.code + ' · ' + (lang === 'id' ? 'rute berhenti di sini' : 'route stops here');
    return 'hop ' + hop + ' · ' + name + ' · ' + (lang === 'id' ? 'belum dicoba' : 'not reached');
  }
  function setTip(lang, hop){
    var tip = document.querySelector('.l-' + lang + ' .tr-tip'); if (tip) tip.textContent = tipText(lang, hop);
  }
  function resetTip(lang){
    var tip = document.querySelector('.l-' + lang + ' .tr-tip'); if (tip) tip.textContent = lang === 'id' ? 'klik hop untuk label' : 'click a hop for its label';
  }
  function settle(lis, stop){
    lis.forEach(function(li, i){ var h = i + 1; li.classList.remove('on', 'fail', 'pend'); li.classList.add(h < stop ? 'on' : (h === stop ? 'fail' : 'pend')); });
  }
  function run(lang, code, animate){
    state.lang = lang; state.code = code;
    var box = document.querySelector('.l-' + lang + ' .trace'); if (!box) return;
    var lis = Array.prototype.slice.call(box.children), stop = STOPS[code] || 4;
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
  function redraw(animate, code, lang){
    var c = code || state.code, l = lang || state.lang;
    state.code = c; state.lang = l;
    ['id', 'en'].forEach(function(lg){
      if (lg === l) { run(lg, c, animate); }
      else { var box = document.querySelector('.l-' + lg + ' .trace'); if (box) settle(Array.prototype.slice.call(box.children), STOPS[c] || 4); }
    });
  }
  document.addEventListener('codechange', function(e){ redraw(true, e.detail.code, e.detail.lang); });
  document.addEventListener('click', function(e){
    var rb = e.target.closest('[data-replay]');
    if (rb) { redraw(true, state.code, state.lang); }
  });
  document.addEventListener('pointerover', function(e){
    var h = e.target.closest && e.target.closest('.trace .hop'); if (!h) return;
    setTip(h.closest('.l-en') ? 'en' : 'id', parseInt(h.getAttribute('data-hop'), 10));
  });
  document.addEventListener('pointerout', function(e){
    var h = e.target.closest && e.target.closest('.trace .hop'); if (!h) return;
    resetTip(h.closest('.l-en') ? 'en' : 'id');
  });
  document.addEventListener('focusin', function(e){
    var h = e.target.closest && e.target.closest('.trace .hop'); if (!h) return;
    setTip(h.closest('.l-en') ? 'en' : 'id', parseInt(h.getAttribute('data-hop'), 10));
  });
  document.addEventListener('focusout', function(e){
    var h = e.target.closest && e.target.closest('.trace .hop'); if (!h) return;
    resetTip(h.closest('.l-en') ? 'en' : 'id');
  });
  var q = '';
  try { q = new URLSearchParams(location.search).get('code') || '404'; } catch (e) {}
  state.code = /^(403|404|410|500|502|503)$/.test(q) ? q : '404';
  state.lang = root.getAttribute('data-lang') || 'id';
  redraw(true, state.code, state.lang);
  window.__plusErr = { run: redraw, state: state };
})();
