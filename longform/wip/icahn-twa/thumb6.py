"""Thumbnail, video 6. Figure: 50 cents per $1 = bottom of the Dec 15, 2026 tender range for the 2029/2030 notes (facts.md row 35).
Generic airliner (no livery, no logo), recreated bond certificate, no people."""
import sys
from PIL import Image, ImageDraw, ImageFilter
from engine import *
from thumbs import base, glow_text, save
import scenes as S

def thumb(out):
    img, d = base()
    img = Image.blend(img, Image.new("RGB", img.size, (4, 6, 10)), 0.25); d = ImageDraw.Draw(img)
    # recreated bond certificate, tilted
    pap = Image.new("RGBA", (860, 600), (0, 0, 0, 0)); pd = ImageDraw.Draw(pap)
    pd.rounded_rectangle([0, 0, 859, 599], radius=8, fill=PAPER + (255,))
    pd.rectangle([22, 22, 837, 577], outline=(150, 130, 90), width=4)
    pd.text((430, 70), "SENIOR NOTE", font=font("serifb", 72), fill=PAPER_INK, anchor="mm")
    pd.text((430, 150), "DUE 2029", font=font("serif", 50), fill=(90, 90, 96), anchor="mm")
    pd.rectangle([60, 220, 800, 300], fill=(250, 215, 90))
    pd.text((430, 260), "FACE VALUE  $1,000", font=font("serifb", 50), fill=(30, 30, 34), anchor="mm")
    for i in range(5): pd.rounded_rectangle([70, 340 + i * 44, 70 + 700 - (i * 97) % 300, 356 + i * 44], radius=6, fill=(190, 184, 172))
    pd.text((70, 560), "RECREATION", font=font("semi", 22), fill=(140, 136, 126))
    pap = pap.rotate(-7, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", pap.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 180), (0, 0), pap.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(26))
    img.paste(sh, (70, 470), sh); img.paste(pap, (40, 430), pap)
    # red glow + airliner overhead casting a shadow
    gl = Image.new("L", img.size, 0); gd = ImageDraw.Draw(gl)
    gd.ellipse([0, 0, 1100, 700], fill=180); gl = gl.filter(ImageFilter.GaussianBlur(120))
    img.paste(Image.new("RGB", img.size, (120, 30, 36)), (0, 0), gl.point(lambda v: int(v * 0.6)))
    d = ImageDraw.Draw(img)
    S.plane(d, 560, 300, 1000, 1.0, tail=RED)
    # stamp across the note
    stamp(img, "OFFER: $500", 470, 840, RED, -12, 96, 1.0)
    glow_text(img, "50¢", 1890, 40, 380, GOLD, align="r")
    glow_text(img, "ON THE DOLLAR", 1890, 450, 118, INK, align="r", blur=12)
    glow_text(img, "THE RAIDER'S TURN", 1890, 620, 96, RED, align="r", blur=14)
    d = ImageDraw.Draw(img)
    f = font("black", 56); s = "TWA 1988 → 2026"
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([1890 - tw - 40, 820, 1890, 916], radius=10, fill=GOLD)
    d.text((1890 - tw - 20, 832), s, font=f, fill=(12, 14, 20))
    save(img, out)

if __name__ == "__main__":
    thumb(sys.argv[1])
