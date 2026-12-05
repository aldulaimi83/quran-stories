# Original line-art coloring pages for stories.youooo.com.
# No people, prophets or angels are drawn: only scenes, animals, plants and places.
# Fillable areas have class "r"; outlines-only have class "l"; solid dark details "d".
import math

STYLE = ('<style>.r{fill:#fff;stroke:#2b2b2b;stroke-width:4;stroke-linejoin:round}'
         '.l{fill:none;stroke:#2b2b2b;stroke-width:4;stroke-linecap:round;stroke-linejoin:round}'
         '.d{fill:#2b2b2b}</style>')


def star(cx, cy, R, r=None, n=5, rot=-90):
    r = r or R * 0.45
    pts = []
    for i in range(n * 2):
        rad = R if i % 2 == 0 else r
        a = math.radians(rot + i * 180 / n)
        pts.append(f'{cx + rad * math.cos(a):.1f},{cy + rad * math.sin(a):.1f}')
    return f'<polygon class="r" points="{" ".join(pts)}"/>'


def flower(cx, cy, s=1.0, petals=6):
    out = []
    for i in range(petals):
        a = math.radians(i * 360 / petals)
        out.append(f'<circle class="r" cx="{cx + 16 * s * math.cos(a):.1f}" cy="{cy + 16 * s * math.sin(a):.1f}" r="{12 * s:.1f}"/>')
    out.append(f'<circle class="r" cx="{cx}" cy="{cy}" r="{11 * s:.1f}"/>')
    return ''.join(out)


def sun(cx, cy, r, rays=10):
    out = []
    for i in range(rays):
        a = math.radians(i * 360 / rays)
        out.append(f'<line class="l" x1="{cx + (r + 12) * math.cos(a):.1f}" y1="{cy + (r + 12) * math.sin(a):.1f}" x2="{cx + (r + 34) * math.cos(a):.1f}" y2="{cy + (r + 34) * math.sin(a):.1f}"/>')
    out.append(f'<circle class="r" cx="{cx}" cy="{cy}" r="{r}"/>')
    return ''.join(out)


def cloud(x, y, s=1.0):
    return (f'<path class="r" transform="translate({x} {y}) scale({s})" d="M0 40 C-30 40 -30 0 0 0 C5 -30 50 -35 60 -10 '
            f'C75 -30 115 -20 110 10 C135 12 135 40 110 40 Z"/>')


def crescent(cx, cy, r):
    return (f'<path class="r" d="M{cx} {cy - r} A{r} {r} 0 1 0 {cx} {cy + r} '
            f'A{r * 0.78:.1f} {r * 0.78:.1f} 0 1 1 {cx} {cy - r} Z"/>')


def waves(y, amp=22, w=100, h=600):
    d = f'M0 {y}'
    for x in range(0, 600, w):
        d += f' Q{x + w / 4} {y - amp} {x + w / 2} {y} T{x + w} {y}'
    return f'<path class="r" d="{d} V{h} H0 Z"/>'


def palm(x, base, height=230, s=1.0):
    out = []
    seg = 28 * s
    n = int(height / seg)
    for i in range(n):
        y = base - (i + 1) * seg
        lean = i * 2.2 * s
        out.append(f'<rect class="r" x="{x - 16 * s + lean:.1f}" y="{y:.1f}" width="{32 * s:.1f}" height="{seg:.1f}" rx="6"/>')
    tx, ty = x + n * 2.2 * s, base - n * seg
    for ang, ln in [(-160, 120), (-120, 110), (-60, 110), (-20, 120), (-90, 80), (160, 100), (20, 100)]:
        a = math.radians(ang)
        ex, ey = tx + ln * s * math.cos(a), ty + ln * s * math.sin(a)
        mx, my = tx + ln * s * 0.5 * math.cos(a) - 20 * s * math.sin(a), ty + ln * s * 0.5 * math.sin(a) + 20 * s * math.cos(a)
        mx2, my2 = tx + ln * s * 0.5 * math.cos(a) + 12 * s * math.sin(a), ty + ln * s * 0.5 * math.sin(a) - 12 * s * math.cos(a)
        out.append(f'<path class="r" d="M{tx:.1f} {ty:.1f} Q{mx2:.1f} {my2:.1f} {ex:.1f} {ey:.1f} Q{mx:.1f} {my:.1f} {tx:.1f} {ty:.1f} Z"/>')
    return ''.join(out), (tx, ty)


def bird(x, y, s=1.0):
    return f'<path class="l" d="M{x} {y} q{12 * s} {-14 * s} {24 * s} 0 q{12 * s} {-14 * s} {24 * s} 0"/>'


def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">{STYLE}{body}</svg>'


PAGES = []


def page(pid, title, story, note, body):
    PAGES.append({'id': pid, 'title': title, 'story': story, 'note': note, 'svg': svg(body)})


