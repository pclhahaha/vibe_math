// Sweep: at what problem size does WASM start to win?
import { julia_set } from '../pkg-node/vibe_wasm.js';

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

function bench(fn, runs) {
  for (let i = 0; i < 2; i++) fn();
  const t0 = process.hrtime.bigint();
  for (let i = 0; i < runs; i++) fn();
  return Number(process.hrtime.bigint() - t0) / 1e6 / runs;
}

console.log('Julia set, maxIter=120 — JS vs WASM across grid sizes');
console.log('N'.padStart(6), 'JS(ms)'.padStart(10), 'WASM(ms)'.padStart(10), 'speedup'.padStart(9));
for (const N of [200, 400, 800, 1200, 1600, 2000]) {
  const runs = N <= 400 ? 10 : N <= 1200 ? 4 : 2;
  const js = bench(() => juliaSetJS(-0.8, 0.156, 0, 0, 3.6, N, 120), runs);
  const rs = bench(() => julia_set(-0.8, 0.156, 0, 0, 3.6, N, 120), runs);
  console.log(String(N).padStart(6), js.toFixed(2).padStart(10), rs.toFixed(2).padStart(10), (js / rs).toFixed(2).padStart(9) + 'x');
}
