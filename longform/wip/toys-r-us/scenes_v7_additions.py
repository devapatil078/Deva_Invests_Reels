
# ======================= video 7: Toys "R" Us, who got paid =======================
TOYC = [(229, 72, 77), (245, 185, 66), (61, 214, 198), (96, 140, 235), (170, 120, 220), (240, 130, 80)]

def storefront(d, x, y, w, h, a, light=1.0, banner=None, ba=0.0, sign="TOYS", body=1.0):
    """Generic big-box toy store (no real logo or livery). light 0..1 = windows; body fades the building, sign stays."""
    if a <= 0: return
    e = ease(a); eb = e * body
    if eb > 0.02:
        d.rectangle([x, y, x + w, y + h], fill=mix(BG, (44, 54, 78), eb), outline=mix(BG, (84, 96, 124), eb), width=3)
        d.rectangle([x, y + h * 0.40, x + w, y + h * 0.46], fill=mix(BG, (70, 82, 110), eb))
        n = 8; gw = w / n
        for i in range(n):
            gx = x + i * gw + 12
            fc = mix((22, 27, 40), (250, 214, 132), light)
            d.rectangle([gx, y + h * 0.5, gx + gw - 24, y + h - 8], fill=mix(BG, fc, eb), outline=mix(BG, (84, 96, 124), eb), width=3)
            if i in (3, 4): d.line([gx + (gw - 24) / 2, y + h * 0.5, gx + (gw - 24) / 2, y + h - 8], fill=mix(BG, (84, 96, 124), eb), width=4)
            elif light > 0.15:
                for k in range(3):
                    s = 26 + (i * 7 + k * 11) % 18; bx = gx + 14 + k * (gw - 60) / 3; by = y + h - 14
                    c_ = TOYC[(i * 2 + k) % 6]
                    d.rectangle([bx, by - s, bx + s, by], fill=mix(BG, mix((40, 40, 50), c_, light), eb))
    sw, sh = w * 0.42, h * 0.27; sx, sy = x + w / 2 - sw / 2, y + h * 0.07
    d.rounded_rectangle([sx, sy, sx + sw, sy + sh], radius=14, fill=mix(BG, (18, 22, 34), e), outline=mix(BG, GOLD, e * (0.35 + 0.65 * light)), width=5)
    f = font("black", int(sh * 0.7)); tw = d.textlength(sign, font=f); cx = x + w / 2 - tw / 2
    for i, ch in enumerate(sign):
        d.text((cx, sy + sh * 0.07), ch, font=f, fill=mix(BG, mix((70, 74, 88), TOYC[i % 6], light), e)); cx += d.textlength(ch, font=f)
    if banner and ba > 0:
        b = ease(ba); f = font("black", 60); tw = d.textlength(banner, font=f); bw = tw + 90
        by = y + h * 0.50
        d.rectangle([x + w / 2 - bw / 2, by, x + w / 2 - bw / 2 + bw * b, by + 104], fill=RED)
        if b > 0.6: d.text((x + w / 2 - tw / 2, by + 14), banner, font=f, fill=INK)

def store(img, d, t, dur, c, line1, line2=None, l2_at=None, banner=None, b_at=None, dark_at=None, body_at=None, src=None, color2=GOLD):
    li = 1.0 - (A(t, _at(c, dark_at, 1.5), 1.2) if dark_at is not None else 0)
    bo = 1.0 - (A(t, _at(c, body_at, 2.0), 1.5) if body_at is not None else 0)
    storefront(d, 360, 400, 1200, 520, A(t, 0, 0.5), li, banner, A(t, _at(c, b_at, 1.0), 0.6) if banner else 0, body=bo)
    line(d, 100, 922, 1820, 922, (60, 70, 92), 3, A(t, 0))
    sz = 80
    while d.textlength(line1, font=font("black", sz)) > 1700: sz -= 4
    text(d, line1, W / 2, 110, sz, "black", INK, "c", a=A(t, 0.1))
    if line2: text(d, line2, W / 2, 230, 50, "bold", color2, "c", a=A(t, _at(c, l2_at, 1.0)), maxw=1700)
    if src: source(d, src, A(t, 0.5))