# 1. Nuh's Ark
b = '<rect class="r" x="2" y="2" width="596" height="596" rx="20"/>'
b += sun(500, 105, 50) + cloud(70, 120, 1.1) + cloud(300, 70, .8)
b += '<path class="r" d="M260 440 L400 230 L540 440 Z"/><path class="r" d="M400 230 L435 282 L415 275 L400 290 L383 276 L365 283 Z"/>'
b += waves(440)
b += '<path class="r" d="M95 372 L505 372 L450 478 L150 478 Z"/>'
b += '<line class="l" x1="120" y1="405" x2="488" y2="405"/><line class="l" x1="137" y1="440" x2="470" y2="440"/>'
b += '<rect class="r" x="185" y="285" width="230" height="92" rx="10"/><path class="r" d="M165 292 L300 222 L435 292 Z"/>'
b += ''.join(f'<circle class="r" cx="{x}" cy="330" r="19"/>' for x in (235, 300, 365))
b += ''.join(f'<circle class="d" cx="{x - 6}" cy="326" r="3"/><circle class="d" cx="{x + 6}" cy="326" r="3"/><path class="l" d="M{x - 6} 336 q6 5 12 0"/>' for x in (235, 365))
b += '<path class="r" d="M268 222 q12 -18 26 -6 l14 -4 -8 12 q2 14 -16 14 q-18 0 -16 -16 Z"/><circle class="d" cx="286" cy="214" r="3"/>'
b += '<path class="r" d="M318 222 q12 -18 26 -6 l14 -4 -8 12 q2 14 -16 14 q-18 0 -16 -16 Z"/><circle class="d" cx="336" cy="214" r="3"/>'
b += waves(500, amp=18)
b += bird(120, 230) + bird(180, 260, .8)
page('ark', 'Nuh\'s Ark', 'nuh', 'The ark sailing safely, with Mount Judi behind it', b)

