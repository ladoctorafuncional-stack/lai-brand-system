/* LAI · Visor de libros con efecto de pasar página (pdf.js + StPageFlip) */
(function () {
  'use strict';
  var BASE = (document.currentScript && document.currentScript.src || '').replace(/[^/]*$/, '');
  var CSS = '' +
    '#lai-lb{position:fixed;inset:0;z-index:100001;display:none;flex-direction:column;background:radial-gradient(70% 60% at 50% 0%,rgba(78,87,255,.35) 0%,rgba(78,87,255,0) 70%),linear-gradient(180deg,#120C3E 0%,#06031F 100%);font-family:Lato,Arimo,Helvetica,Arial,sans-serif;color:#fff}' +
    '#lai-lb.on{display:flex}' +
    '#lai-lb .tb{display:flex;align-items:center;gap:12px;padding:12px 18px;border-bottom:1px solid rgba(255,255,255,.1)}' +
    '#lai-lb .tt{flex:1;min-width:0;font-weight:700;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
    '#lai-lb .tt small{display:block;font-weight:700;font-size:10.5px;letter-spacing:.18em;text-transform:uppercase;color:#4AF1D2;margin-bottom:2px}' +
    '#lai-lb .bt{all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 14px;border-radius:999px;font:700 12.5px Lato,sans-serif;white-space:nowrap}' +
    '#lai-lb .bt.g{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);color:#fff}' +
    '#lai-lb .bt.p{background:linear-gradient(90deg,#4E57FF,#8D89F7);color:#fff}' +
    '#lai-lb .bt:hover{filter:brightness(1.15)}' +
    '#lai-lb .st{flex:1;position:relative;display:flex;align-items:center;justify-content:center;padding:18px 70px;min-height:0}' +
    '#lai-lb .bk{width:100%;height:100%;max-width:1200px}' +
    '#lai-lb .pg{background:#fff;overflow:hidden}' +
    '#lai-lb .pg canvas{display:block;width:100%;height:100%}' +
    '#lai-lb .pg .ld{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#9A98C0;font:700 12px Lato,sans-serif;letter-spacing:.12em;text-transform:uppercase;background:linear-gradient(110deg,#F5F5FB 30%,#ECECF8 50%,#F5F5FB 70%);background-size:200% 100%;animation:laiSh 1.4s linear infinite}' +
    '@keyframes laiSh{to{background-position:-200% 0}}' +
    '#lai-lb .ar{all:unset;cursor:pointer;position:absolute;top:50%;transform:translateY(-50%);width:48px;height:48px;border-radius:999px;display:flex;align-items:center;justify-content:center;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.18)}' +
    '#lai-lb .ar:hover{background:linear-gradient(135deg,#4E57FF,#8D89F7)}' +
    '#lai-lb .ar.l{left:14px}#lai-lb .ar.r{right:14px}' +
    '#lai-lb .ft{display:flex;align-items:center;gap:14px;padding:10px 22px 16px}' +
    '#lai-lb .ft .mp,#lai-lb .ft .mn{display:none;font-size:20px;padding:0 16px}#lai-lb .ft input{flex:1;accent-color:#4AF1D2}' +
    '#lai-lb .ft .n{font:700 13px Lato,sans-serif;min-width:92px;text-align:right;color:#CFD2FF}' +
    '#lai-lb .msg{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;color:#CFD2FF;font-size:14px}' +
    '#lai-lb .msg i{width:38px;height:38px;border-radius:999px;border:3px solid rgba(255,255,255,.15);border-top-color:#4AF1D2;animation:laiSp 1s linear infinite}' +
    '@keyframes laiSp{to{transform:rotate(360deg)}}' +
    '#lai-lb .zm{position:absolute;inset:0;overflow:auto;background:linear-gradient(180deg,#0E0836,#06031F);display:none;padding:18px;z-index:2;cursor:grab;-webkit-overflow-scrolling:touch}' +
    '#lai-lb .zm.on{display:block}#lai-lb .zm.gr{cursor:grabbing}' +
    '#lai-lb .zm canvas{display:block;margin:0 auto;background:#fff;box-shadow:0 30px 70px -25px rgba(0,0,0,.7)}' +
    '#lai-lb .zm .zl2{display:flex;align-items:center;justify-content:center;min-height:60%;color:#CFD2FF;font:700 12px Lato,sans-serif;letter-spacing:.12em;text-transform:uppercase}' +
    '#lai-lb .ar{z-index:3}' +
    '#lai-lb .zg{display:inline-flex;gap:6px;align-items:center}#lai-lb .zg .bt{padding:0 12px;min-width:36px;justify-content:center}#lai-lb .zg .zl{min-width:58px}' +
    '#lai-lb .nb.on{background:linear-gradient(90deg,#4E57FF,#8D89F7);border-color:transparent}#lai-lb .nb i{display:none;width:7px;height:7px;border-radius:99px;background:#4AF1D2}#lai-lb .nb.has i{display:inline-block}' +
    '#lai-lb .nt{position:absolute;top:0;right:0;bottom:0;width:340px;max-width:92%;display:none;flex-direction:column;gap:10px;padding:16px;background:rgba(10,6,40,.97);border-left:1px solid rgba(255,255,255,.14);z-index:6;box-shadow:-20px 0 50px -20px rgba(0,0,0,.6)}' +
    '#lai-lb .nt.on{display:flex}#lai-lb .nt h4{margin:0;font:800 14px Lato,sans-serif;color:#fff;display:flex;justify-content:space-between;align-items:center}' +
    '#lai-lb .nt h4 button{all:unset;cursor:pointer;color:#CFD2FF;font-size:18px;padding:0 4px}' +
    '#lai-lb .nt textarea{width:100%;box-sizing:border-box;min-height:130px;resize:vertical;border-radius:12px;border:1px solid rgba(255,255,255,.2);background:rgba(255,255,255,.07);color:#fff;padding:10px 12px;font:400 14px/1.45 Lato,Arimo,sans-serif;outline:none}' +
    '#lai-lb .nt textarea:focus{border-color:#8D89F7}#lai-lb .nt .ns{font:700 11px Lato,sans-serif;color:#4AF1D2;min-height:14px}' +
    '#lai-lb .nt .nl{flex:1;overflow:auto;display:flex;flex-direction:column;gap:6px;min-height:0}' +
    '#lai-lb .nt .ni{display:flex;gap:8px;align-items:flex-start;padding:8px 10px;border-radius:10px;background:rgba(255,255,255,.06);cursor:pointer;font:400 12.5px/1.4 Lato,Arimo,sans-serif;color:#E4E6FF}' +
    '#lai-lb .nt .ni b{color:#4AF1D2;white-space:nowrap}#lai-lb .nt .ni span{flex:1;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}' +
    '#lai-lb .nt .ni u{text-decoration:none;color:#CFD2FF;padding:0 4px}' +
    '#lai-lb .nt .ex{align-self:flex-start}' +
    '@media(max-width:700px){#lai-lb .zg .zl{display:none}#lai-lb .nb span{display:none}#lai-lb .st .nt{width:100%;max-width:100%}}' +
    '@media(max-width:700px){#lai-lb .st{padding:10px 8px}#lai-lb .ar{display:none}#lai-lb .tb{padding:10px 12px}#lai-lb .bt.g.dl span{display:none}#lai-lb .ft .mp,#lai-lb .ft .mn{display:inline-flex}#lai-lb .ft .n{min-width:60px}}';

  var lb, bookEl, flip, pdf, pages = [], rendered = {}, total = 0, title = '', url = '';
  function el(t, c, h) { var e = document.createElement(t); if (c) e.className = c; if (h != null) e.innerHTML = h; return e; }
  function loadScript(src) { return new Promise(function (ok, ko) { var s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = ko; document.head.appendChild(s); }); }
  var libs, PDFJS;
  var Z = 1, ZS = [1, 1.25, 1.5, 2, 2.5, 3], cur = 0, zTok = 0, notes = {}, nNonce = '', nTimer = 0, nDirty = 0;
  var AJAX = (location.origin || '') + '/wp-admin/admin-ajax.php';
  function post(a, d) {
    var b = new URLSearchParams(); b.append('action', a); for (var k in d) b.append(k, d[k]);
    return fetch(AJAX, { method: 'POST', credentials: 'same-origin', body: b }).then(function (r) { return r.json(); });
  }
  function getNonce() {
    if (nNonce) return Promise.resolve(nNonce);
    return post('lai_notas_nonce', {}).then(function (j) { nNonce = j && j.success ? j.data.n : ''; return nNonce; });
  }
  function nq(a, d) { return getNonce().then(function (n) { if (!n) throw 0; d.n = n; d.key = url; return post(a, d); }); }
  function ensureLibs() {
    if (libs) return libs;
    var prev = window.pdfjsLib;
    libs = loadScript(BASE + 'pdf.min.js?v=3.11.174').then(function () {
      PDFJS = window.pdfjsLib; if (prev && prev !== PDFJS) window.pdfjsLib = prev;
      PDFJS.GlobalWorkerOptions.workerSrc = BASE + 'pdf.worker.min.js?v=3.11.174';
      return window.St ? 0 : loadScript(BASE + 'pageflip.js');
    });
    return libs;
  }
  function build() {
    if (lb) return;
    var st = el('style'); st.textContent = CSS; document.head.appendChild(st);
    lb = el('div'); lb.id = 'lai-lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true');
    lb.innerHTML = '<div class="tb"><div class="tt"><small>Libro del módulo</small><span></span></div>' +
      '<div class="zg"><button class="bt g zo" type="button" aria-label="Alejar" title="Alejar (-)">−</button><button class="bt g zl" type="button" aria-label="Tamaño normal" title="Tamaño normal">100%</button><button class="bt g zi" type="button" aria-label="Acercar" title="Acercar (+)">+</button></div><button class="bt g nb" type="button" aria-label="Mis notas" title="Mis notas"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg><span>Notas</span><i></i></button><a class="bt g dl" target="_blank" rel="noopener" download><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg><span>Descargar</span></a>' +
      '<button class="bt p cl" type="button">Cerrar ✕</button></div>' +
      '<div class="st"><button class="ar l" type="button" aria-label="Página anterior"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15 18l-6-6 6-6"/></svg></button>' +
      '<div class="zm"></div><div class="bk"></div><div class="msg"><i></i><span>Abriendo el libro…</span></div>' +
      '<div class="nt"><h4><span class="nh">Mis notas</span><button type="button" class="nx" aria-label="Cerrar notas">✕</button></h4><textarea placeholder="Escribe aquí tu nota para esta página…" maxlength="4000"></textarea><div class="ns"></div><div class="nl"></div><button class="bt g ex" type="button">Descargar mis notas (.txt)</button></div>' +
      '<button class="ar r" type="button" aria-label="Página siguiente"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18l6-6-6-6"/></svg></button></div>' +
      '<div class="ft"><button class="bt g mp" type="button" aria-label="Anterior">‹</button><input type="range" min="1" max="1" value="1" aria-label="Ir a la página"><span class="n">1 / 1</span><button class="bt g mn" type="button" aria-label="Siguiente">›</button></div>';
    document.body.appendChild(lb);
    lb.querySelector('.cl').onclick = close;
    lb.querySelector('.ar.l').onclick = function () { go(-1); };
    lb.querySelector('.mp').onclick=function(){go(-1);};lb.querySelector('.mn').onclick=function(){go(1);};
    lb.querySelector('.ar.r').onclick = function () { go(1); };
    lb.querySelector('.ft input').oninput = function () { goPage(+this.value - 1); };
    lb.querySelector('.zi').onclick = function () { zoomStep(1); };
    lb.querySelector('.zo').onclick = function () { zoomStep(-1); };
    lb.querySelector('.zl').onclick = function () { setZoom(1); };
    lb.querySelector('.nb').onclick = function () { noteOpen(); };
    lb.querySelector('.nx').onclick = function () { noteOpen(false); };
    lb.querySelector('.nt .ex').onclick = noteExport;
    lb.querySelector('.nt textarea').oninput = function () { nDirty = 1; setSt('Escribiendo…'); clearTimeout(nTimer); nTimer = setTimeout(noteFlush, 800); };
    lb.querySelector('.st').addEventListener('wheel', function (e) { if (e.ctrlKey || e.metaKey) { e.preventDefault(); zoomStep(e.deltaY < 0 ? 1 : -1); } }, { passive: false });
    (function () { var zm = lb.querySelector('.zm'), d = 0, x = 0, y = 0, sl = 0, st = 0; zm.addEventListener('mousedown', function (e) { d = 1; x = e.clientX; y = e.clientY; sl = zm.scrollLeft; st = zm.scrollTop; zm.classList.add('gr'); }); window.addEventListener('mousemove', function (e) { if (!d) return; zm.scrollLeft = sl - (e.clientX - x); zm.scrollTop = st - (e.clientY - y); }); window.addEventListener('mouseup', function () { d = 0; zm.classList.remove('gr'); }); })();
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('on')) return;
      var typing = e.target && /^(TEXTAREA|INPUT)$/.test(e.target.tagName) && e.target.type !== 'range';
      if (e.key === 'Escape') { if (lb.querySelector('.nt').classList.contains('on') && typing) { noteOpen(false); } else close(); return; }
      if (typing) return;
      if (e.key === 'ArrowRight') go(1);
      if (e.key === 'ArrowLeft') go(-1);
      if (e.key === '+' || e.key === '=') zoomStep(1);
      if (e.key === '-' || e.key === '_') zoomStep(-1);
      if (e.key === '0') setZoom(1);
    });
  }
  function go(d) {
    if (Z > 1) { goPage(Math.max(0, Math.min(total - 1, cur + d))); return; }
    if (flip) { d > 0 ? flip.flipNext() : flip.flipPrev(); }
  }
  function goPage(i) {
    i = Math.max(0, Math.min(total - 1, i)); noteFlush();
    cur = i;
    if (flip) { try { flip.turnToPage(i); } catch (e) {} }
    update(i);
    if (Z > 1) zoomRender();
  }
  function zoomLabel() { lb.querySelector('.zl').textContent = Math.round(Z * 100) + '%'; }
  function setZoom(z) {
    z = Math.max(1, Math.min(3, z)); if (z === Z) return;
    var was = Z; Z = z; zoomLabel();
    var zm = lb.querySelector('.zm'), bk = lb.querySelector('.bk'), arr = lb.querySelectorAll('.ar');
    if (Z === 1) { zm.classList.remove('on'); bk.style.visibility = ''; [].forEach.call(arr, function (a) { a.style.display = total > 1 ? '' : 'none'; }); if (flip) { try { flip.turnToPage(cur); } catch (e) {} } update(cur); return; }
    zm.classList.add('on'); bk.style.visibility = 'hidden';
    [].forEach.call(arr, function (a) { a.style.display = total > 1 ? '' : 'none'; });
    zoomRender(was === 1);
  }
  function zoomStep(dir) {
    var k = 0; for (var i = 0; i < ZS.length; i++) if (Math.abs(ZS[i] - Z) < .01) k = i;
    var n = Math.max(0, Math.min(ZS.length - 1, k + dir)); setZoom(ZS[n]);
  }
  function zoomRender(center) {
    if (!pdf) return;
    var zm = lb.querySelector('.zm'), my = ++zTok;
    pdf.getPage(cur + 1).then(function (p) {
      var vp0 = p.getViewport({ scale: 1 }), dpr = Math.min(2, window.devicePixelRatio || 1);
      var base = Math.min(zm.clientWidth - 36, (zm.clientHeight - 36) * vp0.width / vp0.height);
      var cssW = Math.max(240, base * Z), sc = (cssW / vp0.width) * dpr;
      if (vp0.width * sc > 4096) sc = 4096 / vp0.width;
      var vp = p.getViewport({ scale: sc }), c = document.createElement('canvas');
      c.width = Math.floor(vp.width); c.height = Math.floor(vp.height);
      c.style.width = Math.floor(cssW) + 'px'; c.style.height = Math.floor(cssW * vp.height / vp.width) + 'px';
      return p.render({ canvasContext: c.getContext('2d', { alpha: false }), viewport: vp }).promise.then(function () {
        if (my !== zTok) return;
        zm.innerHTML = ''; zm.appendChild(c); p.cleanup();
        if (center) { zm.scrollLeft = (zm.scrollWidth - zm.clientWidth) / 2; zm.scrollTop = 0; }
      });
    }).catch(function () {});
  }
  function noteFlush() {
    if (!nDirty) return; clearTimeout(nTimer); nDirty = 0;
    var ta = lb.querySelector('.nt textarea'), pg = +ta.getAttribute('data-p') || (cur + 1), tx = ta.value;
    setSt('Guardando…');
    nq('lai_notas_set', { page: pg, text: tx }).then(function (j) {
      if (j && j.success) { if (tx.trim()) notes[pg] = tx; else delete notes[pg]; setSt('Guardado ✓'); noteList(); noteBadge(); } else setSt('No se pudo guardar');
    }).catch(function () { setSt('No se pudo guardar'); });
  }
  function setSt(t) { var e = lb.querySelector('.nt .ns'); if (e) e.textContent = t; }
  function noteShow() {
    var ta = lb.querySelector('.nt textarea'), pg = cur + 1;
    ta.setAttribute('data-p', pg); ta.value = notes[pg] || '';
    lb.querySelector('.nt .nh').textContent = 'Mis notas · Página ' + pg; noteBadge();
  }
  function noteBadge() { lb.querySelector('.nb').classList.toggle('has', !!notes[cur + 1]); }
  function noteList() {
    var box = lb.querySelector('.nt .nl'); box.innerHTML = '';
    Object.keys(notes).map(Number).sort(function (a, b) { return a - b; }).forEach(function (pg) {
      var d = el('div', 'ni'); d.innerHTML = '<b>p. ' + pg + '</b><span></span><u title="Borrar" aria-label="Borrar nota">✕</u>';
      d.querySelector('span').textContent = notes[pg];
      d.onclick = function (e) {
        if (e.target.tagName === 'U') { if (window.confirm('¿Borrar la nota de la página ' + pg + '?')) { nq('lai_notas_set', { page: pg, text: '' }).then(function () { delete notes[pg]; noteList(); noteShow(); }); } return; }
        goPage(pg - 1);
      };
      box.appendChild(d);
    });
  }
  function noteOpen(on) {
    var nt = lb.querySelector('.nt'), nb = lb.querySelector('.nb');
    if (on === undefined) on = !nt.classList.contains('on');
    if (!on) { noteFlush(); nt.classList.remove('on'); nb.classList.remove('on'); return; }
    nt.classList.add('on'); nb.classList.add('on'); noteShow(); setSt('');
    if (!nt.getAttribute('data-l')) {
      nt.setAttribute('data-l', '1'); setSt('Cargando…');
      nq('lai_notas_get', {}).then(function (j) { notes = (j && j.success && j.data) ? j.data : {}; noteList(); noteShow(); setSt(''); }).catch(function () { setSt('No se pudieron cargar tus notas'); });
    }
  }
  function noteExport() {
    var t = (title || 'Libro') + '\nMis notas\n\n';
    Object.keys(notes).map(Number).sort(function (a, b) { return a - b; }).forEach(function (pg) { t += 'Página ' + pg + ':\n' + notes[pg] + '\n\n'; });
    var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([t], { type: 'text/plain;charset=utf-8' }));
    a.download = 'Mis-notas-' + (title || 'libro').replace(/[^A-Za-z0-9\u00c0-\u017f]+/g, '-') + '.txt'; document.body.appendChild(a); a.click(); a.remove();
  }
  function update(i) {
    cur = i;
    if (lb.querySelector('.nt').classList.contains('on')) { noteFlush(); noteShow(); } else noteBadge();
    var n = lb.querySelector('.ft .n'), r = lb.querySelector('.ft input');
    r.max = total; r.value = i + 1; n.textContent = (i + 1) + ' / ' + total;
    render(i); render(i + 1); for (var k = i - 1; k <= i + 4; k++) render(k);
  }
  var queue = [], busy = false;
  function render(i) {
    if (i < 0 || i >= total || rendered[i]) return;
    rendered[i] = 1; queue.push(i); pump();
  }
  function pump() {
    if (busy || !queue.length || !pdf) return;
    busy = true; var i = queue.shift(), doc = pdf;
    doc.getPage(i + 1).then(function (p) {
      var box = pages[i], w = box.clientWidth || 600, vp0 = p.getViewport({ scale: 1 });
      var scale = Math.min(2.2, (w / vp0.width) * Math.min(2, Math.max(1.25, window.devicePixelRatio || 1)));
      var vp = p.getViewport({ scale: scale }), c = document.createElement('canvas');
      c.width = Math.floor(vp.width); c.height = Math.floor(vp.height);
      return p.render({ canvasContext: c.getContext('2d', { alpha: false }), viewport: vp }).promise.then(function () {
        var ld = box.querySelector('.ld'); if (ld) ld.remove(); box.appendChild(c); p.cleanup();
      });
    }).catch(function () { rendered[i] = 0; }).then(function () { busy = false; setTimeout(pump, 30); });
  }
  function close() {
    if (!lb) return;
    noteFlush(); lb.classList.remove('on'); document.documentElement.style.overflow = '';
    Z = 1; cur = 0; notes = {}; zoomLabel(); var zz = lb.querySelector('.zm'); zz.classList.remove('on'); zz.innerHTML = ''; var nn = lb.querySelector('.nt'); nn.classList.remove('on'); nn.removeAttribute('data-l'); lb.querySelector('.nb').classList.remove('on', 'has'); lb.querySelector('.nt .nl').innerHTML = '';
    try { flip && flip.destroy(); } catch (e) {}
    flip = null; pdf && pdf.destroy && pdf.destroy(); pdf = null;
    var st = lb.querySelector('.st'), bk = el('div', 'bk'), ob = st.querySelector('.bk'); if (ob) st.replaceChild(bk, ob); else st.insertBefore(bk, st.querySelector('.msg'));
  }
  function open(u, t) {
    build(); url = u; title = t || 'Libro';
    lb.querySelector('.tt span').textContent = title;
    var dl = lb.querySelector('.dl'); dl.href = u;
    var msg = lb.querySelector('.msg'); msg.style.display = 'flex'; msg.querySelector('span').textContent = 'Abriendo el libro…';
    lb.classList.add('on'); document.documentElement.style.overflow = 'hidden';
    rendered = {}; pages = []; queue = []; busy = false; Z = 1; cur = 0; notes = {}; zoomLabel();
    lb.querySelector('.zm').classList.remove('on'); lb.querySelector('.nt').classList.remove('on'); lb.querySelector('.nt').removeAttribute('data-l'); lb.querySelector('.nb').classList.remove('on', 'has');
    ensureLibs().then(function () { return PDFJS.getDocument({ url: u, isEvalSupported: false, disableAutoFetch: true, disableFontFace: true }).promise; }).then(function (d) {
      pdf = d; total = d.numPages;
      return d.getPage(1);
    }).then(function (p1) {
      var vp = p1.getViewport({ scale: 1 }), W = Math.round(vp.width), H = Math.round(vp.height);
      bookEl = lb.querySelector('.bk');
      if (total === 1) {
        var stg = lb.querySelector('.st'), aw = stg.clientWidth - 40, ah = stg.clientHeight - 36, k = Math.min(aw / W, ah / H);
        var one = el('div', 'pg', '<div class="ld">Página 1</div>');
        one.style.cssText = 'position:relative;width:' + Math.floor(W * k) + 'px;height:' + Math.floor(H * k) + 'px;margin:auto;box-shadow:0 30px 70px -25px rgba(0,0,0,.7)';
        bookEl.style.cssText = 'display:flex;align-items:center;justify-content:center';
        bookEl.appendChild(one); pages = [one];
        lb.querySelector('.ar.l').style.display = lb.querySelector('.ar.r').style.display = 'none';
        lb.querySelector('.ft').style.visibility = 'hidden';
        msg.style.display = 'none'; render(0); return;
      }
      lb.querySelector('.ar.l').style.display = lb.querySelector('.ar.r').style.display = '';
      lb.querySelector('.ft').style.visibility = '';
      for (var i = 0; i < total; i++) {
        var pg = el('div', 'pg', '<div class="ld">Página ' + (i + 1) + '</div>');
        if (total > 2 && (i === 0 || i === total - 1)) pg.setAttribute('data-density', 'hard');
        bookEl.appendChild(pg); pages.push(pg);
      }
      flip = new window.St.PageFlip(bookEl, {
        width: W, height: H, size: 'stretch', minWidth: 240, maxWidth: 900, minHeight: 310, maxHeight: 1165,
        showCover: total > 2, usePortrait: true, maxShadowOpacity: 0.55, drawShadow: true, flippingTime: 750,
        mobileScrollSupport: false, autoSize: true, showPageCorners: true
      });
      flip.loadFromHTML(pages);
      flip.on('flip', function (e) { update(e.data); });
      msg.style.display = 'none';
      update(0);
    }).catch(function (er) {
      if (window.console) console.warn('LAI libro', er);
      msg.querySelector('i').style.display = 'none';
      msg.querySelector('span').innerHTML = 'No se pudo abrir el libro aquí. <a style="color:#4AF1D2" href="' + u + '" target="_blank" rel="noopener">Ábrelo en una pestaña nueva</a>.';
    });
  }
  window.LAILibro = { open: open, close: close };
  // Cualquier enlace con data-lai-libro abre el visor
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-lai-libro]');
    if (!a) return;
    e.preventDefault();
    open(a.getAttribute('data-lai-libro') || a.getAttribute('href'), a.getAttribute('data-titulo') || a.textContent.trim());
  });
})();
