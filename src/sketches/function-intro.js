// Function intro — vertical line test, live.
// Blue parabola y = x^2 - 2 is a function (one intersection).
// Orange circle x^2 + y^2 = 4 is NOT (two intersections in the middle).
import p5 from 'p5';
import { sketchInfo } from '../shared/p5-helpers.js';

const sketch = (p) => {
  let __tx = -1e5, __ty = -1e5;
  p.__touch = false;
  const __sync = () => { if (p.touches && p.touches[0]) { __tx = p.touches[0].x; __ty = p.touches[0].y; } p.mouseX = __tx; p.mouseY = __ty; };
  p.touchStarted = () => { p.__touch = true; __sync(); if (typeof p.mousePressed === 'function') p.mousePressed(); return false; };
  p.touchMoved = () => { __sync(); if (typeof p.mouseDragged === 'function') p.mouseDragged(); return false; };
  p.touchEnded = () => { if (typeof p.mouseReleased === 'function') p.mouseReleased(); return false; };

  const U = 62;         // px per unit
  let vx = 0.8;         // vertical scan line position (world units)
  let info;

  const trackMouse = () => {
    vx = p.constrain((p.mouseX - p.width / 2) / U, -2.7, 2.7);
  };

  p.setup = () => {
    p.pixelDensity(Math.min(window.devicePixelRatio || 1, 2));
    p.createCanvas(560, 460).parent('p5canvas');
    info = sketchInfo();

    const col = document.querySelector('.sketch-col');
    const hint = document.createElement('div');
    hint.style.cssText = 'font-size:.78em;color:#6e7681;margin:6px 0';
    hint.textContent = '拖动鼠标（或手指）左右移动竖线，看它与两条曲线各交几个点。';
    if (col) col.appendChild(hint);
  };

  p.draw = () => {
    p.background('#0d1117');
    const cx = p.width / 2;
    const cy = p.height / 2;

    p.push();
    p.translate(cx, cy);
    p.scale(1, -1);

    // grid
    p.stroke('#161b22'); p.strokeWeight(1);
    for (let i = -4; i <= 4; i++) {
      p.line(i * U, -3.4 * U, i * U, 3.4 * U);
      p.line(-4.4 * U, i * U, 4.4 * U, i * U);
    }
    // axes
    p.stroke('#30363d'); p.strokeWeight(1.3);
    p.line(-4.4 * U, 0, 4.4 * U, 0);
    p.line(0, -3.4 * U, 0, 3.4 * U);

    // parabola y = x^2 - 2  (blue, IS a function)
    p.stroke('#58a6ff'); p.strokeWeight(2.6); p.noFill();
    p.beginShape();
    for (let x = -2.6; x <= 2.6; x += 0.02) {
      p.vertex(x * U, (x * x - 2) * U);
    }
    p.endShape();

    // circle x^2 + y^2 = 4  (orange, NOT a function)
    p.stroke('#f78166'); p.strokeWeight(2.6);
    p.beginShape();
    for (let a = 0; a <= Math.PI * 2 + 0.01; a += 0.03) {
      p.vertex(2 * Math.cos(a) * U, 2 * Math.sin(a) * U);
    }
    p.endShape(p.CLOSE);

    // scan line
    p.stroke('#e6edf3'); p.strokeWeight(1.5);
    p.drawingContext.setLineDash([5, 4]);
    p.line(vx * U, -3.2 * U, vx * U, 3.2 * U);
    p.drawingContext.setLineDash([]);

    // intersections with the parabola (always exactly one)
    let blueHits = 0;
    if (Math.abs(vx) <= 2.6) {
      const py = vx * vx - 2;
      p.noStroke(); p.fill('#79c0ff');
      p.circle(vx * U, py * U, 9);
      blueHits = 1;
    }

    // intersections with the circle (two in the middle, one at the edges)
    let orangeHits = 0;
    if (Math.abs(vx) <= 2.0001) {
      const dy = Math.sqrt(Math.max(0, 4 - vx * vx));
      p.noStroke(); p.fill('#f78166');
      p.circle(vx * U, dy * U, 9);
      orangeHits = 1;
      if (dy > 0.03) {
        p.circle(vx * U, -dy * U, 9);
        orangeHits = 2;
      }
    }

    p.pop();

    info.set(
      `竖线 x = ${vx.toFixed(2)}　　` +
      `蓝(抛物线) 交点 ${blueHits} 个 → 是函数　　` +
      `橙(圆) 交点 ${orangeHits} 个${orangeHits >= 2 ? ' → 不是函数' : ''}　　` +
      `· 竖线任意扫：蓝线永远 1 个交点，橙线中间会出现 2 个`
    );
  };

  p.mouseMoved = () => trackMouse();
  p.mouseDragged = () => trackMouse();
};

new p5(sketch);
