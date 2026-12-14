"""Big readable cover overlay for older Shorts (Ch5-8): PNG 1080x1920 with a title card in the Instagram 3:4 safe area."""
import sys
from PIL import Image, ImageDraw, ImageFont
GP = "/usr/share/fonts/truetype/google-fonts/"
def F(n, s): return ImageFont.truetype(GP + n, s)
def make(out, label, l1, l2, pill):
    W, H = 1080, 1920
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([30, 200, 1050, 820], 46, fill=(12, 12, 26, 238), outline=(251, 191, 36, 255), width=6)
    d.text((W / 2, 262), label, font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 42), fill=(251, 191, 36, 255), anchor="mm")
    for txt, y, col in ((l1, 410, (255, 255, 255)), (l2, 580, (251, 191, 36))):
        size = 160
        while F("Poppins-Bold.ttf", size).getlength(txt) > 960: size -= 4
        d.text((W / 2, y), txt, font=F("Poppins-Bold.ttf", size), fill=col + (255,), anchor="mm", stroke_width=12, stroke_fill=(8, 6, 14, 255))
    f = F("Poppins-Bold.ttf", 60); w = f.getlength(pill) + 80
    d.rounded_rectangle([W / 2 - w / 2, 690, W / 2 + w / 2, 780], 45, fill=(210, 20, 40, 255), outline=(255, 255, 255, 255), width=5)
    d.text((W / 2, 735), pill, font=f, fill=(255, 255, 255, 255), anchor="mm")
    im.save(out)
C = {5: ("CHAPTER 5 · CYBER SAFE", "FAKE TEXT", "OR REAL?", "3 SIGNS TO SPOT IT"),
     6: ("CHAPTER 6 · CYBER SAFE", "FREE WI-FI", "SAFE?", "3 RULES FOR YOUR BANK APP"),
     7: ("CHAPTER 7 · CYBER SAFE", "YOUR APPS", "LISTENING?", "3 PERMISSION CHECKS"),
     8: ("CHAPTER 8 · CYBER SAFE", "STILL TAPPING", "\"LATER\"?", "3 REASONS TO UPDATE")}
for n, a in C.items(): make(f"cover{n}.png", *a)
