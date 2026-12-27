import { existsSync, mkdirSync, writeFileSync } from 'node:fs'
import { resolve } from 'node:path'

const slug = process.argv[2]
if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(slug ?? '') || process.argv.length !== 3) {
  console.error('Usage: npm run blog:new -- my-first-post')
  process.exit(1)
}
const now = new Date()
const date = new Date(now.getTime() - now.getTimezoneOffset() * 60000).toISOString().slice(0, 10)
const folders = ['docs/blog/posts', 'docs/en/blog/posts']
for (const folder of folders) {
  if (['.md', '.draft.md'].some(ext => existsSync(resolve(folder, slug + ext)))) {
    console.error(`Post or draft already exists in ${folder} for ${slug}`)
    process.exit(1)
  }
}
for (const [i, folder] of folders.entries()) {
  mkdirSync(folder, { recursive: true })
  const file = `${folder}/${slug}.draft.md`
  writeFileSync(file, `---
date: '${date}'
description: ''
author: ''
tags: []
---

# ${i ? 'Article title' : '文章标题'}

`, { flag: 'wx' })
  console.log(file)
}
