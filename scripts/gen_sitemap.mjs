// Generate sitemap.xml + robots.txt for the static site.
//
// Usage:
//   node scripts/gen_sitemap.mjs
//
// Env:
//   VITE_BASE   site base path, e.g. "/vibe_math/" for GitHub Pages project pages
//               (default "/")
//   SITE_ORIGIN scheme + host, e.g. "https://pclhahaha.github.io"
//               (default "https://pclhahaha.github.io")
//
// Output goes to public/ so `vite build` copies it into dist/.
import { readdirSync, statSync, writeFileSync, mkdirSync } from 'node:fs';
import { execSync } from 'node:child_process';
import { resolve, join } from 'node:path';

const root = resolve(import.meta.dirname, '..');
const publicDir = resolve(root, 'public');
mkdirSync(publicDir, { recursive: true });

// Resolve origin + base.
// Priority: explicit env > GitHub Actions auto-detect > local default.
let origin = process.env.SITE_ORIGIN;
let base = process.env.VITE_BASE;

if ((!origin || !base) && process.env.GITHUB_REPOSITORY) {
  const [owner, repo] = process.env.GITHUB_REPOSITORY.split('/');
  const isUserPage = repo.toLowerCase() === `${owner.toLowerCase()}.github.io`;
  if (!origin) origin = `https://${owner}.github.io`;
  if (!base) base = isUserPage ? '/' : `/${repo}/`;
}

origin = (origin || 'https://pclhahaha.github.io').replace(/\/+$/, '');
base = base || '/';
if (!base.startsWith('/')) base = '/' + base;
if (!base.endsWith('/')) base += '/';

// Full URL prefix for the site root, e.g. https://host/vibe_math/
const rootUrl = origin + (base === '/' ? '/' : base);

// lastmod must be reproducible: file mtimes change on every CI checkout,
// which would make the generated sitemap differ from the committed one and
// fail the "generated outputs are fresh" QA check. Use the date of the last
// commit that touched curriculum.json instead — it only moves when lessons
// actually change.
function resolveLastmod() {
  if (process.env.SITEMAP_LASTMOD) return process.env.SITEMAP_LASTMOD;
  try {
    const d = execSync('git log -1 --format=%cs -- curriculum.json', {
      cwd: root, encoding: 'utf8',
    }).trim();
    if (/^\d{4}-\d{2}-\d{2}$/.test(d)) return d;
  } catch { /* git unavailable */ }
  return '2026-11-22';
}

const LASTMOD = resolveLastmod();

function isoDate(_p) {
  return LASTMOD;
}

const urls = [];

// top-level pages
const topLevel = [
  { file: 'index.html', path: '', priority: '1.0', freq: 'weekly' },
  { file: 'learn.html', path: 'learn.html', priority: '0.9', freq: 'weekly' },
  { file: 'quals.html', path: 'quals.html', priority: '0.8', freq: 'monthly' },
  { file: 'graph.html', path: 'graph.html', priority: '0.7', freq: 'monthly' },
  { file: 'rankings.html', path: 'rankings.html', priority: '0.8', freq: 'monthly' },
];
for (const t of topLevel) {
  urls.push({
    loc: rootUrl + t.path,
    lastmod: isoDate(resolve(root, t.file)),
    changefreq: t.freq,
    priority: t.priority,
  });
}

// lesson pages
const pagesDir = resolve(root, 'pages');
let lessonFiles = [];
try {
  lessonFiles = readdirSync(pagesDir).filter((f) => f.endsWith('.html')).sort();
} catch {
  console.warn('[sitemap] pages/ not found — run `npm run gen` first');
}
for (const f of lessonFiles) {
  urls.push({
    loc: rootUrl + 'pages/' + encodeURIComponent(f),
    lastmod: isoDate(join(pagesDir, f)),
    changefreq: 'monthly',
    priority: '0.6',
  });
}

const xml = [
  '<?xml version="1.0" encoding="UTF-8"?>',
  '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
  ...urls.map(
    (u) =>
      `  <url>\n    <loc>${u.loc}</loc>\n    <lastmod>${u.lastmod}</lastmod>\n    <changefreq>${u.changefreq}</changefreq>\n    <priority>${u.priority}</priority>\n  </url>`
  ),
  '</urlset>',
  '',
].join('\n');

writeFileSync(resolve(publicDir, 'sitemap.xml'), xml, 'utf8');

const robots = [
  'User-agent: *',
  'Allow: /',
  '',
  `Sitemap: ${rootUrl}sitemap.xml`,
  '',
].join('\n');
writeFileSync(resolve(publicDir, 'robots.txt'), robots, 'utf8');

console.log(`[sitemap] ${urls.length} URLs -> public/sitemap.xml`);
console.log(`[sitemap] root = ${rootUrl}`);
console.log(`[sitemap] robots.txt -> public/robots.txt`);
