// Tap-to-fill coloring for stories.youooo.com
(function () {
  'use strict';
  var PAGES = window.COLORING_PAGES || {};
  var COLORS = ['#ff595e', '#ff924c', '#ffca3a', '#8ac926', '#2a9d8f', '#1982c4', '#6a4c93', '#f15bb5',
    '#a0522d', '#d4a373', '#fefae0', '#b5e48c', '#90e0ef', '#cdb4db', '#ffafcc', '#6c757d', '#ffffff', '#222222'];
  var STORE = 'stories-coloring-v1';
  var studio = document.getElementById('studio');
  var wrap = document.getElementById('canvasWrap');
  var palette = document.getElementById('palette');
  var current = COLORS[2];
  var undoStack = [];
  var pageId = null;

  function load() { try { return JSON.parse(localStorage.getItem(STORE) || '{}'); } catch (e) { return {}; } }
  function save() {
    if (!pageId) return;
    var all = load();
    all[pageId] = Array.prototype.map.call(wrap.querySelectorAll('.r'), function (el) { return el.getAttribute('data-fill') || ''; });
    try { localStorage.setItem(STORE, JSON.stringify(all)); } catch (e) { /* storage unavailable */ }
  }

  COLORS.forEach(function (c) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'swatch'; b.style.background = c; b.setAttribute('aria-label', 'Color ' + c);
    b.addEventListener('click', function () { pick(c); });
    palette.appendChild(b);
  });
  function pick(c) {
    current = c;
    document.getElementById('currentSwatch').style.background = c;
    Array.prototype.forEach.call(palette.children, function (b) { b.classList.toggle('on', b.style.background === hexToRgb(c)); });
  }
  function hexToRgb(h) {
    var n = parseInt(h.slice(1), 16);
    return 'rgb(' + (n >> 16) + ', ' + ((n >> 8) & 255) + ', ' + (n & 255) + ')';
  }

  function setFill(el, c) {
    if (c) { el.style.fill = c; el.setAttribute('data-fill', c); } else { el.style.fill = ''; el.removeAttribute('data-fill'); }
  }

  function open(id, push) {
    var p = PAGES[id]; if (!p) return;
    pageId = id; undoStack = [];
    wrap.innerHTML = p.svg;
    var svg = wrap.querySelector('svg');
    svg.setAttribute('role', 'img'); svg.setAttribute('aria-label', p.title + ' coloring page');
    var saved = load()[id] || [];
    Array.prototype.forEach.call(svg.querySelectorAll('.r'), function (el, i) { if (saved[i]) setFill(el, saved[i]); });
    svg.addEventListener('click', function (e) {
      var el = e.target.closest('.r'); if (!el) return;
      var before = el.getAttribute('data-fill') || '';
      var after = current === 'erase' ? '' : current;
      if (before === after) return;
      undoStack.push([el, before]);
      setFill(el, after); save();
    });
    document.getElementById('studioTitle').textContent = '🎨 ' + p.title;
    var story = (window.STORY_TITLES || {})[p.story];
    document.getElementById('studioStory').innerHTML = story ? 'From the story: <a href="stories/' + p.story + '.html">' + story + '</a>' : '';
    studio.hidden = false;
    document.querySelector('.color-grid').closest('.section').hidden = true;
    if (push !== false) window.history.replaceState(null, '', '#' + id);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }
  function closeStudio() {
    studio.hidden = true; pageId = null;
    document.querySelector('.color-grid').closest('.section').hidden = false;
    window.history.replaceState(null, '', location.pathname);
  }

  document.querySelectorAll('[data-page]').forEach(function (b) { b.addEventListener('click', function () { open(b.dataset.page); }); });
  document.getElementById('backToGallery').addEventListener('click', closeStudio);
  document.getElementById('undoBtn').addEventListener('click', function () { var h = undoStack.pop(); if (h) { setFill(h[0], h[1]); save(); } });
  document.getElementById('eraserBtn').addEventListener('click', function () {
    current = 'erase'; document.getElementById('currentSwatch').style.background = '#fff';
    Array.prototype.forEach.call(palette.children, function (b) { b.classList.remove('on'); });
  });
  document.getElementById('clearBtn').addEventListener('click', function () {
    if (!window.confirm('Start this picture again?')) return;
    Array.prototype.forEach.call(wrap.querySelectorAll('.r'), function (el) { setFill(el, ''); }); undoStack = []; save();
  });
  document.getElementById('printBtn').addEventListener('click', function () { window.print(); });

  function toPng(blank, name) {
    var svg = wrap.querySelector('svg'); if (!svg) return;
    var clone = svg.cloneNode(true);
    clone.setAttribute('width', '1800'); clone.setAttribute('height', '1800');
    Array.prototype.forEach.call(clone.querySelectorAll('.r'), function (el) {
      var f = blank ? '#ffffff' : (el.getAttribute('data-fill') || '#ffffff');
      el.setAttribute('style', 'fill:' + f);
    });
    var data = new XMLSerializer().serializeToString(clone);
    var img = new Image();
    img.onload = function () {
      var c = document.createElement('canvas'); c.width = 1800; c.height = 1800;
      var g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, 1800, 1800); g.drawImage(img, 0, 0, 1800, 1800);
      c.toBlob(function (blob) {
        var a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name;
        document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
      }, 'image/png');
    };
    img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(data);
  }
  document.getElementById('downloadBtn').addEventListener('click', function () { toPng(false, 'my-' + pageId + '-coloring.png'); });
  document.getElementById('blankBtn').addEventListener('click', function () { toPng(true, pageId + '-coloring-page.png'); });


  // ---------- "Make a new picture": builds a new scene from ready-made pieces ----------
  var GEN = window.COLORING_GEN;
  function rng(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  var measure = null;
  function fit(markup, box, align) {
    if (!measure) {
      measure = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
      measure.setAttribute('viewBox', '0 0 600 600');
      measure.style.cssText = 'position:absolute;left:-9999px;top:0;width:600px;height:600px;visibility:hidden';
      measure.innerHTML = GEN.style;
      document.body.appendChild(measure);
    }
    var g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
    g.innerHTML = markup; measure.appendChild(g);
    var bb = g.getBBox(); measure.removeChild(g);
    var s = Math.min(box.w / bb.width, box.h / bb.height);
    var x = box.x + (box.w - bb.width * s) / 2 - bb.x * s;
    var y = (align === 'top' ? box.y : box.y + box.h - bb.height * s) - bb.y * s;
    return '<g transform="translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') scale(' + s.toFixed(3) + ')">' + markup + '</g>';
  }
  function pickOne(r, arr) { return arr[Math.floor(r() * arr.length)]; }
  function generate(seed) {
    var r = rng(seed);
    var mains = Object.keys(GEN.main), main = pickOne(r, mains);
    var sea = GEN.mainGround[main] === 'sea';
    var night = r() < 0.4;
    var gy = 400 + Math.floor(r() * 40);
    var out = '<rect class="r" x="2" y="2" width="596" height="596" rx="20"/>';
    var leftSky = r() < 0.5;
    if (night) {
      out += fit(GEN.sky.moon, { x: leftSky ? 50 : 450, y: 40, w: 100, h: 100 }, 'top');
      for (var i = 0; i < 5; i++) out += fit(GEN.sky.star, { x: 40 + r() * 520, y: 30 + r() * 220, w: 22 + r() * 20, h: 22 + r() * 20 }, 'top');
    } else {
      out += fit(GEN.sky.sun, { x: leftSky ? 40 : 440, y: 30, w: 130, h: 130 }, 'top');
      out += fit(GEN.sky.cloud, { x: leftSky ? 260 + r() * 140 : 40 + r() * 140, y: 50 + r() * 60, w: 150, h: 70 }, 'top');
      var birds = Math.floor(r() * 3);
      for (var j = 0; j < birds; j++) out += fit(GEN.sky.bird, { x: 120 + r() * 340, y: 160 + r() * 90, w: 60, h: 20 }, 'top');
    }
    if (sea) {
      var d = 'M0 ' + gy; for (var x = 0; x < 600; x += 100) d += ' Q' + (x + 25) + ' ' + (gy - 22) + ' ' + (x + 50) + ' ' + gy + ' T' + (x + 100) + ' ' + gy;
      out += '<path class="r" d="' + d + ' V600 H0 Z"/>';
    } else if (r() < 0.5) {
      out += '<path class="r" d="M0 ' + gy + ' C120 ' + (gy - 40) + ' 240 ' + (gy + 10) + ' 330 ' + (gy - 15) + ' C430 ' + (gy - 40) + ' 520 ' + (gy - 10) + ' 600 ' + (gy - 20) + ' V600 H0 Z"/>';
    } else {
      out += '<path class="r" d="M0 ' + gy + ' C100 ' + (gy - 30) + ' 200 ' + (gy + 20) + ' 300 ' + gy + ' C400 ' + (gy - 30) + ' 500 ' + (gy + 20) + ' 600 ' + gy + ' V600 H0 Z"/><path class="l" d="M60 ' + (gy + 70) + ' q20 -8 40 0 M420 ' + (gy + 90) + ' q20 -8 40 0"/>';
    }
    if (!sea) {
      var smalls = Object.keys(GEN.small).filter(function (k) { return k !== 'lantern' && k !== 'butterfly'; });
      var leftItem = pickOne(r, smalls), rightItem = pickOne(r, smalls);
      var tall = function (k) { return k === 'palm' || k === 'tree'; };
      out += fit(GEN.small[leftItem], { x: 15, y: tall(leftItem) ? gy - 250 : gy - 40, w: tall(leftItem) ? 140 : 70, h: tall(leftItem) ? 290 : 110 });
      out += fit(GEN.small[rightItem], { x: tall(rightItem) ? 450 : 500, y: tall(rightItem) ? gy - 250 : gy - 40, w: tall(rightItem) ? 140 : 70, h: tall(rightItem) ? 290 : 110 });
      if (!night && r() < 0.6) out += fit(GEN.small.butterfly, { x: r() < 0.5 ? 60 : 480, y: 170 + r() * 40, w: 55, h: 45 }, 'top');
      if (night && r() < 0.6) out += fit(GEN.small.lantern, { x: leftSky ? 470 : 80, y: 20, w: 60, h: 140 }, 'top');
    }
    var big = main === 'kabah' || main === 'masjid';
    out += fit(GEN.main[main], sea ? { x: 110, y: gy - 230, w: 380, h: 300 } : { x: 140, y: gy - (big ? 220 : 230), w: 320, h: (big ? 290 : 290) });
    var svgText = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">' + GEN.style + out + '</svg>';
    var id = 'new-' + seed;
    PAGES[id] = { title: 'My New Picture #' + (seed % 10000), story: '', svg: svgText };
    open(id);
  }
  document.querySelectorAll('[data-generate]').forEach(function (b) {
    b.addEventListener('click', function () { generate(Math.floor(Math.random() * 1e9)); });
  });

  pick(current);
  var hash = location.hash.slice(1);
  if (hash && PAGES[hash]) open(hash, false);
  else if (/^new-\d+$/.test(hash) && GEN) generate(parseInt(hash.slice(4), 10));
})();
