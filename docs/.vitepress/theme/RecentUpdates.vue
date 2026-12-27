<script setup>
import { computed, ref } from 'vue'
import { useData } from 'vitepress'
import { repositories, updates } from '../updates.mjs'

const { lang } = useData()
const locale = computed(() => lang.value.startsWith('en') ? 'en' : 'zh')
const labels = computed(() => locale.value === 'zh' ? {
  all: '全部', filter: '按仓库筛选', query: '搜索版本、组件或功能', reset: '重置筛选',
  stable: '正式版', preview: '预览版', commit: '提交', empty: '没有匹配的更新。',
} : {
  all: 'All', filter: 'Filter by repository', query: 'Search versions, components or features', reset: 'Reset filters',
  stable: 'Stable', preview: 'Preview', commit: 'Commit', empty: 'No matching updates.',
})
const repo = ref('')
const query = ref('')
const days = computed(() => {
  const terms = query.value.trim().toLowerCase().split(/\s+/)
  return updates.map(({ date, entries }) => ({
    date,
    entries: entries.filter(item => {
      if (repo.value && repo.value !== item.repo) return false
      const text = [date, item.repo, repositories[item.repo][locale.value], labels.value[item.channel],
        item[locale.value], ...item.sources.flatMap(s => [s.label, s.ref])].join(' ').toLowerCase()
      return terms.every(term => text.includes(term))
    }),
  })).filter(day => day.entries.length)
})
const count = computed(() => days.value.reduce((n, day) => n + day.entries.length, 0))
function reset() {
  repo.value = ''
  query.value = ''
}
</script>

<template>
  <div class="updates">
    <div class="filters" role="group" :aria-label="labels.filter">
      <button :aria-pressed="!repo" @click="repo = ''">{{ labels.all }}</button>
      <button v-for="(info, id) in repositories" :key="id" :aria-pressed="repo === id" @click="repo = id">
        {{ info[locale] }}
      </button>
    </div>
    <div class="search-row">
      <label>
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
          <circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/>
        </svg>
        <input v-model="query" type="search" :aria-label="labels.query" :placeholder="labels.query">
      </label>
      <span role="status">{{ locale === 'zh' ? `${count} 组更新` : `${count} ${count === 1 ? 'entry' : 'entries'}` }}</span>
    </div>
    <div v-if="!days.length" class="empty">
      {{ labels.empty }} <button @click="reset">{{ labels.reset }}</button>
    </div>
    <section v-for="day in days" :key="day.date" :aria-label="day.date">
      <time :datetime="day.date">{{ day.date }}</time>
      <div>
        <article v-for="item in day.entries" :key="item.sources[0].url">
          <header>
            <strong>{{ repositories[item.repo][locale] }}</strong>
            <span class="channel" :class="item.channel">{{ labels[item.channel] }}</span>
            <span class="repo">{{ item.repo }}</span>
          </header>
          <div class="summary">{{ item[locale] }}</div>
          <div class="sources">
            <a v-for="source in item.sources" :key="source.ref" :href="source.url" :title="source.ref" target="_blank" rel="noopener noreferrer">
              {{ source.label }}<svg width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M4 12l8-8m-7 0h7v7"/></svg>
            </a>
          </div>
        </article>
      </div>
    </section>
  </div>
</template>

<style scoped>
.updates { margin-top: 24px; line-height: 1.65; container-type: inline-size; }
.filters, .search-row, label, header, .sources { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.filters button {
  padding: 6px 13px;
  border-radius: 8px;
  background: var(--vp-c-bg-soft);
  font-size: 14px;
  font-weight: 550;
  color: var(--vp-c-text-2);
}
.filters button:hover { color: var(--vp-c-brand-1); }
.filters button[aria-pressed=true] { color: var(--vp-c-brand-1); background: var(--vp-c-brand-soft); }
.search-row { margin: 16px 0 24px; justify-content: space-between; color: var(--vp-c-text-2); font-size: 14px; }
label { flex: 1; flex-wrap: nowrap; max-width: 420px; border-radius: 8px; border: 1px solid var(--vp-c-divider); padding: 8px 12px; }
label:focus-within, button:focus-visible { outline: 2px solid var(--vp-c-brand-1); outline-offset: 2px; }
input { flex: 1; min-width: 0; width: 100%; outline: none; }
input::placeholder { color: var(--vp-c-text-2); }
section { display: grid; grid-template-columns: 140px minmax(0, 1fr); border-top: 1px solid var(--vp-c-divider); }
time { align-self: start; position: sticky; top: 90px; padding-top: 25px; font-size: 15px; font-weight: 650; font-variant-numeric: tabular-nums; }
article { padding: 24px 0; }
article + article { border-top: 1px dashed var(--vp-c-divider); }
header strong { font-size: 17px; }
.channel { border-radius: 5px; padding: 1px 7px; font-size: 12px; font-weight: 600; background: var(--vp-c-brand-soft); color: var(--vp-c-brand-1); }
.preview { background: var(--vp-c-warning-soft); color: var(--vp-c-warning-1); }
.commit { background: var(--vp-c-default-soft); color: var(--vp-c-text-2); }
.repo { font: 12px var(--vp-font-family-mono); color: var(--vp-c-text-2); }
.summary { margin: 8px 0 12px; max-width: 75ch; overflow-wrap: anywhere; font-size: 15px; }
.sources a { display: inline-flex; align-items: center; gap: 4px; font: 13px/1.6 var(--vp-font-family-mono); text-decoration: none; overflow-wrap: anywhere; }
.sources a:hover, .empty button { text-decoration: underline; color: var(--vp-c-brand-1); }
.empty { text-align: center; padding: 36px 0; }
@container (max-width: 640px) {
  section { display: block; }
  time { display: block; position: static; padding-top: 18px; color: var(--vp-c-text-2); }
  article { padding: 14px 0 20px; }
  .filters button { padding: 7px 10px; }
  .search-row label { flex-basis: 100%; max-width: none; }
  .search-row { margin-bottom: 12px; }
}
</style>
