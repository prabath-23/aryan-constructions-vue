// Aryan's own site photos, selected and edited by tools/process_client_photos.py
// (framing and tone only, all metadata stripped). Self-hosted as WebP. To add a
// photo: add it to that script, run it, then give it alt text here.
const files = import.meta.glob('../assets/photos/*.webp', { eager: true, import: 'default' })

const index = {}
for (const [path, url] of Object.entries(files)) {
  const [, key, width] = path.match(/([^/]+)-(\d+)\.webp$/)
  ;(index[key] ||= []).push({ w: Number(width), url })
}
Object.values(index).forEach((list) => list.sort((a, b) => a.w - b.w))

const alts = {
  about: 'Double-height living room and kitchen seen from a glass staircase with a gold-finish rail',
  why: 'Aryan engineer on a roof slab ready for concrete, with hills behind',
  founder: 'Er. Manikandan M. at his desk in the Aryan Constructions & Interiors by Aryan Global Pvt. Ltd. office',
  // Aryan's own work photos (tools/import_service_photos.py), seen nowhere else on the site
  'service-turnkey': 'Aryan handing over the keys to a family at the garlanded door of their new home',
  'service-construction': 'Aryan crew tying the reinforcement for a roof slab',
  'service-architecture': 'A house designed and built by Aryan, lit up at night',
  'service-interiors': 'Carved teak main door opening onto a bright hall',
  'service-renovation': 'A new floor going up on an existing house, in scaffolding',
  'service-consultation': 'Aryan engineer overseeing the foundation set-out on a new site',

  'nedungundram-1': 'House front with geometric cladding and a jali screen',
  'nedungundram-3': 'White modular kitchen with an island counter',
  'nedungundram-4': 'Double-height marble feature wall with a ring chandelier',
  'nedungundram-5': 'Floating staircase with glass and gold-finish railing',
  'nedungundram-6': 'Bedroom with a backlit circular mirror unit',
  'nedungundram-7': 'Carved wooden pooja room doors',
  'nedungundram-8': 'Carved wooden main door with a sunburst pattern',

  'mapedu-1': 'White corner house with curved balconies, seen from the corner',
  'mapedu-7': 'The same house from the front, with its crescent screen and curved balconies',
  'mapedu-2': 'Staircase with timber rail and jali windows',
  'mapedu-3': 'Open living room and kitchen with a staircase behind',
  'mapedu-4': 'Living room with polished grey floor',
  'mapedu-5': 'Covered terrace sit-out with a round skylight',
  'mapedu-6': 'Stairwell seen from the top floor',

  'selvi-1': 'Green modular kitchen framed by a wooden partition',
  'selvi-2': 'Living room with a wooden false ceiling and staircase',
  'selvi-3': 'Wooden unit with carved panels beside the staircase',
  'selvi-4': 'Floating glass staircase beside the kitchen',
  'selvi-5': 'Window seat set into a wardrobe wall',
  'selvi-6': 'Bathroom with black and white marble walls',
  'selvi-7': 'Balcony with a stone-clad wall',
  'selvi-8': 'Floating staircase with step lights beside a carved wooden unit',

  'mudichur-1': 'Two-floor house with a glass balcony and a screen panel, beside a coconut palm',
  'mudichur-2': 'The same house from the front, with its wood-finish gate',

  'thalambur-1': 'Living room with a chandelier and a kitchen behind a wooden frame',
  'thalambur-2': 'Glass-front modular kitchen with a white counter',
  'thalambur-3': 'Kitchen seen through a wooden partition',
  'thalambur-4': 'Wardrobe wall built around a window seat',
  'thalambur-5': 'Bedroom wardrobe with arched blue panels',
  'thalambur-6': 'Bathroom with grey stone walls',
  'thalambur-7': 'Galley kitchen with full-height glass cabinets',

  'selaiyur-1': 'Corner house with wood cladding and vertical fins',
  'selaiyur-2': 'The same house lit up at night',

  'jabamani-1': 'Two-floor house lit up with coloured lights at night',
  'jabamani-2': 'Floating timber staircase in the living room',
  'jabamani-3': 'Kitchen with a patterned tile backsplash',
  'jabamani-4': 'Carved wooden main door',
  'jabamani-5': 'Stairwell with a red jali wall and skylight',
  'jabamani-6': 'Living room with a cove-lit ceiling and a floating staircase beyond',

  'porur-1': '3D design view of a three-floor white building with wood accents',
  'porur-2': '3D design view of the same building from the front',
  'porur-3': '3D design view of the second front design, with stone cladding',
}

export function photo(key) {
  const list = index[key]
  const main = list.find((f) => f.w >= 1200) || list[list.length - 1]
  return {
    src: main.url,
    srcset: list.map((f) => `${f.url} ${f.w}w`).join(', '),
    alt: alts[key] || '',
  }
}
