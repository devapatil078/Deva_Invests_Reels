
# ======================= video 8: Big Lots, the promise =======================
def shop(d, x, y, w, h, a, light=1.0, sign="DISCOUNT STORE", banner=None, ba=0.0):
    """Generic big-box discount store. No real sign, colour or livery."""
    if a <= 0: return
    e = ease(a)
    d.rectangle([x, y, x + w, y + h], fill=mix(BG, (46, 56, 80), e), outline=mix(BG, (88, 100, 128), e), width=3)
    d.rectangle([x, y + h * .42, x + w, y + h * .47], fill=mix(BG, (72, 84, 112), e))
    n = 9; gw = w / n
    for i in range(n):
        gx = x + i * gw + 10; top = y + h * .52; bot = y + h - 8
        d.rectangle([gx, top, gx + gw - 20, bot], fill=mix(BG, mix((20, 25, 38), (250, 214, 132), light), e), outline=mix(BG, (88, 100, 128), e), width=3)
        if i == 4: d.line([gx + (gw - 20) / 2, top, gx + (gw - 20) / 2, bot], fill=mix(BG, (88, 100, 128), e), width=4)
        elif light > .15:
            for k in range(2):
                s = (30 + (i * 13 + k * 17) % 26) * w / 1200; bx = gx + 12 * w / 1200 + k * (gw - 20) * .46
                d.rectangle([bx, bot - 5 - s, bx + s, bot - 5], fill=mix(BG, mix((40, 40, 50), (150, 112, 70), light), e))
    sw, sh = w * .56, h * .26; sx, sy = x + w / 2 - sw / 2, y + h * .08
    d.rounded_rectangle([sx, sy, sx + sw, sy + sh], radius=12, fill=mix(BG, (18, 22, 34), e), outline=mix(BG, TEAL, e * (.3 + .7 * light)), width=5)
    sz = int(sh * .62)
    while d.textlength(sign, font=font("black", sz)) > sw - 50: sz -= 2
    d.text((x + w / 2, sy + sh / 2), sign, font=font("black", sz), fill=mix(BG, mix((78, 84, 100), INK, light), e), anchor="mm")
    if banner and ba > 0:
        b = ease(ba); f = font("black", 58); bw = d.textlength(banner, font=f) + 90; by = y + h * .55
        d.rectangle([x + w / 2 - bw / 2, by, x + w / 2 - bw / 2 + bw * b, by + 104], fill=RED)
        if b > .6: d.text((x + w / 2, by + 52), banner, font=f, fill=INK, anchor="mm")

def bigbox(img, d, t, dur, c, line1, line2=None, l2_at=None, sign="DISCOUNT STORE", banner=None, b_at=None, dark_at=None, src=None):
    li = 1 - (A(t, _at(c, dark_at, 1.5), 1.2) if dark_at is not None else 0)
    shop(d, 360, 400, 1200, 520, A(t, 0, .5), li, sign, banner, A(t, _at(c, b_at, 1.0), .6) if banner else 0)
    line(d, 100, 922, 1820, 922, (60, 70, 92), 3, A(t, 0))
    sz = 80
    while d.textlength(line1, font=font("black", sz)) > 1700: sz -= 4
    text(d, line1, W / 2, 110, sz, "black", INK, "c", a=A(t, .1))
    if line2: text(d, line2, W / 2, 230, 50, "bold", GOLD, "c", a=A(t, _at(c, l2_at, 1.0)), maxw=1700)
    if src: source(d, src, A(t, .5))

