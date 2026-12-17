"""Video 6 scenes appended to the video-5 scenes.py (wip/ftx-105/scenes.py)."""
# ======================= video 6: Carl Icahn, TWA and Icahn Enterprises =======================

def plane(d, cx, cy, s, a, col=(200, 206, 218), tail=None):
    """Generic side-view 1980s airliner silhouette (no livery, no logo). s = length in px."""
    if a <= 0: return
    cc = mix(BG, col, ease(a)); dk = mix(BG, (120, 128, 146), ease(a))
    L = s; hgt = s * 0.11
    x0 = cx - L / 2; y0 = cy - hgt / 2
    d.rounded_rectangle([x0 + L * 0.06, y0, x0 + L * 0.9, y0 + hgt], radius=int(hgt / 2), fill=cc)
    d.polygon([(x0 + L * 0.9, y0 + hgt * 0.1), (x0 + L, y0 + hgt * 0.55), (x0 + L * 0.9, y0 + hgt)], fill=cc)   # nose
    d.polygon([(x0 + L * 0.06, y0 + hgt * 0.5), (x0, y0 - hgt * 0.1), (x0 + L * 0.07, y0)], fill=cc)            # tail cone
    tc = mix(BG, tail, ease(a)) if tail else cc
    d.polygon([(x0 + L * 0.02, y0 - s * 0.22), (x0 + L * 0.1, y0 - s * 0.22), (x0 + L * 0.2, y0 + 2), (x0 + L * 0.06, y0 + 2)], fill=tc)  # fin
    d.polygon([(x0 + L * 0.35, y0 + hgt * 0.75), (x0 + L * 0.62, y0 + hgt * 0.75), (x0 + L * 0.44, y0 + hgt + s * 0.13), (x0 + L * 0.36, y0 + hgt + s * 0.13)], fill=dk)  # wing
    for k in range(18):
        wx = x0 + L * 0.2 + k * L * 0.035
        d.ellipse([wx, y0 + hgt * 0.3, wx + hgt * 0.16, y0 + hgt * 0.48], fill=mix(BG, (60, 70, 92), ease(a)))
    d.rectangle([x0 + L * 0.84, y0 + hgt * 0.28, x0 + L * 0.9, y0 + hgt * 0.45], fill=mix(BG, (60, 70, 92), ease(a)))

def airliner(img, d, t, dur, c, line1, line2=None, l2_at=None, tag=None, tag_at=None, tail=None, src=None, fly=True):
    """A generic airliner crossing the frame; optional hanging debt tag."""
    p = t / max(dur, 1)
    cx = 760 + (60 * p if fly else 0); cy = 560
    for k in range(5):
        line(d, 100, 760 + k * 42, 1820, 760 + k * 42, (24, 32, 48), 2, A(t, 0))
    plane(d, cx, cy, 1100, A(t, 0, 0.6), tail=tail)
    text(d, line1, W / 2, 110, 72, "black", INK, "c", a=A(t, 0.2), maxw=1700)
    if line2: text(d, line2, W / 2, 210, 46, "semi", GOLD, "c", a=A(t, _at(c, l2_at, 1.2)), maxw=1700)
    if tag:
        ta = A(t, _at(c, tag_at, 2.0), 0.6)
        if ta > 0:
            sw = math.sin(t * 1.6) * 6
            line(d, cx + 40, cy + 70, cx + 40 + sw, cy + 230, (150, 150, 160), 3, ta)
            rect(d, cx - 160 + sw, cy + 230, 400, 140, fill=(40, 16, 20), outline=RED, width=4, r=10, a=ta)
            text(d, tag, cx + 40 + sw, cy + 262, 64, "black", RED, "c", a=ta, rise=0)
    if src: source(d, src, A(t, 0.5))

def lbo(img, d, t, dur, c, debt="$540M", cash="$469M", debt_at=None, cash_at=None, title="A LEVERAGED BUYOUT, 1988", src=None):
    """Lenders -> airline (debt sits on the airline); airline -> owner (cash)."""
    text(d, title, W / 2, 100, 32, "semi", GOLD, "c", a=A(t, 0), track=3)
    a0 = A(t, 0, 0.5)
    node(d, 160, 420, 420, 200, "LENDERS", "banks, bondholders", a0)
    node(d, 750, 420, 420, 200, "THE AIRLINE", "TWA", a0, col=INK, edge=GOLD)
    node(d, 1340, 420, 420, 200, "THE OWNER", "Carl Icahn", a0)
    da = A(t, min(0.4, _at(c, debt_at, 0.4)), 0.8); ca = A(t, _at(c, cash_at, 2.5), 0.8)
    arrow(d, 590, 520, 740, 520, RED, 8, da, head=26)
    if da > 0:
        rect(d, 790, 660, 340, 150, fill=(44, 16, 22), outline=RED, width=4, r=12, a=da)
        text(d, debt, 960, 680, 72, "black", RED, "c", a=da, rise=0)
        text(d, "new debt, on the airline", 960, 830, 30, "semi", INK, "c", a=da, rise=0)
    arrow(d, 1180, 520, 1330, 520, TEAL, 8, ca, head=26)
    if ca > 0:
        rect(d, 1380, 660, 340, 150, fill=(12, 40, 40), outline=TEAL, width=4, r=12, a=ca)
        text(d, cash, 1550, 680, 72, "black", TEAL, "c", a=ca, rise=0)
        text(d, "paid to the owner", 1550, 830, 30, "semi", INK, "c", a=ca, rise=0)
    if src: source(d, src, A(t, 0.5))

