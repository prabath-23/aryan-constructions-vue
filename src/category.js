// Entry for the project pages (projects/<category>/index.html)
import { createApp } from 'vue'
import './style.css'
import CategoryApp from './CategoryApp.vue'
import { vReveal } from './directives/reveal'
import { vSplit } from './directives/split'
import { vParallax } from './directives/parallax'

const app = createApp(CategoryApp)
app.directive('reveal', vReveal)
app.directive('split', vSplit)
app.directive('parallax', vParallax)
app.mount('#app')