# 2. Yunus and the big fish
b = '<rect class="r" x="2" y="2" width="596" height="596" rx="20"/>' + sun(90, 90, 45) + cloud(380, 70, .9)
b += waves(230, amp=16)
b += '<path class="r" d="M100 370 C100 260 290 225 420 290 C470 315 500 360 482 400 C462 440 380 462 280 458 C170 452 100 420 100 370 Z"/>'
b += '<path class="r" d="M468 330 L565 262 L548 338 L578 410 L482 382 Z"/>'
b += '<path class="r" d="M150 410 C230 450 360 452 445 412 C400 455 240 462 150 410 Z"/>'
b += '<circle class="r" cx="190" cy="335" r="16"/><circle class="d" cx="194" cy="336" r="7"/>'
b += '<path class="l" d="M128 382 q30 22 64 10"/><path class="r" d="M300 330 q30 40 70 20 q-20 -40 -70 -20 Z"/>'
b += '<path class="l" d="M255 252 q-25 -45 -55 -55 M258 250 q0 -50 4 -70 M262 252 q25 -45 55 -55"/>'
b += '<circle class="r" cx="196" cy="190" r="9"/><circle class="r" cx="262" cy="168" r="9"/><circle class="r" cx="322" cy="190" r="9"/>'
b += '<path class="r" d="M60 520 q35 -30 70 0 q-35 30 -70 0 Z"/><path class="r" d="M130 520 l25 -18 v36 Z"/><circle class="d" cx="78" cy="516" r="4"/>'
b += '<path class="r" d="M420 535 q30 -26 60 0 q-30 26 -60 0 Z"/><path class="r" d="M480 535 l22 -16 v32 Z"/><circle class="d" cx="436" cy="531" r="4"/>'
b += '<path class="r" d="M260 598 C250 560 280 545 270 510 C300 540 285 565 300 598 Z"/><path class="r" d="M540 598 C530 565 560 550 552 520 C580 548 566 570 578 598 Z"/>'
b += ''.join(f'<circle class="r" cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((360, 500, 10), (380, 470, 7), (170, 560, 9)))
page('fish', 'Yunus and the Big Fish', 'yunus', 'The huge fish in the deep blue sea', b)

# 3. Salih's she-camel
b = '<rect class="r" x="2" y="2" width="596" height="596" rx="20"/>' + sun(500, 95, 45)
b += '<path class="r" d="M0 330 L90 200 L190 310 L290 190 L400 330 L480 260 L600 340 V420 H0 Z"/>'
b += '<path class="r" d="M70 310 v-40 a20 20 0 0 1 40 0 v40 Z"/><path class="r" d="M268 280 v-40 a22 22 0 0 1 44 0 v40 Z"/><path class="r" d="M540 340 v-30 a16 16 0 0 1 32 0 v30 Z"/>'
b += '<path class="r" d="M0 410 C150 380 260 430 600 400 V600 H0 Z"/>'
p, top = palm(95, 430, 210, .9)
b += p + ''.join(f'<circle class="r" cx="{top[0] + dx:.0f}" cy="{top[1] + dy:.0f}" r="9"/>' for dx, dy in ((-12, 16), (6, 20), (18, 10)))
b += ''.join(f'<rect class="r" x="{x}" y="395" width="24" height="125" rx="10"/>' for x in (255, 295, 375, 412))
b += '<ellipse class="r" cx="335" cy="370" rx="115" ry="52"/>'
b += '<path class="r" d="M268 332 C282 262 352 258 372 326 C340 318 300 320 268 332 Z"/>'
b += '<path class="r" d="M425 360 C440 320 448 280 452 240 L482 244 C480 290 470 330 452 380 Z"/>'
b += '<path class="r" d="M445 238 C455 205 520 205 528 236 C532 256 500 264 462 258 Z"/><path class="r" d="M462 216 l-8 -22 l20 12 Z"/>'
b += '<circle class="d" cx="494" cy="228" r="5"/><path class="l" d="M512 248 q8 4 14 -2"/><path class="l" d="M222 360 q-22 22 -16 58"/>'
page('camel', 'The She-Camel of Salih', 'salih', 'Allah\'s sign: the she-camel, near homes carved in the mountains', b)

# 4. Sulaiman and the ants
b = '<rect class="r" x="2" y="2" width="596" height="596" rx="20"/>' + sun(100, 95, 45) + cloud(360, 80, .9)
b += '<path class="r" d="M0 390 C120 360 250 380 600 360 V600 H0 Z"/>'
b += '<path class="r" d="M380 470 C400 360 540 360 560 470 Z"/><ellipse class="d" cx="470" cy="455" rx="22" ry="16"/>'
b += flower(80, 330) + '<line class="l" x1="80" y1="345" x2="80" y2="395"/>' + flower(560, 300, .8) + '<line class="l" x1="560" y1="314" x2="560" y2="365"/>'
b += '<line class="l" x1="185" y1="445" x2="150" y2="505"/><line class="l" x1="215" y1="450" x2="215" y2="515"/><line class="l" x1="250" y1="445" x2="285" y2="505"/>'
b += '<line class="l" x1="185" y1="430" x2="145" y2="400"/><line class="l" x1="250" y1="430" x2="290" y2="400"/>'
b += '<ellipse class="r" cx="140" cy="430" rx="60" ry="45"/><ellipse class="r" cx="218" cy="432" rx="40" ry="32"/><circle class="r" cx="300" cy="400" r="45"/>'
b += '<path class="l" d="M290 360 q-10 -50 -40 -60 M315 362 q15 -50 45 -55"/><circle class="r" cx="248" cy="298" r="10"/><circle class="r" cx="362" cy="306" r="10"/>'
b += '<circle class="r" cx="288" cy="392" r="13"/><circle class="d" cx="291" cy="394" r="6"/><circle class="r" cx="320" cy="392" r="13"/><circle class="d" cx="323" cy="394" r="6"/><path class="l" d="M288 418 q16 14 32 0"/>'
b += '<ellipse class="r" cx="480" cy="530" rx="22" ry="16"/><circle class="r" cx="508" cy="522" r="13"/><ellipse class="r" cx="80" cy="540" rx="20" ry="14"/><circle class="r" cx="106" cy="533" r="12"/>'
page('ant', 'The Little Ant', 'sulaiman', 'The ant who warned the others, from the story of Sulaiman', b)

# 5. The Hudhud (hoopoe)
b = '<rect class="r" x="2" y="2" width="596" height="596" rx="20"/>' + sun(520, 90, 42) + cloud(60, 90, .8)
b += '<path class="r" d="M0 470 C200 440 380 470 600 440 V600 H0 Z"/>'
b += '<path class="r" d="M40 405 C200 380 380 390 560 370 L562 392 C380 412 200 405 42 428 Z"/>'
b += ''.join(f'<path class="r" d="M{x} {y} q30 -30 60 -6 q-30 26 -60 6 Z"/>' for x, y in ((90, 392), (440, 372), (500, 360)))
b += '<path class="r" d="M190 330 C200 290 270 270 330 300 L410 285 L360 335 C330 380 230 385 190 330 Z"/>'
b += '<path class="r" d="M230 330 C260 300 320 300 340 330 C310 350 260 352 230 330 Z"/><path class="l" d="M250 330 l20 10 M280 333 l20 10 M310 332 l14 8"/>'
for i, ang in enumerate((-160, -135, -110, -85, -60)):
    a = math.radians(ang)
    x, y = 192 + 95 * math.cos(a), 270 + 95 * math.sin(a)
    b += f'<path class="r" d="M192 262 L{x - 14 * math.sin(a):.0f} {y + 14 * math.cos(a):.0f} Q{x + 10 * math.cos(a):.0f} {y + 10 * math.sin(a):.0f} {x + 14 * math.sin(a):.0f} {y - 14 * math.cos(a):.0f} Z"/>'
b += '<circle class="r" cx="190" cy="290" r="38"/><path class="r" d="M154 296 L70 316 L150 282 Z"/><circle class="d" cx="186" cy="282" r="6"/>'
b += '<line class="l" x1="260" y1="375" x2="255" y2="402"/><line class="l" x1="290" y1="375" x2="292" y2="400"/>'
b += flower(470, 520, .9) + flower(120, 530, .8)
page('hoopoe', 'The Hudhud Bird', 'sulaiman', 'The hoopoe who brought news to Sulaiman', b)

# 6. The Ka'bah
b = '<rect class="r" x="2" y="2" width="596" height="596" rx="20"/>' + crescent(500, 90, 40)
b += star(90, 80, 18) + star(180, 140, 12) + star(380, 70, 14) + star(560, 190, 11)
b += '<path class="r" d="M0 300 H600 V600 H0 Z"/>'
b += ''.join(f'<path class="r" d="M{x} 300 v-70 a30 30 0 0 1 60 0 v70 Z"/>' for x in (10, 80, 460, 530))
b += '<path class="r" d="M0 470 L600 470 L600 600 L0 600 Z"/><path class="l" d="M0 520 H600 M100 470 L60 600 M300 470 V600 M500 470 L540 600"/>'
b += '<path class="r" d="M170 230 L360 230 L360 470 L170 470 Z"/><path class="r" d="M360 230 L440 200 L440 430 L360 470 Z"/><path class="r" d="M170 230 L250 200 L440 200 L360 230 Z"/>'
b += '<path class="r" d="M170 275 L360 275 L360 310 L170 310 Z"/><path class="r" d="M360 275 L440 247 L440 280 L360 310 Z"/>'
b += '<path class="l" d="M185 292 q10 -10 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0"/>'
b += '<path class="r" d="M290 360 L340 360 L340 470 L290 470 Z"/><path class="l" d="M315 360 V470"/><circle class="d" cx="308" cy="415" r="4"/><circle class="d" cx="322" cy="415" r="4"/>'
page('kabah', 'The Ka\'bah', 'ismail', 'The House of Allah in Makkah, built by Ibrahim and Ismail', b)

# 7. Masjid
b = '<rect class="r" x="2" y="2" width="596" height="596" rx="20"/>' + crescent(90, 90, 36) + star(520, 70, 16) + star(450, 130, 10) + star(200, 60, 12)
b += '<path class="r" d="M0 500 H600 V600 H0 Z"/>'
for x in (95, 455):
    b += f'<rect class="r" x="{x}" y="200" width="50" height="300"/><rect class="r" x="{x - 10}" y="260" width="70" height="20" rx="6"/>'
    b += f'<path class="r" d="M{x} 200 L{x + 25} 140 L{x + 50} 200 Z"/>' + crescent(x + 25, 122, 12)
    b += f'<path class="r" d="M{x + 15} 330 v-25 a10 10 0 0 1 20 0 v25 Z"/>'
b += '<rect class="r" x="160" y="300" width="280" height="200"/>'
b += '<path class="r" d="M190 300 C190 200 410 200 410 300 Z"/><rect class="r" x="292" y="172" width="16" height="30"/>' + crescent(300, 155, 15)
b += '<path class="r" d="M265 500 v-80 a35 35 0 0 1 70 0 v80 Z"/>'
b += ''.join(f'<path class="r" d="M{x} 400 v-40 a18 18 0 0 1 36 0 v40 Z"/>' for x in (185, 379))
p1, _ = palm(40, 520, 200, .7)
p2, _ = palm(560, 520, 200, .7)
b += p1 + p2
page('masjid', 'A Beautiful Masjid', 'hijrah', 'A masjid with domes and minarets', b)

# 8. Cave of Al-Kahf with the dog
b = '<rect class="r" x="2" y="2" width="596" height="596" rx="20"/>' + crescent(480, 90, 42)
b += star(90, 70, 15) + star(200, 120, 10) + star(330, 60, 13) + star(560, 200, 10)
b += '<path class="r" d="M0 520 L0 300 C80 200 150 160 260 170 C360 130 480 180 600 300 L600 520 Z"/>'
b += '<path class="r" d="M170 520 C170 380 230 300 310 300 C390 300 450 380 450 520 Z"/>'
b += '<path class="l" d="M60 330 l40 20 M520 330 l-30 25 M110 420 l35 -10"/>'
b += '<path class="r" d="M0 510 C150 490 450 495 600 510 V600 H0 Z"/>'
b += '<path class="r" d="M260 500 C255 430 360 405 430 430 C480 448 490 495 470 512 L275 515 C262 512 260 506 260 500 Z"/>'
b += '<path class="r" d="M465 470 C510 440 560 470 548 505 C530 505 500 500 470 505 Z"/>'
b += '<path class="r" d="M205 512 C192 470 225 430 270 438 C310 446 318 492 300 512 Z"/>'
b += '<path class="r" d="M240 440 C220 430 205 455 212 485 C232 485 248 465 240 440 Z"/>'
b += '<path class="r" d="M150 508 L240 506 C250 516 244 530 232 530 L150 530 C138 530 138 508 150 508 Z"/>'
b += '<path class="r" d="M160 480 L245 484 C255 494 248 507 236 506 L160 502 C148 501 148 480 160 480 Z"/>'
b += '<path class="l" d="M252 470 q10 6 22 0"/><ellipse class="d" cx="212" cy="486" rx="8" ry="6"/><path class="l" d="M232 498 q8 6 16 0"/>'
b += ''.join(f'<path class="r" d="M{x} 600 C{x - 5} 570 {x + 10} 555 {x + 5} 535 C{x + 25} 560 {x + 15} 580 {x + 25} 600 Z"/>' for x in (40, 120, 520))
page('cave', 'The Cave and the Faithful Dog', 'kahf', 'The cave of the young believers, with their dog at the entrance', b)

# 9. Maryam's date palm and stream
b = '<rect class="r" x="2" y="2" width="596" height="596" rx="20"/>' + sun(110, 100, 46) + cloud(380, 80, .9)
b += '<path class="r" d="M0 380 C120 330 260 350 360 330 C460 310 540 330 600 350 V600 H0 Z"/>'
p, top = palm(330, 520, 300, 1.15)
b += p
b += ''.join(f'<circle class="r" cx="{top[0] + dx:.0f}" cy="{top[1] + dy:.0f}" r="11"/>' for dx, dy in ((-24, 22), (-6, 30), (12, 24), (-16, 44), (4, 48), (24, 40), (30, 18)))
b += '<path class="r" d="M0 520 C120 480 200 560 330 530 C450 505 520 560 600 540 V600 H0 Z"/>'
b += '<path class="l" d="M60 540 q20 -8 40 0 M220 560 q20 -8 40 0 M420 552 q20 -8 40 0"/>'
b += '<ellipse class="r" cx="150" cy="500" rx="30" ry="16"/><ellipse class="r" cx="510" cy="505" rx="34" ry="18"/>'
b += ''.join(f'<circle class="r" cx="{x}" cy="{y}" r="10"/>' for x, y in ((420, 490), (440, 500), (230, 505)))
page('palm', 'The Date Palm and the Stream', 'maryam', 'The palm tree with fresh dates, from the story of Maryam', b)

# 10. The elephant and the birds
b = '<rect class="r" x="2" y="2" width="596" height="596" rx="20"/>' + sun(520, 90, 40)
b += '<path class="r" d="M0 450 C200 430 400 460 600 440 V600 H0 Z"/>'
b += ''.join(f'<rect class="r" x="{x}" y="400" width="44" height="110" rx="14"/>' for x in (150, 210, 300, 360))
b += '<path class="r" d="M120 360 C120 270 220 240 330 250 C410 258 430 320 420 380 C410 420 370 425 330 425 L170 425 C130 425 120 400 120 360 Z"/>'
b += '<path class="r" d="M400 300 C410 240 500 230 520 290 C530 330 515 360 500 380 C495 430 520 470 540 470 C548 470 552 484 540 488 C500 494 470 450 470 400 C455 400 420 380 400 300 Z"/>'
b += '<path class="r" d="M405 270 C370 260 345 300 352 345 C360 380 400 385 425 360 Z"/>'
b += '<circle class="d" cx="470" cy="300" r="7"/><path class="r" d="M486 360 C500 372 520 372 528 360 L520 352 C510 360 500 360 492 352 Z"/>'
b += '<path class="l" d="M120 340 q-30 10 -30 50"/>'
for x, y, s in ((90, 120, 1), (180, 80, .8), (270, 140, 1), (360, 90, .9), (440, 160, .8), (60, 220, .8)):
    b += f'<path class="r" d="M{x} {y} q{20 * s} {-20 * s} {40 * s} 0 q{20 * s} {-20 * s} {40 * s} 0 q{-20 * s} {12 * s} {-40 * s} {6 * s} q{-20 * s} {-6 * s} {-40 * s} {-6 * s} Z"/>'
    b += f'<circle class="r" cx="{x + 40 * s:.0f}" cy="{y + 18 * s:.0f}" r="{6 * s:.1f}"/>'
page('elephant', 'The Elephant and the Birds', 'elephant', 'Flocks of birds, from Surah Al-Fil', b)

# 11. Yusuf's dream: sun, moon and eleven stars
b = '<rect class="r" x="2" y="2" width="596" height="596" rx="20"/>'
b += sun(150, 170, 62, 12) + crescent(470, 160, 58)
for i in range(11):
    a = math.radians(200 + i * 14)
    b += star(300 + 230 * math.cos(a), 440 + 230 * math.sin(a) + 10, 20)
b += '<path class="r" d="M0 480 C120 430 240 470 330 450 C430 430 520 450 600 470 V600 H0 Z"/>'
b += '<path class="r" d="M0 540 C150 510 330 560 600 530 V600 H0 Z"/>'
page('dream', 'Yusuf\'s Dream', 'yusuf', 'The sun, the moon and eleven stars from Yusuf\'s dream', b)

# 12. The sea split for Musa
b = '<rect class="r" x="2" y="2" width="596" height="596" rx="20"/>' + sun(300, 90, 46)
b += '<path class="r" d="M0 600 L0 175 C30 140 70 140 80 175 C90 140 140 140 150 175 C160 140 215 140 230 175 L250 600 Z"/><path class="l" d="M50 175 a14 14 0 1 1 18 -8 M120 175 a14 14 0 1 1 18 -8 M195 175 a14 14 0 1 1 18 -8"/>'
b += '<path class="r" d="M600 600 L600 175 C570 140 530 140 520 175 C510 140 460 140 450 175 C440 140 385 140 370 175 L350 600 Z"/><path class="l" d="M550 175 a14 14 0 1 0 -18 -8 M480 175 a14 14 0 1 0 -18 -8 M405 175 a14 14 0 1 0 -18 -8"/>'
b += '<path class="r" d="M250 600 L230 175 C265 205 335 205 370 175 L350 600 Z"/>'
b += '<path class="l" d="M30 260 q30 -12 60 0 t60 0 M40 380 q30 -12 60 0 t60 0 M440 300 q30 -12 60 0 t60 0 M450 430 q30 -12 60 0 t60 0"/>'
b += '<path class="r" d="M80 470 q30 -24 60 0 q-30 24 -60 0 Z"/><path class="r" d="M140 470 l20 -14 v28 Z"/><circle class="d" cx="96" cy="466" r="4"/>'
b += '<path class="r" d="M470 520 q30 -24 60 0 q-30 24 -60 0 Z"/><path class="r" d="M470 520 l-20 -14 v28 Z"/><circle class="d" cx="514" cy="516" r="4"/>'
b += '<path class="r" d="M60 330 q24 -20 48 0 q-24 20 -48 0 Z"/><path class="r" d="M492 240 q24 -20 48 0 q-24 20 -48 0 Z"/>'
b += ''.join(f'<path class="r" d="M{x} {y} a14 14 0 0 1 28 0 Z"/>' for x, y in ((270, 520), (310, 430), (285, 330)))
b += '<path class="l" d="M270 560 l8 -6 M320 500 l8 -6 M280 440 l8 -6 M318 380 l6 -5 M290 300 l6 -5 M312 250 l5 -4"/>'
page('sea', 'The Path Through the Sea', 'musa', 'The sea split into two walls of water, from the story of Musa', b)


# ---------------- Extra building blocks ----------------
def ram(x, y, s=1.0):
    """A cute ram standing with its feet at (x, y)."""
    t = f'transform="translate({x} {y}) scale({s})"'
    o = f'<g {t}>'
    o += ''.join(f'<rect class="r" x="{lx}" y="-70" width="20" height="70" rx="8"/>' for lx in (-90, -55, 25, 60))
    o += ''.join(f'<circle class="r" cx="{cx}" cy="{cy}" r="{r}"/>' for cx, cy, r in
                 ((-80, -110, 38), (45, -110, 38), (-60, -78, 34), (-10, -75, 36), (35, -80, 34), (-40, -130, 40), (5, -128, 40)))
    o += '<ellipse class="r" cx="-15" cy="-108" rx="55" ry="30"/>'
    o += '<path class="r" d="M60 -150 C60 -185 125 -190 132 -150 C138 -120 120 -95 95 -95 C70 -95 60 -120 60 -150 Z"/>'
    o += '<path class="r" d="M70 -165 C40 -195 15 -160 40 -140 C55 -128 72 -142 62 -154 C56 -160 48 -156 50 -150"/>'
    o += '<path class="r" d="M122 -165 C150 -195 178 -160 152 -140 C138 -128 120 -142 130 -154 C136 -160 144 -156 142 -150"/>'
    o += '<circle class="d" cx="85" cy="-140" r="5"/><circle class="d" cx="108" cy="-140" r="5"/><path class="l" d="M88 -115 q8 6 16 0"/>'
    o += '</g>'
    return o


def lantern(x, y, s=1.0):
    """A Ramadan lantern hanging from (x, y)."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<line class="l" x1="0" y1="0" x2="0" y2="40"/><circle class="r" cx="0" cy="48" r="10"/>'
    o += '<path class="r" d="M-40 95 L0 58 L40 95 Z"/><rect class="r" x="-48" y="95" width="96" height="16" rx="4"/>'
    o += '<path class="r" d="M-40 111 L40 111 L50 220 L-50 220 Z"/>'
    o += '<path class="r" d="M-14 125 v60 a14 14 0 0 0 28 0 v-60 Z"/><path class="r" d="M-34 135 v40 h12 v-40 Z"/><path class="r" d="M22 135 v40 h12 v-40 Z"/>'
    o += '<rect class="r" x="-58" y="220" width="116" height="18" rx="5"/><path class="r" d="M-40 238 L40 238 L20 262 L-20 262 Z"/>'
    o += '</g>'
    return o


def butterfly(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path class="r" d="M0 0 C-40 -60 -90 -30 -60 10 C-90 40 -40 70 0 20 Z"/><path class="r" d="M0 0 C40 -60 90 -30 60 10 C90 40 40 70 0 20 Z"/>'
    o += '<circle class="r" cx="-40" cy="-10" r="10"/><circle class="r" cx="40" cy="-10" r="10"/>'
    o += '<ellipse class="r" cx="0" cy="10" rx="7" ry="28"/><path class="l" d="M-3 -16 q-10 -20 -18 -24 M3 -16 q10 -20 18 -24"/>'
    o += '</g>'
    return o


def cat(x, y, s=1.0):
    """A sitting cat with its base at (x, y)."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += '<path class="r" d="M40 -20 C90 -20 110 -70 80 -90 C70 -60 60 -45 35 -45 Z"/>'
    o += '<path class="r" d="M-50 0 C-60 -70 -40 -120 0 -120 C40 -120 60 -70 50 0 Z"/>'
    o += '<path class="r" d="M-45 -150 L-38 -195 L-12 -170 Z"/><path class="r" d="M45 -150 L38 -195 L12 -170 Z"/>'
    o += '<ellipse class="r" cx="0" cy="-145" rx="50" ry="42"/>'
    o += '<ellipse class="r" cx="-22" cy="0" rx="20" ry="11"/><ellipse class="r" cx="22" cy="0" rx="20" ry="11"/>'
    o += '<circle class="d" cx="-18" cy="-150" r="6"/><circle class="d" cx="18" cy="-150" r="6"/><path class="l" d="M-8 -132 q8 8 16 0 M-60 -135 h30 M-58 -122 l28 -5 M60 -135 h-30 M58 -122 l-28 -5"/>'
    o += '</g>'
    return o


def tree(x, base, s=1.0):
    o = f'<g transform="translate({x} {base}) scale({s})">'
    o += '<path class="r" d="M-18 0 L-14 -110 L14 -110 L18 0 Z"/>'
    o += ''.join(f'<circle class="r" cx="{cx}" cy="{cy}" r="{r}"/>' for cx, cy, r in ((-45, -130, 42), (45, -130, 42), (0, -170, 50), (-20, -115, 35), (25, -112, 35)))
    o += ''.join(f'<circle class="r" cx="{cx}" cy="{cy}" r="8"/>' for cx, cy in ((-40, -140), (30, -160), (50, -120), (-5, -190)))
    o += '</g>'
    return o


def grapes(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})"><path class="l" d="M0 -20 q10 -20 25 -25"/><path class="r" d="M5 -25 q30 -25 50 -5 q-25 15 -50 5 Z"/>'
    for row, n in enumerate((4, 3, 2, 1)):
        for k in range(n):
            o += f'<circle class="r" cx="{(k - (n - 1) / 2) * 22:.0f}" cy="{row * 20:.0f}" r="12"/>'
    return o + '</g>'


