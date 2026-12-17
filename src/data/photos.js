// Aryan's own photos, self-hosted as WebP with all metadata stripped:
//   assets/photos    the home page's own photos (tools/import_*_photos.py)
//   assets/projects  the project pages (tools/import_projects.py); their alt
//                    text is set from the project data in projects.js
// Only URLs are imported here, so a page downloads just the photos it shows.
const files = import.meta.glob(['../assets/photos/*.webp', '../assets/projects/*.webp'], { eager: true, import: 'default' })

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

export function setAlt(key, text) {
  alts[key] = text
}