def store_grid(img, d, t, dur, c, n, big, sub, off_at=None, lit=None, sub_at=None, src=None):
    """One small storefront per store. off_at: all go dark in a sweep; lit: how many stay on."""
    cols = 42 if n < 1000 else 56; rows = math.ceil(n / cols); px = 1722 / cols; s = px - 7; gx = (W - cols * px) / 2; y0 = 410; dy = min(41, 510 / rows)
    o = _at(c, off_at, 999) if off_at is not None else 999; keep = lit or 0; a0 = ease(A(t, 0, .5))
    for k in range(n):
        r_, q = divmod(k, cols); x = gx + q * px; y = y0 + r_ * dy
        off = A(t, o + (k / n) * 2.2, .3) if k >= keep else 0
        col = mix((250, 214, 132), (44, 50, 68), off)
        d.rectangle([x, y + 6, x + s, y + dy - 8], fill=mix(BG, col, a0))
        d.rectangle([x - 1, y + 2, x + s + 1, y + 8], fill=mix(BG, mix(TEAL, (70, 40, 46), off), a0))
    text(d, big, W / 2, 90, 170, "black", INK, "c", a=A(t, .1))
    text(d, sub, W / 2, 310, 48, "bold", RED if off_at is not None and not keep else GOLD, "c", a=A(t, min(1.2, _at(c, sub_at, .6))), maxw=1700)
    if src: source(d, src, A(t, .5))

def promise(img, d, t, dur, c, q_at=None, hl_at=None, st=None, st_at=None, caption=None, cap_at=None, src=None):
    """Recreated supplier FAQ page. The highlighted sentence is the company's own wording (facts row 3)."""
    a = A(t, 0, .5); yy = paper(d, 210, 150, 1500, 620, a=a)
    if yy is None: return
    d.rectangle([210, yy, 1710, yy + 56], fill=mix(BG, (70, 80, 104), ease(a)))
    for k, cc in enumerate((RED, GOLD, TEAL)): d.ellipse([236 + k * 36, yy + 18, 256 + k * 36, yy + 38], fill=mix(BG, cc, ease(a)))
    ptext(d, "Vendor FAQ", 280, yy + 96, 44, "serifb", a=a)
    fake_lines(d, 280, yy + 176, 1200, 2, a=a, seed=3)
    s = "“We will pay vendors in full for goods delivered and services provided after the filing.”"
    qa = A(t, min(.8, _at(c, q_at, .5)) if q_at is None else _at(c, q_at, .5), .5); ha = ease(A(t, _at(c, hl_at, 1.4), 1.2)); f = font("serifb", 70)
    if qa > 0:
        for i, ln in enumerate(wrap(d, s, f, 1340)):
            tw = d.textlength(ln, font=f); y = yy + 262 + i * 92; p = clamp(ha * 3 - i)
            if p > 0: d.rectangle([272, y - 2, 272 + (tw + 16) * p, y + 78], fill=(250, 215, 90))
            d.text((280, y), ln, font=f, fill=mix(PAPER, PAPER_INK, ease(qa)))
    recreation(d, 1540, yy + 580, a)
    if st: stamp(img, st, 1400, 610, RED, -9, 84, A(t, _at(c, st_at, 2.0), .35))
    if caption: text(d, caption, W / 2, 850, 56, "black", INK, "c", a=A(t, _at(c, cap_at, 1.5)), maxw=1700)
    if src: source(d, src, A(t, .5))

def bill_check(img, d, t, dur, c, b_at=.1, p_at=2.0, src=None, foot=None, f_at=None):
    """Left: the bill. Right: the first payment. Both recreations."""
    ba = A(t, min(.4, _at(c, b_at, .1)), .5); pa = A(t, _at(c, p_at, 2.0), .5)
    text(d, "THE BILL", 510, 120, 44, "black", GOLD, "c", a=A(t, 0)); text(d, "THE FIRST PAYMENT", 1390, 120, 44, "black", GOLD, "c", a=pa)
    yy = paper(d, 210, 210, 600, 640, a=ba)
    if yy is not None:
        ptext(d, "Bankruptcy claim", 260, yy + 46, 40, "serifb", a=ba); fake_lines(d, 260, yy + 130, 480, 7, gap=38, a=ba, seed=9)
        d.line([260, yy + 420, 760, yy + 420], fill=mix(BG, (150, 146, 134), ease(ba)), width=3)
        ptext(d, "Amount allowed", 260, yy + 446, 30, "serif", (110, 110, 116), a=ba); ptext(d, "$55,000.00", 510, yy + 490, 96, "serifb", a=ba, align="c"); recreation(d, 230, yy + 606, ba)
    yy = paper(d, 970, 330, 840, 370, a=pa)
    if yy is not None:
        ptext(d, "Pay to the order of", 1010, yy + 50, 28, "serif", (110, 110, 116), a=pa); ptext(d, "one creditor", 1010, yy + 90, 42, "seriti", a=pa)
        d.line([1010, yy + 150, 1400, yy + 150], fill=mix(BG, (150, 146, 134), ease(pa)), width=2)
        ptext(d, "$14,932.50", 1390, yy + 178, 116, "serifb", (170, 30, 36), a=pa, align="c"); recreation(d, 990, yy + 336, pa)
    if foot: text(d, foot, 1390, 760, 48, "black", RED, "c", a=A(t, _at(c, f_at, 3.5)), maxw=840)
    if src: source(d, src, A(t, .5))

