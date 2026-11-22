// Matrix intro — a matrix as a "moving instruction" for the whole plane.
// Deliberately minimal: no determinant, no eigenvalues, no basis change.
// Audience: someone who knows the coordinate plane and basic arithmetic.
import p5 from 'p5';
import { sketchInfo } from '../shared/p5-helpers.js';

const sketch = (p) => {
  let __tx = -1e5, __ty = -1e5;
  p.__touch = false;
  const __sync = () => { if (p.touches && p.touches[0]) { __tx = p.touches[0].x; __ty = p.touches[0].y; } p.mouseX = __tx; p.mouseY = __ty; };
  p.touchStarted = () => { p.__touch = true; __sync(); if (typeof p.mousePressed === 'function') p.mousePressed(); return false; };
  p.touchMoved = () => { __sync(); if (typeof p.mouseDragged === 'function') p.mouseDragged(); return false; };
  p.touchEnded = () => { if (typeof p.mouseReleased === 'function') p.mouseReleased(); return false; };

  let a = 2, b = 0, c = 0, d = 1;   // matrix [[a,b],[c,d]] — starts as horizontal stretch
  let info;
  const UNIT = 72;                   // px per unit at 460px canvas

  p.setup = () => {
    p.pixelDensity(Math.min(window.devicePixelRatio || 1, 2));
    p.createCanvas(460, 460).parent('p5canvas');
    info = sketchInfo();

    const col = document.querySelector('.sketch-col');

    // presets
    const preRow = document.createElement('div');
    preRow.style.cssText = 'display:flex;gap:4px;flex-wrap:wrap;margin:4px 0';
    [
      ['拉宽', 2, 0, 0, 1],
      ['旋转 90°', 0, -1, 1, 0],
      ['剪切', 1, 1, 0, 1],
      ['压扁成线', 1, 0, 0, 0],
    ].forEach(([name, na, nb, nc, nd]) => {
      const btn = document.createElement('button');
      btn.textContent = name;
      btn.style.cssText = 'background:#161b22;color:#58a6ff;border:1px solid #30363d;padding:4px 11px;border-radius:6px;cursor:pointer;font-size:.78em;margin:2px';
      btn.addEventListener('click', () => {
        a = na; b = nb; c = nc; d = nd;
        ['a', 'b', 'c', 'd'].forEach((k, i) => {
          const sl = document.getElementById('mi-' + k);
          if (sl) sl.value = String([a, b, c, d][i]);
        });
      });
      preRow.appendChild(btn);
    });
    if (col) col.appendChild(preRow);

    // sliders
    const slRow = document.createElement('div');
    slRow.style.cssText = 'display:flex;gap:9px;flex-wrap:wrap;margin:4px 0;font-size:.78em;align-items:center';
    const mk = (key, get, set) => {
      const wrap = document.createElement('label');
      wrap.style.cssText = 'display:flex;align-items:center;gap:4px';
      const lab = document.createElement('span');
      lab.textContent = key;
      lab.style.cssText = 'color:#58a6ff;font-weight:700;width:9px';
      const sl = document.createElement('input');
      sl.id = 'mi-' + key;
      sl.type = 'range';
      sl.min = '-2'; sl.max = '3'; sl.step = '0.1'; sl.value = String(get());
      sl.style.cssText = 'width:64px;accent-color:#58a6ff';
      sl.addEventListener('input', () => set(parseFloat(sl.value)));
      wrap.appendChild(lab); wrap.appendChild(sl);
      slRow.appendChild(wrap);
    };
    mk('a', () => a, (v) => { a = v; });
    mk('b', () => b, (v) => { b = v; });
    mk('c', () => c, (v) => { c = v; });
    mk('d', () => d, (v) => { d = v; });
    if (col) col.appendChild(slRow);
  };

  const arrow = (x1, y1, x2, y2, col) => {
    p.stroke(col); p.strokeWeight(3); p.fill(col);
    p.line(x1, y1, x2, y2);
    const ang = Math.atan2(y2 - y1, x2 - x1);
    p.push();
    p.translate(x2, y2);
    p.rotate(ang);
    p.noStroke();
    p.triangle(0, 0, -11, 5.5, -11, -5.5);
    p.pop();
  };

  p.draw = () => {
    p.background('#0d1117');
    p.push();
    p.translate(p.width / 2, p.height / 2);
    p.scale(1, -1);   // y points up

    // grid
    p.stroke('#161b22'); p.strokeWeight(1);
    for (let i = -3; i <= 3; i++) {
      p.line(i * UNIT, -3 * UNIT, i * UNIT, 3 * UNIT);
      p.line(-3 * UNIT, i * UNIT, 3 * UNIT, i * UNIT);
    }
    // axes
    p.stroke('#30363d'); p.strokeWeight(1.3);
    p.line(-3 * UNIT, 0, 3 * UNIT, 0);
    p.line(0, -3 * UNIT, 0, 3 * UNIT);

    // original unit square (blue)
    p.noStroke(); p.fill(88, 166, 255, 38);
    p.rect(0, 0, UNIT, UNIT);
    p.noFill(); p.stroke('#58a6ff'); p.strokeWeight(2);
    p.rect(0, 0, UNIT, UNIT);

    // transformed quadrilateral (orange): e1 -> (a,c), e2 -> (b,d)
    const quad = [[0, 0], [a, c], [a + b, c + d], [b, d]];
    p.noStroke(); p.fill(247, 129, 102, 42);
    p.beginShape();
    for (const [x, y] of quad) p.vertex(x * UNIT, y * UNIT);
    p.endShape(p.CLOSE);
    p.noFill(); p.stroke('#f78166'); p.strokeWeight(2.3);
    p.beginShape();
    for (const [x, y] of quad) p.vertex(x * UNIT, y * UNIT);
    p.endShape(p.CLOSE);

    // the two basis arrows, shown only at their landing position
    // (the original e1/e2 are already the right and top edges of the blue square)
    arrow(0, 0, a * UNIT, c * UNIT, '#3fb950');            // e1 -> (a, c)
    arrow(0, 0, b * UNIT, d * UNIT, '#d29922');            // e2 -> (b, d)

    p.pop();

    info.set(
      `矩阵 [[${a.toFixed(1)}, ${b.toFixed(1)}], [${c.toFixed(1)}, ${d.toFixed(1)}]]    ` +
      `绿箭头 = e₁ (1,0) 的新位置 (${a.toFixed(1)}, ${c.toFixed(1)})　黄箭头 = e₂ (0,1) 的新位置 (${b.toFixed(1)}, ${d.toFixed(1)})    ` +
      `· 蓝 = 原正方形，橙 = 搬走后的形状`
    );
  };
};

new p5(sketch);
