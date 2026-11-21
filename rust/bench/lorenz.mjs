// Lorenz trajectory: three implementations compared.
//   1. JS + object array   — what src/sketches/lorenz-attractor.js does today
//   2. JS + Float64Array   — same algorithm, no per-point objects
//   3. WASM + Float64Array — the Rust port
// This separates "Rust speed" from "data-structure win".
import { lorenz_trajectory } from '../pkg-node/vibe_wasm.js';

const STEPS = 8000, SKIP = 2000, DT = 0.008;
const KEPT = STEPS - SKIP - 1;   // i = SKIP+1 .. STEPS-1

// --- 1. current JS: array of {x,y,z} objects ---
function genTrajObjects(x0, y0, z0, rho) {
  const arr = [];
  let xx = x0, yy = y0, zz = z0;
  for (let i = 0; i < STEPS; i++) {
    const dx = 10 * (yy - xx), dy = xx * (rho - zz) - yy, dz = xx * yy - 8 * zz / 3;
    xx += dx * DT; yy += dy * DT; zz += dz * DT;
    if (i > SKIP) arr.push({ x: xx, y: yy, z: zz });
  }
  return arr;
}

// --- 2. JS with a flat Float64Array ---
function genTrajFlat(x0, y0, z0, rho) {
  const out = new Float64Array(KEPT * 3);
  let xx = x0, yy = y0, zz = z0, w = 0;
  for (let i = 0; i < STEPS; i++) {
    const dx = 10 * (yy - xx), dy = xx * (rho - zz) - yy, dz = xx * yy - 8 * zz / 3;
    xx += dx * DT; yy += dy * DT; zz += dz * DT;
    if (i > SKIP) { out[w++] = xx; out[w++] = yy; out[w++] = zz; }
  }
  return out;
}

function bench(label, fn, runs = 200) {
  for (let i = 0; i < 20; i++) fn();          // warmup / JIT
  const t0 = process.hrtime.bigint();
  for (let i = 0; i < runs; i++) fn();
  const ms = Number(process.hrtime.bigint() - t0) / 1e6 / runs;
  console.log(`${label.padEnd(24)} ${ms.toFixed(4)} ms/call`);
  return ms;
}

console.log('--- Lorenz trajectory, 8000 steps (5999 kept), 200 runs ---');
const a = bench('JS + objects', () => genTrajObjects(0.1, 0, 0, 28));
const b = bench('JS + Float64Array', () => genTrajFlat(0.1, 0, 0, 28));
const c = bench('WASM + Float64Array', () => lorenz_trajectory(0.1, 0, 0, 28, STEPS, DT, SKIP));

console.log('\n--- relative ---');
console.log(`JS-float vs JS-objects : ${(a / b).toFixed(2)}x`);
console.log(`WASM vs JS-objects     : ${(a / c).toFixed(2)}x  <- straight port`);
console.log(`WASM vs JS-float       : ${(b / c).toFixed(2)}x  <- pure Rust speed`);

// sanity: same output
const jsOut = genTrajFlat(0.1, 0, 0, 28);
const rsOut = lorenz_trajectory(0.1, 0, 0, 28, STEPS, DT, SKIP);
let maxErr = 0;
for (let i = 0; i < Math.min(jsOut.length, rsOut.length); i++) {
  maxErr = Math.max(maxErr, Math.abs(jsOut[i] - rsOut[i]));
}
console.log(`\nlength JS=${jsOut.length} WASM=${rsOut.length}, max |diff| = ${maxErr.toExponential(2)}`);
