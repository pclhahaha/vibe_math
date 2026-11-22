// Domino induction — mathematical induction as falling dominoes.
// Base case = push the first tile. Inductive step = each tile knocks the next.
// "Remove a middle tile" shows why the inductive step cannot be skipped.
import p5 from 'p5';
import { sketchInfo } from '../shared/p5-helpers.js';

const sketch = (p) => {
  let __tx = -1e5, __ty = -1e5;
  p.__touch = false;
  const __sync = () => { if (p.touches && p.touches[0]) { __tx = p.touches[0].x; __ty = p.touches[0].y; } p.mouseX = __tx; p.mouseY = __ty; };
  p.touchStarted = () => { p.__touch = true; __sync(); if (typeof p.mousePressed === 'function') p.mousePressed(); return false; };
  p.touchMoved = () => { __sync(); if (typeof p.mouseDragged === 'function') p.mouseDragged(); return false; };
  p.touchEnded = () => { if (typeof p.mouseReleased === 'function') p.mouseReleased(); return false; };

  const N = 9;
  const BASE_Y = 330;
  const START_X = 76;
  const GAP_X = 54;

  let doms = [];
  let gapAt = -1;
  let phase = 'idle';   // idle | falling | done
  let prog = 0;
  let info;

  const reset = () => {
    doms = Array.from({ length: N }, () => ({ angle: 0 }));
    gapAt = -1;
    phase = 'idle';
    prog = 0;
  };

  p.setup = () => {
    p.pixelDensity(Math.min(window.devicePixelRatio || 1, 2));
    p.createCanvas(560, 400).parent('p5canvas');
    info = sketchInfo();
    reset();

    const col = document.querySelector('.sketch-col');
    const row = document.createElement('div');
    row.style.cssText = 'display:flex;gap:6px;flex-wrap:wrap;margin:6px 0';
    const mk = (label, fn, color) => {
      const b = document.createElement('button');
      b.textContent = label;
      b.style.cssText = 'background:#161b22;color:' + (color || '#58a6ff') +
        ';border:1px solid #30363d;padding:5px 13px;border-radius:6px;cursor:pointer;font-size:.8em';
      b.addEventListener('click', fn);
      row.appendChild(b);
    };
    mk('推倒第一块', () => {
      if (phase === 'idle') { phase = 'falling'; prog = 0; }
    });
    mk('抽掉中间一块', () => {
      if (phase === 'idle') gapAt = Math.floor(N / 2) + 1;
    }, '#f78166');
    mk('重置', () => reset(), '#8b949e');
    if (col) col.appendChild(row);
  };

  p.draw = () => {
    p.background('#0d1117');

    if (phase === 'falling') {
      prog += 0.085;
      const stopAt = gapAt >= 0 ? gapAt : N;
      if (prog > stopAt + 0.6) phase = 'done';
    }

    // ground
    p.stroke('#21262d'); p.strokeWeight(2);
    p.line(44, BASE_Y + 2, 524, BASE_Y + 2);

    for (let i = 0; i < N; i++) {
      const x = START_X + i * GAP_X;

      if (i === gapAt) {
        p.stroke('#f78166'); p.strokeWeight(2);
        p.line(x - 9, BASE_Y - 22, x + 9, BASE_Y - 4);
        p.line(x - 9, BASE_Y - 4, x + 9, BASE_Y - 22);
        continue;
      }

      const t = prog - i;
      const ang = t > 0 ? Math.min(Math.PI / 2, t * 3) : 0;
      const stalled = gapAt >= 0 && i > gapAt;

      p.push();
      p.translate(x, BASE_Y);
      p.rotate(ang);
      p.noStroke();
      // standing: blue ; stalled behind the gap: dim grey ; already fallen: green tint
      if (stalled) p.fill('#30363d');
      else if (ang > 0.05) p.fill('#3fb950');
      else p.fill('#58a6ff');
      p.rect(-5, -92, 10, 92, 3);
      p.pop();
    }

    let msg;
    if (phase === 'idle') {
      msg = '点「推倒第一块」开始 · 第一块倒 = 基础情形，每块撞倒下一块 = 归纳步骤'
        + (gapAt >= 0 ? '　（中间已抽掉一块，注意后果）' : '');
    } else if (phase === 'falling') {
      msg = '正在倒下…  第 ' + Math.min(N, Math.floor(prog) + 1) + ' 块';
    } else if (gapAt >= 0) {
      msg = '断在第 ' + (gapAt + 1) + ' 块！归纳步骤断了，后面 ' + (N - gapAt - 1)
        + ' 块全部站住——这就是为什么归纳法必须证明"每一步都能传递到下一步"';
    } else {
      msg = '全部倒下 = 结论对所有 n 成立　　基础情形 ✓　归纳步骤 ✓';
    }
    info.set(msg);
  };
};

new p5(sketch);
