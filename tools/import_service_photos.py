#!/usr/bin/env python3
"""Imports the client's own work photos (Downloads/ARYAN2, Dec 2026) into the
six Services cards and the Why Aryan panel, in place of the Unsplash stock.

  python3 tools/import_service_photos.py "<ARYAN2 folder>" [out_dir]

None of these appear anywhere else on the site. Each is resized, stripped of
all metadata and saved as WebP (640, 1200 and up to 1800 wide) at high
quality. Phone shots get a light finishing grade first: levels balanced,
bright walls and sky held back from clipping, a little depth and local
contrast, colour lifted a touch, a light noise clean-up, and crisp
sharpening after each resize. The night view and the already vivid Why
photo get a gentler pass with no colour lift. The Why panel is a fixed 4:3
frame, so its photo is cut to 4:3 here (w, h, x, y): the engineer whole,
with the palm and the hills behind.
"""
import os, subprocess, sys, tempfile

# site key: (file in the ARYAN2 folder, optional crop, optional upscale)
PHOTOS = {
    # keys handed to the family at the garlanded door. The client only had a
    # small copy (key-handover-family.png, 536 x 600), so it was cut to
    # 536 x 480 from y 50 to keep faces and hands central, upscaled 4x with
    # Real-ESRGAN (realesrgan-x4plus, v0.2.5.0) and taken to 3840 wide:
    #   realesrgan-ncnn-vulkan -i in.png -o x4.png -n realesrgan-x4plus
    'service-turnkey': ('key-handover-family-4k.png', None),
    'service-construction': ('onsite-working-hd.jpg', None),       # slab reinforcement, crew at work
    'service-architecture': ('file_00000000d50c821199bdd524f12d1c9b.png', None),  # finished house at night
    'service-interiors': ('file_000000000cb482118c3c021213ea965e.png', None),     # carved main door into the hall
    'service-renovation': ('file_00000000ef8c821181a982f2d1a18909.png', None),    # storey going up on a lived-in house
    'service-consultation': ('file_00000000e314821198e85d896e2aeb48.png', None),  # engineer overseeing the foundation set-out
    'why': ('IMG_20261215_003006_037.jpg', (1920, 1440, 0, 620)),   # engineer on the roof-slab rebar
}


GRADE = ['-channel', 'RGB', '-contrast-stretch', '0.25%x0.05%', '+channel',
         '-enhance',
         '(', '+clone', '-colorspace', 'gray', '-fx', 'u>0.8?1-(u-0.8)*0.45:1', ')',
         '-compose', 'Multiply', '-composite',
         '-sigmoidal-contrast', '2.6x50%',
         '-unsharp', '0x20+0.16+0',
         '-modulate', '101,110,100']
GENTLE = ['-channel', 'RGB', '-contrast-stretch', '0.1%x0.02%', '+channel',
         '-sigmoidal-contrast', '1.8x45%',
         '-unsharp', '0x20+0.12+0']
GENTLE_KEYS = {'service-architecture', 'why', 'service-turnkey'}
# served up to 4K as well as the usual widths
FOUR_K_KEYS = {'service-turnkey'}


def width(path):
    return int(subprocess.check_output(['magick', 'identify', '-format', '%w', path], text=True))


def write(src, out, key, crop, tmp, up=1):
    for old in os.listdir(out):
        if old.rsplit('-', 1)[0] == key and old.endswith('.webp'):
            os.remove(os.path.join(out, old))
    graded = os.path.join(tmp, key + '.png')
    cut = []
    if crop:
        w, h, x, y = crop
        cut = ['-crop', f'{w}x{h}+{x}+{y}', '+repage']
    grade = GENTLE if key in GENTLE_KEYS else GRADE
    # small sources: a gentle noise clean-up, then a Lanczos upscale
    scale = ['-enhance', '-filter', 'Lanczos', '-resize', f'{up * 100}%', '-unsharp', '0x1.2+0.6+0.01'] if up > 1 else []
    subprocess.run(['magick', src, '-auto-orient', *cut, *scale, *grade, graded], check=True)
    w = width(graded)
    widths = (640, 1200, 1800, 2400, 3840) if key in FOUR_K_KEYS else (640, 1200, 1800)
    for s in sorted({min(s, w) for s in widths}):
        subprocess.run(['magick', graded, '-filter', 'Lanczos', '-resize', f'{s}x',
                        '-unsharp', '0x0.6+0.7+0.008', '-strip', '-quality', '86',
                        '-define', 'webp:method=6', f'{out}/{key}-{s}.webp'], check=True)


if __name__ == '__main__':
    folder = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else 'src/assets/photos'
    with tempfile.TemporaryDirectory() as tmp:
        for key, (name, crop, *up) in PHOTOS.items():
            write(os.path.join(folder, name), out, key, crop, tmp, *up)
    print(len(PHOTOS), 'photos written to', out)
