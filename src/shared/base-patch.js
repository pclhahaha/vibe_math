// Rewrite absolute internal links to respect the deployment base path.
// Used on hand-written pages (index/learn/quals/graph/rankings) so they work
// under GitHub Pages project subpaths, e.g. https://user.github.io/vibe_math/
//
// NOTE: this must run on localhost too. Previously it skipped 127.0.0.1 and
// localhost, which meant that running `vite preview` with VITE_BASE=/vibe_math/
// locally left every absolute link unprefixed → clicking "历史名人堂" or
// "学习路径" 404'd. The BASE !== '/' guard alone is sufficient: when BASE is
// '/' every absolute link already starts with BASE and is skipped below.
const BASE = import.meta.env.BASE_URL || '/';

if (BASE !== '/') {
  document.querySelectorAll('a[href^="/"]').forEach(function (a) {
    var h = a.getAttribute('href');
    // skip protocol-relative and already-prefixed links
    if (h.length > 1 && !h.startsWith('//') && !h.startsWith(BASE)) {
      a.setAttribute('href', BASE + h.slice(1));
    }
  });
}
