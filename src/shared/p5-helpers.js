// Shared responsive canvas helper for p5 sketches
// Usage: import { responsiveCanvas } from '/src/shared/p5-helpers.js';
// In setup: responsiveCanvas(p, 600, 420, 'p5canvas');
// In draw: use p.width and p.height instead of hardcoded numbers

export function responsiveCanvas(p, maxW, maxH, parentId) {
  const w = Math.min(maxW, p.windowWidth - 80);
  const h = Math.min(maxH, (w / maxW) * maxH);
  const c = p.createCanvas(w, h);
  if (parentId) c.parent(parentId);
  return c;
}

// 画布下方的数字读数条。把矩阵值 / λ 值 / det 这类"调试式"信息从
// canvas 里挪到 HTML，既不遮挡图形，又能用等宽字体排整齐。
//
// Usage:
//   import { sketchInfo } from '../shared/p5-helpers.js';
//   const info = sketchInfo();          // in setup
//   info.set(`A = [...]  det = 2.0`);   // in draw
export function sketchInfo() {
  const host = document.getElementById('p5canvas');
  const el = document.createElement('div');
  el.className = 'sketch-info';
  if (host && host.parentElement) {
    // 放在画布之前：画布放大后垂直空间紧张，读数条在下方会被挤出视口
    host.parentElement.insertBefore(el, host);
  } else {
    document.body.appendChild(el);
  }
  let last = '';
  return {
    el,
    set(text) {
      if (text === last) return;   // 只在变化时写 DOM
      last = text;
      el.textContent = text;
    },
    setHtml(html) {
      if (html === last) return;
      last = html;
      el.innerHTML = html;
    },
    show() { el.style.display = ''; },
    hide() { el.style.display = 'none'; },
  };
}
