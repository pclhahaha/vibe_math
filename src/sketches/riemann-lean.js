import p5 from 'p5';
import { sketchInfo } from '../shared/p5-helpers.js';

// 左：临界带里的零点（拖动探针看 |ζ|）
// 右：一次机器验证的四道关（点击看每一关在挡什么）
const sketch = (p) => {
  let __tx = -1e5, __ty = -1e5;
  let info;
  p.__touch = false;
  const __sync = () => { if (p.touches && p.touches[0]) { __tx = p.touches[0].x; __ty = p.touches[0].y; } p.mouseX = __tx; p.mouseY = __ty; };
  p.touchStarted = () => { p.__touch = true; __sync(); if (typeof p.mousePressed === 'function') p.mousePressed(); return false; };
  p.touchMoved = () => { __sync(); if (typeof p.mouseDragged === 'function') p.mouseDragged(); return false; };
  p.touchEnded = () => { if (typeof p.mouseReleased === 'function') p.mouseReleased(); return false; };

  // 前 10 个非平凡零点的虚部（全部在 Re(s)=1/2 上）
  const ZEROS = [14.1347, 21.0220, 25.0109, 30.4249, 32.9351, 37.5862, 40.9187, 43.3271, 48.0052, 49.7738];

  const STAGES = [
    {
      tag: '①',
      name: '陈述',
      sub: 'statement',
      text: '先确认形式化的命题就是黎曼猜想本身。这一步错了，后面全白做——Palomar 的第一条检查就是"陈述是否忠实"。',
      short: '陈述必须忠实于原命题，这一步错了后面全白做。',
    },
    {
      tag: '②',
      name: '证明',
      sub: '1700 万行',
      text: 'Lean 代码全文，不允许 sorry、不允许新公理。AI 生成，耗时不足 6 周。',
      short: '1700 万行，不许 sorry、不许新公理。',
    },
    {
      tag: '③',
      name: '内核',
      sub: 'kernel',
      text: 'Lean 内核逐行检查，只信少数几条公理；#print axioms 列出全部依赖。',
      short: '逐行检查；#print axioms 列出公理依赖。',
    },
    {
      tag: '④',
      name: '复核',
      sub: 'review',
      text: '数十人独立编译 + comparator 比对陈述 + 第三方检查器交叉验证。通过才算"社区认证"，但仍不等于"理解"。',
      short: '独立编译 + comparator + 第三方检查器。',
    },
  ];

  let sigma = 0.5, t = 14.1347;
  let dragging = false;
  let hoverStage = -1;
  let activeStage = 0;

  // 布局
  const OX = 44, OY = 56, PW = 286, PH = 372;
  const CX = 372, CY = 76, CW = 168, CH = 66, GAP = 12;

  // ζ(s) 用 η 级数算：ζ = η / (1 - 2^{1-s})，在 0<σ<1 收敛
  const cache = { key: '', val: null };
  function zetaAbs(sigma, t) {
    const key = sigma.toFixed(3) + '|' + t.toFixed(2);
    if (cache.key === key) return cache.val;
    let er = 0, ei = 0;
    const N = 1800;
    for (let n = 1; n <= N; n++) {
      const mag = Math.pow(n, -sigma);
      const ang = -t * Math.log(n);
      const sign = (n % 2 === 1) ? 1 : -1;
      er += sign * mag * Math.cos(ang);
      ei += sign * mag * Math.sin(ang);
    }
    const m = Math.pow(2, 1 - sigma);
    const a2 = -t * Math.log(2);
    const dr = 1 - m * Math.cos(a2);
    const di = -m * Math.sin(a2);
    const den = dr * dr + di * di;
    const zr = (er * dr + ei * di) / den;
    const zi = (ei * dr - er * di) / den;
    cache.key = key;
    cache.val = Math.hypot(zr, zi);
    return cache.val;
  }

  const inStrip = (x, y) => x >= OX && x <= OX + PW && y >= OY && y <= OY + PH;
  const stageRect = (i) => ({ x: CX, y: CY + i * (CH + GAP), w: CW, h: CH });

  p.setup = () => {
    p.pixelDensity(Math.min(window.devicePixelRatio || 1, 2));
    p.createCanvas(Math.min(560, p.windowWidth - 40), 500).parent('p5canvas');
    info = sketchInfo();
  };

  p.mousePressed = () => {
    for (let i = 0; i < STAGES.length; i++) {
      const r = stageRect(i);
      if (p.mouseX >= r.x && p.mouseX <= r.x + r.w && p.mouseY >= r.y && p.mouseY <= r.y + r.h) {
        activeStage = i;
        return;
      }
    }
    if (inStrip(p.mouseX, p.mouseY)) {
      dragging = true;
      updateProbe(p.mouseX, p.mouseY);
    }
  };

  p.mouseDragged = () => {
    if (dragging) updateProbe(p.mouseX, p.mouseY);
  };

  p.mouseReleased = () => { dragging = false; };

  p.mouseMoved = () => {
    hoverStage = -1;
    for (let i = 0; i < STAGES.length; i++) {
      const r = stageRect(i);
      if (p.mouseX >= r.x && p.mouseX <= r.x + r.w && p.mouseY >= r.y && p.mouseY <= r.y + r.h) hoverStage = i;
    }
  };

  function updateProbe(mx, my) {
    sigma = p.constrain(p.map(mx, OX, OX + PW, 0, 1), 0.02, 0.98);
    t = p.constrain(p.map(my, OY + PH, OY, 0, 50), 0.02, 50);
  }

  p.draw = () => {
    p.background('#16161a');
    drawStrip();
    drawStages();
    updateInfo();
  };

  function drawStrip() {
    // 标题
    p.noStroke();
    p.fill('#d8d5cf');
    p.textSize(13);
    p.textAlign(p.LEFT, p.TOP);
    p.text('临界带里的零点', OX, 26);
    p.fill('#8f8c84');
    p.textSize(10);
    p.text('拖动探针，看 |ζ| 在零点处塌陷', OX, 42);

    // 临界带底色（0 < σ < 1）
    p.fill('#1d1d23');
    p.noStroke();
    p.rect(OX, OY, PW, PH, 4);

    // 网格：σ 轴刻度
    p.stroke('#2c2c34');
    p.strokeWeight(1);
    for (let v = 0; v <= 1.0001; v += 0.25) {
      const x = p.map(v, 0, 1, OX, OX + PW);
      p.line(x, OY, x, OY + PH);
    }
    for (let v = 0; v <= 50; v += 10) {
      const y = p.map(v, 0, 50, OY + PH, OY);
      p.line(OX, y, OX + PW, y);
    }

    // 边框
    p.stroke('#3a3a45');
    p.noFill();
    p.rect(OX, OY, PW, PH, 4);

    // 轴线与刻度文字
    p.noStroke();
    p.fill('#8f8c84');
    p.textSize(10);
    p.textAlign(p.CENTER, p.TOP);
    for (let v = 0; v <= 1.0001; v += 0.5) {
      const x = p.map(v, 0, 1, OX, OX + PW);
      p.text(v.toFixed(1), x, OY + PH + 6);
    }
    p.textAlign(p.RIGHT, p.CENTER);
    for (let v = 0; v <= 50; v += 10) {
      const y = p.map(v, 0, 50, OY + PH, OY);
      p.text(String(v), OX - 6, y);
    }
    p.textAlign(p.LEFT, p.TOP);
    p.text('σ', OX + PW + 8, OY + PH - 4);
    p.text('t', OX + PW + 8, OY - 2);

    // 临界线 σ = 1/2
    const cx = p.map(0.5, 0, 1, OX, OX + PW);
    p.stroke('#a78bfa');
    p.strokeWeight(1.5);
    p.drawingContext.setLineDash([6, 4]);
    p.line(cx, OY, cx, OY + PH);
    p.drawingContext.setLineDash([]);
    p.noStroke();
    p.fill('#a78bfa');
    p.textSize(10);
    p.textAlign(p.LEFT, p.TOP);
    p.text('Re(s) = 1/2', cx + 5, OY + 4);

    // 已核验的零点
    for (const zt of ZEROS) {
      const zy = p.map(zt, 0, 50, OY + PH, OY);
      p.fill('#7ee787');
      p.noStroke();
      p.circle(cx, zy, 4);
    }

    // 探针
    const px = p.map(sigma, 0, 1, OX, OX + PW);
    const py = p.map(t, 0, 50, OY + PH, OY);
    const az = zetaAbs(sigma, t);
    const near = az < 0.35;
    p.stroke('#f78166');
    p.strokeWeight(1);
    p.noFill();
    p.circle(px, py, 14);
    p.noStroke();
    p.fill(near ? '#7ee787' : '#f78166');
    p.circle(px, py, 7);
  }

  function drawStages() {
    p.noStroke();
    p.fill('#d8d5cf');
    p.textSize(13);
    p.textAlign(p.LEFT, p.TOP);
    p.text('一次机器验证的四道关', CX, 26);
    p.fill('#8f8c84');
    p.textSize(10);
    p.text('点击看每一关在挡什么', CX, 42);

    for (let i = 0; i < STAGES.length; i++) {
      const r = stageRect(i);
      const on = i === activeStage;
      const hov = i === hoverStage;

      p.fill(on ? '#26232e' : (hov ? '#202027' : '#1c1c22'));
      p.stroke(on ? '#a78bfa' : '#33333d');
      p.strokeWeight(on ? 1.5 : 1);
      p.rect(r.x, r.y, r.w, r.h, 6);

      // 序号圆
      p.noStroke();
      p.fill(on ? '#a78bfa' : '#3a3a45');
      p.circle(r.x + 20, r.y + 22, 22);
      p.fill(on ? '#16161a' : '#d8d5cf');
      p.textSize(12);
      p.textAlign(p.CENTER, p.CENTER);
      p.text(STAGES[i].tag, r.x + 20, r.y + 22);

      // 文字
      p.textAlign(p.LEFT, p.TOP);
      p.fill(on ? '#efe9ff' : '#d8d5cf');
      p.textSize(12);
      p.text(STAGES[i].name, r.x + 38, r.y + 12);
      p.fill('#8f8c84');
      p.textSize(9.5);
      p.text(STAGES[i].sub, r.x + 38, r.y + 30);

      // 状态点
      p.fill(on ? '#7ee787' : '#3a3a45');
      p.circle(r.x + r.w - 14, r.y + 16, 6);
    }

    // 底部提示
    p.noStroke();
    p.fill('#5c5952');
    p.textSize(9.5);
    p.textAlign(p.LEFT, p.TOP);
    p.text('绿色点：已核验的非平凡零点（前 10 个）', OX, 470);
  }

  function updateInfo() {
    const az = zetaAbs(sigma, t);
    const s = STAGES[activeStage];
    const zetaTxt = az < 0.05 ? '≈ 0' : az.toFixed(3);
    info.set(
      `σ = ${sigma.toFixed(2)}　t = ${t.toFixed(2)}　|ζ| = ${zetaTxt}　·　` +
      `${s.tag} ${s.name}：${s.short}`
    );
  }
};

new p5(sketch);
