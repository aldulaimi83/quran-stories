# Builds stories.youooo.com from _src/stories.json and _src/coloring.py.
# Run from the repo root:  python3 _src/build.py
import json, re, html, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, '_src'))
import coloring  # noqa: E402

STORIES = json.load(open(os.path.join(ROOT, '_src', 'stories.json')))
NEW = {'zakariya', 'khidr', 'elephant', 'garden', 'two-gardens', 'hundred-years', 'hijrah'}
CATS = {
    'prophets': ['adam', 'nuh', 'ibrahim', 'ismail', 'yusuf', 'musa', 'dawud', 'sulaiman', 'yunus', 'ayub', 'zakariya',
                 'isa', 'salih', 'hud', 'shuayb'],
    'wisdom': ['luqman', 'kahf', 'khidr', 'dhulqarnayn', 'garden', 'two-gardens', 'hundred-years', 'maryam'],
    'seerah': ['elephant', 'hijrah'],
}
COLOR_BY_STORY = {}
for p in coloring.PAGES:
    COLOR_BY_STORY.setdefault(p['story'], p)
VER = '20261205'
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Baloo+2:wght@600;700;800&family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">')
ANALYTICS = ''


def head(title, desc, canonical, prefix=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}" />
  <meta name="theme-color" content="#0f5c5c" />
  <link rel="canonical" href="{canonical}" />
  <meta property="og:title" content="{html.escape(title)}" />
  <meta property="og:description" content="{html.escape(desc)}" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="https://stories.youooo.com/assets/youooo_logo.png" />
  <link rel="icon" type="image/png" href="{prefix}assets/youooo_logo.png" />
  {FONTS}
  <link rel="stylesheet" href="{prefix}css/kids.css?v={VER}" />
</head>'''


def nav(active, prefix=''):
    def a(href, label, key, ext=False):
        cls = ' class="on"' if key == active else (' class="ext"' if ext else '')
        tgt = ' target="_blank" rel="noopener"' if ext else ''
        return f'<a href="{href}"{cls}{tgt}>{label}</a>'
    return f'''<header class="topnav">
  <a class="logo" href="{prefix}index.html"><span class="logo-badge">📖</span><span>Quran Stories<small>for kids · YouOOO</small></span></a>
  <nav class="navlinks" aria-label="Main">
    {a(prefix + 'index.html#stories', '📚 Stories', 'stories')}
    {a(prefix + 'coloring.html', '🎨 Coloring', 'coloring')}
    {a('https://quran.youooo.com/', '📖 Quran Reader', '', True)}
    {a('https://salah.youooo.com/', '🕌 Learn Salah', '', True)}
  </nav>
</header>'''


def footer(prefix=''):
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div>
      <h3>Quran Stories for Kids</h3>
      <p>True stories from the Quran, told simply for children, with the verses they come from. Every Arabic verse comes from the Quran.com text, and English meanings follow the Saheeh International translation.</p>
      <p class="dua">رَبِّ زِدْنِي عِلْمًا</p>
      <p>"My Lord, increase me in knowledge." (Ta-Ha 20:114)</p>
    </div>
    <div>
      <h3>More for families</h3>
      <div class="foot-links">
        <a href="https://quran.youooo.com/" target="_blank" rel="noopener">Quran Reader</a>
        <a href="https://salah.youooo.com/" target="_blank" rel="noopener">Wudu &amp; Salah for Kids</a>
        <a href="{prefix}coloring.html">Coloring pages</a>
        <a href="https://youooo.com/" target="_blank" rel="noopener">YouOOO.com</a>
      </div>
    </div>
  </div>
</footer>'''


ANALYTICS_TAG = "<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{\"token\": \"__TOKEN__\"}'></script>"


def ref_link(ref):
    m = re.search(r'\((\d+):(\d+)', ref)
    if not m:
        return ''
    return f'<a class="verse-link" href="https://quran.youooo.com/?surah={m.group(1)}&ayah={m.group(2)}" target="_blank" rel="noopener">🎧 Listen in the Quran Reader</a>'


