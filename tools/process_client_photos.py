#!/usr/bin/env python3
"""Turns Mani's selected site photos into the web images the site uses.

  python3 tools/process_client_photos.py "<WhatsApp export folder>" [out_dir]

Needs macOS `sips` plus ImageMagick (`magick`). For each entry below it:
  - straightens (`rot` degrees) and corrects converging verticals (`key`,
    fraction of the width pulled in at the top of the source)
  - crops to (`crop` = left, top, right, bottom as fractions removed)
  - grades tone (see grade()), keeping the real colours of the finishes
  - strips ALL metadata: iPhone originals carry the GPS of clients' homes
  - writes WebP at 640 and 1200 wide (1800 for `big` landscape crops)

Edits are limited to framing and tone. Nothing in a building is painted out.
"""
import glob, os, subprocess, sys, tempfile

# key: (WhatsApp export number, {options})
PHOTOS = {
    # Only the slots the enhanced set (import_enhanced_photos.py) has no
    # version of. Everything else now comes from that set.
    'mapedu-3': (108, {}),
    'mapedu-4': (110, {}),
    'selvi-2': (209, {}),
    'selvi-6': (239, {}),
}

# Night shots keep the old light-touch tone, so the lights stay bright.
TONE = ['-channel', 'RGB', '-contrast-stretch', '0.15%x0.1%', '+channel',
        '-sigmoidal-contrast', '2x50%', '-modulate', '101,106,100',
        '-unsharp', '0x0.8+0.35+0.01']


def grade(w, h):
    """Daylight grade, so the photos hold their own on the dark page:
    white walls roll off instead of clipping, mid-tones get depth and a
    little local contrast, colour is lifted and warmed slightly, and a soft
    vignette pulls the eye to the middle. Finishes keep their real colours."""
    return ['-channel', 'RGB', '-contrast-stretch', '0.3%x0.05%', '+channel',
            '(', '+clone', '-colorspace', 'gray', '-fx', 'u>0.75?1-(u-0.75)*0.5:1', ')',
            '-compose', 'Multiply', '-composite',
            '-sigmoidal-contrast', '3.4x48%',
            '-unsharp', '0x24+0.22+0',
            '-modulate', '100,114,100',
            '-channel', 'R', '-evaluate', 'multiply', '1.025',
            '-channel', 'B', '-evaluate', 'multiply', '0.955', '+channel',
            '(', '-size', f'{w}x{h}', "radial-gradient:white-#a8a8a8", '-level', '0,100%,1.8', ')',
            '-compose', 'Multiply', '-composite',
            '-unsharp', '0x0.8+0.35+0.01']


def source(folder, n):
    hits = [f for f in glob.glob(f'{folder}/{n:08d}-*') if f.lower().endswith(('.heic', '.jpg'))]
    if not hits:
        sys.exit(f'missing photo {n}')
    return hits[0]


def size(path):
    out = subprocess.check_output(['magick', 'identify', '-format', '%w %h', path], text=True)
    return map(int, out.split())


def process(folder, out, key, n, o):
    with tempfile.TemporaryDirectory() as tmp:
        base, master = f'{tmp}/base.jpg', f'{tmp}/master.png'
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '95', '-Z', '3000',
                        source(folder, n), '--out', base], capture_output=True, check=True)
        subprocess.run(['magick', base, '-auto-orient', '-strip', base], check=True)
        w, h = size(base)
        args = ['magick', base]
        if o.get('rot'):
            args += ['-background', 'black', '-distort', 'SRT', str(o['rot'])]
        if o.get('key'):
            k = o['key'] * w
            args += ['-distort', 'Perspective',
                     f'{k},0 0,0  {w - k},0 {w},0  0,{h} 0,{h}  {w},{h} {w},{h}']
        if o.get('crop'):
            l, t, r, b = o['crop']
            args += ['-crop', f'{int(w * (1 - l - r))}x{int(h * (1 - t - b))}+{int(w * l)}+{int(h * t)}', '+repage']
        subprocess.run(args + ['-strip', master], check=True)
        if o.get('night'):
            subprocess.run(['magick', master, *TONE, master], check=True)
        elif not o.get('render'):
            mw, mh = size(master)
            subprocess.run(['magick', master, *grade(mw, mh), master], check=True)
        cw, _ = size(master)
        for width in ([640, 1200, 1800] if o.get('big') else [640, 1200]):
            if width > cw and width != 640:
                width = cw
            subprocess.run(['magick', master, '-resize', f'{width}x', '-strip', '-quality', '66',
                            '-define', 'webp:method=6', f'{out}/{key}-{width}.webp'], check=True)


if __name__ == '__main__':
    folder = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else 'src/assets/photos'
    os.makedirs(out, exist_ok=True)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(lambda kv: process(folder, out, kv[0], kv[1][0], kv[1][1]), PHOTOS.items()))
    print(len(PHOTOS), 'photos written to', out)