def hills(y=430):
    return f'<path class="r" d="M0 {y} C120 {y - 40} 240 {y + 10} 330 {y - 15} C430 {y - 40} 520 {y - 10} 600 {y - 20} V600 H0 Z"/>'


FRAME = '<rect class="r" x="2" y="2" width="596" height="596" rx="20"/>'

# 13. Ibrahim's ram
b = FRAME + sun(500, 95, 45) + cloud(70, 100, .9) + hills(420)
b += tree(110, 470, .9) + ram(330, 520, 1.25) + flower(520, 520) + flower(470, 555, .7) + butterfly(200, 230, .6)
page('ram', 'The Great Ram', 'ismail', 'The ram Allah sent, from the story of Ibrahim and Ismail', b)

# 14. Ramadan lantern
b = FRAME + crescent(470, 400, 60) + star(110, 90, 18) + star(250, 60, 12) + star(560, 260, 12) + star(80, 300, 12)
b += '<path class="l" d="M0 30 Q150 90 300 40 Q450 -10 600 50"/>'
b += lantern(170, 62, 1.05) + lantern(330, 47, 1.3) + lantern(470, 34, .9)
b += '<path class="r" d="M0 520 C150 500 450 500 600 520 V600 H0 Z"/>'
page('lantern', 'Ramadan Lanterns', 'hijrah', 'Lanterns and a crescent moon for Ramadan', b)

