// Which page this is. The home page is the site root; each project page is
// projects/<category>/index.html, which mounts with data-category set. Links
// to home page sections go through toHome(), so the shared header, footer and
// lightbox work on both.
const app = document.getElementById('app')

export const pageCategory = app?.dataset.category || null
export const onHome = !pageCategory
export const homeHref = onHome ? '#top' : '../../'
export const toHome = (hash) => (onHome ? hash : `../../${hash}`)
export const categoryHref = (id) => (onHome ? `projects/${id}/` : `../${id}/`)