ATL = {"NEW YORK": (300, 520), "BOSTON": (360, 430), "CHICAGO": (180, 470), "LOS ANGELES": (90, 640), "LONDON": (1540, 360)}
def routes(img, d, t, dur, c, sold_at=None, price="$445M", src=None):
    """Schematic transatlantic routes to London; turn red and peel off on sold_at."""
    text(d, "TWA'S LONDON ROUTES · SCHEMATIC", W / 2, 100, 30, "semi", GOLD, "c", a=A(t, 0), track=3)
    for k in range(9):
        line(d, 760 + k * 50, 260, 700 + k * 50, 900, (22, 34, 56), 2, A(t, 0))
    text(d, "ATLANTIC", 960, 820, 40, "light", (60, 76, 104), "c", a=A(t, 0.2), track=12)
    sa = ease(A(t, _at(c, sold_at, 3.0), 1.0))
    lx, ly = ATL["LONDON"]
    for i, (nm, (x, y)) in enumerate(ATL.items()):
        if nm == "LONDON": continue
        a = A(t, 0.2 + i * 0.15, 0.6)
        col = mix(GOLD, RED, sa)
        if a > 0:
            n = 40
            pts = [(x + (lx - x) * k / n, y + (ly - y) * k / n - math.sin(math.pi * k / n) * 140) for k in range(n + 1)]
            m = int(n * ease(a))
            for k in range(m): d.line([pts[k], pts[k + 1]], fill=mix(BG, col, ease(a)), width=5)
        dot(d, x, y, 9, INK, a, ring=False); text(d, nm, x - 10, y + 22, 24, "semi", MUTED, "l", a=a, rise=0)
    dot(d, lx, ly, 14, GOLD, A(t, 0.2), ring=True, t=t); text(d, "LONDON", lx + 24, ly - 20, 34, "black", INK, a=A(t, 0.2), rise=0)
    if sa > 0:
        rect(d, 1180, 520, 560, 230, fill=(44, 16, 22), outline=RED, width=4, r=14, a=sa)
        text(d, "SOLD TO AMERICAN", 1460, 548, 36, "semi", INK, "c", a=sa, rise=0)
        text(d, price, 1460, 610, 96, "black", RED, "c", a=sa, rise=0)
    if src: source(d, src, A(t, 0.5))

