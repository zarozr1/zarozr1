"""Downloads Apple's official iPad mini pictures and clips into public/ipad-mini and cuts them out.
They belong to Apple, so they are not kept in this repo. Needs curl, ffmpeg, and Python with Pillow."""
import pathlib, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFilter

OUT = pathlib.Path(__file__).parent.parent / "public/ipad-mini"
IMG = "https://www.apple.com/v/ipad-mini/a/images/overview/"
TILE = "https://www.apple.com/mideast/ipad-mini/a/t3/"
CLIP = "https://www.apple.com/105/media/us/ipad-mini/2026/854955ba-4d19-4d46-bc88-e3f3fe663662/anim/"
tmp = pathlib.Path(tempfile.mkdtemp())
(OUT / "hero").mkdir(parents=True, exist_ok=True)


def get(url):
    to = tmp / url.split("/")[-2].__add__("-" + url.split("/")[-1])
    subprocess.run(["curl", "-sf", url, "-o", to], check=True)
    return to


def cut(url, name, box, width, thresh):
    """Removes the white page behind a product, starting from the corners."""
    im = Image.open(get(url)).convert("RGB").crop(box)
    mask, (w, h) = im.copy(), im.size
    for p in [(1, 1), (w - 2, 1), (w - 2, h - 2), (1, h - 2), (1, h // 2)]:
        if min(mask.getpixel(p)) > 250:
            ImageDraw.floodfill(mask, p, (255, 0, 255), thresh=thresh)
    a = Image.new("L", mask.size)
    a.putdata([0 if q == (255, 0, 255) else 255 for q in mask.getdata()])
    im.putalpha(a.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1)))
    im.thumbnail((width, width * 3))
    im.save(OUT / name)


def save(url, name, width=None, box=None):
    im = Image.open(get(url))
    im = im.crop(box) if box else im
    if width:
        im.thumbnail((width, width * 3))
    im.convert("RGB").save(OUT / name, quality=92) if name.endswith("jpg") else im.convert("RGBA").save(OUT / name)


cut(IMG + "product-viewer/colors__d9k5xngnrpsi_large_2x.jpg", "midnight.png", (1290, 266, 2510, 1520), 1000, 70)
cut(IMG + "product-viewer/colors_starlight__dhspjs4772ye_large_2x.jpg", "starlight.png", (1290, 266, 2510, 1520), 1000, 14)
cut(IMG + "product-viewer/pv_water_resistance_endframe__hb7tmikyqo66_large_2x.jpg", "wet.png", (785, 218, 2558, 1315), 1400, 70)
save(IMG + "oled-display/nano_texture__dkjet8ff878m_large_2x.jpg", "read.jpg")
save(IMG + "product-stories/performance/pencil_pro__fudptpz6juy6_large_2x.jpg", "game.jpg", 1200)
save(IMG + "product-viewer/pencil__b8d14qe0fr7m_large_2x.jpg", "notes.jpg", 1100, (1210, 60, 2660, 1520))
save(TILE + "tiles/images/stage_camera_large_2x.png", "call.png")
save(TILE + "images/overview/product-stories/upgrader/ultraportable_large_2x.png", "edge.png")
save(TILE + "images/overview/product-stories/upgrader/a20_pro_chip_large_2x.png", "hand.png")
save(IMG + "ipados-apps/hero_1__9mcussrpo1e2_large_2x.png", "windows.png")
save(IMG + "ipados-apps/hero_2__cc63euertk02_large_2x.png", "photo.png")
save(IMG + "media-hero/hero_endframe__fa28q2pr6ree_large_2x.png", "held.png")
ff = ["ffmpeg", "-v", "error", "-y"]
subprocess.run(ff + ["-f", "lavfi", "-i", "color=black:s=1228x1832:r=60", "-c:v", "libvpx-vp9", "-i", get(CLIP + "hero/large_2x.webm"),
                     "-filter_complex", "[0][1]overlay=shortest=1:format=auto,fps=60", "-q:v", "2", OUT / "hero/%03d.jpg"], check=True)
subprocess.run(ff + ["-i", get(CLIP + "highlights-pencil/large_2x.mp4"), "-t", "1.9", "-vf", "crop=1000:1224:900:0,scale=1080:-2",
                     "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", OUT / "pencil.mp4"], check=True)
