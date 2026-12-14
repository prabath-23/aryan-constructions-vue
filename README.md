# Aryan Constructions — Vue 3 site

Vue 3 + Vite rebuild of the marketing site. Component-based, content driven by
`src/data/content.js` so copy/services/projects/testimonials can be swapped
for a CMS or API later without touching templates.

## Develop

```bash
npm install
npm run dev
```

## Build for deployment (Hostinger or any static host)

```bash
npm run build
```

This produces a `dist/` folder — upload **the contents of `dist/`** (not the
project source) to your host's public/www root. `npm run preview` serves that
build locally if you want to sanity-check it first.

> Note: unlike a plain HTML/CSS/JS static site, this is a Vue single-page app,
> so it needs this build step before every deploy — there's no "just upload
> the files" version. If you'd rather skip Node/npm entirely on your host,
> the build step still runs on your machine (or in CI); only the compiled
> `dist/` output needs to reach Hostinger.

## Deploy to GitHub Pages

`main` holds the source. The `gh-pages` branch holds only the built site. The
build uses relative paths (`base: './'` in `vite.config.js`), so it works on a
project URL, a custom domain or Hostinger. It is served at demo.prabath.in:
`public/CNAME` holds that domain and is copied into every build, because the
deploy below replaces the whole branch and GitHub would drop the domain
without it. To publish a new version:

```bash
npm run build
cd dist
touch .nojekyll
git init -b gh-pages
git add -A
git commit -m "Deploy"
git push -f https://github.com/prabath-23/aryan-constructions-vue.git gh-pages
rm -rf .git
```

## Logo and loading screen

`src/assets/logo-mark.svg` (and the favicon copy in `public/`) is traced from the
client's artwork: five brush strokes and four window panes, each its own shape.

The loading screen is inlined in `index.html` so it paints before any JS or CSS
arrives, and `src/motion/loader.js` lifts it once the app is ready, about 1.35s
in. It draws the strokes in, then lights the window. It shows on the first visit
in a tab only and is skipped for reduced motion. **To replay it, add `?intro` to
the URL.**

## Credit

The footer ends with "Designed and developed by" and the 7°N logo
(`src/assets/7on-logo.svg`, copied from the 7on-agency repo), linking to https://7on.in.

Contact details are real (from the Google listing).

**Copy and layout.** The copy and section order come from the client's content
document (Nov 2026): established 2019, 60+ projects, founder Er. Manikandan M.
(B.E. Civil, CMDA-registered, 12+ years), six services, team structure, vision,
mission and five core values. The document's mockup images set each section's
layout and headline. All of it lives in `src/data/content.js`. Visible text uses
no em or en dashes; use a comma, colon, full stop or "to" instead.

Section order: Hero, Who We Are, Our Story (vision, mission, founder), Team,
Portfolio, Services, Why Aryan (core values), Reviews, Contact.

## Design system

**Concept:** the site reads like an active construction document set — a
drawing sheet, not a lifestyle brochure. This was a deliberate pivot away
from the "premium dark editorial agency" template look (warm serif italics,
gold-on-black, `01 —— Label` eyebrows) that a lot of sites in this space have
converged on. Concretely:

- **Sheet-code title blocks** instead of decorative eyebrows — `.index-rule`
  renders a bordered code (`A-101`, `A-201`, `G-001`) rather than a plain
  number. The codes follow real AIA drawing-set numbering (A-1xx plans,
  A-2xx elevations, A-3xx sections, A-4xx details), so Portfolio is
  genuinely tagged as an elevations sheet, Process as a sections sheet, etc.
  — not arbitrary, in case a construction-literate visitor notices.
- **The logo's colours, and only those.** Sampled from the artwork: bronze
  `--gold-start #BF7B25`, gold `--gold-end #CEA437` (also `--gold` and `--mark`),
  window `--gold-deep #B8892E`. `--gold-grad` matches the logo's gradient, which
  reaches full gold just past halfway.
- **Crop/registration marks** (`.crop` utility) on full-bleed panels like the
  hero — corner brackets like a printer's crop mark or a surveyor's
  benchmark.