def pledge_bar(img, d, t, dur, c, total=756961276, pledged=658924537, p_at=None, o_at=None, src=None):
    """All IEP units as one bar; pledged block (87%) chained; outside holders 13%."""
    text(d, "ALL ICAHN ENTERPRISES UNITS · SEPT 30, 2026", W / 2, 110, 30, "semi", GOLD, "c", a=A(t, 0), track=3)
    x0, y0, w, h = 180, 380, 1560, 220
    a0 = A(t, 0, 0.5)
    rect(d, x0, y0, w, h, fill=(30, 38, 56), outline=EDGE, r=12, a=a0)
    text(d, f"{total / 1e6:,.1f}M units", x0 + w, y0 - 70, 40, "semi", MUTED, "r", a=a0, rise=0)
    pa = ease(A(t, min(0.4, _at(c, p_at, 0.4)), 1.4))
    pw = w * pledged / total * pa
    if pw > 4:
        d.rounded_rectangle([x0, y0, x0 + pw, y0 + h], radius=12, fill=(120, 30, 36))
        for k in range(int(pw // 90)):
            cx = x0 + 45 + k * 90
            d.ellipse([cx - 26, y0 + h / 2 - 18, cx + 26, y0 + h / 2 + 18], outline=mix(BG, RED, 1.0), width=6)
        counter(d, x0 + 40, y0 + h + 40, 0, pledged / 1e6, pa, size=84, suffix="M", color=RED, align="l", decimals=1)
        text(d, "pledged by Icahn and affiliates for personal loans", x0 + 40, y0 + h + 150, 36, "semi", INK, a=pa, rise=0)
        text(d, f"≈ {100 * pledged / total * pa:.0f}%", x0 + pw / 2, y0 - 90, 72, "black", RED, "c", a=pa, rise=0)
    oa = A(t, _at(c, o_at, 999), 0.6) if o_at else 0
    if oa > 0:
        ox = x0 + w * pledged / total
        rect(d, ox + 4, y0, w - (ox - x0) - 4, h, fill=mix(BG, TEAL, 0.55 * oa), r=12)
        text(d, "≈13%", ox + (x0 + w - ox) / 2, y0 + 70, 56, "black", INK, "c", a=oa, rise=0)
        text(d, "everyone else", x0 + w, y0 + h + 40, 36, "semi", TEAL, "r", a=oa, rise=0)
    if src: source(d, src, A(t, 0.5))

def tender_scale(img, d, t, dur, c, r_at=None, x_at=None, src=None):
    """Bond price scale 0-100 cents; 50-57 bracket for the 2029/2030 bonds; May 2027 notes outside the offer."""
    text(d, "DECEMBER 15, 2026 · CASH TENDER OFFER (UP TO $300M)", W / 2, 100, 30, "semi", GOLD, "c", a=A(t, 0), track=2)
    x0, x1, y = 200, 1720, 470
    a0 = A(t, 0, 0.5)
    line(d, x0, y, x1, y, (90, 100, 125), 6, a0)
    for v in range(0, 101, 10):
        x = x0 + (x1 - x0) * v / 100
        line(d, x, y - 16, x, y + 16, (90, 100, 125), 3, a0)
        text(d, f"{v}¢", x, y + 34, 26, "semi", MUTED, "c", a=a0, rise=0)
    text(d, "PRICE PER $1 OF FACE VALUE", x1, y - 90, 26, "semi", MUTED, "r", a=a0, rise=0)
    ra = ease(A(t, min(0.5, _at(c, r_at, 0.5)), 0.9))
    if ra > 0:
        xa = x0 + (x1 - x0) * 0.50; xb = x0 + (x1 - x0) * (0.50 + 0.07 * ra)
        d.rectangle([xa, y - 60, xb, y + 4], fill=GOLD)
        text(d, "50–57¢", (xa + xb) / 2, y - 160, 84, "black", GOLD, "c", a=ra, rise=0)
        text(d, "offered for the 2029 and 2030 bonds", (xa + xb) / 2, y + 100, 36, "semi", INK, "c", a=ra, rise=0)
    xa_ = A(t, _at(c, x_at, 999), 0.6) if x_at else 0
    if xa_ > 0:
        rect(d, 420, 720, 1080, 190, fill=(44, 16, 22), outline=RED, width=4, r=14, a=xa_)
        text(d, "MAY 2027 NOTES · ≈ $1.4B", 960, 748, 40, "semi", INK, "c", a=xa_, rise=0)
        text(d, "NOT IN THE OFFER", 960, 805, 72, "black", RED, "c", a=xa_, rise=0)
    if src: source(d, src, A(t, 0.5))

def two_sides(img, d, t, dur, c, r_at=None, title="1988 vs 2026"):
    """Table seen from above: 'who carries the debt' then and now."""
    text(d, title, W / 2, 100, 32, "semi", GOLD, "c", a=A(t, 0), track=4)
    rect(d, 140, 220, 780, 640, fill=PANEL, outline=EDGE, r=16, a=A(t, 0))
    text(d, "1988 · TWA", 530, 260, 40, "black", MUTED, "c", a=A(t, 0.1))
    for i, (k, v, col) in enumerate([("The debt", "on the airline", RED), ("The cash", "to the owner", TEAL), ("When it failed", "workers, pension insurer, creditors", GOLD)]):
        text(d, k, 200, 380 + i * 150, 32, "semi", MUTED, a=A(t, 0.3 + i * 0.3), rise=0)
        text(d, v, 200, 420 + i * 150, 46, "black", col, a=A(t, 0.3 + i * 0.3), rise=0, maxw=680)
    ra = _at(c, r_at, 2.0)
    rect(d, 1000, 220, 780, 640, fill=PANEL, outline=RED, width=3, r=16, a=A(t, ra - 0.2))
    text(d, "2026 · ICAHN ENTERPRISES", 1390, 260, 40, "black", INK, "c", a=A(t, ra))
    for i, (k, v, col) in enumerate([("The debt", "on Icahn's own company", RED), ("The units", "≈87% pledged for his loans", RED), ("The raider", "on both sides of the table", GOLD)]):
        text(d, k, 1060, 380 + i * 150, 32, "semi", MUTED, a=A(t, ra + 0.3 + i * 0.4), rise=0)
        text(d, v, 1060, 420 + i * 150, 46, "black", col, a=A(t, ra + 0.3 + i * 0.4), rise=0, maxw=680)

def endscreen(img, d, t, dur, c, next_title="TOYS \"R\" US:\nBOUGHT WITH DEBT"):
    text(d, "NEXT", 160, 210, 32, "semi", GOLD, a=A(t, 0.2), track=3)
    rect(d, 160, 270, 960, 540, fill=(20, 26, 40), outline=GOLD, width=4, r=16, a=A(t, 0.3))
    text(d, next_title, 640, 460, 60, "black", INK, "c", a=A(t, 0.5), rise=0)
    d.ellipse([1340, 330, 1740, 730], outline=mix(BG, (90, 100, 125), ease(A(t, 0.6))), width=4)
    text(d, "SUBSCRIBE", 1540, 510, 40, "black", INK, "c", a=A(t, 0.7), rise=0)
    text(d, "Holding Icahn's bonds: 50 cents now, or wait for May? Tell me in the comments.", W / 2, 900, 36, "semi", GOLD, "c", a=A(t, 1.0))
    text(d, "Sources and fact-check in the description.", W / 2, 970, 26, "med", MUTED, "c", a=A(t, 1.2))