def story_page(i, st):
    prev_st = STORIES[i - 1] if i > 0 else None
    next_st = STORIES[i + 1] if i + 1 < len(STORIES) else None
    parts = []
    for b in st['blocks']:
        if b['type'] == 'section':
            h = f'<h2>{b["h"]}</h2>' if b['h'] else ''
            parts.append(f'<div class="story-box">{h}' + ''.join(f'<p>{p}</p>' for p in b['p']) + '</div>')
        else:
            parts.append(f'<div class="quran-verse"><p class="verse-arabic" lang="ar">{b["ar"]}</p>'
                         f'<p class="verse-text">{b["en"]}</p><span class="verse-ref">{b["ref"]}</span><br>{ref_link(b["ref"])}</div>')
    lessons = ''.join(f'<div class="lesson-item"><span class="lesson-icon">{l["icon"]}</span><p>{l["t"]}</p></div>' for l in st['lessons'])
    name = re.sub(r'<[^>]+>', '', st['title'])
    parts.append(f'<div class="lesson-box"><h3>🌟 What We Learn</h3>{lessons}</div>')
    cp = COLOR_BY_STORY.get(st['slug'])
    if cp:
        parts.append(f'<a class="color-cta" href="../coloring.html#{cp["id"]}"><span class="ico">🎨</span><span><b>Color this story!</b><span>Color "{cp["title"]}" online, or print it out.</span></span></a>')
    navs = []
    navs.append(f'<a class="btn small" href="{prev_st["slug"]}.html">← {re.sub(r"<[^>]+>", "", prev_st["title"])}</a>' if prev_st else '<a class="btn small" href="../index.html#stories">← All stories</a>')
    navs.append(f'<a class="btn small sun" href="{next_st["slug"]}.html">Next: {re.sub(r"<[^>]+>", "", next_st["title"])} →</a>' if next_st else '<a class="btn small sun" href="../index.html#stories">All stories →</a>')
    parts.append('<div class="story-nav">' + ''.join(navs) + '</div>')
    title = f'{name} — Quran Story for Kids | YouOOO'
    return f'''{head(title, st['desc'], f"https://stories.youooo.com/stories/{st['slug']}.html", '../')}
<body>
{nav('stories', '../')}
<header class="story-hero" style="background:{st['grad']}">
  <span class="deco" style="top:20px;right:8%">✨</span><span class="deco" style="top:60%;right:22%">⭐</span><span class="deco" style="top:30%;left:4%">🌙</span>
  <div class="wrap">
    <div class="big-emoji" aria-hidden="true">{st['emoji']}</div>
    <div>
      <div class="crumbs"><a href="../index.html#stories">📚 Stories</a> · Story {i + 1} of {len(STORIES)}</div>
      <h1>{st['title']}</h1>
      <p class="tagline">{st['tagline']}</p>
    </div>
  </div>
</header>
<div class="story-content">
{chr(10).join(parts)}
</div>
{footer('../')}
<script src="../js/stories.js?v={VER}" defer></script>
__ANALYTICS__
</body>
</html>
'''


def card(i, st):
    name = re.sub(r'<[^>]+>', '', st['title'])
    cats = ' '.join(k for k, v in CATS.items() if st['slug'] in v)
    new = '<span class="badge-new">NEW</span>' if st['slug'] in NEW else ''
    desc = st.get('card') or st['desc']
    return (f'<a href="stories/{st["slug"]}.html" class="story-card" data-cat="{cats}">{new}'
            f'<div class="card-top" style="background:{st["grad"]}"><span>{st["emoji"]}</span></div>'
            f'<div class="card-body"><span class="card-num">Story {i + 1}</span><h3>{name}</h3><p>{desc}</p><span class="card-go">Read story →</span></div></a>')


