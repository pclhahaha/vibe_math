// f32x4 vs f64x2 vs scalar — is the SIMD slowdown a lane-width issue?
import {
  heat_solve_scalar, heat_solve_simd,
  heat_solve_f32_scalar, heat_solve_f32_simd,
} from '../pkg-node/vibe_wasm.js';

const n = 240, k = 0.45, steps = 12500;
const init64 = new Float64Array(n);
const init32 = new Float32Array(n);
for (let i = 0; i < n; i++) {
  const v = Math.sin(Math.PI * i / (n - 1));
  init64[i] = v; init32[i] = v;
}

function measure(fn, reps = 15) {
  fn(); fn();
  const times = [];
  for (let r = 0; r < reps; r++) {
    const t0 = process.hrtime.bigint();
    fn();
    times.push(Number(process.hrtime.bigint() - t0) / 1e6);
  }
  times.sort((a, b) => a - b);
  return times[Math.floor(reps / 2)];
}

const f64s = measure(() => heat_solve_scalar(init64, k, steps));
const f64v = measure(() => heat_solve_simd(init64, k, steps));
const f32s = measure(() => heat_solve_f32_scalar(init32, k, steps));
const f32v = measure(() => heat_solve_f32_simd(init32, k, steps));

console.log('heat equation, n=240, steps=12500 (median ms)');
console.log('  f64 scalar   ', f64s.toFixed(3));
console.log('  f64x2 SIMD   ', f64v.toFixed(3), ` (${(f64s / f64v).toFixed(2)}x vs f64 scalar)`);
console.log('  f32 scalar   ', f32s.toFixed(3), ` (${(f64s / f32s).toFixed(2)}x vs f64 scalar)`);
console.log('  f32x4 SIMD   ', f32v.toFixed(3), ` (${(f32s / f32v).toFixed(2)}x vs f32 scalar, ${(f64s / f32v).toFixed(2)}x vs f64 scalar)`);

// correctness: f32 vs f64 loose tolerance
const a = heat_solve_scalar(init64, k, steps);
const b = heat_solve_f32_simd(init32, k, steps);
let maxErr = 0;
for (let i = 0; i < n; i++) maxErr = Math.max(maxErr, Math.abs(a[i] - b[i]));
console.log(`\nf64 vs f32x4 max |diff| = ${maxErr.toExponential(2)} (f32 precision floor ~1e-7)`);