def crate(d, x, y, w, h, a, col=(150, 112, 70), lab=None):
    if a <= 0: return
    e = ease(a); y -= (1 - e) * 60
    d.rectangle([x, y, x + w, y + h], fill=mix(BG, col, e), outline=mix(BG, (92, 66, 38), e), width=4)
    d.rectangle([x + w * .42, y, x + w * .58, y + h], fill=mix(BG, mix(col, (230, 205, 160), .5), e))
    if lab: d.text((x + w / 2, y + h * .72), lab, font=font("black", 26), fill=mix(BG, (40, 28, 14), e), anchor="mm")

def warehouse(img, d, t, dur, c, line1, line2=None, l2_at=None, out_at=None, tag=None, tag_at=None, src=None):
    """A wall of crates that nobody wants. out_at: they get carried off."""
    text(d, line1, W / 2, 80, 76, "black", INK, "c", a=A(t, .1), maxw=1700)
    line(d, 100, 902, 1820, 902, (70, 80, 104), 5, A(t, 0)); o = _at(c, out_at, 999) if out_at is not None else 999
    rng = random.Random(11); k = 0
    for q in range(11):
        for r_ in range(rng.choice([2, 3, 3, 4])):
            g = ease(A(t, o + k * .06, .5)); a = A(t, .02 * k, .35) * (1 - g); cc = rng.choice([(150, 112, 70), (168, 126, 80), (128, 96, 62)])
            crate(d, 150 + q * 149 + g * 200, 900 - (r_ + 1) * 132, 140, 128, a, cc); k += 1
    if tag: price_tag(img, tag, 960, 560, 92, A(t, _at(c, tag_at, 1.5), .4))
    if line2: text(d, line2, W / 2, 925, 46, "black", GOLD, "c", a=A(t, _at(c, l2_at, 1.5)), maxw=1700)
    if src: source(d, src, A(t, .5))