HERO_ART = '''<svg viewBox="0 0 600 490" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A night sky with a crescent moon over a masjid">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#173b6c"/><stop offset="1" stop-color="#2f7d8c"/></linearGradient></defs>
<rect width="600" height="490" fill="url(#sky)"/>
<path d="M470 60 A52 52 0 1 0 470 164 A40 40 0 1 1 470 60 Z" fill="#ffd66b"/>
<g fill="#fff6c9">
<circle cx="80" cy="70" r="4"/><circle cx="160" cy="40" r="3"/><circle cx="250" cy="90" r="4"/><circle cx="350" cy="50" r="3"/><circle cx="560" cy="200" r="3"/><circle cx="120" cy="170" r="3"/><circle cx="300" cy="170" r="2.5"/>
</g>
<path d="M0 360 C120 320 220 350 300 330 C400 305 500 330 600 320 V490 H0 Z" fill="#1f6b5c"/>
<g fill="#ffefc2"><rect x="130" y="200" width="34" height="200" rx="4"/><rect x="436" y="200" width="34" height="200" rx="4"/>
<path d="M130 200 L147 150 L164 200 Z"/><path d="M436 200 L453 150 L470 200 Z"/>
<rect x="190" y="270" width="220" height="140"/><path d="M215 272 C215 180 385 180 385 272 Z"/></g>
<g fill="#f3c969"><rect x="124" y="250" width="46" height="12" rx="4"/><rect x="430" y="250" width="46" height="12" rx="4"/></g>
<path d="M300 165 A12 12 0 1 0 300 189 A9 9 0 1 1 300 165 Z" fill="#ffd66b"/><rect x="297" y="186" width="6" height="20" fill="#ffd66b"/>
<g fill="#173b6c"><path d="M278 410 v-60 a22 22 0 0 1 44 0 v60 Z"/><path d="M215 340 v-28 a12 12 0 0 1 24 0 v28 Z"/><path d="M361 340 v-28 a12 12 0 0 1 24 0 v28 Z"/></g>
<path d="M0 420 C150 395 450 440 600 410 V490 H0 Z" fill="#2a8f6f"/>
<g font-size="44"><text x="40" y="460">🐪</text><text x="510" y="470">🐑</text><text x="220" y="140">⭐</text></g>
</svg>'''


def index_page():
    cards = '\n'.join(card(i, s) for i, s in enumerate(STORIES))
    hd = head('Quran Stories for Kids — True Stories from the Quran | YouOOO', f'{len(STORIES)} true Quran stories for kids in English and Arabic, with verses, narration, lessons and free Islamic coloring pages.', 'https://stories.youooo.com/')
    return f'''{hd}
<body>
{nav('stories')}
<main class="wrap">
  <section class="hero">
    <div>
      <div class="bismillah" lang="ar">بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ</div>
      <h1>True stories from the <span>Quran</span> for kids</h1>
      <p>Brave prophets, wise lessons and amazing signs from Allah. Read them, listen to them, and color them in!</p>
      <div class="hero-actions">
        <a class="btn sun" href="#stories">📚 Start reading</a>
        <a class="btn coral" href="coloring.html">🎨 Coloring pages</a>
      </div>
      <div class="stats"><span class="stat"><b>{len(STORIES)}</b> stories</span><span class="stat"><b>{len(coloring.PAGES)}</b> coloring pages</span><span class="stat">English <b>+</b> العربية</span><span class="stat">🔊 Read-aloud</span></div>
    </div>
    <div class="hero-art">{HERO_ART}</div>
  </section>

  <section class="section" id="stories">
    <div class="section-head">
      <div><h2>📚 Choose a story</h2><p>Every story comes with the Quran verses it is based on.</p></div>
      <div class="chips" role="group" aria-label="Filter stories">
        <button class="chip on" data-filter="all" type="button">All</button>
        <button class="chip" data-filter="prophets" type="button">Prophets</button>
        <button class="chip" data-filter="wisdom" type="button">Wisdom &amp; lessons</button>
        <button class="chip" data-filter="seerah" type="button">Life of the Prophet ﷺ</button>
      </div>
    </div>
    <div class="grid" id="storyGrid">
{cards}
    </div>
  </section>

  <section class="section">
    <div class="section-head"><div><h2>👨‍👩‍👧 For the whole family</h2><p>Keep learning together on our other free sites.</p></div></div>
    <div class="family">
      <a href="https://quran.youooo.com/" target="_blank" rel="noopener"><span class="ico" style="background:#d9f2ec">📖</span><span><b>Quran Reader</b><span>Read and listen to the whole Quran with translation and word-by-word meanings.</span></span></a>
      <a href="https://salah.youooo.com/" target="_blank" rel="noopener"><span class="ico" style="background:#fff1c7">🕌</span><span><b>Wudu &amp; Salah for Kids</b><span>Learn how to make wudu and pray, step by step, with pictures.</span></span></a>
      <a href="coloring.html"><span class="ico" style="background:#ffe2d8">🎨</span><span><b>Coloring pages</b><span>Color story pictures on screen, or print them for free.</span></span></a>
    </div>
  </section>
</main>
{footer()}
<script>
document.querySelectorAll('[data-filter]').forEach(function (chip) {{
  chip.addEventListener('click', function () {{
    var f = chip.dataset.filter;
    document.querySelectorAll('[data-filter]').forEach(function (c) {{ c.classList.toggle('on', c === chip); }});
    document.querySelectorAll('#storyGrid .story-card').forEach(function (card) {{
      card.hidden = f !== 'all' && card.dataset.cat.split(' ').indexOf(f) === -1;
    }});
  }});
}});
</script>
__ANALYTICS__
</body>
</html>
'''


