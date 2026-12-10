"""OG image + touch icon for Split, drawn in code. No brand marks."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("SPLIT_OUT", "/home/claude/split")
T = lambda n, s: ImageFont.truetype(f"{H}/ttf/{n}.ttf", s)
FONT = "rubik-mono-one-latin-400-normal"
W, Hh = 1200, 630
BG, INK, HI, MUTED = (16, 18, 16), (242, 242, 236), (61, 220, 132), (160, 160, 150)
im = Image.new("RGB", (W, Hh), BG); d = ImageDraw.Draw(im)

for k in range(9):
    y=40+k*62
    d.rectangle([800,y,1140,y+31],fill=(28,40,32) if k%2==0 else BG)
for k in range(10):
    d.ellipse([772,46+k*58,786,60+k*58],fill=(40,48,42))
for k,(w,c) in enumerate([(.62,HI),(.4,INK),(.78,HI),(.3,INK),(.55,HI)]):
    d.rectangle([830,70+k*100,830+280*w,92+k*100],fill=c)

n_src = sys.argv[1] if len(sys.argv) > 1 else ""
d.text((60, 92), "COLD.FYI DEEP DIVE NO. 18", font=T("ibm-plex-mono-latin-600-normal", 20), fill=MUTED)
d.text((56, 125), "THE", font=T(FONT, 92), fill=INK)
d.text((56, 125 + int(92 * 1.05)), "SPLIT", font=T(FONT, 92), fill=HI)
d.text((60, 412), "How a song gets paid: copyrights, royalties,", font=T("source-serif-4-latin-400-italic", 30), fill=INK)
d.text((60, 452), "streams, syncs, deals and the court cases.", font=T("source-serif-4-latin-400-italic", 30), fill=INK)
d.text((60, 530), "SPLIT.COLD.FYI" + (f"  ·  {n_src} SOURCES" if n_src else ""), font=T("ibm-plex-mono-latin-600-normal", 20), fill=MUTED)
d.rectangle([0, Hh - 6, W, Hh], fill=HI)
im.save(f"{OUT}/og.png", optimize=True)
ic = Image.new("RGB", (180, 180), BG); di = ImageDraw.Draw(ic)
di.text((22, 40), "S", font=T(FONT, 100), fill=HI)
ic.save(f"{OUT}/apple-touch-icon.png")
print("og ok")