def price_tag(img, s, x, y, size, a, rot=-6, col=(250, 208, 70)):
    if a <= 0: return
    f = font("black", size); tw = int(f.getlength(s)); w, h = tw + 190, int(size * 1.9)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); q = ImageDraw.Draw(im)
    q.polygon([(h // 2, 0), (w - 1, 0), (w - 1, h - 1), (h // 2, h - 1), (0, h // 2)], fill=col + (255,)); q.ellipse([h * .32, h * .42, h * .32 + 26, h * .42 + 26], fill=BG + (255,))
    q.text((h / 2 + (w - h / 2) / 2, h / 2), s, font=f, fill=(150, 20, 28, 255), anchor="mm")
    e = ease(a); k = 1 + (1 - e) * .5; im = im.resize((int(w * k), int(h * k)), Image.BILINEAR).rotate(rot, expand=True, resample=Image.BICUBIC)
    if e < 1: im.putalpha(im.split()[3].point(lambda v: int(v * e)))
    img.paste(im, (int(x - im.width / 2), int(y - im.height / 2)), im)

def wedge_car(img, d, t, dur, c, line1, line2=None, l2_at=None, door_at=None, tag=None, tag_at=None, src=None):
    """A generic 1980s wedge sports car, own drawing, no badge. Doors lift on door_at."""
    a = ease(A(t, 0, .6)); ox = 330 - (1 - a) * 160; y = 800
    def P(p): return [(ox + X * 1.26, y - Y * 1.26) for X, Y in p]
    st = mix(BG, (168, 176, 190), a); dk = mix(BG, (96, 104, 120), a); gl = mix(BG, (34, 46, 66), a)
    line(d, 100, y + 6, 1820, y + 6, (70, 80, 104), 4, A(t, 0))
    dr = ease_io(A(t, _at(c, door_at, 1.0), 1.0)) if door_at is not None else 0
    d.polygon(P([(10, 60), (30, 125), (330, 170), (500, 268), (720, 268), (930, 176), (985, 160), (990, 60)]), fill=st, outline=dk)
    d.polygon(P([(352, 172), (508, 254), (705, 254), (850, 178)]), fill=gl); d.line(P([(20, 110), (985, 118)]), fill=dk, width=5)
    for k in range(4): d.line(P([(735 + k * 42, 250 - k * 18), (850 + k * 25, 178)]), fill=dk, width=4)
    d.polygon(P([(12, 84), (60, 84), (60, 104), (18, 112)]), fill=mix(BG, (250, 226, 160), a)); d.rectangle([*P([(955, 128)])[0], *P([(990, 100)])[0]], fill=mix(BG, RED, a))
    d.polygon(P([(400, 66), (400, 176), (512, 248), (640, 248), (640, 66)]), fill=mix(st, gl, .85 * dr), outline=dk)
    if dr > .02:
        hx, hy = 575, 262; an = math.radians(-100 * dr)
        pts = [(400, 66), (400, 176), (512, 248), (640, 248), (640, 66)]
        d.polygon(P([(hx + (X - hx) * (1 - .12 * dr), hy + (Yy - hy) * math.cos(an)) for X, Yy in pts]), fill=mix(st, (210, 216, 226), .4), outline=dk)
    for wx in (205, 800):
        cx, cy = P([(wx, 58)])[0]
        d.ellipse([cx - 84, cy - 84, cx + 84, cy + 84], fill=mix(BG, (18, 20, 28), a), outline=dk, width=5); d.ellipse([cx - 44, cy - 44, cx + 44, cy + 44], fill=dk)
    text(d, line1, W / 2, 80, 80, "black", INK, "c", a=A(t, .1), maxw=1700)
    if line2: text(d, line2, W / 2, 200, 48, "bold", GOLD, "c", a=A(t, _at(c, l2_at, 1.2)), maxw=1700)
    if tag: price_tag(img, tag, 1430, 420, 80, A(t, _at(c, tag_at, 2.0), .4), rot=8)
    text(d, "Illustration, not a real model", 1800, 850, 22, "med", MUTED, "r", a=A(t, .5))
    if src: source(d, src, A(t, .5))

def truck(d, x, y, s, a, col=TEAL):
    if a <= 0: return
    e = ease(a)
    d.rounded_rectangle([x, y - 190 * s, x + 330 * s, y - 34 * s], radius=int(8 * s), fill=mix(BG, (206, 212, 222), e), outline=mix(BG, col, e), width=4)
    d.polygon([(x + 340 * s, y - 34 * s), (x + 340 * s, y - 140 * s), (x + 408 * s, y - 140 * s), (x + 446 * s, y - 86 * s), (x + 446 * s, y - 34 * s)], fill=mix(BG, col, e))
    d.polygon([(x + 362 * s, y - 88 * s), (x + 362 * s, y - 126 * s), (x + 400 * s, y - 126 * s), (x + 426 * s, y - 88 * s)], fill=mix(BG, (30, 40, 58), e))
    for wx in (62, 128, 268, 392): d.ellipse([x + (wx - 30) * s, y - 58 * s, x + (wx + 30) * s, y + 2 * s], fill=mix(BG, (16, 18, 26), e), outline=mix(BG, (110, 118, 136), e), width=4)

def trucks(img, d, t, dur, c, line1, line2=None, l2_at=None, go_at=None, bills=False, b_at=None, src=None):
    """Supplier trucks roll toward the store. bills: an unpaid bill pops over each."""
    text(d, line1, W / 2, 90, 80, "black", INK, "c", a=A(t, .1), maxw=1700)
    line(d, 60, 842, 1860, 842, (70, 80, 104), 5, A(t, 0))
    shop(d, 1400, 520, 430, 320, A(t, 0, .4), 1.0, "STORE"); p = ease_io(A(t, _at(c, go_at, .3), max(2.5, min(6, dur - .5))))
    for k in range(3):
        x = -80 + k * 430 + 190 * p; truck(d, x, 838 + 2 * math.sin(t * 14 + k) * (0 < p < 1), .86, A(t, .1 * k, .4), [TEAL, GOLD, (120, 160, 240)][k])
        if bills:
            b = A(t, _at(c, b_at, 1.5) + k * .3, .35)
            if b > 0: price_tag(img, "UNPAID", x + 185, 560, 56, b, rot=-5 + 5 * k)
    if line2: text(d, line2, W / 2, 210, 50, "bold", GOLD, "c", a=A(t, _at(c, l2_at, 1.5)), maxw=1700)
    if src: source(d, src, A(t, .5))

def leaseback(img, d, t, dur, c, flip_at=None, v_at=None, src=None):
    """Four warehouses: OWNED turns into RENTED."""
    text(d, "FOUR WAREHOUSES", W / 2, 80, 60, "black", GOLD, "c", a=A(t, 0)); fl = _at(c, flip_at, 3.0)
    for i, nm in enumerate(["COLUMBUS, OH", "DURANT, OK", "MONTGOMERY, AL", "TREMONT, PA"]):
        x = 110 + i * 435; a = A(t, .1 + i * .12, .4); e = ease(a)
        d.polygon([(x, 380), (x + 195, 280), (x + 390, 380)], fill=mix(BG, (72, 84, 112), e)); d.rectangle([x, 380, x + 390, 600], fill=mix(BG, (46, 56, 80), e), outline=mix(BG, (88, 100, 128), e), width=3)
        for k in range(3): d.rectangle([x + 30 + k * 118, 480, x + 124 + k * 118, 598], fill=mix(BG, (24, 30, 46), e), outline=mix(BG, (110, 120, 144), e), width=3)
        text(d, nm, x + 195, 620, 32, "bold", MUTED, "c", a=a, rise=0); f = A(t, fl + i * .15, .35)
        if f <= 0: label_box(d, x + 195, 402, "OWNED", 36, TEAL, TEAL, a)
        else: label_box(d, x + 195, 402, "RENTED", 36, RED, RED, f)
    text(d, "$725M", W / 2, 720, 170, "black", INK, "c", a=A(t, _at(c, v_at, 1.5)))
    if src: source(d, src, A(t, .5))

def paid_table(img, d, t, dur, c, stage=9, at=None, src=None, title="WHO GOT PAID"):
    """The payoff picture: one bar per group. Rows up to `stage` show; row `stage` animates on `at`."""
    R = [("Bankruptcy lenders", 1.0, "IN FULL", TEAL), ("Lawyers and advisers", 1.0, "IN FULL*", TEAL), ("Some landlords", None, "UP TO $17M", GOLD),
         ("Suppliers, after the filing", .2715, "27¢ SO FAR", RED), ("Suppliers, before the filing", 0.0, "MAYBE NOTHING", MUTED)]
    text(d, title, 160, 90, 50, "black", GOLD, a=A(t, 0))
    for i, (lab, v, s, col) in enumerate(R):
        y = 200 + i * 145; on = i <= stage; a = A(t, 0, .3) if i < stage else (A(t, _at(c, at, .3), .5) if i == stage else 0); g = A(t, 0, .3)
        text(d, lab, 160, y, 40, "bold", mix((74, 82, 102), INK, ease(a) if on else 0), a=g, rise=0)
        rect(d, 160, y + 54, 1050, 52, fill=(26, 33, 50), r=8, a=g)
        if on and a > 0:
            p = ease(A(t, _at(c, at, .3), 1.0)) if i == stage else 1
            if v is None: 
                for k in range(0, int(1050 * p), 42): d.polygon([(160 + k, y + 106), (160 + k + 20, y + 106), (160 + k + 40, y + 54), (160 + k + 20, y + 54)], fill=mix(BG, col, .8))
            elif v > 0: d.rounded_rectangle([160, y + 54, 160 + max(20, 1050 * v * p), y + 106], radius=8, fill=col)
            text(d, s, 1250, y + 38, 68, "black", col if col != MUTED else INK, a=a, rise=0)
    if stage >= 1: text(d, "* according to one analysis of the case; the total was not found", 160, 938, 24, "med", MUTED, a=A(t, .4), rise=0)
    if src: source(d, src, A(t, .5))

def cents27(img, d, t, dur, c, lit=27, big="27¢ on the dollar", title="EVERY DOLLAR OF UNPAID BANKRUPTCY BILLS, SO FAR", v_at=None, sub=None, src=None, col=GOLD):
    text(d, title, W / 2, 80, 34, "semi", GOLD, "c", a=A(t, 0), track=2); t0 = min(.5, _at(c, v_at, .4))
    for k in range(100):
        r_, q = divmod(k, 20); x = 250 + q * 72; y = 180 + r_ * 84; on = ease(A(t, t0 + k * .03, .3)) if k < lit else 0; g = ease(A(t, 0, .4))
        d.ellipse([x, y, x + 62, y + 62], fill=mix(BG, mix((36, 43, 62), col, on), g), outline=mix(BG, (84, 94, 120), g), width=3)
    text(d, big, W / 2, 650, 140, "black", col, "c", a=A(t, t0)); 
    if sub: text(d, sub, W / 2, 850, 46, "bold", INK, "c", a=A(t, t0 + .8), maxw=1700)
    if src: source(d, src, A(t, .5))

def shelf_count(img, d, t, dur, c, v_at=None, src=None):
    """The appraisal: stacked goods, the value needed, and the value found below it. No figures: none were published."""
    text(d, "WHAT IS ALL THIS WORTH?", W / 2, 90, 76, "black", INK, "c", a=A(t, .1)); line(d, 160, 862, 1100, 862, (70, 80, 104), 5, A(t, 0)); rng = random.Random(3); k = 0
    for q in range(6):
        for r_ in range([3, 4, 2, 4, 3, 2][q]): crate(d, 180 + q * 150, 860 - (r_ + 1) * 132, 140, 128, A(t, .03 * k, .35), rng.choice([(150, 112, 70), (168, 126, 80), (128, 96, 62)])); k += 1
    x0, x1 = 1240, 1760; a = A(t, .4)
    line(d, x0, 330, x1, 330, TEAL, 8, a); text(d, "What the deal needed", x0, 270, 38, "bold", TEAL, a=a, rise=0)
    p = ease_io(A(t, _at(c, v_at, 2.0), 1.4))
    if p > 0:
        y = 340 + 250 * p; d.rectangle([x0, y, x1, 860], fill=mix(BG, RED, .55)); d.line([x0, y, x1, y], fill=RED, width=8); text(d, "What the count said", x0 + 24, y + 24, 38, "bold", INK, a=p, rise=0)
    text(d, "Illustration: the amounts were not published", x0, 880, 24, "med", MUTED, a=A(t, .6), rise=0)
    if src: source(d, src, A(t, .5))

def judge_choice(img, d, t, dur, c, y_at=None, n_at=None, src=None):
    text(d, "DECEMBER 31, 2024 · THE JUDGE'S CHOICE", W / 2, 110, 44, "black", GOLD, "c", a=A(t, 0))
    for x, lab, when, col, rows in ((110, "SAY NO", n_at, RED, ["Every store closes", "Suppliers might still", "not get paid"]), (990, "SAY YES", y_at, TEAL, ["Some stores live", "Suppliers carry", "the loss"])):
        a = A(t, .15 if when is n_at else .3, .4); w = A(t, _at(c, when, 1.0), .5)
        rect(d, x, 240, 820, 580, fill=PANEL, outline=mix(EDGE, col, ease(w)), width=4, r=16, a=a); text(d, lab, x + 410, 290, 100, "black", mix(MUTED, col, ease(w)), "c", a=a, rise=0)
        for i, s in enumerate(rows): text(d, s, x + 410, 480 + i * 84, 62, "bold", INK, "c", a=A(t, _at(c, when, 1.0) + .25 * i), rise=0)
    if src: source(d, src, A(t, .5))

def endscreen(img, d, t, dur, c, next_title="HOSTESS:\nTHE COMPANY THAT\nDIED AND SOLD FOR $5.6B"):
    text(d, "NEXT", 160, 210, 32, "semi", GOLD, a=A(t, .2), track=3); rect(d, 160, 270, 960, 540, fill=(20, 26, 40), outline=GOLD, width=4, r=16, a=A(t, .3))
    text(d, next_title, 640, 415, 62, "black", INK, "c", a=A(t, .5), rise=0)
    d.ellipse([1340, 330, 1740, 730], outline=mix(BG, (90, 100, 125), ease(A(t, .6))), width=4); text(d, "SUBSCRIBE", 1540, 510, 40, "black", INK, "c", a=A(t, .7), rise=0)
    text(d, "Would you send the truck? Tell me in the comments.", W / 2, 900, 38, "semi", GOLD, "c", a=A(t, .8)); text(d, "Sources and fact-check in the description.", W / 2, 970, 26, "med", MUTED, "c", a=A(t, 1.0))

def crowd(img, d, t, dur, c, big, sub, sub_at=None, note=None, src=None):
    for k in range(300):
        q, r_ = k % 50, k // 50
        person(d, 190 + q * 31.4, 610 + r_ * 66, 54, TOYC[(k * 7) % 6], A(t, (k % 50) * .008, .3))
    text(d, big, W / 2, 130, 170, "black", INK, "c", a=A(t, .1)); text(d, sub, W / 2, 360, 54, "bold", RED, "c", a=A(t, _at(c, sub_at, 1.0)), maxw=1700)
    if src: source(d, src, A(t, .5))

def ledger(img, d, t, dur, c, rows, title, total=None, total_at=None, src=None):
    """Vertically centred ledger (replaces the video-4 version)."""
    n = len(rows); y0 = 560 - n * 90 - (40 if total else 0)
    text(d, title, 200, y0 - 90, 40, "black", GOLD, a=A(t, 0))
    for i, (lab, val, p, col) in enumerate(rows):
        tw_ = _at(c, p, .4 + i * 1.5); tw_ = min(tw_, .3) if i == 0 else tw_
        a = A(t, tw_, .5); y = y0 + i * 180
        line(d, 200, y + 150, 1720, y + 150, (40, 48, 68), 2, a)
        vs = 104
        while d.textlength(val, font=font("black", vs)) > 560: vs -= 4
        text(d, lab, 200, y + 48, 52, "bold", INK, a=a, rise=0, maxw=1520 if not val else 940); text(d, val, 1720, y + 20 + (104 - vs) / 2, vs, "black", col, "r", a=a, rise=0)
    if total: text(d, total, W / 2, y0 + n * 180 + 20, 52, "black", RED, "c", a=A(t, _at(c, total_at, 5.0)), maxw=1600)
    if src: source(d, src, A(t, .5))

def bullets(img, d, t, dur, c, items, title=None, src=None, x=200, size=60):
    """Vertically centred bullets; the first one is on screen from the start."""
    n = len(items); y0 = 560 - n * 70
    if title: text(d, title, x, y0 - 110, 40, "black", GOLD, a=A(t, 0))
    for i, (s, p) in enumerate(items):
        a = A(t, min(.3, _at(c, p, .3)) if i == 0 else _at(c, p, .4 + i)); sz = size
        while d.textlength(s, font=font("bold", sz)) > 1500: sz -= 2
        dot(d, x + 10, y0 + i * 140 + size * .62, 10, RED, a, ring=False); text(d, s, x + 50, y0 + i * 140 + (size - sz) / 2, sz, "bold", INK, a=a)
    if src: source(d, src, A(t, .5))