def check_hour(img, d, t, dur, c, k_at=0.0, h_at=2.0, src=None):
    """Left: recreated $735 check. Right: clock running one hour, $973."""
    ka = A(t, _at(c, k_at, 0.2), 0.5); ha = A(t, _at(c, h_at, 2.0), 0.6)
    text(d, "SEVEN YEARS IN THE STORE", 520, 130, 44, "black", GOLD, "c", a=A(t, 0.05))
    yy = paper(d, 130, 300, 780, 360, a=ka)
    if yy is not None:
        ptext(d, "HARDSHIP FUND", 170, yy + 34, 30, "serifb", a=ka)
        ptext(d, "Pay to the order of", 170, yy + 110, 26, "serif", (110, 110, 116), a=ka)
        ptext(d, "a store supervisor, 7 years", 170, yy + 146, 36, "seriti", a=ka)
        d.line([170, yy + 200, 620, yy + 200], fill=(150, 146, 134), width=2)
        d.rectangle([640, yy + 130, 880, yy + 206], outline=(120, 116, 106), width=3)
        ptext(d, "$735.00", 760, yy + 142, 48, "serifb", a=ka, align="c")
        fake_lines(d, 170, yy + 260, 420, 2, a=ka, seed=4)
        recreation(d, 150, yy + 326, ka)
    text(d, "$735", 520, 700, 170, "black", RED, "c", a=ka)
    text(d, "ONE AVERAGE HOUR OF THE LAW FIRM", 1400, 130, 38, "black", GOLD, "c", a=ha)
    if ha > 0:
        cx, cy, R = 1400, 470, 190; e = ease(ha)
        d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=mix(BG, PANEL, e), outline=mix(BG, INK, e), width=8)
        pr = ease_io(A(t, _at(c, h_at, 2.0), 2.2))
        d.pieslice([cx - R + 16, cy - R + 16, cx + R - 16, cy + R - 16], -90, -90 + 360 * pr, fill=mix(BG, (110, 84, 30), e))
        for k in range(12):
            an = k * math.pi / 6
            d.line([cx + math.sin(an) * R * .82, cy - math.cos(an) * R * .82, cx + math.sin(an) * R * .93, cy - math.cos(an) * R * .93], fill=mix(BG, MUTED, e), width=6)
        an = 2 * math.pi * pr
        d.line([cx, cy, cx + math.sin(an) * R * .75, cy - math.cos(an) * R * .75], fill=mix(BG, INK, e), width=9)
        counter(d, 1400, 700, 0, 973, pr, 170, "≈$", "", GOLD, a=ha)
    text(d, "≈ $55.7M in approved fees ÷ 57,237 hours billed", 1400, 930, 28, "med", MUTED, "c", a=A(t, _at(c, h_at, 2.0) + 1.0))
    if src: source(d, src, A(t, 0.5))

def person(d, x, y, s, col, a):
    if a <= 0: return
    f = mix(BG, col, ease(a)); o = BG if s > 80 else None
    d.rounded_rectangle([x - s * .26, y - s * .62, x + s * .26, y], radius=int(s * .16), fill=f, outline=o, width=4)
    d.ellipse([x - s * .17, y - s, x + s * .17, y - s * .66], fill=f, outline=o, width=3)

LINE = [("LAWYERS, ADVISERS", 1, GOLD), ("SECURED LENDERS", 2, GOLD), ("TOY MAKERS", 3, TEAL), ("WORKERS", 6, RED), ("OWNERS", 1, MUTED)]
def queue(img, d, t, dur, c, stage=None, notes=None, title="THE LINE TO GET PAID", src=None, s_at=0.2):
    """The video's central picture: a pay window and the line. stage = highlighted group index; notes = {idx: (amount, phrase)}"""
    text(d, title, W / 2, 150, 64, "black", GOLD, "c", a=A(t, 0))
    a0 = A(t, 0, 0.4)
    rect(d, 70, 400, 220, 400, fill=(44, 38, 20), outline=GOLD, width=5, r=12, a=a0)
    text(d, "PAY", 180, 430, 56, "black", GOLD, "c", a=a0, rise=0)
    rect(d, 105, 530, 150, 120, fill=(250, 214, 132), r=8, a=a0)
    text(d, "$", 180, 532, 90, "black", BG, "c", a=a0, rise=0)
    line(d, 60, 802, 1860, 802, (70, 80, 104), 4, a0)
    gx = [330, 640, 950, 1270, 1610]; gw = [290, 290, 300, 320, 230]
    st = _at(c, s_at, 0.2)
    for i, (nm, n, col) in enumerate(LINE):
        a = A(t, 0.05 + i * 0.08 if stage is not None else _at(c, None, 0.15 + i * 0.35), 0.5)
        hl = 1.0 if stage is None else (ease(A(t, st, 0.5)) if i == stage else 0.0)
        cc = mix((62, 70, 90), col, hl)
        cx = gx[i] + gw[i] / 2
        for k in range(n):
            px = cx + (k - (n - 1) / 2) * min(62, (gw[i] - 40) / n)
            person(d, px, 796 + (4 * math.sin(t * 2 + k + i) if hl > .5 else 0), 210, cc, a)
        text(d, nm, cx, 826, 29, "black", mix(MUTED, col, hl), "c", a=a, rise=0, maxw=gw[i] - 10)
        if hl > 0.1 and stage is not None:
            d.polygon([(cx - 24, 530), (cx + 24, 530), (cx, 564)], fill=mix(BG, col, hl))
        if notes and i in notes:
            amt, when = notes[i]; na = A(t, _at(c, when, 0.8))
            text(d, amt, cx, 400, 62, "black", col if i != 4 else INK, "c", a=na, rise=0)
    if src: source(d, src, A(t, 0.5))