# 15. The Quran on its stand
b = FRAME + '<path class="r" d="M60 520 L540 520 L560 600 L40 600 Z"/>'
b += '<path class="r" d="M150 500 L450 300 L470 320 L175 520 Z"/><path class="r" d="M450 500 L150 300 L130 320 L425 520 Z"/>'
b += '<path class="r" d="M120 300 C180 250 270 260 300 290 C330 260 420 250 480 300 L470 330 C420 290 340 295 300 320 C260 295 180 290 130 330 Z"/>'
b += '<path class="r" d="M140 290 C190 220 270 225 300 260 L300 300 C270 270 200 265 145 305 Z"/><path class="r" d="M460 290 C410 220 330 225 300 260 L300 300 C330 270 400 265 455 305 Z"/>'
b += '<path class="l" d="M175 262 q40 -18 90 4 M180 278 q40 -16 85 4 M335 266 q50 -22 90 -4 M335 282 q45 -18 85 -2"/>'
b += star(300, 130, 40) + flower(80, 140, .9) + flower(520, 150, .9) + '<path class="l" d="M60 420 q30 -30 60 0 M480 420 q30 -30 60 0"/>'
page('quran', 'The Quran on its Stand', 'luqman', 'An open Mushaf resting on a wooden stand', b)

# 16. Dawud: mountains and birds praising Allah
b = FRAME + sun(300, 110, 50)
b += '<path class="r" d="M0 450 L130 220 L260 450 Z"/><path class="r" d="M180 450 L330 190 L480 450 Z"/><path class="r" d="M380 450 L500 250 L600 380 V450 Z"/>'
b += '<path class="r" d="M130 220 L160 272 L140 265 L130 280 L118 266 L100 272 Z"/><path class="r" d="M330 190 L366 252 L345 244 L330 262 L314 245 L294 252 Z"/>'
b += hills(470)
for x, y, s in ((90, 150, 1), (180, 110, .8), (420, 140, 1), (500, 190, .8), (380, 80, .7)):
    b += f'<path class="r" d="M{x} {y} q{20 * s} {-20 * s} {40 * s} 0 q{20 * s} {-20 * s} {40 * s} 0 q{-20 * s} {12 * s} {-40 * s} {6 * s} q{-20 * s} {-6 * s} {-40 * s} {-6 * s} Z"/>'
