(function(){
  var d=document;
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* hero stagger on load */
  requestAnimationFrame(function(){ requestAnimationFrame(function(){
    d.querySelectorAll('[data-hero]').forEach(function(el){ el.classList.add('is-in'); });
  }); });

  /* scroll reveal, once */
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(entries){
      entries.forEach(function(en){ if(en.isIntersecting){ en.target.classList.add('is-in'); io.unobserve(en.target); } });
    },{rootMargin:'0px 0px -10% 0px', threshold:0.1});
    d.querySelectorAll('[data-reveal]').forEach(function(el){ io.observe(el); });
  } else {
    d.querySelectorAll('[data-reveal]').forEach(function(el){ el.classList.add('is-in'); });
  }

  /* counters: rAF + easeOutCubic */
  function fmt(v,dec){ return dec? v.toFixed(dec) : String(Math.round(v)); }
  function runCounters(root){
    root.querySelectorAll('[data-count]').forEach(function(el){
      if(el.getAttribute('data-done')) return;
      el.setAttribute('data-done','1');
      if(reduce) return;
      var to=parseFloat(el.getAttribute('data-count'));
      var from=parseFloat(el.getAttribute('data-from')||'0');
      var dec=parseInt(el.getAttribute('data-dec')||'0',10);
      var suffix=el.getAttribute('data-suffix')||'';
      var range=el.getAttribute('data-range');
      var dur=1100, t0=null;
      function frame(ts){
        if(!t0) t0=ts;
        var p=Math.min(1,(ts-t0)/dur), e=1-Math.pow(1-p,3), v=from+(to-from)*e;
        el.textContent=range? (fmt(from,dec)+'-'+fmt(v,dec)) : (fmt(v,dec)+suffix);
        if(p<1){ requestAnimationFrame(frame); }
        else { el.textContent=range? (fmt(from,dec)+'-'+fmt(to,dec)) : (fmt(to,dec)+suffix); }
      }
      requestAnimationFrame(frame);
    });
  }
  if('IntersectionObserver' in window){
    var cio=new IntersectionObserver(function(entries){
      entries.forEach(function(en){ if(en.isIntersecting){ runCounters(en.target); cio.unobserve(en.target); } });
    },{threshold:0.3});
    d.querySelectorAll('[data-counts]').forEach(function(el){ cio.observe(el); });
  } else { d.querySelectorAll('[data-counts]').forEach(runCounters); }

  /* parallax: <= 16px via translate property */
  var pxEls=[].slice.call(d.querySelectorAll('[data-parallax]'));
  if(pxEls.length && !reduce && window.innerWidth>720){
    var ticking=false;
    var px=function(){
      ticking=false; var vh=window.innerHeight;
      pxEls.forEach(function(el){
        var r=el.getBoundingClientRect();
        if(r.bottom<-160 || r.top>vh+160) return;
        var c=(r.top+r.height/2)-vh/2;
        var s=parseFloat(el.getAttribute('data-parallax')||'0.05');
        var lim=parseFloat(el.getAttribute('data-limit')||'20');
        var y=Math.max(-lim,Math.min(lim,-c*s));
        el.style.translate='0 '+y.toFixed(2)+'px';
      });
    };
    var onPx=function(){ if(!ticking){ ticking=true; requestAnimationFrame(px); } };
    window.addEventListener('scroll', onPx, {passive:true});
    window.addEventListener('resize', onPx);
    px();
  }

  /* reading progress (scaleX only) */
  var prog=d.querySelector('[data-progress] i');
  if(prog){
    var pTick=false;
    var pp=function(){
      pTick=false;
      var h=d.documentElement.scrollHeight-window.innerHeight;
      var p=h>0? Math.min(1, window.scrollY/h):0;
      prog.style.transform='scaleX('+p.toFixed(4)+')';
    };
    var pOn=function(){ if(!pTick){ pTick=true; requestAnimationFrame(pp); } };
    window.addEventListener('scroll', pOn, {passive:true});
    window.addEventListener('resize', pOn);
    pp();
  }

  /* pointer tilt on cards (fine pointers only) */
  if(!reduce && window.matchMedia('(hover:hover) and (pointer:fine)').matches){
    d.querySelectorAll('[data-tilt]').forEach(function(card){
      var rect=null, raf=0, tx=0, ty=0;
      function apply(){
        raf=0;
        card.style.setProperty('--rx', ty.toFixed(2)+'deg');
        card.style.setProperty('--ry', tx.toFixed(2)+'deg');
      }
      card.addEventListener('pointermove', function(e){
        if(!rect) rect=card.getBoundingClientRect();
        var x=(e.clientX-rect.left)/rect.width-0.5;
        var y=(e.clientY-rect.top)/rect.height-0.5;
        tx=x*3.2; ty=-y*2.4;
        if(!raf) raf=requestAnimationFrame(apply);
      });
      card.addEventListener('pointerleave', function(){
        tx=0; ty=0;
        if(!raf) raf=requestAnimationFrame(function(){
          raf=0; card.style.removeProperty('--rx'); card.style.removeProperty('--ry');
        });
      });
    });
  }

  /* cursor spotlight layer (off on coarse pointers) */
  var spot=d.querySelector('[data-spot]');
  if(spot && !reduce && window.matchMedia('(hover:hover) and (pointer:fine)').matches){
    var sx=window.innerWidth*0.6, sy=window.innerHeight*0.35, cx=sx, cy=sy, sr=0;
    var loop=function(){
      cx+=(sx-cx)*0.07; cy+=(sy-cy)*0.07;
      spot.style.setProperty('--mx', cx.toFixed(1)+'px');
      spot.style.setProperty('--my', cy.toFixed(1)+'px');
      spot.style.setProperty('--so','1');
      sr=(Math.abs(sx-cx)>0.4 || Math.abs(sy-cy)>0.4)? requestAnimationFrame(loop) : 0;
    };
    window.addEventListener('pointermove', function(e){
      sx=e.clientX; sy=e.clientY;
      if(!sr) sr=requestAnimationFrame(loop);
    }, {passive:true});
  }

  /* live clock in Makassar (WITA) */
  var clk=d.querySelector('[data-clock]');
  if(clk){
    var tick=function(){
      try{
        var t=new Date();
        var hh=String((t.getUTCHours()+8)%24).padStart(2,'0');
        var mm=String(t.getUTCMinutes()).padStart(2,'0');
        clk.textContent=hh+':'+mm+' WITA';
      }catch(e){}
    };
    tick(); setInterval(tick, 20000);
  }

  /* theme toggle: terang = P1 Editorial Ivory, gelap = P4 Charcoal Ivory */
  var tBtn=d.querySelector('[data-theme-btn]');
  function themeNow(){
    var t=d.documentElement.getAttribute('data-theme');
    return t || (window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');
  }
  function syncTheme(){
    if(tBtn) tBtn.setAttribute('aria-pressed', String(themeNow()==='dark'));
  }
  if(tBtn){
    tBtn.addEventListener('click', function(){
      var next=themeNow()==='dark'?'light':'dark';
      var root=d.documentElement;
      root.classList.add('theming');
      root.setAttribute('data-theme', next);
      try{ localStorage.setItem('premium-theme', next); }catch(e){}
      syncTheme();
      window.setTimeout(function(){ root.classList.remove('theming'); }, 240);
    });
    syncTheme();
  }
})();
