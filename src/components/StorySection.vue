<script setup>
import LineIcon from './LineIcon.vue'
import { founder, story } from '../data/content'
import { photo } from '../data/photos'

const pic = founder.photo ? photo(founder.photo) : null
</script>

<template>
  <section class="story" id="story">
    <div class="container">
      <div class="index-rule" v-reveal>
        <span class="num">A-002</span>
        <span class="line"></span>
        <span class="label">About Us</span>
      </div>
      <h2 class="section-title" v-split>Our Story. <em>Our Vision.</em></h2>

      <!-- The founder: his photo on the left, who he is on the right -->
      <div class="founder">
        <figure class="photo" v-reveal>
          <div class="frame">
            <img
              v-if="pic"
              :src="pic.src"
              :srcset="pic.srcset"
              sizes="(min-width: 900px) 40vw, 100vw"
              :alt="pic.alt"
              loading="lazy"
              decoding="async"
              width="1220"
              height="1088"
            >
            <span v-else class="monogram" aria-hidden="true">{{ founder.initials }}</span>
          </div>
          <figcaption class="note">{{ founder.caption }}</figcaption>
        </figure>

        <div class="about" v-reveal>
          <p class="label">Our Founder</p>
          <h3 class="name">{{ founder.name }}</h3>
          <p class="role">{{ founder.role }}</p>
          <ul class="creds">
            <li v-for="c in founder.credentials" :key="c">{{ c }}</li>
          </ul>
          <div class="bio">
            <p v-for="(para, i) in founder.bio" :key="i" class="body-copy">{{ para }}</p>
          </div>

          <ul class="facts">
            <li v-for="f in story.facts" :key="f.label">
              <LineIcon :name="f.icon" />
              <span><strong>{{ f.value }}</strong>{{ f.label }}</span>
            </li>
          </ul>
        </div>
      </div>

      <div class="vm-row">
        <div class="vm" v-reveal>
          <span class="icon-box"><LineIcon name="binoculars" /></span>
          <div>
            <h3>Our <em>Vision</em></h3>
            <p class="body-copy">{{ story.vision }}</p>
          </div>
        </div>
        <div class="vm" v-reveal>
          <span class="icon-box"><LineIcon name="target" /></span>
          <div>
            <h3>Our <em>Mission</em></h3>
            <p class="body-copy">{{ story.mission }}</p>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.story {
  padding: var(--section) 0;
  background: var(--ink-1);
  border-top: 1px solid var(--rule);
}
.section-title { margin-bottom: clamp(2.5rem, 5vw, 4rem); }

.founder {
  display: grid;
  grid-template-columns: minmax(0, 0.85fr) minmax(0, 1fr);
  gap: clamp(2.5rem, 6vw, 6rem);
  align-items: center;
}

/* Photo: a plain gold-ruled frame, offset by a hairline, like a mounted print */
.photo { margin: 0; position: relative; }
.frame {
  position: relative;
  /* The photo's own shape (1220 x 1088), so none of it is cropped */
  aspect-ratio: 1220 / 1088;
  overflow: hidden;
  background: var(--ink-2);
  border: 1px solid rgba(206, 164, 55, 0.55);
}
.frame img { width: 100%; height: 100%; object-fit: cover; display: block; }
.photo::before {
  content: "";
  position: absolute;
  inset: 0.9rem -0.9rem -0.9rem 0.9rem;
  border: 1px solid var(--rule);
  z-index: -1;
}
.monogram {
  position: absolute;
  inset: 0;
  display: grid;
  place-items: center;
  font-size: 3rem;
  font-weight: 700;
  color: var(--gold);
  background: var(--gold-wash);
}
.photo figcaption { margin-top: 1.6rem; }

.about .label { color: var(--bone-45); margin: 0 0 0.6rem; }
.name {
  font-family: var(--font-head);
  font-size: clamp(1.9rem, 3.6vw, 2.9rem);
  font-weight: 600;
  letter-spacing: -0.03em;
  margin-bottom: 0.5rem;
}
.role {
  margin: 0 0 1.5rem;
  font-family: var(--font-ui);
  font-size: 0.6875rem;
  font-weight: 600;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: var(--gold);
}
.creds { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 1.75rem; }
.creds li {
  font-size: 0.6875rem;
  letter-spacing: 0.06em;
  padding: 0.35rem 0.7rem;
  border: 1px solid var(--rule);
  color: var(--bone-70);
}
.bio { display: grid; gap: 1rem; }

.facts {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem 2.25rem;
  margin-top: 2.25rem;
  padding-top: 1.75rem;
  border-top: 1px solid var(--rule);
}
.facts li { display: flex; align-items: center; gap: 0.7rem; color: var(--gold); }
.facts span {
  display: flex;
  flex-direction: column;
  font-family: var(--font-ui);
  font-size: 0.625rem;
  font-weight: 600;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--bone-45);
  line-height: 1.4;
}
.facts strong { color: var(--bone); font-size: 0.75rem; }

/* Vision and mission side by side under the founder */
.vm-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: clamp(2rem, 5vw, 5rem);
  margin-top: clamp(4rem, 8vw, 6.5rem);
  padding-top: clamp(2.5rem, 5vw, 3.5rem);
  border-top: 1px solid var(--rule);
}
.vm { display: grid; grid-template-columns: 3.5rem 1fr; gap: 1.25rem; align-items: start; }
.icon-box {
  display: grid;
  place-items: center;
  width: 3.5rem;
  height: 3.5rem;
  border: 1px solid var(--rule);
  color: var(--gold);
}
.vm h3 { font-family: var(--font-head); font-size: clamp(1.4rem, 2.3vw, 1.85rem); font-weight: 600; letter-spacing: -0.03em; margin-bottom: 0.6rem; }
.vm h3 em { font-style: normal; font-weight: 400; color: var(--gold); }

@media (max-width: 899px) {
  .founder { grid-template-columns: 1fr; }
  .photo { max-width: 30rem; margin-right: 0.9rem; }
  .vm-row { grid-template-columns: 1fr; }
}
@media (max-width: 560px) {
  .vm { grid-template-columns: 2.75rem 1fr; gap: 1rem; }
  .icon-box { width: 2.75rem; height: 2.75rem; }
}
</style>
