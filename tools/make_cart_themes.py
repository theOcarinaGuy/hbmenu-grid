"""Build the three cartridge themes (Night, Shelf, Sunset) into themes/carts/*.zip.

Each theme is a zip holding theme.cfg and a 1280x720 background.jpg, which hbmenu loads
from sdmc:/config/nx-hbmenu/themes/. The backgrounds are drawn here from scratch (no
outside artwork). Needs Pillow. Run from the repository root.
"""
import math, random, zipfile, io
from pathlib import Path
from PIL import Image, ImageDraw

W, H = 1280, 720
OUT = Path("themes/carts")

def grad(top, bot):
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(top, bot)))
    return im

def night():
    im = grad((14, 18, 48), (22, 70, 92)); d = ImageDraw.Draw(im, "RGBA"); r = random.Random(3)
    for _ in range(160):
        x, y = r.randrange(W), r.randrange(int(H * .75)); s = r.choice([1, 1, 1, 2])
        d.ellipse([x, y, x + s, y + s], fill=(255, 255, 255, r.randrange(60, 200)))
    for k, (col, amp, base) in enumerate([((30, 60, 80, 255), 40, 560), ((18, 40, 58, 255), 30, 610), ((10, 26, 40, 255), 22, 655)]):
        pts = [(x, base + amp * math.sin(x / 170 + k * 1.7) + 12 * math.sin(x / 53 + k)) for x in range(0, W + 8, 8)]
        d.polygon(pts + [(W, H), (0, H)], fill=col)
    d.ellipse([1040, 90, 1110, 160], fill=(240, 236, 210, 230))
    return im

def shelf():
    im = grad((34, 30, 38), (20, 18, 24)); d = ImageDraw.Draw(im, "RGBA")
    for x in range(0, W, 24): d.line([(x, 0), (x, H)], fill=(255, 255, 255, 8))
    for y in range(0, H, 24): d.line([(0, y), (W, y)], fill=(255, 255, 255, 8))
    for row in range(3):  # one shelf under each grid row (rows start at 118, step 168, cart 152 tall)
        y = 118 + row * 168 + 152 + 8
        d.rectangle([24, y, 748, y + 10], fill=(92, 64, 44, 255))
        d.rectangle([24, y + 10, 748, y + 14], fill=(50, 34, 24, 255))
    return im

def sunset():
    im = grad((236, 140, 100), (96, 50, 128)); d = ImageDraw.Draw(im, "RGBA")
    d.ellipse([900, 380, 1180, 660], fill=(255, 214, 150, 170))
    for k in range(3):
        pts = [(x, 600 + k * 30 + 25 * math.sin(x / 120 + k * 2)) for x in range(0, W + 8, 8)]
        d.polygon(pts + [(W, H), (0, H)], fill=(70 - k * 15, 30, 90 - k * 15, 255))
    return im

def cfg(name, colors):
    c = lambda v: "[%d, %d, %d, %d]" % (*v, 255)
    block = "\n".join(f"    {k} = {c(v)};" for k, v in colors.items())
    return f"""// {name}: apps drawn as game cartridges over a drawn background. Needs hbmenu grid.
themeInfo = {{
    name = "{name}";
    author = "TheOcarinaGuy";
    version = "1.0";
}};
lightTheme = {{
{block}
}};
darkTheme = {{
{block}
}};
layout = {{
    tileStyle     = "cart";
    menuList      = {{ posStart = [40, 118]; posEnd = [140, 168]; size = [120, 152]; }};
    menuListTiles = {{ posEnd = [5, 3]; }};
    menuListIcon  = {{ posStart = [8, 18]; size = [104, 104]; }};
    menuListName  = {{ posStart = [8, 142]; size = [104, 0]; }};
    backgroundImage = {{ visible = true; posStart = [0, 0]; }};
    frontWave     = {{ visible = false; }};
    middleWave    = {{ visible = false; }};
    backWave      = {{ visible = false; }};
}};
assets = {{
    background_image = {{ path = "background.jpg"; imageSize = [1280, 720]; }};
}};
"""

BASE = dict(textColor=(255, 255, 255), logoColor=(255, 255, 255), borderColor=(44, 46, 54),
            borderTextColor=(225, 228, 236), highlightColor=(95, 212, 196),
            highlightGradientEdgeColor=(177, 140, 255), separatorColor=(255, 255, 255),
            backgroundColor=(20, 20, 28))
THEMES = [("Carts Night", "carts-night", night, {}),
          ("Carts Shelf", "carts-shelf", shelf, {"highlightColor": (255, 196, 110), "highlightGradientEdgeColor": (255, 140, 80)}),
          ("Carts Sunset", "carts-sunset", sunset, {"highlightColor": (255, 240, 180), "highlightGradientEdgeColor": (255, 170, 120)})]

OUT.mkdir(parents=True, exist_ok=True)
for name, slug, draw, extra in THEMES:
    jpg = io.BytesIO(); draw().save(jpg, "JPEG", quality=90)
    with zipfile.ZipFile(OUT / f"{slug}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("theme.cfg", cfg(name, {**BASE, **extra}))
        z.writestr("background.jpg", jpg.getvalue())
    print(OUT / f"{slug}.zip")