def debt_move(img, d, t, dur, c, move_at=None, src=None, equity_at=None):
    """The buyers borrow; the debt block slides onto the company."""
    a0 = A(t, 0, 0.5)
    text(d, "WHO OWES THE MONEY?", W / 2, 90, 34, "semi", GOLD, "c", a=a0, track=4)
    node(d, 140, 250, 620, 190, "THE THREE BUYERS", "Bain Capital · KKR · Vornado", a0)
    node(d, 1160, 250, 620, 190, "TOYS \"R\" US", "the company they bought", a0, col=INK, edge=GOLD)
    m = ease_io(A(t, _at(c, move_at, 2.0), 1.4)); x = 450 + (1470 - 450) * m; y = 560 - 60 * math.sin(math.pi * m)
    for k in range(5):
        yy = y + k * 62
        rect(d, x - 230, yy, 460, 56, fill=(74, 22, 28), outline=RED, width=3, r=6, a=a0)
    text(d, "≈$5B", x, y + 84, 110, "black", INK, "c", a=a0, rise=0)
    text(d, "of debt", x, y + 215, 40, "bold", INK, "c", a=a0, rise=0)
    text(d, "The buyers don't owe it." if m > .5 else "", 450, 620, 46, "black", MUTED, "c", a=m, rise=0)
    if src: source(d, src, A(t, 0.5))

def blocks(img, d, t, dur, c, left, right, r_at=None, title="", unit=10, src=None, tag=None, tag_at=None):
    """Two towers of toy blocks. left/right: (label, value in $M). One block = unit $M."""
    text(d, title, W / 2, 80, 34, "semi", GOLD, "c", a=A(t, 0), track=3)
    for j, ((lab, v), x0, when) in enumerate([(left, 300, 0.1), (right, 1060, _at(c, r_at, 2.0))]):
        n = round(v / unit); cols = 6; s = 74
        for k in range(n):
            r_, q = divmod(k, cols)
            a = A(t, when + k * 0.03, 0.3)
            if a <= 0: continue
            e = ease(a); bx = x0 + q * (s + 6); by = 840 - (r_ + 1) * (s + 6) - (1 - e) * 60
            col = (TEAL if j == 0 else RED)
            d.rounded_rectangle([bx, by, bx + s, by + s], radius=8, fill=mix(BG, mix(col, (20, 24, 36), 0.25 + 0.12 * ((k * 7) % 3)), e), outline=mix(BG, col, e), width=3)
            text(d, "$", bx + s / 2, by + 10, 42, "black", mix(col, (255, 255, 255), .55), "c", a=a, rise=0)
        text(d, f"${v}M", x0 + 240, 846, 76, "black", TEAL if j == 0 else RED, "c", a=A(t, when + 0.2), rise=0)
        text(d, lab, x0 + 240, 938, 32, "semi", INK, "c", a=A(t, when + 0.2), rise=0)
    if tag: text(d, tag, 300, 230, 84, "black", INK, a=A(t, _at(c, tag_at, 4.0)), maxw=640)
    if src: source(d, src, A(t, 0.5))

