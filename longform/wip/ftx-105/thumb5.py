"""Thumbnail, video 5. Figure: 105% cumulative paid to FTX customer classes 5A/5B after July 31, 2026 (facts.md row 22).
Bitcoin claim value $16,871 (row 13). Generic coin, no logos, no people."""
import sys, random
from PIL import Image, ImageDraw, ImageFilter
import engine as E
from engine import *
from thumbs import base, glow_text, save
import scenes as S
ICE = (150, 205, 235)

def thumb(out):
    img, d = base()
    img = Image.blend(img, Image.new("RGB", img.size, (4, 6, 10)), 0.30); d = ImageDraw.Draw(img)
    # claim form (generic, no logo)
    pap = Image.new("RGBA", (780, 980), (0, 0, 0, 0)); pd = ImageDraw.Draw(pap)
    pd.rounded_rectangle([0, 0, 779, 979], radius=10, fill=PAPER + (255,))
    pd.text((50, 50), "CUSTOMER CLAIM", font=font("serifb", 60), fill=PAPER_INK)
    pd.text((50, 130), "Valued as of Nov 11, 2022", font=font("serif", 38), fill=(90, 90, 96))
    pd.rectangle([40, 220, 740, 310], fill=(250, 215, 90))
    pd.text((60, 232), "1 BTC = $16,871", font=font("serifb", 54), fill=(30, 30, 34))
    for i in range(10): pd.rounded_rectangle([50, 360 + i * 50, 50 + 660 - (i * 61) % 280, 376 + i * 50], radius=6, fill=(190, 184, 172))
    pap = pap.rotate(6, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", pap.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (0, 0), pap.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(24))
    img.paste(sh, (90, 160), sh); img.paste(pap, (50, 110), pap)
    # PAID stamp on the form
    # cold glow + frozen coin
    gl = Image.new("L", img.size, 0); gd = ImageDraw.Draw(gl)
    gd.ellipse([250, 480, 850, 1080], fill=200); gl = gl.filter(ImageFilter.GaussianBlur(90))
    img.paste(Image.new("RGB", img.size, ICE), (0, 0), gl.point(lambda v: int(v * 0.55)))
    d = ImageDraw.Draw(img)
    S.coin(d, 560, 780, 230, 1.0, label="BTC", ice=0.12)
    # ice block over the coin
    ice = Image.new("RGBA", img.size, (0, 0, 0, 0)); idr = ImageDraw.Draw(ice)
    idr.rounded_rectangle([290, 520, 830, 1050], radius=30, fill=ICE + (38,), outline=(220, 240, 255, 220), width=7)
    rng = random.Random(3)
    for k in range(9):
        x = rng.randint(320, 800); y = rng.randint(550, 1020)
        pts = [(x, y)]
        for j in range(4): x += rng.randint(-50, 50); y += rng.randint(-40, 40); pts.append((x, y))
        idr.line(pts, fill=(235, 248, 255, 170), width=3)
    idr.polygon([(310, 540), (420, 540), (330, 700)], fill=(255, 255, 255, 60))
    img.paste(ice, (0, 0), ice)
    glow_text(img, "105%", 1880, 90, 300, GOLD, align="r")
    glow_text(img, "BACK", 1880, 420, 150, INK, align="r", blur=12)
    glow_text(img, "THEY STILL LOST", 1880, 620, 110, RED, align="r", blur=14)
    d = ImageDraw.Draw(img)
    f = font("black", 60); s = "FTX · 2022 → 2026"
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([1880 - tw - 40, 830, 1880, 930], radius=10, fill=ICE)
    d.text((1880 - tw - 20, 842), s, font=f, fill=(12, 14, 20))
    save(img, out)

if __name__ == "__main__":
    thumb(sys.argv[1])
