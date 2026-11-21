// Correctness + benchmark: Rust/WASM vs pure JS for the Julia set kernel.
// Run:  node rust/bench/compare.mjs
import { julia_set } from '../pkg-node/vibe_wasm.js';

// --- pure JS reference, copied from src/sketches/complex-dynamics.js ---
function juliaSetJS(cRe, cIm, cx, cy, span, N, maxIter) {
  const out = new Uint16Array(N * N);
  for (let py = 0; py < N; py++) {
    const zi0 = cy + span * (0.5 - py / N);
    for (let px = 0; px < N; px++) {
      const zr0 = cx + span * (px / N - 0.5);
      let zr = zr0, zi = zi0, k = 0;
      for (; k < maxIter; k++) {
        const zr2 = zr * zr, zi2 = zi * zi;
        if (zr2 + zi2 > 16) break;
        zi = 2 * zr * zi + cIm;
        zr = zr2 - zi2 + cRe;
      }
      out[py * N + px] = (k >= maxIter) ? 0xffff : k;
    }
  }
  return out;
}

const c = { re: -0.8, im: 0.156 };
const view = { cx: 0, cy: 0, span: 3.6 };
const maxIter = 120;

// ---------- correctness ----------
let mismatchTotal = 0;
for (const N of [50, 200, 400]) {
  const js = juliaSetJS(c.re, c.im, view.cx, view.cy, view.span, N, maxIter);
  const rs = julia_set(c.re, c.im, view.cx, view.cy, view.span, N, maxIter);
  let diff = 0;
  for (let i = 0; i < js.length; i++) if (js[i] !== rs[i]) diff++;
  mismatchTotal += diff;
  console.log(`N=${N}: ${js.length} px, mismatches = ${diff}`);
}
console.log(mismatchTotal === 0 ? 'RESULT: outputs identical ✓' : 'RESULT: MISMATCH ✗');

// ---------- benchmark ----------
console.log('\n--- benchmark (ms per call, 20 runs each) ---');
for (const N of [200, 400, 800]) {
  // warmup
  for (let i = 0; i < 3; i++) { juliaSetJS(c.re, c.im, 0, 0, 3.6, N, maxIter); julia_set(c.re, c.im, 0, 0, 3.6, N, maxIter); }

  const t0 = process.hrtime.bigint();
  for (let i = 0; i < 20; i++) juliaSetJS(c.re, c.im, 0, 0, 3.6, N, maxIter);
  const tJs = Number(process.hrtime.bigint() - t0) / 1e6;

  const t1 = process.hrtime.bigint();
  for (let i = 0; i < 20; i++) julia_set(c.re, c.im, 0, 0, 3.6, N, maxIter);
  const tRs = Number(process.hrtime.bigint() - t1) / 1e6;

  console.log(`N=${String(N).padStart(3)}  JS ${tJs.toFixed(1).padStart(7)} ms   WASM ${tRs.toFixed(1).padStart(7)} ms   speedup ${(tJs / tRs).toFixed(2)}x`);
}