def in_out(img, d, t, dur, c, out_at=None, left_at=None, src=None):
    text(d, "A YEAR AT TOYS \"R\" US, BEFORE THE BANKRUPTCY", W / 2, 90, 34, "semi", GOLD, "c", a=A(t, 0), track=3)
    x0, w = 260, 1400; a0 = ease(A(t, 0.1, 0.9))
    text(d, "Earned from operations", x0, 200, 38, "semi", INK, a=A(t, 0.1), rise=0)
    d.rectangle([x0, 260, x0 + w * a0, 390], fill=mix(BG, TEAL, 0.8)); text(d, "≈$460M", x0 + 30, 272, 90, "black", BG, a=a0, rise=0)
    oa = ease(A(t, _at(c, out_at, 2.0), 1.0))
    if oa > 0:
        text(d, "Debt payments", x0, 450, 38, "semi", INK, a=oa, rise=0)
        d.rectangle([x0, 510, x0 + w * 457 / 460 * oa, 640], fill=RED); text(d, "≈$457M", x0 + 30, 522, 90, "black", INK, a=oa, rise=0)
    la = A(t, _at(c, left_at, 4.0))
    if la > 0:
        d.rectangle([x0 + w * 457 / 460, 700, x0 + w, 830], fill=mix(BG, GOLD, ease(la)))
        text(d, "Left over: ≈$3M", x0 + w - 40, 712, 90, "black", GOLD, "r", a=la, rise=0)
    if src: source(d, src, A(t, 0.5))

def dominos(img, d, t, dur, c, items, fall_at=None, title=None, src=None):
    """items: labels on the dominoes; they topple left to right from fall_at."""
    if title: text(d, title, W / 2, 110, 64, "black", INK, "c", a=A(t, 0.1), maxw=1700)
    n = len(items); f0 = _at(c, fall_at, 1.0); base_y = 830
    line(d, 100, base_y + 4, 1820, base_y + 4, (70, 80, 104), 4, A(t, 0))
    for i, lab in enumerate(items):
        a = A(t, i * 0.06, 0.3); x = 200 + i * (1230 / max(1, n - 1)); p = ease_io(A(t, f0 + i * 0.35, 0.6))
        ang = math.radians(62 * p); L, th = 400, 62
        ca, sa = math.cos(ang), math.sin(ang); px = x + th
        pts = [(px + dx * ca + dy * sa, base_y - (-dx * sa + dy * ca)) for dx, dy in ((-th, 0), (-th, L), (0, L), (0, 0))]
        col = mix((210, 214, 224), RED, p)
        d.polygon(pts, fill=mix(BG, col, ease(a)), outline=mix(BG, (30, 34, 46), ease(a)))
        text(d, lab, x + 40, base_y + 26, 30, "bold", mix(MUTED, INK, p), "c", a=a, rise=0, maxw=280)
    if src: source(d, src, A(t, 0.5))

def shelves(img, d, t, dur, c, line1, empty_at=None, line2=None, l2_at=None, src=None):
    """Store shelves of generic toy boxes that empty out."""
    text(d, line1, W / 2, 80, 72, "black", INK, "c", a=A(t, 0.1), maxw=1700)
    e0 = _at(c, empty_at, 1.0) if empty_at is not None else 999
    rng = random.Random(5); span = max(1.5, min(5.0, dur - e0 - 0.5)) if e0 < 900 else 1
    for r_ in range(3):
        y = 440 + r_ * 200
        line(d, 160, y, 1760, y, (120, 100, 70), 12, A(t, 0))
        x = 180
        while x < 1690:
            w_ = rng.randint(54, 110); h_ = rng.randint(70, 140); gone = A(t, e0 + rng.random() * span, 0.35); col = TOYC[rng.randint(0, 5)]
            a = ease(A(t, 0, 0.4)) * (1 - gone)
            if a > 0.02:
                d.rounded_rectangle([x, y - 6 - h_ * (1 - gone * .3), x + w_, y - 6], radius=7, fill=mix(BG, mix(col, (24, 28, 40), .3), a))
                d.ellipse([x + w_ * .25, y - h_ * .62, x + w_ * .75, y - h_ * .62 + w_ * .5], fill=mix(BG, mix(col, (255, 255, 255), .5), a))
            x += w_ + 12
    if line2: text(d, line2, W / 2, 920, 46, "black", RED, "c", a=A(t, _at(c, l2_at, 1.5)), maxw=1700)
    if src: source(d, src, A(t, 0.5))

