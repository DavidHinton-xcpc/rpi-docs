<script setup>
import { computed, onMounted, onUnmounted, ref, watch } from 'vue'
import { onContentUpdated, useData, useRoute } from 'vitepress'

const { lang } = useData()
const route = useRoute()
const labels = computed(() => lang.value.startsWith('en') ? {
  viewer: 'Image viewer', open: 'Enlarge image', close: 'Close', fit: 'Fit to screen',
  plus: 'Zoom in', minus: 'Zoom out', error: 'Image unavailable',
} : {
  viewer: '图片预览', open: '放大图片', close: '关闭', fit: '适应窗口',
  plus: '放大', minus: '缩小', error: '无法加载图片',
})
const dialog = ref(null)
const stage = ref(null)
const photo = ref(null)
const src = ref('')
const caption = ref('')
const failed = ref(false)
const minZoom = 0.25
const maxZoom = 8
const scale = ref(1)
const x = ref(0)
const y = ref(0)
const pointers = new Map()
const imageSelector = '#VPContent img, .VPNavBarTitle img.logo'
let origin

function reset() {
  scale.value = 1
  x.value = y.value = 0
}

function open(event) {
  if (event.defaultPrevented || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return
  const trigger = event.target.closest('[data-preview]')
  const img = trigger?.querySelector('img') || event.target.closest(imageSelector)
  if (!img && !trigger?.href) return
  event.preventDefault()
  reset()
  // A tall screenshot fitted to the viewport can be smaller than its inline preview.
  const rect = img?.getBoundingClientRect()
  origin = rect?.width && rect.height ? {
    width: rect.width,
    x: event.detail ? (event.clientX - rect.left) / rect.width - 0.5 : 0,
    y: event.detail ? (event.clientY - rect.top) / rect.height - 0.5 : 0,
  } : null
  failed.value = false
  src.value = trigger?.href || img.currentSrc || img.src
  caption.value = img?.alt || trigger?.dataset.preview || 'rpi'
  dialog.value.showModal()
}

function prepareImages() {
  for (const img of document.querySelectorAll(imageSelector)) {
    if (img.closest('button, a[data-preview]')) continue
    img.tabIndex = 0
    img.setAttribute('role', 'button')
    img.setAttribute('aria-haspopup', 'dialog')
    img.setAttribute('aria-label', `${labels.value.open} · ${img.alt || 'rpi'}`)
  }
}

function onKey(event) {
  if (dialog.value.open) {
    if (event.ctrlKey || event.metaKey || event.altKey) return
    if (['+', '='].includes(event.key)) zoom(1.25)
    else if (event.key === '-') zoom(0.8)
    else if (event.key === '0') reset()
    else if (event.key.startsWith('Arrow')) {
      if (event.key === 'ArrowLeft') x.value += 64
      if (event.key === 'ArrowRight') x.value -= 64
      if (event.key === 'ArrowUp') y.value += 64
      if (event.key === 'ArrowDown') y.value -= 64
      constrain()
    } else return
    event.preventDefault()
  } else if (event.target.matches('img[aria-haspopup="dialog"]') && ['Enter', ' '].includes(event.key)) {
    open(event)
  }
}

// Keep the point under the cursor or between two fingers fixed while zooming.
function zoom(factor, point, previous = point) {
  const next = Math.max(minZoom, Math.min(maxZoom, scale.value * factor))
  const ratio = next / scale.value
  x.value = (point?.x || 0) + (x.value - (previous?.x || 0)) * ratio
  y.value = (point?.y || 0) + (y.value - (previous?.y || 0)) * ratio
  scale.value = next
  constrain()
}

function constrain() {
  if (!photo.value) return
  const limitX = Math.max(0, (photo.value.offsetWidth * scale.value - stage.value.clientWidth) / 2)
  const limitY = Math.max(0, (photo.value.offsetHeight * scale.value - stage.value.clientHeight) / 2)
  x.value = Math.max(-limitX, Math.min(limitX, x.value))
  y.value = Math.max(-limitY, Math.min(limitY, y.value))
}

function fitImage({ target }) {
  target.style.setProperty('--ratio', target.naturalWidth / target.naturalHeight)
  if (target.src.endsWith('/logo.png')) target.style.setProperty('--limit', '320px')
  if (origin && target.offsetWidth && target.offsetWidth <= origin.width) {
    zoom(1.25 * origin.width / target.offsetWidth, { x: 0, y: 0 }, {
      x: origin.x * target.offsetWidth, y: origin.y * target.offsetHeight,
    })
  }
}

function wheel(event) {
  const delta = event.deltaMode === 0 ? event.deltaY : event.deltaY * 16
  zoom(Math.exp(-delta * 0.002), position(event))
}

function position(event) {
  const rect = stage.value.getBoundingClientRect()
  return { x: event.clientX - rect.left - rect.width / 2, y: event.clientY - rect.top - rect.height / 2 }
}

function gesture() {
  const [a, b] = pointers.values()
  if (!b) return { ...a, distance: 1 }
  return { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2, distance: Math.max(1, Math.hypot(a.x - b.x, a.y - b.y)) }
}

function start(event) {
  if (event.button !== 0 || pointers.size >= 2) return
  event.currentTarget.setPointerCapture(event.pointerId)
  pointers.set(event.pointerId, position(event))
}

function move(event) {
  if (!pointers.has(event.pointerId)) return
  const prev = gesture()
  pointers.set(event.pointerId, position(event))
  const current = gesture()
  zoom(current.distance / prev.distance, current, prev)
}

function close() {
  dialog.value?.close()
  pointers.clear()
  src.value = ''
}

watch(() => route.path, close)
onContentUpdated(prepareImages)
onMounted(() => {
  prepareImages()
  document.addEventListener('click', open)
  document.addEventListener('keydown', onKey)
  window.addEventListener('resize', constrain)
})
onUnmounted(() => {
  document.removeEventListener('click', open)
  document.removeEventListener('keydown', onKey)
  window.removeEventListener('resize', constrain)
})
</script>

<template>
  <dialog ref="dialog" class="image-viewer" :aria-label="labels.viewer" @cancel.prevent="close" @click.self="close">
    <header @click.self="close">
      <span>{{ caption }}</span>
      <button autofocus :title="labels.close" :aria-label="labels.close" @click="close">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M6 18 18 6"/></svg>
      </button>
    </header>
    <div ref="stage" class="stage" @click.self="close" @wheel.prevent="wheel">
      <span v-if="failed" role="alert">{{ labels.error }}</span>
      <img v-else-if="src" ref="photo" :src="src" :alt="caption" draggable="false"
        :style="{ transform: `translate(${x}px, ${y}px) scale(${scale})` }"
        :class="{ movable: scale > 1 }"
        @load="fitImage" @error="failed = true"
        @pointerdown="start" @pointermove="move" @lostpointercapture="pointers.delete($event.pointerId)"
        @dblclick="scale > 1 ? reset() : zoom(2, position($event))">
    </div>
    <div class="controls" @click.self="close">
      <div class="toolbar">
        <button :title="labels.minus" :aria-label="labels.minus" :disabled="scale <= minZoom" @click="zoom(0.8)">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/></svg>
        </button>
        <output>{{ Math.round(scale * 100) }}%</output>
        <button :title="labels.plus" :aria-label="labels.plus" :disabled="scale >= maxZoom" @click="zoom(1.25)">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M12 5v14"/></svg>
        </button>
        <button :title="labels.fit" :aria-label="labels.fit" @click="reset">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5m6 0h5v5M4 15v5h5m6 0h5v-5"/></svg>
        </button>
      </div>
    </div>
  </dialog>
</template>

<style scoped>
:global(html:has(.image-viewer[open])) { overflow: hidden; }
:global(#VPContent img), :global(.VPNavBarTitle img.logo) { cursor: zoom-in; }
.image-viewer {
  position: fixed;
  inset: 0;
  width: 100%;
  height: 100%;
  max-width: none;
  max-height: none;
  margin: 0;
  border: 0;
  padding: env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);
  background: #11151c;
  color: #fff;
  overflow: hidden;
  user-select: none;
  overscroll-behavior: contain;
}
.image-viewer[open] { display: grid; grid-template-rows: auto minmax(0, 1fr) auto; }
header, .toolbar, .controls { display: flex; align-items: center; justify-content: center; }
header { justify-content: space-between; padding: 8px 14px 8px 22px; gap: 16px; font-size: 14px; }
header span { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.stage { display: grid; place-items: center; overflow: hidden; touch-action: none; container-type: size; }
.stage img {
  max-width: none;
  width: min(94cqw, calc(96cqh * var(--ratio, 1)), var(--limit, 100cqw));
  height: auto;
  background: white;
  cursor: zoom-in;
  touch-action: none;
}
.stage img.movable { cursor: grab; }
.stage img.movable:active { cursor: grabbing; }
.controls { padding: 12px 0 18px; }
.toolbar, header button { border-radius: 24px; border: 1px solid #ffffff30; background: #202631; }
button { display: grid; place-items: center; flex: none; width: 44px; height: 44px; border-radius: 50%; color: inherit; }
button:hover:not(:disabled) { background: #ffffff25; }
button:focus-visible { outline: 2px solid #5eead4; }
button:disabled { opacity: .4; cursor: default; }
svg { width: 21px; height: 21px; stroke: currentColor; fill: none; stroke-width: 2; stroke-linecap: round; }
output { width: 62px; text-align: center; font-size: 14px; font-variant-numeric: tabular-nums; }
</style>
