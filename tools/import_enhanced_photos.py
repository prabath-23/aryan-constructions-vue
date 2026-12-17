#!/usr/bin/env python3
"""Imports the About photo from the client's enhanced photo set
(Downloads/ARYAN, Dec 2026).

  python3 tools/import_enhanced_photos.py "<ARYAN folder>" [out_dir]

It is already edited, so no grade is applied: it is only resized, stripped of
all metadata and saved as WebP (640, 1200 and up to 1800 wide, never wider
than the file). The project photos that also came from this set were replaced
by the client's project folders: see import_projects.py.
"""
import os, subprocess, sys

# site key: file in the ARYAN folder
PHOTOS = {
    'about': 'file_00000000c1f0821188538a9f1ddcc465.png',
}


def width(path):
    return int(subprocess.check_output(['magick', 'identify', '-format', '%w', path], text=True))


def write(src, out, key):
    for old in os.listdir(out):
        if old.rsplit('-', 1)[0] == key and old.endswith('.webp'):
            os.remove(os.path.join(out, old))
    w = width(src)
    sizes = sorted({min(s, w) for s in (640, 1200, 1800)})
    for s in sizes:
        subprocess.run(['magick', src, '-auto-orient', '-resize', f'{s}x', '-strip', '-quality', '72',
                        '-define', 'webp:method=6', f'{out}/{key}-{s}.webp'], check=True)


if __name__ == '__main__':
    folder = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else 'src/assets/photos'
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(lambda kv: write(os.path.join(folder, kv[1]), out, kv[0]), PHOTOS.items()))
    print(len(PHOTOS), 'photos written to', out)
