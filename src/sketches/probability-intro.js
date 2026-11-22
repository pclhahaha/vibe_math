// Probability intro — coin-flip frequency converging to 1/2.
// Audience: knows fractions and has seen the intuition of a limit.
import p5 from 'p5';
import { sketchInfo } from '../shared/p5-helpers.js';

const sketch = (p) => {
  let __tx = -1e5, __ty = -1e5;
  p.__touch = false;
  const __sync = () => { if (p.touches && p.touches[0]) { __tx = p.touches[0].x; __ty = p.touches[0].y; } p.mouseX = __tx; p.mouseY = __ty; };
  p.touchStarted = () => { p.__touch = true; __sync(); if (typeof p.mousePressed === 'function') p.mousePressed(); return false; };
  p.touchMoved = () => { __sync(); if (typeof p.mouseDragged === 'function') p.mouseDragged(); return false; };
  p.touchEnded = () => { if (typeof p.mouseReleased === 'function') p.mouseReleased(); return false; };

  const MAX_N = 20000;
  let cum = [];          // cum[i] = 前 i+1 次里正面的比例
  let heads = [];        // heads[i] = 前 i+1 次里正面的总数
  let n = 300;
  let info;

  // deterministic PRNG so the curve is identical on every load
  const buildSequence = () => {
    let seed = 987654321;
    const rnd = () => {
      seed = (seed * 1103515245 + 12345) & 0x7fffffff;
      return seed / 0x7fffffff;
    };
    let sum = 0;
    for (let i = 0; i < MAX_N; i++) {
      sum += rnd() < 0.5 ? 1 : 0;
      heads.push(sum);
      cum.push(sum / (i + 1));
    }
  };

  p.setup = () => {
    p.pixelDensity(Math.min(window.devicePixelRatio || 1, 2));
    p.createCanvas(560, 400).parent('p5canvas');
    info = sketchInfo();
    buildSequence();

    const col = document.querySelector('.sketch-col');
    const row = document.createElement('div');
    row.style.cssText = 'display:flex;align-items:center;gap:9px;margin:6px 0;font-size:.82em;color:#8b949e';

    const lab = document.createElement('span');
    lab.textContent = '抛掷次数 n';
    lab.style.cssText = 'color:#58a6ff;font-weight:600';

    const sl = document.createElement('input');
    sl.type = 'range';
    sl.min = '10'; sl.max = String(MAX_N); sl.step = '10'; sl.value = String(n);
    sl.style.cssText = 'width:250px;accent-color:#58a6ff';
    sl.addEventListener('input', () => { n = parseInt(sl.value, 10); });

    const hint = document.createElement('span');
    hint.textContent = '10 … 20000';

    row.appendChild(lab); row.appendChild(sl); row.appendChild(hint);
    if (col) col.appendChild(row);
  };

  p.draw = () => {
    p.background('#0d1117');

    const x0 = 64, y0 = 34, w = 452, h = 296;

    // grid lines at 0, 0.25, 0.5, 0.75, 1
    p.stroke('#161b22'); p.strokeWeight(1);
    p.textSize(10); p.textAlign(p.RIGHT, p.CENTER);
    p.noStroke();
    for (let k = 0; k <= 4; k++) {
      const v = k / 4;
      const y = y0 + (1 - v) * h;
      p.stroke('#161b22'); p.strokeWeight(1);
      p.line(x0, y, x0 + w, y);
      p.noStroke();
      p.fill('#484f58');
      p.text(v.toFixed(2), x0 - 8, y);
    }

    // axes
    p.stroke('#30363d'); p.strokeWeight(1.4);
    p.line(x0, y0, x0, y0 + h);
    p.line(x0, y0 + h, x0 + w, y0 + h);

    // theoretical 0.5 dashed
    const y05 = y0 + (1 - 0.5) * h;
    p.stroke('#d29922'); p.strokeWeight(1.6);
    p.drawingContext.setLineDash([6, 5]);
    p.line(x0, y05, x0 + w, y05);
    p.drawingContext.setLineDash([]);

    // frequency curve, sampled so at most ~600 segments are drawn
    p.stroke('#58a6ff'); p.strokeWeight(2); p.noFill();
    p.beginShape();
    const step = Math.max(1, Math.floor(n / 600));
    for (let i = 0; i < n; i += step) {
      const x = x0 + (i / (n - 1)) * w;
      const y = y0 + (1 - cum[i]) * h;
      p.vertex(x, y);
    }
    p.endShape();

    // end point
    const ended = cum[n - 1];
    const ex = x0 + w;
    const ey = y0 + (1 - ended) * h;
    p.noStroke(); p.fill('#58a6ff');
    p.circle(ex, ey, 6);

    // labels
    p.fill('#6e7681'); p.textSize(10); p.textAlign(p.LEFT, p.TOP);
    p.text('正面比例', x0 - 52, y0 - 18);
    p.text('抛掷次数 →', x0 + w - 78, y0 + h + 10);

    const hd = heads[n - 1];
    info.set(
      `抛 ${n} 次   正面 ${hd} 次   频率 = ${ended.toFixed(4)}   ` +
      `与 0.5 的差 = ${Math.abs(ended - 0.5).toFixed(4)}    · 次数越多，蓝线越贴近橙色虚线`
    );
  };
};

new p5(sketch);
