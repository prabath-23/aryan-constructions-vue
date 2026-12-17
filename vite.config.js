import { resolve } from 'node:path'
import vue from '@vitejs/plugin-vue'
import { defineConfig } from 'vite'

const root = import.meta.dirname
const categories = ['residential', 'apartment', 'interior', 'commercial']

// https://vite.dev/config/
export default defineConfig({
  // Relative paths, so the same build works on a GitHub Pages project URL
  // (/repo-name/), a custom domain or the Hostinger web root.
  base: './',
  plugins: [vue()],
  build: {
    rollupOptions: {
      // The home page, plus one page per project category
      input: {
        main: resolve(root, 'index.html'),
        ...Object.fromEntries(categories.map((c) => [c, resolve(root, `projects/${c}/index.html`)])),
      },
    },
  },
})