def shortfall(img, d, t, dur, c, a_at=None, src=None):
    text(d, "HOLIDAY 2017 · PROFIT AGAINST BUDGET (EBITDA)", W / 2, 100, 34, "semi", GOLD, "c", a=A(t, 0), track=3)
    line(d, 300, 300, 1620, 300, (120, 130, 155), 5, A(t, 0)); text(d, "THE BUDGET", 300, 235, 36, "bold", MUTED, a=A(t, 0.1), rise=0)
    p = ease_io(A(t, min(0.6, _at(c, a_at, 0.6)), 1.6)); y = max(306, 300 + 420 * p)
    d.rectangle([700, 304, 1220, y], fill=(120, 30, 36)); d.line([700, y, 1220, y], fill=RED, width=8)
    counter(d, 960, y + 24 if p > 0 else 330, 0, 250, p, 130, "−$", "M", RED, a=1.0)
    if src: source(d, src, A(t, 0.5))

def days(img, d, t, dur, c, n=16, label="of interest = the workers' $20M fund", src=None, d_at=None):
    text(d, "ONE YEAR OF INTEREST, DAY BY DAY", W / 2, 80, 34, "semi", GOLD, "c", a=A(t, 0), track=3)
    t0 = _at(c, d_at, 1.0)
    for k in range(365):
        q, r_ = divmod(k, 13); on = A(t, t0 + k * 0.05, 0.2) if k < n else 0
        x = 180 + q * 54; y = 170 + r_ * 38
        d.rounded_rectangle([x, y, x + 44, y + 29], radius=5, fill=mix(BG, mix((42, 50, 72), GOLD, on), ease(A(t, 0, 0.4))))
    text(d, f"≈{n} days", W / 2, 700, 150, "black", GOLD, "c", a=A(t, t0 + 0.4))
    text(d, label, W / 2, 880, 46, "bold", INK, "c", a=A(t, t0 + 0.7))
    if src: source(d, src, A(t, 0.5))

def crowd(img, d, t, dur, c, big, sub, sub_at=None, gray_at=None, src=None):
    """300 figures; each stands for about 100 workers."""
    g = A(t, _at(c, gray_at, 999), 1.5) if gray_at is not None else 0
    for k in range(300):
        q, r_ = k % 50, k // 50
        person(d, 190 + q * 31.4, 610 + r_ * 66, 54, mix(TOYC[(k * 7) % 6], (80, 86, 104), ease(clamp(g * 1.6 - (k % 50) / 90))), A(t, (k % 50) * 0.008, 0.3))
    text(d, big, W / 2, 130, 170, "black", INK, "c", a=A(t, 0.1))
    text(d, sub, W / 2, 360, 54, "bold", RED, "c", a=A(t, _at(c, sub_at, 1.0)), maxw=1700)
    text(d, "each figure ≈ 100 people", W / 2, 965, 26, "med", MUTED, "c", a=A(t, 0.4))
    if src: source(d, src, A(t, 0.5))

def cents(img, d, t, dur, c, src=None, v_at=None):
    text(d, "GOODS SHIPPED DURING THE BANKRUPTCY: ESTIMATED RECOVERY", W / 2, 90, 34, "semi", GOLD, "c", a=A(t, 0), track=2)
    t0 = _at(c, v_at, 0.5)
    for k in range(100):
        r_, q = divmod(k, 20); on = ease(A(t, min(0.4, t0) + k * 0.03, 0.3)) if k < 21 else 0
        x = 250 + q * 73; y = 200 + r_ * 84
        d.ellipse([x, y, x + 62, y + 62], fill=mix(BG, mix((36, 43, 62), GOLD, on), ease(A(t, 0, .4))), outline=mix(BG, (84, 94, 120), ease(A(t, 0, .4))), width=3)
    text(d, "≈21¢ on the dollar", W / 2, 690, 130, "black", GOLD, "c", a=A(t, min(0.5, t0)))
    if src: source(d, src, A(t, 0.5))

def _fit(d, s, size, maxw, lines):
    while size > 40 and len(wrap(d, s, font("black", size), maxw)) > lines: size -= 4
    return size

def two_panels(img, d, t, dur, c, lt, lv, rt, rv, rat=1.5, lcol=GOLD, rcol=GOLD, title=None, src=None):
    """Two big sentence panels, vertically centred (replaces the video-5 version)."""
    if title: text(d, title, W / 2, 110, 36, "semi", GOLD, "c", a=A(t, 0), track=3)
    ra = _at(c, rat, 1.5)
    for x, lab, val, col, a0 in ((100, lt, lv, lcol, 0.0), (980, rt, rv, rcol, ra - 0.2)):
        rect(d, x, 230, 840, 600, fill=PANEL, outline=EDGE, r=16, a=A(t, a0))
        text(d, lab, x + 420, 280, 42, "black", col, "c", a=A(t, a0 + 0.1), rise=0)
        sz = _fit(d, val, 88 if len(val) > 8 else 170, 740, 3); n = len(wrap(d, val, font("black", sz), 740))
        text(d, val, x + 420, 570 - n * sz * 1.18 / 2, sz, "black", INK, "c", a=A(t, a0 + 0.3), maxw=740)
    if src: source(d, src, A(t, 0.5))

