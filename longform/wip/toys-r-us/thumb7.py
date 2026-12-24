"""Thumbnail, video 7. Figures: $735 (facts row 39) and 7 years (row 39); $56M approved for one law firm (row 21). Generic toy store, no logo, no people."""
import sys; sys.path.insert(0,'/tmp/ytw/engine')
from PIL import Image, ImageDraw, ImageFilter
from engine import *
from thumbs import base, glow_text, save
import scenes as S
img, d = base()
img = Image.blend(img, Image.new("RGB", img.size, (4, 6, 10)), 0.3)
gl = Image.new("L", img.size, 0); ImageDraw.Draw(gl).ellipse([-200, 300, 1250, 1300], fill=190); gl = gl.filter(ImageFilter.GaussianBlur(140))
img.paste(Image.new("RGB", img.size, (130, 34, 38)), (0, 0), gl.point(lambda v: int(v * 0.6)))
d = ImageDraw.Draw(img)
S.storefront(d, 40, 330, 1010, 560, 1.0, 0.0, sign="TOYS")
d.rectangle([0, 890, 1920, 1080], fill=(10, 12, 18)); d.rectangle([0, 886, 1920, 892], fill=(70, 80, 104))
# lit sign over the dark store
f = font("black", 105); x = 40 + 505 - d.textlength("TOYS", font=f) / 2
for i, ch in enumerate("TOYS"):
    glow_text(img, ch, x, 380, 105, S.TOYC[i], blur=16); x += d.textlength(ch, font=f)
# closing banner
bn = Image.new("RGBA", (960, 170), (0, 0, 0, 0)); bd = ImageDraw.Draw(bn)
bd.rectangle([0, 0, 959, 169], fill=RED + (255,)); bd.text((480, 85), "STORE CLOSING", font=font("black", 104), fill=INK, anchor="mm")
bn = bn.rotate(4, expand=True, resample=Image.BICUBIC); img.paste(bn, (60, 640), bn)
glow_text(img, "1 WORKER", 1880, 90, 158, INK, align="r", blur=12)
glow_text(img, "$735", 1880, 255, 300, RED, align="r")
glow_text(img, "1 LAW FIRM", 1880, 610, 132, INK, align="r", blur=12)
glow_text(img, "$56M", 1880, 740, 280, GOLD, align="r")
save(img, sys.argv[1])
