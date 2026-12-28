import DefaultTheme from 'vitepress/theme'
import CompositionDiagram from './CompositionDiagram.vue'
import Layout from './Layout.vue'
import './style.css'

function setupUmamiRecorder() {
  const tracker = document.querySelector('script[data-website-id][data-recorder-url]')
  // Umami's recorder does not enforce the tracker's data-domains setting.
  if (!tracker?.dataset.domains?.split(',').some(domain => domain.trim() === location.hostname)) return

  function loadRecorder() {
    const recorder = document.createElement('script')
    recorder.src = new URL(tracker.dataset.recorderUrl, tracker.src).href
    recorder.dataset.websiteId = tracker.dataset.websiteId
    document.head.appendChild(recorder)
  }

  if (window.umami?.getSession) loadRecorder()
  else tracker.addEventListener('load', loadRecorder, { once: true })
}

export default {
  extends: DefaultTheme,
  Layout,
  enhanceApp({ app }) {
    app.component('CompositionDiagram', CompositionDiagram)
    if (typeof window === 'undefined') return
    setupUmamiRecorder()
    if ('serviceWorker' in navigator) {
      window.addEventListener('load', () => {
        navigator.serviceWorker.register('/sw.js', { scope: '/' })
      }, { once: true })
    }
  },
}
