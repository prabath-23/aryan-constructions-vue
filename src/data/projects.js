// The client's projects in four categories, each with its own page
// (projects/<id>/). Order, names and photos follow the client's numbered
// folders (Downloads/ARYAN_PROJECTS); tools/import_projects.py writes the
// photos and projectPhotos.json, which lists each project's photos in order.
//
// `name` is a building or business name, shown as the title when there is
// one; otherwise the place is the title. `render` marks 3D design views, which
// are always labelled as such, never passed off as photos.
import photoList from './projectPhotos.json'
import { setAlt } from './photos'

const raw = [
  {
    id: 'residential',
    title: 'Residential',
    lead: 'Independent houses across Chennai, built from the foundation up to the last finish.',
    // Not mannivakkam-1: the home page already shows it as a service photo
    cover: 'selaiyur-joel-1',
    projects: [
      { id: 'mannivakkam', client: 'Mr. Krishnan', place: 'Mannivakkam' },
      { id: 'mapedu', client: 'Mr. Prabhu', place: 'Mapedu' },
      { id: 'nedungundram', client: 'Mrs. Venkatalakshmi', place: 'Nedungundram' },
      { id: 'selaiyur-joel', client: 'Mr. Joel', place: 'Selaiyur' },
      { id: 'tambaram-kannapan', client: 'Mr. Kannapan', place: 'Tambaram' },
    ],
  },
  {
    id: 'apartment',
    title: 'Apartment',
    lead: 'Apartment buildings, built and designed. Design views are marked as 3D designs.',
    cover: 'dks-temple-bay-1',
    projects: [
      { id: 'dks-temple-bay', name: 'DKS Temple Bay', place: 'Mudichur' },
      { id: 'vandalur-kumar', client: 'Mr. Kumar', place: 'Vandalur', render: true },
      { id: 'porur-banu', client: 'Mrs. Banu', place: 'Porur', render: true },
      { id: 'vandalur-k-kumar', client: 'Mr. K. Kumar', place: 'Vandalur' },
    ],
  },
  {
    id: 'interior',
    title: 'Interior',
    lead: 'Kitchens, wardrobes, living rooms, bedrooms and bathrooms, designed and fitted out by our team.',
    cover: 'vandalur-tk-kumar-2',
    projects: [
      { id: 'vandalur-selvi', client: 'Mrs. Selvi', place: 'Vandalur' },
      { id: 'thalambur-pondurai', client: 'Mr. Pondurai', place: 'Thalambur' },
      { id: 'urapakkam-vignesh', client: 'Mr. Vignesh', place: 'Urapakkam' },
      { id: 'selaiyur-prabhu', client: 'Mr. Prabhu', place: 'Selaiyur' },
      { id: 'vandalur-tk-kumar', client: 'Mr. T. K. Kumar', place: 'Vandalur' },
    ],
  },
  {
    id: 'commercial',
    title: 'Commercial',
    lead: 'An office, a spa, a dental clinic and a café, built for businesses around Tambaram.',
    cover: 'tara-spa-2',
    projects: [
      { id: 'dg-groups', name: 'DG Groups', client: 'Mr. Natraj', place: 'Tambaram' },
      { id: 'tara-spa', name: 'Tara Spa', client: 'Mr. Natraj', place: 'East Tambaram' },
      { id: 'bluedent', name: 'Bluedent', client: 'Mr. Madhu', place: 'Selaiyur' },
      { id: 'cafe-king', name: 'Cafe King', client: 'Mr. Kannapan', place: 'West Tambaram' },
    ],
  },
]

export const categories = raw.map((cat, c) => {
  const projects = cat.projects.map((p) => {
    const photos = photoList[p.id]
    const title = p.name || p.place
    const by = [p.client, p.name ? p.place : null].filter(Boolean).join(' · ')
    photos.forEach((ph, i) =>
      setAlt(ph.key, `${title}${p.client ? `, ${p.client}` : ''}: ${p.render ? '3D design view' : 'photo'} ${i + 1} of ${photos.length}`)
    )
    return {
      ...p,
      title,
      by,
      photos,
      // The shape the lightbox reads
      images: photos.map((ph) => ph.key),
      client: by,
      label: cat.title,
      description: p.render ? '3D design views, not photos.' : '',
    }
  })
  return {
    ...cat,
    num: String(c + 1).padStart(2, '0'),
    projects,
    photoCount: projects.reduce((n, p) => n + p.photos.length, 0),
  }
})

export const categoryById = Object.fromEntries(categories.map((c) => [c.id, c]))