def compare(img, d, t, dur, c, lt, lv, rt, rv, lcol=TEAL, rcol=RED, rat=1.5, src=None, title=None):
    if title: text(d, title, W / 2, 120, 36, "semi", GOLD, "c", a=A(t, 0), track=3)
    ra = _at(c, rat, 1.5)
    for x, lab, val, col, a0 in ((100, lt, lv, lcol, 0.0), (980, rt, rv, rcol, ra)):
        rect(d, x, 240, 840, 560, fill=PANEL, outline=EDGE, r=16, a=A(t, a0))
        text(d, lab, x + 420, 300, 42, "black", MUTED, "c", a=A(t, a0 + 0.1), rise=0)
        text(d, val, x + 420, 440, 170, "black", col, "c", a=A(t, a0 + 0.2))
    if src: source(d, src, A(t, 0.5))

def calendar(d, x, y, top, big, a):
    if a <= 0: return
    rect(d, x, y, 360, 380, fill=(236, 231, 220), r=14, a=a); rect(d, x, y, 360, 90, fill=RED, r=14, a=a)
    text(d, top, x + 180, y + 22, 40, "black", INK, "c", a=a, rise=0)
    sz = 150
    while d.textlength(big, font=font("black", sz)) > 310: sz -= 6
    d.text((x + 180, y + 232), big, font=font("black", sz), fill=mix(BG, (30, 30, 34), ease(a)), anchor="mm")

def cal_scene(img, d, t, dur, c, top, big, line1, line2=None, color=INK):
    calendar(d, 260, 330, top, big, A(t, 0, 0.5))
    text(d, line1, 760, 380, 64, "black", color, a=A(t, 0.4), maxw=1000)
    n = len(wrap(d, line1, font("black", 64), 1000))
    if line2: text(d, line2, 760, 420 + n * 76, 42, "med", MUTED, a=A(t, 0.9), maxw=1000)

def tl_scene(img, d, t, dur, c, title, items):
    text(d, title, W / 2, 150, 50, "black", GOLD, "c", a=A(t, 0))
    timeline(d, t, [(a_, b_, min(0.4, _at(c, p, 0.5)) if i == 0 else _at(c, p, 0.5 + i * 1.5), col) for i, (a_, b_, p, col) in enumerate(items)])

def endscreen(img, d, t, dur, c, next_title="BIG LOTS:\nTHE CLOSEOUT KING\nTHAT CLOSED OUT"):
    text(d, "NEXT", 160, 210, 32, "semi", GOLD, a=A(t, 0.2), track=3)
    rect(d, 160, 270, 960, 540, fill=(20, 26, 40), outline=GOLD, width=4, r=16, a=A(t, 0.3))
    text(d, next_title, 640, 420, 64, "black", INK, "c", a=A(t, 0.5), rise=0)
    d.ellipse([1340, 330, 1740, 730], outline=mix(BG, (90, 100, 125), ease(A(t, 0.6))), width=4)
    text(d, "SUBSCRIBE", 1540, 510, 40, "black", INK, "c", a=A(t, 0.7), rise=0)
    text(d, "Workers before lawyers, or after? Tell me in the comments.", W / 2, 900, 38, "semi", GOLD, "c", a=A(t, 1.0))
    text(d, "Sources and fact-check in the description.", W / 2, 970, 26, "med", MUTED, "c", a=A(t, 1.2))

def steps(img, d, t, dur, c, items):
    text(d, "FOLLOW THE MONEY", 260, 190, 36, "semi", GOLD, a=A(t, 0), track=3)
    for i, (num, s, p) in enumerate(items):
        a = A(t, min(0.35, _at(c, p, 0.4)) if i == 0 else _at(c, p, 0.4 + i)); y = 300 + i * 190
        text(d, num, 260, y, 110, "black", RED, a=a); text(d, s, 420, y + 30, 54, "bold", INK, a=a, maxw=1300)
