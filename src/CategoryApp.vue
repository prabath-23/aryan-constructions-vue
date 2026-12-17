<script setup>
import { onMounted } from 'vue'
import TheHeader from './components/TheHeader.vue'
import TheFooter from './components/TheFooter.vue'
import Lightbox from './components/Lightbox.vue'
import WhatsAppButton from './components/WhatsAppButton.vue'
import BlueprintGrid from './components/BlueprintGrid.vue'
import { categories, categoryById } from './data/projects'
import { pageCategory, categoryHref, toHome } from './data/page'
import { photo } from './data/photos'
import { useLightbox } from './composables/useLightbox'
import { runMotion } from './motion'
import { finishLoader } from './motion/loader'

// One project page per category (projects/<id>/index.html). Projects and
// their photos keep the client's own numbered order.
const cat = categoryById[pageCategory]
const next = categories[(categories.indexOf(cat) + 1) % categories.length]
const { open } = useLightbox()
const pad = (n) => String(n).padStart(2, '0')

onMounted(() => {
  runMotion()
  finishLoader()
})
</script>

<template>
  <div id="top">
    <BlueprintGrid />
    <TheHeader />
    <main class="page">
      <section class="intro container">
        <a class="back" :href="toHome('#portfolio')"><span class="arrow">←</span> All projects</a>
        <div class="index-rule" v-reveal>
          <span class="num">A-201 · {{ cat.num }}</span>
          <span class="line"></span>
          <span class="label">Our Portfolio</span>
        </div>
        <h1 class="section-title" v-split>{{ cat.title }} <em>Projects.</em></h1>
        <p class="body-copy lead" v-reveal>{{ cat.lead }}</p>

        <nav class="tabs" aria-label="Project categories" v-reveal>
          <a
            v-for="c in categories"
            :key="c.id"
            :href="categoryHref(c.id)"
            :class="['tab', { active: c.id === cat.id }]"
            :aria-current="c.id === cat.id ? 'page' : undefined"
          >{{ c.title }}<sup>{{ c.projects.length }}</sup></a>
        </nav>
      </section>

      <section v-for="(p, n) in cat.projects" :id="p.id" :key="p.id" class="project container">
        <header class="p-head" v-reveal>
          <span class="idx num-display">{{ pad(n + 1) }}</span>
          <div class="p-text">
            <h2>{{ p.title }}</h2>
            <p v-if="p.by">{{ p.by }}</p>
          </div>
          <div class="p-side">
            <span v-if="p.render" class="tag">3D design views</span>
            <span class="p-count">{{ pad(p.photos.length) }} {{ p.render ? 'views' : 'photos' }}</span>
          </div>
        </header>

        <div class="gallery">
          <button
            v-for="(ph, k) in p.photos"
            :key="ph.key"
            class="tile"
            :style="{ '--ar': (ph.w / ph.h).toFixed(4) }"
            :aria-label="`Open ${photo(ph.key).alt}`"
            @click="open(p, k)"
          >
            <img
              :src="photo(ph.key).src"
              :srcset="photo(ph.key).srcset"
              sizes="(min-width: 900px) 34vw, (min-width: 560px) 45vw, 60vw"
              :alt="photo(ph.key).alt"
              :width="ph.w"
              :height="ph.h"
              loading="lazy"
              decoding="async"
            >
            <span class="no num-display" aria-hidden="true">{{ pad(k + 1) }}</span>
          </button>
        </div>
      </section>

      <section class="next container" v-reveal>
        <a :href="categoryHref(next.id)" class="next-link">
          <span class="label">Next · {{ next.num }}</span>
          <strong>{{ next.title }} <span class="arrow">→</span></strong>
        </a>
        <a :href="toHome('#contact')" class="btn btn-gold">
          <span>Start a similar project</span><span class="arrow">→</span>
        </a>
      </section>
    </main>
    <TheFooter />
    <WhatsAppButton />
    <Lightbox />
  </div>
</template>

<style scoped>
.page { padding-bottom: var(--section); }

.intro { padding-top: clamp(8rem, 14vw, 11rem); }
.back {
  display: inline-flex;
  gap: 0.5rem;
  margin-bottom: 2rem;
  font-size: 0.6875rem;
  font-weight: 600;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--bone-70);
  transition: color 0.3s var(--ease);
}
.back:hover { color: var(--gold); }
.back .arrow { transition: transform 0.3s var(--ease); }
.back:hover .arrow { transform: translateX(-3px); }

.intro h1 { margin: 0; }
.lead { max-width: 52ch; margin: 1.5rem 0 0; }

.tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem 1.75rem;
  margin-top: clamp(2rem, 4vw, 3rem);
  padding-bottom: 1rem;
  border-bottom: 1px solid var(--rule);
}
.tab {
  position: relative;
  padding-bottom: 0.5rem;
  font-size: 0.75rem;
  font-weight: 500;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--bone-45);
  white-space: nowrap;
  transition: color 0.35s var(--ease);
}
.tab sup { font-size: 0.6em; margin-left: 0.35em; font-variant-numeric: tabular-nums; }
.tab::after {
  content: "";
  position: absolute;
  left: 0; bottom: 0;
  width: 100%; height: 1px;
  background: var(--gold-grad);
  transform: scaleX(0);
  transform-origin: right;
  transition: transform 0.45s var(--ease);
}
.tab:hover { color: var(--bone-70); }
.tab.active { color: var(--bone); }
.tab.active::after { transform: scaleX(1); transform-origin: left; }

.project { padding-top: clamp(3.5rem, 7vw, 6rem); scroll-margin-top: 5rem; }

.p-head {
  display: flex;
  align-items: flex-end;
  gap: 1.1rem;
  padding-bottom: 1.25rem;
  margin-bottom: 1.25rem;
  border-bottom: 1px solid var(--rule);
}
.idx { align-self: flex-start; font-size: 0.8125rem; color: var(--gold); padding-top: 0.75rem; }
.p-text { flex: 1; min-width: 0; }
.p-text h2 {
  margin: 0;
  font-family: var(--font-head);
  font-weight: 600;
  font-size: clamp(1.6rem, 3.2vw, 2.4rem);
  letter-spacing: -0.02em;
  line-height: 1.1;
}
.p-text p { margin: 0.4rem 0 0; font-size: 0.875rem; color: var(--bone-45); letter-spacing: 0.02em; }
.p-side { display: flex; flex-direction: column; align-items: flex-end; gap: 0.5rem; padding-bottom: 0.35rem; }
.p-count {
  font-size: 0.625rem;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: var(--bone-45);
  white-space: nowrap;
}
.tag {
  font-size: 0.5625rem;
  font-weight: 600;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: var(--gold);
  border: 1px solid rgba(206, 164, 55, 0.4);
  padding: 0.35rem 0.6rem;
  white-space: nowrap;
}

/* Justified rows: every photo is shown whole, in the client's order. Each
   grows in proportion to its width-to-height ratio, so a row shares one
   height and fills the line. The last row keeps its natural size. */
.gallery {
  --row: 17rem;
  display: flex;
  flex-wrap: wrap;
  align-items: flex-start;
  gap: clamp(0.5rem, 1vw, 0.85rem);
}
.gallery::after { content: ""; flex-grow: 1000000; }
.tile {
  position: relative;
  flex: calc(var(--ar) * 1000) 1 calc(var(--ar) * var(--row));
  aspect-ratio: var(--ar);
  padding: 0;
  border: 1px solid var(--rule);
  background: var(--ink-1);
  overflow: hidden;
  cursor: zoom-in;
}
.tile img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: scale 0.9s var(--ease-out), opacity 0.4s var(--ease);
}
.tile:hover img { scale: 1.04; }
.no {
  position: absolute;
  left: 0.6rem; bottom: 0.6rem;
  padding: 0.2rem 0.45rem;
  font-size: 0.625rem;
  color: var(--bone-70);
  background: rgba(8, 8, 7, 0.65);
  opacity: 0;
  transition: opacity 0.35s var(--ease);
}
.tile:hover .no, .tile:focus-visible .no { opacity: 1; }
.tile:focus-visible { outline: 1px solid var(--gold); outline-offset: 2px; }

.next {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 2rem;
  flex-wrap: wrap;
  margin-top: clamp(4rem, 8vw, 7rem);
  padding-top: 2rem;
  border-top: 1px solid var(--rule);
}
.next-link { display: flex; flex-direction: column; gap: 0.6rem; }
.next-link strong {
  font-family: var(--font-head);
  font-weight: 600;
  font-size: clamp(2rem, 5vw, 3.5rem);
  letter-spacing: -0.03em;
  line-height: 1;
  transition: color 0.35s var(--ease);
}
.next-link .arrow { display: inline-block; color: var(--gold); transition: transform 0.35s var(--ease); }
.next-link:hover strong { color: var(--gold); }
.next-link:hover .arrow { transform: translateX(6px); }

@media (max-width: 900px) {
  .gallery { --row: 12rem; }
}
@media (max-width: 560px) {
  .gallery { --row: 8.5rem; }
  .p-head { flex-wrap: wrap; align-items: flex-start; }
  .p-side { flex-direction: row-reverse; align-items: center; width: 100%; justify-content: flex-end; padding-left: 2rem; }
  .idx { padding: 0.5rem 0 0; }
  .no { display: none; }
}
</style>
