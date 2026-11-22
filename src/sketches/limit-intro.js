// Limit intro — geometric series 1/2 + 1/4 + 1/8 + ... as a filling square.
// Audience: knows fractions and powers, has NOT seen epsilon-delta.
import p5 from 'p5';
import { sketchInfo } from '../shared/p5-helpers.js';

const sketch = (p) => {
  let __tx = -1e5, __ty = -1e5;
  p.__touch = false;
  const __sync = () => { if (p.touches && p.touches[0]) { __tx = p.touches[0].x; __ty = p.touches[0].y; } p.mouseX = __tx; p.mouseY = __ty; };
  p.touchStarted = () => { p.__touch = true; __sync(); if (typeof p.mousePressed === 'function') p.mousePressed(); return false; };
  p.touchMoved = () => { __sync(); if (typeof p.mouseDragged === 'function') p.mouseDragged(); return false; };
  p.touchEnded = () => { if (typeof p.mouseReleased === 'function') p.mouseReleased(); return false; };

  let n = 4;
  let info;
  let slider;

  p.setup = () => {
    p.pixelDensity(Math.min(window.devicePixelRatio || 1, 2));
    p.createCanvas(560, 460).parent('p5canvas');
    info = sketchInfo();

    const col = document.querySelector('.sketch-col');
    const row = document.createElement('div');
    row.style.cssText = 'display:flex;align-items:center;gap:9px;margin:6px 0;font-size:.82em;color:#8b949e';

    const lab = document.createElement('span');
    lab.textContent = '取走次数 n';
    lab.style.cssText = 'color:#58a6ff;font-weight:600';

    slider = document.createElement('input');
    slider.type = 'range';
    slider.min = '1'; slider.max = '12'; slider.step = '1'; slider.value = String(n);
    slider.style.cssText = 'width:220px;accent-color:#58a6ff';
    slider.addEventListener('input', () => { n = parseInt(slider.value, 10); });

    const hint = document.createElement('span');
    hint.textContent = '1 … 12';

    row.appendChild(lab);
    row.appendChild(slider);
    row.appendChild(hint);
    if (col) col.appendChild(row);
  };

  p.draw = () => {
    p.background('#0d1117');

    const S = 360;                       // square side in px
    const x0 = (p.width - S) / 2;
    const y0 = 52;

    // outer frame
    p.noFill(); p.stroke('#30363d'); p.strokeWeight(2);
    p.rect(x0, y0, S, S);

    // fill first n pieces: widths 1/2, 1/4, 1/8, ...
    let acc = 0;
    for (let k = 1; k <= n; k++) {
      const w = Math.pow(0.5, k) * S;
      const x = x0 + acc;

      // shade from bright blue (early pieces) to teal (late pieces)
      const t = Math.min(1, (k - 1) / 11);
      p.noStroke();
      p.fill(
        88 + t * 20,
        166 - t * 40,
        255 - t * 60,
        235
      );
      p.rect(x, y0, w, S);

      // thin divider so the split is visible
      p.stroke('#0d1117'); p.strokeWeight(1);
      p.line(x, y0, x, y0 + S);

      acc += w;
    }

    // remaining strip (orange) — never reaches zero for finite n
    const gapW = S - acc;
    if (gapW > 0.5) {
      p.noStroke();
      p.fill(247, 129, 102, 210);
      p.rect(x0 + acc, y0, gapW, S);
    }

    // bracket under the remaining strip
    p.stroke('#f78166'); p.strokeWeight(2.5);
    const by = y0 + S + 16;
    p.line(x0 + acc, by, x0 + S, by);
    p.line(x0 + acc, by - 5, x0 + acc, by + 5);
    p.line(x0 + S, by - 5, x0 + S, by + 5);

    const Sn = 1 - Math.pow(0.5, n);
    const gap = Math.pow(0.5, n);
    info.set(
      `n = ${n}    蓝色总面积 Sₙ = ${Sn.toFixed(8)}    橙色剩余 = ${gap.toFixed(8)}    ` +
      `· 差多少都不奇怪，关键是：橙色条还在，但只要你把 n 加大，就能让它小过任何给定值`
    );
  };
};

new p5(sketch);
