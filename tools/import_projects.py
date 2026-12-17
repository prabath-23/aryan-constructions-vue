#!/usr/bin/env python3
"""Imports the client's project photos (Downloads/ARYAN_PROJECTS, Dec 2026)
for the four project pages: Residential, Apartment, Interior, Commercial.

  python3 tools/import_projects.py "<ARYAN_PROJECTS folder>" [out_dir]

The client numbered the categories, the projects and the photos in their file
names, and the site shows them in that order. Photos with no number (four in
Pondurai) follow the numbered ones, in name order. "4.Mrs.Banu Elevation
OP3_Night" sorts straight after "4".

The photos are already edited, so no grade is applied: each is resized,
lightly sharpened, stripped of all metadata and saved as WebP at 640 and 1200
wide (never wider than the file). It also writes src/data/projectPhotos.json:
for each project, its photo keys in order with their width and height, which
the project pages use to lay out each photo whole, without cropping.
"""
import glob, json, os, re, subprocess, sys

# (category folder, project folder, site id). Names shown on the site are in
# src/data/projects.js.
PROJECTS = [
    ('1. RESIDENTIAL', '1. Mr. KRISHNAN_ MANNIVAKKAM', 'mannivakkam'),
    ('1. RESIDENTIAL', '2. Mr. PRABHU- MAPEDU', 'mapedu'),
    ('1. RESIDENTIAL', '3. Mrs. VENKATALAKSHMI_NEDUGUNDRAM', 'nedungundram'),
    ('1. RESIDENTIAL', '4. Mr. JOEL_ SELIYUR', 'selaiyur-joel'),
    ('1. RESIDENTIAL', '5. Mr. KANNAPAN_TAMBARAM', 'tambaram-kannapan'),
    ('2. APARTMENT', '1. DKS TEMPLE BAY, MUDICHUR', 'dks-temple-bay'),
    ('2. APARTMENT', '2. Mr.KUMAR_ VANDALUR', 'vandalur-kumar'),
    ('2. APARTMENT', '3. Mrs. BANU_PORUR', 'porur-banu'),
    ('2. APARTMENT', '5. K KUMAR_ VANDALUR', 'vandalur-k-kumar'),
    ('3. INTERIOR', '1. Mrs. Selvi_VANDALUR', 'vandalur-selvi'),
    ('3. INTERIOR', '2_ Mr.PONDURAI_THALAMBUR', 'thalambur-pondurai'),
    ('3. INTERIOR', '3. Mr. VIGNESH_URAPAKKAM', 'urapakkam-vignesh'),
    ('3. INTERIOR', '4. Mr. PRABHU_ SELAIYUR', 'selaiyur-prabhu'),
    ('3. INTERIOR', '5. Mr. TK KUMAR_VANDALUR', 'vandalur-tk-kumar'),
    ('4. COMMERCIAL', '1. DG GROUPS. Mr. Natraj_ Tambaram', 'dg-groups'),
    ('4. COMMERCIAL', '2. TARA SPA, Mr. Natraj_ East Tambaram', 'tara-spa'),
    ('4. COMMERCIAL', '3. BLUEDENT. Mr. Madhu_Seliyur', 'bluedent'),
    ('4. COMMERCIAL', '4. CAFE KING_ Mr. Kannapan_West Tambaram', 'cafe-king'),
]
WIDTHS = (640, 1200)


def order(path):
    """Numbered files first, by number; then the rest by name."""
    name = os.path.basename(path)
    m = re.match(r'(\d+)', name)
    return (0, int(m.group(1)), len(name), name) if m else (1, 0, 0, name)


def size(path):
    out = subprocess.run(['magick', 'identify', '-format', '%w %h', path],
                         capture_output=True, text=True, check=True).stdout
    return tuple(int(v) for v in out.split())


def main():
    src = sys.argv[1]
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(root, 'src/assets/projects')
    os.makedirs(out, exist_ok=True)
    for old in glob.glob(os.path.join(out, '*.webp')):
        os.remove(old)

    manifest = {}
    for cat, folder, pid in PROJECTS:
        files = sorted(glob.glob(os.path.join(src, cat, folder, '*.png')), key=order)
        if not files:
            sys.exit(f'No photos in {cat}/{folder}')
        manifest[pid] = []
        for n, f in enumerate(files, 1):
            key = f'{pid}-{n}'
            w, h = size(f)
            for width in WIDTHS:
                width = min(width, w)
                subprocess.run([
                    'magick', f, '-strip', '-colorspace', 'sRGB',
                    '-filter', 'Lanczos', '-resize', f'{width}x',
                    '-unsharp', '0x0.6+0.5+0.008',
                    '-quality', '84', '-define', 'webp:method=6',
                    os.path.join(out, f'{key}-{width}.webp'),
                ], check=True)
            manifest[pid].append({'key': key, 'w': w, 'h': h})
            print(key, '<-', os.path.relpath(f, src))

    with open(os.path.join(root, 'src/data/projectPhotos.json'), 'w') as fh:
        json.dump(manifest, fh, indent=1)
        fh.write('\n')


if __name__ == '__main__':
    main()
