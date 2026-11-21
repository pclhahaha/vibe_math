// Verify the surprising PDE result:
//   Rust scalar ~4x faster than JS, hand-written f64x2 SIMD *slower* than scalar.
// Checks correctness of all three + re-measures with more repetitions.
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
    const t = u; u = scratch; scratch = t;
  }
  return u;
}

const n = 240, k = 0.45, steps = 12500;
const init = new Float64Array(n);
for (let i = 0; i < n; i++) init[i] = Math.sin(Math.PI * i / (n - 1));

// --- correctness of all three ---
const js = heatJS(init, k, steps);
const rs = heat_solve_scalar(init, k, steps);
const sm = heat_solve_simd(init, k, steps);
const err = (a, b) => { let m = 0; for (let i = 0; i < a.length; i++) m = Math.max(m, Math.abs(a[i] - b[i])); return m; };
console.log('max |JS - RustScalar| =', err(js, rs).toExponential(2));
console.log('max |RustScalar - SIMD| =', err(rs, sm).toExponential(2));
console.log('sum JS        =', Array.from(js).reduce((a, b) => a + b, 0).toFixed(10));
console.log('sum RustScalar=', Array.from(rs).reduce((a, b) => a + b, 0).toFixed(10));

// --- repeated measurement, report min (least noisy) ---
function measure(fn, reps = 15) {
  fn(); fn();                                // warm
  const times = [];
  for (let r = 0; r < reps; r++) {
    const t0 = process.hrtime.bigint();
    fn();
    times.push(Number(process.hrtime.bigint() - t0) / 1e6);
  }
  times.sort((a, b) => a - b);
  return { min: times[0], median: times[Math.floor(reps / 2)] };
}

const mJs = measure(() => heatJS(init, k, steps));
const mRs = measure(() => heat_solve_scalar(init, k, steps));
const mSm = measure(() => heat_solve_simd(init, k, steps));

console.log('\nmeasure (median / min, ms):');
console.log('  JS          ', mJs.median.toFixed(3), '/', mJs.min.toFixed(3));
console.log('  Rust scalar ', mRs.median.toFixed(3), '/', mRs.min.toFixed(3));
console.log('  Rust SIMD   ', mSm.median.toFixed(3), '/', mSm.min.toFixed(3));
console.log('\nspeedup (median):');
console.log('  Rust scalar vs JS :', (mJs.median / mRs.median).toFixed(2) + 'x');
console.log('  SIMD vs scalar    :', (mRs.median / mSm.median).toFixed(2) + 'x');
console.log('  SIMD vs JS        :', (mJs.median / mSm.median).toFixed(2) + 'x');
