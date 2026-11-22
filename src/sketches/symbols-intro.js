// Math symbols — a clickable card wall. Each card: symbol, how to read it,
// and one concrete example. Audience: has never seen formal notation.
import p5 from 'p5';
import { sketchInfo } from '../shared/p5-helpers.js';

const sketch = (p) => {
  let __tx = -1e5, __ty = -1e5;
  p.__touch = false;
  const __sync = () => { if (p.touches && p.touches[0]) { __tx = p.touches[0].x; __ty = p.touches[0].y; } p.mouseX = __tx; p.mouseY = __ty; };
  p.touchStarted = () => { p.__touch = true; __sync(); if (typeof p.mousePressed === 'function') p.mousePressed(); return false; };
  p.touchMoved = () => { __sync(); if (typeof p.mouseDragged === 'function') p.mouseDragged(); return false; };
  p.touchEnded = () => { if (typeof p.mouseReleased === 'function') p.mouseReleased(); return false; };

  const SYMS = [
    { s: '\u2200', read: '对所有', ex: '\u2200x\u2208\u211D, x\u00B2 \u2265 0 —— 所有实数 x 都满足 x² 非负' },
    { s: '\u2203', read: '存在', ex: '\u2203x, x\u00B2 = 2 —— 存在一个数，它的平方是 2（就是 √2）' },
    { s: '\u2208', read: '属于', ex: '3 \u2208 {1,2,3} —— 3 是这个集合的成员' },
    { s: '\u2209', read: '不属于', ex: '4 \u2209 {1,2,3} —— 4 不在这个集合里' },
    { s: '\u27F9', read: '推出', ex: 'n 是偶数 \u27F9 n\u00B2 是偶数 —— 前者成立则后者必然成立' },
    { s: '\u27FA', read: '等价', ex: 'n 是偶数 \u27FA n+1 是奇数 —— 两者同真同假' },
    { s: '\u2211', read: '求和', ex: '\u2211 k (k=1..n) = 1+2+…+n —— 把 k 从 1 到 n 全部加起来' },
    { s: '\u2286', read: '包含于', ex: '{1,2} \u2286 {1,2,3} —— 左边每个元素都在右边里' },
    { s: '\u222A', read: '并集', ex: '{1,2} \u222A {2,3} = {1,2,3} —— 合起来、去掉重复' },
    { s: '\u2229', read: '交集', ex: '{1,2} \u2229 {2,3} = {2} —— 两边都有的元素' },
    { s: '\u2260', read: '不等于', ex: '\u221A2 \u2260 p/q —— 对任意整数 p、q 都不相等' },
    { s: '\u221E', read: '无穷', ex: 'n \u2192 \u221E —— n 越来越大、没有上界' },
  ];

  const COLS = 3;
  const CELL_W = 168;
  const CELL_H = 86;
  const X0 = 22;
  const Y0 = 14;

  let sel = 0;
  let info;

  const cellRect = (i) => {
    const c = i % COLS;
    const r = Math.floor(i / COLS);
    return { x: X0 + c * CELL_W, y: Y0 + r * CELL_H, w: CELL_W - 9, h: CELL_H - 9 };
  };

  const updateInfo = () => {
    const s = SYMS[sel];
    info.set(s.s + '　读作「' + s.read + '」　　' + s.ex);
  };

  p.setup = () => {
    p.pixelDensity(Math.min(window.devicePixelRatio || 1, 2));
    p.createCanvas(560, 366).parent('p5canvas');
    info = sketchInfo();
    updateInfo();
  };

  p.draw = () => {
    p.background('#16161a');

    for (let i = 0; i < SYMS.length; i++) {
      const { x, y, w, h } = cellRect(i);
      const isSel = i === sel;

      p.stroke(isSel ? '#58a6ff' : '#2e2e37');
      p.strokeWeight(isSel ? 2 : 1);
      p.fill(isSel ? '#26262e' : '#1f1f25');
      p.rect(x, y, w, h, 8);

      p.noStroke();
      p.fill(isSel ? '#79c0ff' : '#d8d5cf');
      p.textAlign(p.LEFT, p.CENTER);
      p.textSize(27);
      p.text(SYMS[i].s, x + 13, y + h / 2 - 2);

      p.fill(isSel ? '#8f8c84' : '#7a7770');
      p.textSize(11);
      p.text(SYMS[i].read, x + 52, y + h / 2 - 2);
    }
  };

  p.mousePressed = () => {
    for (let i = 0; i < SYMS.length; i++) {
      const { x, y, w, h } = cellRect(i);
      if (p.mouseX >= x && p.mouseX <= x + w && p.mouseY >= y && p.mouseY <= y + h) {
        sel = i;
        updateInfo();
        return false;
      }
    }
  };
};

new p5(sketch);
