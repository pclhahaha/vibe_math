// PDE heat equation: JS vs Rust scalar vs Rust SIMD(f64x2).
// Mirrors solveHeat() in src/sketches/pde.js:
//   u_next[i] = u[i] + k*(u[i+1] - 2*u[i] + u[i-1]),  k = 0.45
import { heat_solve_scalar, heat_solve_simd } from '../pkg-node/vibe_wasm.js';

function heatJS(init, k, steps) {
  const n = init.length;
  let u = Float64Array.from(init);
  let scratch = new Float64Array(n);
  for (let s = 0; s < steps; s++) {
    for (let i = 1; i < n - 1; i++) {
      scratch[i] = u[i] + k * (u[i + 1] - 2 * u[i] + u[i - 1]);
    }
    scratch[0] = 0; scratch[n - 1] = 0;
    const t = u; u = scratch; scratch = t;   // two-buffer swap, same as Rust
  }
  return u;
}

function initProfile(n) {
  const f = new Float64Array(n);
  for (let i = 0; i < n; i++) f[i] = Math.sin(Math.PI * i / (n - 1));
  return f;
}

function bench(fn, runs) {
  fn(); // warm
  const t0 = process.hrtime.bigint();
  for (let i = 0; i < runs; i++) fn();
  return Number(process.hrtime.bigint() - t0) / 1e6 / runs;
}

const K = 0.45;
console.log('Heat equation, k=0.45 — JS vs Rust scalar vs Rust SIMD(f64x2)');
console.log('   n   steps   JS(ms)  RS-scalar  RS-simd  simd/scalar  simd/js');
for (const [n, steps, runs] of [[240, 12500, 3], [1000, 2000, 3], [2000, 1000, 2]]) {
  const init = initProfile(n);
  const js = bench(() => heatJS(init, K, steps), runs);
  const rs = bench(() => heat_solve_scalar(init, K, steps), runs);
  const sm = bench(() => heat_solve_simd(init, K, steps), runs);
  console.log(
    String(n).padStart(4),
    String(steps).padStart(7),
    js.toFixed(2).padStart(8),
    rs.toFixed(2).padStart(10),
    sm.toFixed(2).padStart(8),
    (rs / sm).toFixed(2).padStart(12) + 'x',
    (js / sm).toFixed(2).padStart(8) + 'x'
  );
}

// sanity: simd must match scalar
const init = initProfile(240);
const a = heat_solve_scalar(init, K, 100);
const b = heat_solve_simd(init, K, 100);
let maxErr = 0;
for (let i = 0; i < a.length; i++) maxErr = Math.max(maxErr, Math.abs(a[i] - b[i]));
console.log(`\nscalar vs simd max |diff| = ${maxErr.toExponential(2)}`);
