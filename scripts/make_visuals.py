from PIL import Image, ImageDraw, ImageFont
import textwrap
import os

W, H = 1080, 1350
OUT = "out"
os.makedirs(OUT, exist_ok=True)

title_font = ImageFont.load_default(size=84)
hook_font = ImageFont.load_default(size=46)
small_font = ImageFont.load_default(size=34)
label_font = ImageFont.load_default(size=38)

def base():
    img = Image.new("RGB", (W, H), (245, 247, 250))
    d = ImageDraw.Draw(img)
    return img, d

def wrap(text, width=24):
    return textwrap.wrap(text, width=width)

def draw_title(d, text, y=90):
    d.text((80, y), text, font=title_font, fill=(20, 30, 60))

def draw_hook(d, text, y=260):
    for i, line in enumerate(wrap(text, 26)):
        d.text((80, y + i * 62), line, font=hook_font, fill=(35, 45, 70))

def draw_label(d, text, x, y):
    d.text((x, y), text, font=label_font, fill=(20, 30, 60))

# Episode 1: 2 hours of manual checks vs a short check
img, d = base()
draw_title(d, "Episode 1")
draw_hook(d, "One shift can lose two hours to manual checks.")
# bars
x0, y_base = 180, 980
d.rectangle((x0, y_base - 420, x0 + 180, y_base), fill=(180, 60, 60))
d.rectangle((x0 + 360, y_base - 40, x0 + 540, y_base), fill=(40, 120, 90))
draw_label(d, "Manual", x0, y_base + 30)
draw_label(d, "2 hours", x0, y_base - 470)
draw_label(d, "AI check", x0 + 360, y_base + 30)
draw_label(d, "seconds", x0 + 360, y_base - 90)
img.save(os.path.join(OUT, "episode-01.png"))

# Episode 2: 15 minute slice
img, d = base()
draw_title(d, "Episode 2")
draw_hook(d, "Every flight still carries 15 minutes of manual work.")
cx, cy, r = 540, 860, 220
d.ellipse((cx-r, cy-r, cx+r, cy+r), outline=(20, 30, 60), width=8)
# 15 minute wedge = 90 degrees
d.pieslice((cx-r, cy-r, cx+r, cy+r), start=-90, end=0, fill=(180, 60, 60))
d.ellipse((cx-90, cy-90, cx+90, cy+90), fill=(245, 247, 250))
draw_label(d, "15 min", cx-60, cy-20)
draw_label(d, "of 60", cx-45, cy+40)
img.save(os.path.join(OUT, "episode-02.png"))

# Episode 3: 45 minutes of paperwork
img, d = base()
draw_title(d, "Episode 3")
draw_hook(d, "A security shift can spend 45 minutes on paperwork.")
x, y = 120, 760
d.rectangle((x, y, x + 900, y + 90), outline=(20, 30, 60), width=4)
d.rectangle((x, y, x + 450, y + 90), fill=(180, 60, 60))
draw_label(d, "45 min", x + 470, y + 20)
draw_label(d, "of a 60 min hour", x, y + 120)
img.save(os.path.join(OUT, "episode-03.png"))

print("done")
