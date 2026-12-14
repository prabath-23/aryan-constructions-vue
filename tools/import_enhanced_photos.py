#!/usr/bin/env python3
"""Imports the client's enhanced photo set (Downloads/ARYAN, Dec 2026) into the
site, each into the slot its older version held.

  python3 tools/import_enhanced_photos.py "<ARYAN folder>" [out_dir]

These are already edited, so no grade is applied: each is only resized,
stripped of all metadata and saved as WebP (640, 1200 and up to 1800 wide,
never wider than the file). Slots not listed here keep the photo written by
process_client_photos.py.
"""
import os, subprocess, sys

# site key: file in the ARYAN folder
PHOTOS = {
    'about': 'file_00000000c1f0821188538a9f1ddcc465.png',
    # Nedungundram, Mrs. Venkata Lakshmi
    'nedungundram-1': 'file_000000001f188211a2b720c07ac22c28.png',
    'nedungundram-3': 'file_000000005708821198aaf9573e5e7d92.png',
    'nedungundram-4': 'file_00000000d5588211b8a352bf81f36b5c.png',
    'nedungundram-5': 'file_0000000020fc82119cbcae4decfa1c44.png',
    'nedungundram-6': 'file_00000000c0f0821196430099c96f7ba9.png',
    'nedungundram-7': 'file_0000000057fc821196e23de34a46f0a1.png',
    'nedungundram-8': 'file_000000008154821183e61fedc6b16d64.png',
    # Mapedu, Mr. Prabhu
    'mapedu-1': 'file_000000000e3882118cc539b37a9d21e9.png',
    'mapedu-7': 'file_00000000b95c821199c730c2e14c58a3.png',
    'mapedu-2': 'file_00000000f804821198e3a60ec093868d.png',
    'mapedu-5': 'file_0000000029048211a5cd944bb8f628b3.png',
    'mapedu-6': 'file_000000006d64821197b24e9de14e00ce.png',
    # Vandalur, Mrs. Selvi
    'selvi-1': 'file_0000000070c482118e09f6474aee5e39.png',
    'selvi-3': 'file_0000000057e48211a74ff3a15b9d7377.png',
    'selvi-4': 'file_00000000de7882119a42a1f76d9f95f7.png',
    'selvi-5': 'file_00000000b4dc8211ad0981dd1c0a5db3.png',
    'selvi-7': 'file_00000000dfe88211b04f0eaf59e27a3e.png',
    'selvi-8': 'file_000000000a4882118450d4e7750b175a.png',
    # Mudichur, Mr. Ramesh
    'mudichur-1': 'file_0000000070e482119c78f3b5a021f765.png',
    'mudichur-2': 'file_00000000be7082119f66f831ca50d87b.png',
    # Thalambur, Mr. Pondhuran
    'thalambur-1': 'file_0000000064e88211b3614ec91612d503.png',
    'thalambur-2': 'file_00000000aba08211a2e30e45b59ff0f5.png',
    'thalambur-3': 'file_00000000f6b082118503ef5a9d6f4bdb.png',
    'thalambur-4': 'file_000000009cc482119c7f6900f655ef1e.png',
    'thalambur-5': 'file_00000000486c8211bfa8599e64dacb88.png',
    'thalambur-6': 'file_0000000098388211b3113549f2d2f64c.png',
    'thalambur-7': '4a69a084a41e101e149e2010cf954512c63b02908ff2074f4164e3d4530d3f84.png',
    # Selaiyur, Mr. Joel
    'selaiyur-1': 'file_000000006e608211a0756f7c66800367.png',
    'selaiyur-2': 'file_0000000068ec821195885b819006269c.png',
    # Vandalur, Mr. Jabamani
    'jabamani-1': 'file_000000000468821188a665445348228a.png',
    'jabamani-2': 'file_00000000e8a08211b9f975824f7991bc.png',
    'jabamani-3': 'file_000000008cd88211aa078d6454088276.png',
    'jabamani-4': 'file_00000000e82882118ae4621cf455e2cd.png',
    'jabamani-5': 'file_000000002d0482118376e4a8462d0c4d.png',
    'jabamani-6': 'file_000000007d508211a4ed8ad018927286.png',
    # Porur, Mr. Sathish: one design as 3D views by day, at dusk, at night
    'porur-1': '1_20261114_151312_0000.png',
    'porur-2': '2_20261114_151313_0001.png',
    'porur-3': '3_20261114_151313_0002.png',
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