b += flower(80, 540, .8) + flower(520, 545, .8)
page('mountains', 'Mountains and Birds', 'dawud', 'The mountains and birds that glorified Allah with Dawud', b)

# 17. The two gardens
b = FRAME + sun(520, 90, 40) + cloud(60, 90, .8)
b += '<path class="r" d="M0 380 H600 V600 H0 Z"/><path class="r" d="M250 600 C270 520 330 470 300 380 L330 380 C360 470 300 520 320 600 Z"/>'
b += '<path class="l" d="M40 300 H230 M370 300 H560"/>'
for x in (60, 130, 200, 400, 470, 540):
    b += f'<rect class="r" x="{x - 8}" y="300" width="16" height="110"/>' + grapes(x, 320, .8)
p1, _ = palm(30, 380, 180, .6)
p2, _ = palm(575, 380, 180, .6)
b += p1 + p2 + flower(150, 520, .8) + flower(450, 540, .8)
page('gardens', 'The Two Gardens', 'two-gardens', 'Grapevines, palm trees and a river through the middle', b)

# 18. Ayub's cool spring
b = FRAME + sun(100, 95, 45) + cloud(380, 80, .9) + hills(380)
b += '<path class="r" d="M150 470 C150 400 230 360 300 360 C370 360 450 400 450 470 Z"/>'
b += '<path class="r" d="M280 470 C285 430 290 400 300 380 C310 400 315 430 320 470 Z"/>'
b += '<path class="l" d="M300 380 q-40 -60 -80 -40 M300 380 q0 -70 0 -90 M300 380 q40 -60 80 -40"/>'
b += ''.join(f'<circle class="r" cx="{x}" cy="{y}" r="10"/>' for x, y in ((215, 330), (300, 280), (385, 330), (250, 300), (350, 300)))
b += '<path class="r" d="M60 600 C120 520 220 480 300 470 C380 480 480 520 540 600 Z"/>'
b += '<path class="l" d="M200 540 q20 -8 40 0 M330 560 q20 -8 40 0 M260 590 q20 -8 40 0"/>'
b += flower(80, 470, .8) + flower(520, 460, .8) + butterfly(470, 240, .5)
page('spring', 'Ayub\'s Cool Spring', 'ayub', 'The spring of cool water Allah gave to Ayub', b)

