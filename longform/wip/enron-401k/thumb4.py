"""Thumbnail, video 4. Figures: $30.72 -> $11.69 Enron share price over the 401(k) freeze, Oct 17 - Nov 19, 2001,
per the employees' lawsuit (facts.md row 15), rounded to $31 -> $12."""
import sys
from PIL import Image, ImageDraw, ImageFilter
import engine as E
from engine import *
from thumbs import base, glow_text, save
import scenes as S

def thumb(out):
    img, d = base()
    img = Image.blend(img, Image.new("RGB", img.size, (4, 6, 10)), 0.35); d = ImageDraw.Draw(img)
    # falling red price line behind everything
    pts = [(0, 230), (260, 260), (420, 250), (600, 420), (760, 470), (900, 700), (1050, 760), (1200, 900)]
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.line(pts, fill=RED + (255,), width=14, joint="curve")
    g = lay.filter(ImageFilter.GaussianBlur(16))
    img.paste(Image.new("RGB", img.size, RED), (0, 0), g.split()[3].point(lambda v: int(v * 0.6)))
    img.paste(lay, (0, 0), lay)
    # retirement statement (generic, no logo)
    pap = Image.new("RGBA", (760, 960), (0, 0, 0, 0)); pd = ImageDraw.Draw(pap)
    pd.rounded_rectangle([0, 0, 759, 959], radius=10, fill=PAPER + (255,))
    pd.text((50, 50), "401(k) STATEMENT", font=font("serifb", 56), fill=PAPER_INK)
    pd.text((50, 130), "Q4 2001", font=font("serif", 40), fill=(90, 90, 96))
    pd.text((50, 240), "COMPANY STOCK FUND", font=font("serifb", 40), fill=PAPER_INK)
    pd.rectangle([40, 310, 720, 400], fill=(250, 215, 90))
    pd.text((60, 322), "TRANSFERS: FROZEN", font=font("serifb", 52), fill=(170, 30, 36))
    for i in range(9): pd.rounded_rectangle([50, 470 + i * 50, 50 + 640 - (i * 53) % 260, 486 + i * 50], radius=6, fill=(190, 184, 172))
    pap = pap.rotate(-7, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", pap.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (0, 0), pap.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(24))
    img.paste(sh, (110, 170), sh); img.paste(pap, (70, 120), pap)
    # glowing padlock on top of the statement
    gl = Image.new("L", img.size, 0); gd = ImageDraw.Draw(gl)
    gd.ellipse([330, 600, 790, 1060], fill=130); gl = gl.filter(ImageFilter.GaussianBlur(80))
    img.paste(Image.new("RGB", img.size, RED), (0, 0), gl.point(lambda v: int(v * 0.6)))
    d = ImageDraw.Draw(img)
    S.padlock(d, 560, 820, 360, 1.0, RED)
    glow_text(img, "$31 → $12", 1880, 150, 220, RED, align="r")
    glow_text(img, "THEY COULDN'T", 1880, 430, 120, INK, align="r", blur=12)
    glow_text(img, "SELL", 1880, 570, 160, INK, align="r", blur=12)
    d = ImageDraw.Draw(img)
    f = font("black", 64); s = "ENRON 401(k) · 2001"
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([1880 - tw - 40, 800, 1880, 900], radius=10, fill=GOLD)
    d.text((1880 - tw - 20, 810), s, font=f, fill=(12, 14, 20))
    save(img, out)

if __name__ == "__main__":
    thumb(sys.argv[1])
