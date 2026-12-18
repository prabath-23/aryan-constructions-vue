<script setup>
import { portfolioIntro } from '../data/content'
import { categories } from '../data/projects'
import { categoryHref } from '../data/page'
import { photo } from '../data/photos'

const cover = (cat) => photo(cat.cover)
</script>

<template>
  <section class="portfolio" id="portfolio">
    <div class="container">
      <div class="head">
        <div>
          <div class="index-rule" v-reveal>
            <span class="num">A-201</span>
            <span class="line"></span>
            <span class="label">Our Portfolio</span>
          </div>
          <h2 class="section-title" v-split>Experience Built Through <em>60+ Projects.</em></h2>
          <p class="body-copy intro" v-reveal>{{ portfolioIntro.paragraph }}</p>
          <ul class="facts" v-reveal>
            <li v-for="f in portfolioIntro.facts" :key="f">{{ f }}</li>
          </ul>
        </div>
      </div>

      <div class="grid">
        <article v-for="cat in categories" :key="cat.id" class="card" v-reveal>
          <a class="trigger" :href="categoryHref(cat.id)" :aria-label="`${cat.title} projects: ${cat.projects.length} projects, ${cat.photoCount} photos`">
            <span class="frame frame-media" v-reveal.clip>
              <span class="rv" v-parallax="0.1">
                <img
                  :src="cover(cat).src"
                  :srcset="cover(cat).srcset"
                  sizes="(min-width: 1000px) 25vw, (min-width: 560px) 50vw, 100vw"
                  :alt="cover(cat).alt"
                  loading="lazy"
                  decoding="async"
                >
              </span>
              <span class="scan" aria-hidden="true"></span>
              <!-- Drawn, not the ↗ character: iPhones show that one as an emoji -->
              <span class="view" aria-hidden="true">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="square"><path d="M3.5 12.5l9-9M5.5 3.5h7v7"/></svg>
              </span>
            </span>

            <span class="meta">
              <span class="meta-main">
                <span class="idx num-display">{{ cat.num }}</span>
                <span class="text">
                  <strong>{{ cat.title }}</strong>
                  <em class="note">{{ cat.projects.length }} projects · {{ cat.photoCount }} photos</em>
                </span>
              </span>
              <span class="go" aria-hidden="true">→</span>
            </span>
          </a>
        </article>
      </div>
    </div>
  </section>
</template>

<style scoped>
.intro { max-width: 52ch; margin: 1.5rem 0 0; }
.facts { display: flex; flex-wrap: wrap; gap: 0.5rem 0; margin-top: 1.5rem; }
.facts li {
  font-family: var(--font-ui);
  font-size: 0.6875rem;
  font-weight: 600;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--gold);
  padding: 0 1.1rem;
  border-left: 1px solid var(--rule);
}
.facts li:first-child { padding-left: 0; border-left: 0; }

.portfolio { padding: var(--section) 0; }

.head {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 2rem;
  flex-wrap: wrap;
  margin-bottom: clamp(2.5rem, 5vw, 4rem);
}


.grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: clamp(1.5rem, 3vw, 2.75rem) clamp(1rem, 2vw, 1.75rem);
}


.trigger {
  display: block;
  width: 100%;
  padding: 0;
  border: 0;
  background: none;
  text-align: left;
}

.frame {
  display: block;
  aspect-ratio: 3 / 4;
  background: var(--ink-1);
  border: 1px solid var(--rule);
}
.rv { display: block; }
.trigger:hover img { scale: 1.07; }

/* Hover: a blueprint grid washes over the image while a scan line sweeps
   down it, like a drawing being checked. */
.scan {
  position: absolute;
  inset: 0;
  z-index: 1;
  pointer-events: none;
  opacity: 0;
  background:
    linear-gradient(to bottom, transparent 30%, rgba(206, 164, 55, 0.22) 49.5%, var(--gold) 50%, transparent 50.5%) 0 -10% / 100% 200% no-repeat,
    linear-gradient(var(--rule) 1px, transparent 1px) 0 0 / 28px 28px,
    linear-gradient(90deg, var(--rule) 1px, transparent 1px) 0 0 / 28px 28px;
  transition: opacity 0.4s var(--ease);
}
.trigger:hover .scan { opacity: 1; animation: scan 1.4s var(--ease-out) forwards; }
@keyframes scan {
  from { background-position: 0 100%, 0 0, 0 0; }
  to { background-position: 0 -10%, 0 0, 0 0; }
}

/* The arrow badge is for touch/keyboard; with the custom cursor the cursor
   itself says "View". */

.view {
  position: absolute;
  right: 1rem; bottom: 1rem;
  width: 2.75rem; height: 2.75rem;
  display: grid;
  place-items: center;
  background: var(--gold-grad);
  color: var(--ink);
  opacity: 0;
  transform: translateY(8px);
  transition: opacity 0.45s var(--ease), transform 0.45s var(--ease);
}
.trigger:hover .view, .trigger:focus-visible .view { opacity: 1; transform: none; }

.meta {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 1rem;
  padding-top: 1rem;
  margin-top: 1rem;
  border-top: 1px solid var(--rule);
  transition: border-color 0.45s var(--ease);
}
.trigger:hover .meta { border-top-color: rgba(206, 164, 55, 0.45); }

.meta-main { display: flex; gap: 0.9rem; }
.idx { font-size: 0.75rem; color: var(--gold); padding-top: 0.2rem; }
.text { display: flex; flex-direction: column; gap: 0.15rem; }
.text strong {
  font-family: var(--font-ui);
  font-weight: 600;
  font-size: 1.15rem;
  letter-spacing: -0.01em;
}
.text em { font-size: 0.8125rem; opacity: 0.9; }

.go {
  color: var(--gold);
  font-size: 1.1rem;
  padding-top: 0.15rem;
  transition: transform 0.45s var(--ease);
}
.trigger:hover .go, .trigger:focus-visible .go { transform: translateX(4px); }

@media (max-width: 1000px) {
  .grid { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 560px) {
  .grid { grid-template-columns: 1fr; }
  .frame { aspect-ratio: 4 / 5; }
}
</style>