# 19. The Prophet's Masjid in Madinah
b = FRAME + sun(90, 90, 40) + cloud(380, 70, .8) + '<path class="r" d="M0 500 H600 V600 H0 Z"/>'
b += '<rect class="r" x="60" y="330" width="480" height="170"/>'
b += ''.join(f'<path class="r" d="M{x} 500 v-80 a28 28 0 0 1 56 0 v80 Z"/>' for x in (90, 170, 330, 410))
b += '<rect class="r" x="250" y="250" width="100" height="80"/><path class="r" d="M240 252 C240 170 360 170 360 252 Z"/><rect class="r" x="294" y="160" width="12" height="28"/>' + crescent(300, 146, 13)
b += '<rect class="r" x="470" y="140" width="40" height="190"/><rect class="r" x="462" y="200" width="56" height="16" rx="5"/><path class="r" d="M470 140 L490 95 L510 140 Z"/>' + crescent(490, 80, 10)
b += '<path class="r" d="M260 500 v-70 a40 40 0 0 1 80 0 v70 Z"/>'
p1, _ = palm(30, 520, 170, .6)
b += p1
page('madinah', 'The Prophet\'s Masjid', 'hijrah', 'The masjid of Prophet Muhammad ﷺ in Madinah, with its green dome', b)

# 20. Prayer mat
b = FRAME + '<path class="r" d="M140 40 H460 V560 H140 Z"/><path class="r" d="M165 65 H435 V535 H165 Z"/>'
b += '<path class="r" d="M200 300 V180 C200 120 300 90 300 90 C300 90 400 120 400 180 V300 Z"/>'
b += '<path class="r" d="M235 300 V200 C235 160 300 135 300 135 C300 135 365 160 365 200 V300 Z"/>' + crescent(300, 205, 22)
b += ''.join(f'<rect class="r" x="{x}" y="330" width="36" height="36" transform="rotate(45 {x + 18} 348)"/>' for x in (196, 282, 368))
b += '<path class="r" d="M165 400 H435 V440 H165 Z"/><path class="l" d="M175 420 q12 -12 24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0"/>'
b += ''.join(f'<circle class="r" cx="{x}" cy="490" r="14"/>' for x in (210, 255, 300, 345, 390))
b += ''.join(f'<line class="l" x1="{x}" y1="560" x2="{x}" y2="585"/><line class="l" x1="{x}" y1="40" x2="{x}" y2="15"/>' for x in range(160, 460, 30))
page('mat', 'My Prayer Mat', 'hijrah', 'A prayer mat with a mihrab arch, ready for salah', b)


