import { createContentLoader } from 'vitepress'

export default createContentLoader(['blog/posts/*.md', 'en/blog/posts/*.md'], {
  includeSrc: true,
  transform(pages) {
    return pages
      // The content loader has its own glob, independent of VitePress srcExclude.
      .filter(({ url }) => process.env.NODE_ENV !== 'production' || !url.endsWith('.draft.html'))
      .map(({ url, src, frontmatter }) => {
        const { description, author, tags = [], cover } = frontmatter
        const body = src.replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n/, '')
        const title = body.match(/^#[ \t]+(.+)$/m)?.[1].trim()
        const date = frontmatter.date instanceof Date
          ? frontmatter.date.toISOString().slice(0, 10) : frontmatter.date
        const validDate = /^\d{4}-\d{2}-\d{2}$/.test(date) && Number.isFinite(Date.parse(date))
          && new Date(date).toISOString().slice(0, 10) === date
        if (!title || !validDate || !Array.isArray(tags)) {
          throw new Error(`${url} requires a # heading, a YYYY-MM-DD date and an optional tags array`)
        }
        return { url, title, date, description, author, tags, cover }
      })
      .sort((a, b) => b.date.localeCompare(a.date) || a.url.localeCompare(b.url))
  },
})
