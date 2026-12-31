"""Thumbnail, video 8. Wording: facts row 3 (vendor FAQ, "We will pay vendors in full"); 27 cents: rows 4-5 (27.15% interim). No logo, no people."""
import sys; sys.path.insert(0, '/tmp/ytw/engine')
from PIL import Image, ImageDraw, ImageFilter
from engine import *
from thumbs import base, glow_text, save
import scenes as S
img, d = base(); img = Image.blend(img, Image.new("RGB", img.size, (4, 6, 10)), .25)
gl = Image.new("L", img.size, 0); ImageDraw.Draw(gl).ellipse([700, 100, 2300, 1300], fill=200); gl = gl.filter(ImageFilter.GaussianBlur(150))
img.paste(Image.new("RGB", img.size, (120, 26, 32)), (0, 0), gl.point(lambda v: int(v * .7)))
d = ImageDraw.Draw(img); S.shop(d, 40, 470, 1000, 480, 1.0, .06, sign="CLOSEOUTS"); d.rectangle([0, 946, 1920, 1080], fill=(9, 11, 17)); d.rectangle([0, 943, 1920, 949], fill=(70, 80, 104))
pap = Image.new("RGBA", (900, 640), (0, 0, 0, 0)); p = ImageDraw.Draw(pap); p.rounded_rectangle([0, 0, 899, 639], radius=10, fill=PAPER + (255,))
p.text((50, 36), "VENDOR FAQ · SEPT 2024", font=font("serifb", 44), fill=(110, 110, 116))
f = font("serifb", 124)
for i, s in enumerate(("We will pay", "vendors in full")):
    if i: p.rectangle([40, 300, 50 + p.textlength(s, font=f) + 12, 460], fill=(250, 215, 90))
    p.text((50, 120 + i * 170), s, font=f, fill=PAPER_INK)
for i in range(3): p.rounded_rectangle([50, 510 + i * 36, 50 + 780 - i * 170, 522 + i * 36], radius=5, fill=(190, 184, 172))
p.text((690, 596), "RECREATION", font=font("semi", 24), fill=(150, 140, 120))
pap = pap.rotate(5, expand=True, resample=Image.BICUBIC); sh = Image.new("RGBA", pap.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 190), (0, 0), pap.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(22))
img.paste(sh, (90, 80), sh); img.paste(pap, (60, 50), pap)
glow_text(img, "PAID SO FAR", 1870, 120, 128, INK, align="r", blur=12)
glow_text(img, "27¢", 1890, 250, 500, RED, align="r")
glow_text(img, "ON THE DOLLAR", 1870, 830, 108, INK, align="r", blur=12)
save(img, sys.argv[1])