def coloring_page():
    thumbs = '\n'.join(
        f'<button class="color-thumb" type="button" data-page="{p["id"]}">{p["svg"]}<b>{html.escape(p["title"])}</b><span>{html.escape(p["note"])}</span></button>'
        for p in coloring.PAGES)
    data = json.dumps({p['id']: {'title': p['title'], 'story': p['story'], 'svg': p['svg']} for p in coloring.PAGES})
    titles = {s['slug']: re.sub(r'<[^>]+>', '', s['title']) for s in STORIES}
    hd = head('Free Islamic Coloring Pages for Kids — Quran Stories | YouOOO', "Free Islamic coloring pages for kids from Quran stories: Nuh's ark, Yunus and the big fish, the Ka'bah, a masjid and more. Color online or print.", 'https://stories.youooo.com/coloring.html')
    return f'''{hd}
<body>
{nav('coloring')}
<main class="wrap">
  <section class="section no-print">
    <div class="section-head">
      <div><h2>🎨 Coloring pages</h2><p>Pick a picture. Color it here by tapping, or print it and use your crayons!</p></div>
      <button class="btn coral" type="button" data-generate>✨ Make a new picture</button>
    </div>
    <div class="color-grid">
{thumbs}
    </div>
  </section>

  <section class="section" id="studio" hidden>
    <div class="section-head no-print">
      <div><h2 id="studioTitle">Coloring</h2><p id="studioStory"></p></div>
      <div class="tool-row"><button class="btn small coral" type="button" data-generate>✨ New picture</button><button class="btn small" type="button" id="backToGallery">← All pictures</button></div>
    </div>
    <div class="studio">
      <div class="canvas-wrap" id="canvasWrap"></div>
      <aside class="tools" aria-label="Coloring tools">
        <div class="current">Color: <i id="currentSwatch"></i></div>
        <div class="palette" id="palette"></div>
        <div class="tool-row">
          <button class="btn small" type="button" id="undoBtn">↩️ Undo</button>
          <button class="btn small" type="button" id="eraserBtn">🧽 Eraser</button>
          <button class="btn small" type="button" id="clearBtn">🗑️ Start over</button>
        </div>
        <div class="tool-row">
          <button class="btn small teal" type="button" id="downloadBtn">⬇️ Save picture</button>
          <button class="btn small sun" type="button" id="printBtn">🖨️ Print</button>
        </div>
        <div class="tool-row">
          <button class="btn small" type="button" id="blankBtn">📄 Download blank page</button>
        </div>
        <p class="note">Tip: tap a color, then tap any part of the picture to fill it.</p>
      </aside>
    </div>
  </section>
</main>
{footer()}
<script>window.COLORING_PAGES = {data}; window.STORY_TITLES = {json.dumps(titles)}; window.COLORING_GEN = {json.dumps(coloring.GENERATOR)};</script>
<script src="js/coloring.js?v={VER}b" defer></script>
__ANALYTICS__
</body>
</html>
'''


def sitemap():
    urls = ['https://stories.youooo.com/', 'https://stories.youooo.com/coloring.html'] + [f'https://stories.youooo.com/stories/{s["slug"]}.html' for s in STORIES]
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n'


def write(path, text, token):
    tag = ANALYTICS_TAG.replace('__TOKEN__', token) if token else ''
    with open(os.path.join(ROOT, path), 'w') as f:
        f.write(text.replace('__ANALYTICS__', tag))


if __name__ == '__main__':
    token = os.environ.get('CF_TOKEN', '')
    write('index.html', index_page(), token)
    write('coloring.html', coloring_page(), token)
    for i, st in enumerate(STORIES):
        write(f'stories/{st["slug"]}.html', story_page(i, st), token)
    write('sitemap.xml', sitemap(), '')
    print('built', len(STORIES), 'stories,', len(coloring.PAGES), 'coloring pages')
