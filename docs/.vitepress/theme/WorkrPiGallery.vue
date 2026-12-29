<script setup>
import { computed, ref } from 'vue'
import { useData } from 'vitepress'

const { lang, isDark } = useData()
const en = computed(() => lang.value.startsWith('en'))
const props = defineProps({ initialView: { type: Number, default: 0 } })
const view = ref(props.initialView)
const views = computed(() => [
  {
    name: en.value ? 'Workspace' : '桌面概览',
    image: isDark.value ? 'workbench-dark.webp' : 'workbench-light.webp',
    alt: en.value ? 'WorkrPi preview with projects on the left, chat in the center and a Git diff on the right' : 'WorkrPi 工作台预览，左侧项目和会话，中间为 Agent 对话，右侧为 Git 差异',
    caption: en.value ? 'Official preview · Projects, chat and Git changes' : '官网预览 · 左侧切换项目，中间对话，右侧核对 Git 改动',
  },
  {
    name: en.value ? 'Code review' : '评审实拍',
    image: 'review.png',
    alt: en.value ? 'WorkrPi on Linux with a Rust code block in the conversation and a review panel alongside it' : 'Linux 桌面实拍，WorkrPi 会话中显示 Rust 代码，右侧打开评审面板',
    caption: en.value ? 'Linux desktop screenshot · Review panel on a test node' : 'Linux 桌面截图 · 测试节点上的会话与评审面板',
  },
  {
    name: en.value ? 'Desktop & phone' : '手机接续',
    image: 'pair-workbench.webp',
    alt: en.value ? 'Desktop conversation about feedback while waiting for a reply' : '电脑端正在讨论如何优化等待回复时的提示',
    caption: en.value ? 'Connection demo · The same conversation on both devices' : '联机演示 · 在手机上打开电脑里的同一段对话',
  },
])
const current = computed(() => views.value[view.value])
const imageRoot = '/images/workrpi/'
</script>

<template>
  <figure>
    <div class="switcher" role="group" :aria-label="en ? 'Choose a view' : '切换画面'">
      <button v-for="(item, i) in views" :key="item.name" :aria-pressed="view === i" @click="view = i">
        {{ item.name }}
      </button>
    </div>
    <div class="screen" :class="{ paired: view === 2 }">
      <a :href="imageRoot + current.image" target="_blank" rel="noopener" aria-haspopup="dialog" :data-preview="current.alt" :title="en ? 'Open full size' : '查看原图'">
        <img :src="imageRoot + current.image" :alt="current.alt" loading="lazy" decoding="async">
      </a>
      <a v-if="view === 2" class="phone" :href="imageRoot + 'pair-phone.webp'" target="_blank" rel="noopener" aria-haspopup="dialog" data-preview :title="en ? 'Open phone image' : '查看手机原图'">
        <img :src="imageRoot + 'pair-phone.webp'" :alt="en ? 'The same conversation on a phone' : '手机端显示相同的会话和消息'" loading="lazy" decoding="async">
      </a>
    </div>
    <figcaption aria-live="polite">
      <span>{{ current.caption }}</span>
      <a :href="imageRoot + current.image" target="_blank" rel="noopener" aria-haspopup="dialog" :data-preview="current.alt">{{ en ? 'Full size' : '查看大图' }} ⤢</a>
    </figcaption>
  </figure>
</template>

<style scoped>
figure { container-type: inline-size; margin: 0; min-width: 0; }
.switcher { display: flex; gap: 4px; margin: 0 0 12px; flex-wrap: wrap; }
button { padding: 6px 12px; font-size: 14px; font-weight: 550; color: var(--vp-c-text-2); border-radius: 8px; }
button:hover { color: var(--vp-c-brand-1); }
button[aria-pressed=true] { color: var(--vp-c-brand-1); background: var(--vp-c-brand-soft); }
.screen {
  display: flex;
  align-items: center;
  aspect-ratio: 16 / 10;
  border-radius: 15px;
  padding: 3%;
  background: linear-gradient(135deg, var(--vp-c-brand-soft), var(--vp-c-bg-soft) 55%, #819bfa33);
  border: 1px solid var(--vp-c-divider);
}
.screen a { display: block; width: 100%; height: 100%; cursor: zoom-in; }
.screen img { width: 100%; height: 100%; object-fit: contain; filter: drop-shadow(0 5px 9px #11234421); }
.paired { gap: 3%; }
.paired a { width: 76%; height: auto; }
.paired .phone { width: 21%; }
.paired img { height: auto; border-radius: 6px; }
.paired .phone img { border: 3px solid #243040; border-radius: 10% / 5%; }
figcaption { display: flex; justify-content: space-between; align-items: baseline; gap: 10px; margin-top: 10px; font-size: 13px; color: var(--vp-c-text-2); }
figcaption a { white-space: nowrap; color: var(--vp-c-brand-1); font-weight: 550; text-decoration: none; }
figcaption a:hover { text-decoration: underline; }
@container (max-width: 520px) {
  button { padding: 7px 8px; font-size: 13px; }
  .screen { padding: 2%; border-radius: 10px; }
  figcaption { font-size: 12px; }
}
</style>
