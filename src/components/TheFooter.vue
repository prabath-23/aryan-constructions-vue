<script setup>
import { navLinks, siteInfo } from '../data/content'
const year = new Date().getFullYear()

const letters = [...'Aryan']

const socials = [
  { label: 'Instagram', href: siteInfo.instagramHref },
  { label: 'WhatsApp', href: siteInfo.whatsappHref },
  { label: 'Google Reviews', href: siteInfo.mapsHref },
]
</script>

<template>
  <footer class="footer">
    <div class="container">
      <div class="top">
        <div class="cta-block">
          <p class="label">Ready to start?</p>
          <a href="#contact" class="big-link">
            <span>Book a site visit</span><span class="arrow">→</span>
          </a>
        </div>

        <div class="cols">
          <div class="col">
            <h4 class="label">Navigate</h4>
            <ul>
              <li v-for="l in navLinks" :key="l.href"><a :href="l.href">{{ l.label }}</a></li>
            </ul>
          </div>
          <div class="col">
            <h4 class="label">Contact</h4>
            <ul>
              <li><a :href="siteInfo.phoneHref">{{ siteInfo.phone }}</a></li>
              <li><a :href="siteInfo.emailHref">{{ siteInfo.email }}</a></li>
              <li>{{ siteInfo.address }}</li>
            </ul>
          </div>
          <div class="col">
            <h4 class="label">Follow</h4>
            <ul>
              <li v-for="s in socials" :key="s.label">
                <a :href="s.href" target="_blank" rel="noopener">{{ s.label }}</a>
              </li>
            </ul>
          </div>
        </div>
      </div>

      <!-- Oversized wordmark as the closing gesture -->
      <div class="wordmark" v-reveal aria-hidden="true">
        <span v-for="(ch, i) in letters" :key="i" class="lt-mask">
          <span class="lt" :style="{ '--i': i }">{{ ch === ' ' ? ' ' : ch }}</span>
        </span>
      </div>

      <div class="bottom">
        <p>© {{ year }} {{ siteInfo.name }} <span class="made">Building in Chennai since 2019.</span></p>

        <a class="credit" href="https://7on.in" target="_blank" rel="noopener">
          <span>Designed and developed by</span>
          <!-- 7°N wordmark -->
          <svg class="seven-n" viewBox="0 0 273 123" role="img" aria-label="7°N">
            <path d="M6 51h78L37 123" fill="none" stroke="#ECE8E0" stroke-width="11" stroke-linejoin="miter"/>
            <circle cx="136" cy="21" r="16" fill="none" stroke="#F2662D" stroke-width="9"/>
            <path d="M190 123V51l72 72V51" fill="none" stroke="#ECE8E0" stroke-width="11" stroke-linejoin="miter"/>
          </svg>
        </a>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.made { margin-left: 0.5rem; }

.footer {
  border-top: 1px solid var(--rule);
  background: var(--ink-1);
  padding-top: clamp(3.5rem, 7vw, 6rem);
  overflow: hidden;
}

.top {
  display: grid;
  grid-template-columns: 1fr 1.4fr;
  gap: clamp(2.5rem, 6vw, 5rem);
  padding-bottom: clamp(3rem, 6vw, 5rem);
}

.cta-block .label { display: block; margin-bottom: 1rem; }
.big-link {
  display: inline-flex;
  align-items: baseline;
  gap: 1rem;
  font-family: var(--font-head);
  font-weight: 600;
  font-size: clamp(1.7rem, 3.4vw, 2.6rem);
  letter-spacing: -0.03em;
  line-height: 1.1;
  border-bottom: 1px solid var(--rule);
  padding-bottom: 0.4rem;
  transition: color 0.4s var(--ease), border-color 0.4s var(--ease);
}
.big-link:hover { color: var(--gold); border-bottom-color: var(--gold); }
.big-link .arrow { transition: transform 0.45s var(--ease); font-size: 0.7em; }
.big-link:hover .arrow { transform: translateX(6px); }

.cols { display: grid; grid-template-columns: repeat(3, 1fr); gap: 2rem; }
.col h4 { margin: 0 0 1.25rem; }
.col ul { display: grid; gap: 0.7rem; }
.col li { font-size: 0.8125rem; color: var(--bone-45); line-height: 1.5; }
.col a { transition: color 0.3s var(--ease); }
.col a:hover { color: var(--gold); }
.handle { display: block; font-size: 0.6875rem; color: var(--bone-28); }

.wordmark {
  font-family: var(--font-logo);
  font-weight: 700;
  /* Capped so the full name always fits the container — a wordmark clipped
     mid-letter reads as a bug, not a flourish. */
  font-size: clamp(3rem, 16vw, 14rem);
  line-height: 0.9;
  letter-spacing: 0.22em;
  white-space: nowrap;
  user-select: none;
  margin-bottom: -0.1em;
}
/* Letters rise out of a mask in sequence when the footer arrives, then each
   one lifts and lights up gold under the pointer. */
.lt-mask {
  display: inline-block;
  overflow: hidden;
  padding-top: 0.12em;
  vertical-align: bottom;
}
.lt {
  display: inline-block;
  color: rgba(237, 234, 227, 0.07);
  transform: translateY(105%);
  transition:
    transform 1.1s var(--ease-out) calc(var(--i) * 32ms),
    translate 0.5s var(--ease),
    color 0.5s var(--ease);
}
.wordmark.is-visible .lt { transform: none; }
.lt:hover {
  translate: 0 -0.1em;
  color: var(--gold);
}
.bottom {
  /* The closing line sits centred, clear of the WhatsApp button that floats
     bottom right, and wraps to two centred lines on small screens. */
  display: flex;
  align-items: baseline;
  justify-content: center;
  flex-wrap: wrap;
  column-gap: 2.5rem;
  row-gap: 0.9rem;
  text-align: center;
  border-top: 1px solid var(--rule);
  padding: 1.6rem 0;
}
.bottom p { margin: 0; font-size: 0.6875rem; color: var(--bone-28); letter-spacing: 0.04em; }

.credit {
  display: inline-flex;
  /* The 7 and N stand on the text baseline, the ring rides above, as in the mark */
  align-items: baseline;
  gap: 0.7rem;
  font-size: 0.6875rem;
  letter-spacing: 0.04em;
  color: var(--bone-28);
  transition: color 0.35s var(--ease);
}
.credit:hover { color: var(--bone-70); }
.seven-n { height: 1.2rem; width: auto; display: inline-block; opacity: 0.85; transition: opacity 0.35s var(--ease); }
.credit:hover .seven-n { opacity: 1; }

@media (max-width: 900px) {
  .top { grid-template-columns: 1fr; }
  .cols { grid-template-columns: 1fr 1fr; gap: 2rem 1.5rem; }
}
@media (max-width: 480px) {
  .cols { grid-template-columns: 1fr; }
  .bottom p { text-wrap: balance; }
  .made { display: block; margin: 0.4rem 0 0; }
  /* room below the credit so the WhatsApp button never sits beside it */
  .bottom { padding-bottom: 5.5rem; }
}
</style>