# ---------------- Pieces for the "Make a new picture" button ----------------
def _slice(page_id, start, end=None):
    s = next(p['svg'] for p in PAGES if p['id'] == page_id)
    i = s.index(start)
    j = s.index(end, i) if end else s.index('</svg>')
    return s[i:j]


def _palm_with_dates():
    p, top = palm(100, 300, 220, .9)
    return p + ''.join(f'<circle class="r" cx="{top[0] + dx:.0f}" cy="{top[1] + dy:.0f}" r="9"/>' for dx, dy in ((-12, 16), (6, 20), (18, 10)))


MAIN = {  # big subjects; 'sea' means it needs water under it
    'camel': (_slice('camel', '<rect class="r" x="255" y="395"'), 'land'),
    'elephant': (_slice('elephant', '<rect class="r" x="150" y="400"', '<path class="r" d="M90 120'), 'land'),
    'ram': (ram(0, 0), 'land'),
    'ant': (_slice('ant', '<line class="l" x1="185" y1="445"', '<ellipse class="r" cx="480" cy="530"'), 'land'),
    'hoopoe': (_slice('hoopoe', '<path class="r" d="M190 330 C200 290', '<g') if False else _slice('hoopoe', '<path class="r" d="M190 330 C200 290'), 'land'),
    'cat': (cat(0, 0), 'land'),
    'dog': (_slice('cave', '<path class="r" d="M260 500 C255 430', '<path class="r" d="M40 600'), 'land'),
    'masjid': (_slice('masjid', '<rect class="r" x="95" y="200"', '<rect class="r" x="28'), 'land'),
    'kabah': (_slice('kabah', '<path class="r" d="M170 230 L360 230'), 'land'),
    'ark': (_slice('ark', '<path class="r" d="M95 372', '<path class="r" d="M0 500'), 'sea'),
    'whale': (_slice('fish', '<path class="r" d="M100 370 C100 260', '<path class="r" d="M60 520'), 'sea'),
}
SMALL = {
    'palm': _palm_with_dates(),
    'tree': tree(0, 0),
    'flower': flower(0, 0) + '<line class="l" x1="0" y1="16" x2="0" y2="70"/>',
    'butterfly': butterfly(0, 0),
    'lantern': lantern(0, 0),
    'grapes': grapes(0, 0),
}
SKY = {
    'sun': sun(0, 0, 45), 'cloud': cloud(0, 0), 'moon': crescent(0, 0, 45), 'star': star(0, 0, 18),
    'bird': '<path class="r" d="M0 0 q20 -20 40 0 q20 -20 40 0 q-20 12 -40 6 q-20 -6 -40 -6 Z"/>',
}
GENERATOR = {'style': STYLE, 'main': {k: v[0] for k, v in MAIN.items()}, 'mainGround': {k: v[1] for k, v in MAIN.items()},
             'small': SMALL, 'sky': SKY}
