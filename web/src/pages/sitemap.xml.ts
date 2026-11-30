// 站点地图：两种语言的首页，互相标注对应的语言版本（hreflang）。
// 网站每天凌晨重建一次（统计数据每天更新），lastmod 用构建日期。
import type { APIRoute } from 'astro'
import { COPY, LANGS, PATHS } from '../i18n'

export const GET: APIRoute = ({ site }) => {
  const base = site ?? new URL('https://zaneliu.me')
  const today = new Date().toISOString().slice(0, 10)
  const alternates = [
    ...LANGS.map(l => `    <xhtml:link rel="alternate" hreflang="${COPY[l].htmlLang}" href="${new URL(PATHS[l], base).href}"/>`),
    `    <xhtml:link rel="alternate" hreflang="zh" href="${new URL(PATHS.zh, base).href}"/>`,
    `    <xhtml:link rel="alternate" hreflang="x-default" href="${new URL('/', base).href}"/>`,
  ].join('\n')
  const urls = LANGS.map(l => `  <url>
    <loc>${new URL(PATHS[l], base).href}</loc>
    <lastmod>${today}</lastmod>
    <changefreq>daily</changefreq>
${alternates}
  </url>`).join('\n')
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
${urls}
</urlset>
`
  return new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } })
}
