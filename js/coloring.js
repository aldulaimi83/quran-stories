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

  pick(current);
  var hash = location.hash.slice(1);
  if (hash && PAGES[hash]) open(hash, false);
})();
