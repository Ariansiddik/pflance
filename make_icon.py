import os, shutil
from PIL import Image, ImageDraw

S = 1024
PINK = (255, 105, 180, 255)
WHITE = (255, 255, 255, 255)

def make(rnd):
    m = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(m)
    if rnd:
        md.ellipse((0, 0, S - 1, S - 1), fill=255)
    else:
        md.rounded_rectangle((0, 0, S - 1, S - 1), radius=230, fill=255)
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    im.paste(Image.new("RGBA", (S, S), PINK), (0, 0), m)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((312, 250, 452, 780), radius=45, fill=WHITE)
    d.ellipse((312, 250, 712, 610), fill=WHITE)
    d.ellipse((452, 390, 572, 470), fill=PINK)
    return im

res = "android/app/src/main/res"
shutil.rmtree(res + "/mipmap-anydpi-v26", ignore_errors=True)
for k, s in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
    os.makedirs(f"{res}/mipmap-{k}", exist_ok=True)
    for name, r in (("ic_launcher", False), ("ic_launcher_round", True)):
        make(r).resize((s, s), Image.LANCZOS).save(f"{res}/mipmap-{k}/{name}.png")

for root, _, files in os.walk(res):
    for f in files:
        if f == "splash.png":
            p = os.path.join(root, f)
            w, h = Image.open(p).size
            bg = Image.new("RGBA", (w, h), (255, 228, 239, 255))
            k = min(w, h) // 3
            ic = make(False).resize((k, k), Image.LANCZOS)
            bg.paste(ic, ((w - k) // 2, (h - k) // 2), ic)
            bg.save(p)
