<script setup>
import { computed } from 'vue'
import { useData } from 'vitepress'
import { data } from './posts.data.mjs'

const { lang } = useData()
const en = computed(() => lang.value.startsWith('en'))
const posts = computed(() => data.filter(post => post.url.startsWith('/en/') === en.value))
</script>

<template>
  <div class="blog-list">
    <article v-for="post in posts" :key="post.url">
      <a class="copy" :href="post.url">
        <div class="byline">
          <span v-if="post.url.endsWith('.draft.html')" class="draft">{{ en ? 'Draft' : '草稿' }}</span>
          <time :datetime="post.date">{{ post.date }}</time>
          <span v-if="post.author">· {{ post.author }}</span>
        </div>
        <strong>{{ post.title }}</strong>
        <div v-if="post.description" class="description">{{ post.description }}</div>
        <div class="footer">
          <span v-for="tag in post.tags" :key="tag" class="tag">{{ tag }}</span>
          <span class="read">{{ en ? 'Read article' : '阅读全文' }} <span aria-hidden="true">→</span></span>
        </div>
      </a>
      <button v-if="post.cover" class="cover" data-preview aria-haspopup="dialog" :aria-label="`${en ? 'Enlarge cover' : '放大封面'} · ${post.title}`">
        <img :src="post.cover" :alt="post.title" width="320" height="210">
      </button>
    </article>
  </div>
</template>

<style scoped>
.blog-list { margin-top: 32px; container-type: inline-size; }
article:last-child { border-bottom: 1px solid var(--vp-c-divider); }
article {
  border-top: 1px solid var(--vp-c-divider);
  display: flex;
  align-items: center;
  gap: 5%;
  padding: 30px 0;
}
article a {
  text-decoration: none;
  color: var(--vp-c-text-1);
  font-weight: 400;
  line-height: 1.65;
  overflow-wrap: anywhere;
}
.copy { flex: 1; min-width: 0; }
.byline, .footer { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; font-size: 13px; color: var(--vp-c-text-2); }
.draft { color: var(--vp-c-warning-1); }
article strong { display: block; margin: 9px 0; font-size: clamp(21px, 3cqw, 26px); line-height: 1.4; letter-spacing: -.02em; }
article a:hover strong, .read { color: var(--vp-c-brand-1); }
.description { max-width: 66ch; font-size: 15px; color: var(--vp-c-text-2); }
.footer { margin-top: 20px; }
.tag { border-radius: 6px; background: var(--vp-c-bg-soft); padding: 2px 9px; }
.read { margin-left: auto; font-weight: 600; }
.cover { width: 34%; cursor: zoom-in; }
img { width: 100%; height: auto; aspect-ratio: 32 / 21; object-fit: cover; border-radius: 14px; }
@container (max-width: 620px) {
  article { flex-direction: column-reverse; align-items: stretch; gap: 20px; padding: 22px 0; }
  .cover { width: 100%; }
}
</style>