**Type:** **Cinzel**, the client's brand face, is used only for the logo
wordmark (header, footer and loader; `--font-logo`). The client asked for
it on the logo alone. Titles (`h1`, `h2`, the founder's name, Vision and
Mission) are **Inter Tight** 600 with tight tracking, the client asked for
something like Helvetica Neue (Inter Tight looks the same on Android and
Windows, where Helvetica Neue isn't installed). Gold emphasis inside them
(`<em>`) is the same face at 400. Everything else is Libre Franklin, a revival of Franklin Gothic: 600 for card titles, 400 for
copy. Labels and buttons are uppercase with open tracking (0.12 to 0.16em).
Swap a family in one place: the `--font-*` tokens at the top of
`src/style.css` plus the Google Fonts link in `index.html` (the loader in
`index.html` names Cinzel too).

Four levels of warm black, hairline rules instead of boxes, a film-grain
overlay at 3.5% opacity (flat black reads cheap on large screens).

Reusable primitives: `.index-rule` (the sheet-code marker), `.display`,
`.section-title`, `.lede`, `.body-copy`, `.label`, `.btn`, `.link`, `.glyph`
(the logo's 2×2 window, reused as a bullet), `.crop` (corner registration
marks).

## Motion

### Signature moments
- **Hero — the drawing builds itself.** `HeroBuilding.vue` is a perspective
  drawing modelled on the building in the client's home-page mockup: floors
  with overhanging slabs, glass balustrades, a fin panel, a set-back top floor,
  a tower crane and trees. The building is described in metres and projected
  through a small camera in the component, so changing a dimension keeps the
  perspective right. It draws on load, stroke by stroke (grid → slabs → glazing
  → crane and trees → dimensions), then the windows flicker on. A static copy
  is exported as `aryan-hero-building.svg` alongside the project. Pure CSS
  (`stroke-dashoffset` on `pathLength="1"` paths), so it starts at first
  paint with no JS chunk to wait for. Its layers shift at different depths
  with the pointer, and it sinks back as you scroll away.
- **Removed:** the magnetic pull on buttons, text that scrambled through random
  characters, 3D tilt on photos, the coordinate cursor and the CAD status bar.
  Button hovers are now a quiet colour change and a 3px arrow nudge.
- **No handwriting or hand-drawn marks** (client's call: fully professional).
  Captions and credits ("Built for Mrs. Selvi", photo captions) use `.note`:
  small Franklin in gold.
- **Reviews** are real Google reviews quoted word for word, with initials,
  stars and the rating. Never paraphrase or invent one.
- **Our Story** is built around Mani: his office photo, cropped by
  the client to cut the desk away (1220 x 1088, shown whole in a frame of that shape), beside his
  name, credentials and bio, with Vision and Mission in a row underneath.
  `founder.photo` in `content.js`; null shows his initials.

### How it's wired
- `src/motion/index.js` — the registry. Components call
  `registerMotion(setup)` in `onMounted`; `App.vue` calls `runMotion()`, which
  lazy-loads GSAP, ScrollTrigger and Lenis (separate chunks, off the critical
  path) and runs every setup **in DOM order** so pinned sections measure
  correctly. Call `refreshMotion()` after anything changes page height above a
  pinned section (the portfolio filter already does).
- `src/motion/ticker.js` — one shared rAF loop (scroll position + velocity)
  for parallax, the marquee and the grid.
- **Every animated element's default CSS is its finished state.** If
  JavaScript fails or the visitor prefers reduced motion, the page is complete
  — the build sequence shows the finished, handed-over building; nothing is
  left invisible. Reduced motion also skips Lenis and zeroes animation delays.
- Overlays (mobile menu, lightbox) must call `lockScroll()` — Lenis scrolls
  programmatically, so `overflow: hidden` on `<body>` alone won't stop it.

### Gotchas found while building this
- **Don't use `:global(.x) .y` in scoped styles.** Vue collapses it to just
  `.x`, discarding everything after — that silently applied the process
  section's pinned-layout rules (padding, `position: absolute`, even
  `display: none`) to `<html>`. Write `.x .y`: Vue only scopes the last
  compound selector, so `.motion-on .pin` compiles to exactly what you want.
- **`scroll-behavior: smooth` must be off while Lenis runs**, not just during
  its animations (Lenis 1.3 only adds `.lenis-smooth` mid-animation).
  Otherwise programmatic scrolls — ScrollTrigger's own measurements included —
  get browser-animated on top of Lenis.
- **Never put `clip-path` on an element an IntersectionObserver watches** — it
  zeroes the intersection ratio and the element never reveals. Frames use
  frame (observed) → `.rv` (clipped) → `img`.

Older directives: `v-reveal` (fade + rise), `v-reveal.stagger` and
`v-reveal.clip`. The header nav
has a single indicator that slides between links as the active section
changes.

One gotcha worth knowing if you extend `v-reveal`: don't combine it with a
*reactive* `:class` binding on the same element (e.g. a v-for index used for
conditional sizing). Vue reassigns `className` wholesale whenever that
binding's value could have changed, which wipes the `is-visible` class the
directive adds outside Vue's own bookkeeping — this is exactly what the
portfolio filter used to trigger. The directive now has an `updated` hook
that restores it via a `data-revealed` marker, so this class of bug is
already handled — but it's why that hook exists, in case you're debugging
something that looks similar elsewhere.

## Artwork

Photography is **Aryan's own site photos**. Most slots now use the client's
enhanced set (Downloads/ARYAN, Dec 2026), imported into the slot its older
version held by `tools/import_enhanced_photos.py` (resize and strip only, no
grade; the filename to slot map is in the script). Porur (Mr. Bhanu) keeps its
earlier three 3D views: one three-floor building and its two front designs. The few slots that set has no
version of still come from the original WhatsApp photos, below.

The six Services cards and the Why Aryan panel use the client's own work
photos (Downloads/ARYAN2, Dec 2026): a key handover, slab reinforcement, a
finished house at night, a carved main door, a storey going up, a foundation
set-out and an engineer on a roof slab (Why). None appears anywhere else on the site.
`tools/import_service_photos.py` maps them, gives them a light finishing
grade and sharpening, and cuts the Why photo to its 4:3 frame. The Turnkey photo came only as a small
copy, so it was upscaled with Real-ESRGAN (realesrgan-x4plus) to 3840 wide
and is served up to 4K; the steps are in the script.

The originals were sent by Mani on WhatsApp. About 40
of the 185 were selected and edited by `tools/process_client_photos.py`:
framing and tone only, nothing in a building is painted out. To change the
selection, edit the list in that script, run it against the WhatsApp export
folder, then add alt text in `src/data/photos.js` and list the photo on its
project in `src/data/content.js`.

- All metadata is stripped. The iPhone originals carry GPS, which on a house
  photo is a client's home address. Never publish the originals.
- Porur is 3D renders, not a finished building. The card, filter and gallery
  all say so. Keep it that way.
- Photos with housewarming boards are cropped to remove family names.
- Daylight photos get one shared grade (`grade()` in the script): bright
  whites roll off instead of glaring on the dark page, mid-tones get depth,
  colour is lifted and warmed a little, with a soft vignette. Night shots and
  3D renders skip it. Feature slots (About, Why, Services, card covers) use
  the most striking shot from each project, cropped tight to the
  architecture: low angles against the sky, staircases, the marble wall.
- Reviews are short excerpts of real Google reviews. One review on the listing
  is about a different company ("Arani Construction", Vancouver): do not use it.

## Project structure

- `src/data/content.js` — all site copy, stats, services, projects,
  testimonials, process steps, contact details. Edit this file to update
  content without touching any component.
- `src/components/` — one component per section.
- `src/motion/` — motion registry, shared ticker, shared IntersectionObserver
  helper, environment flags, lazy GSAP loader.
- `src/composables/` — `useLightbox` (shared modal state), `useScrollSpy`
  (header active-link + progress).
- `src/directives/` — `v-reveal`, `v-split`, `v-parallax`.
- `src/assets/` — placeholder SVG imagery and the logo mark. Swap these for
  real photography/logo files (same filenames, or update the references in
  `content.js` / components).

## Still needs real client input

Search the codebase for `[PLACEHOLDER]` and `// TODO` — every instance marks
copy, numbers, contact details, or the contact form's backend wiring that
needs real content before launch.
