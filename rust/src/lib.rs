//! Rust/WASM compute kernels for vibe_math sketches.
//!
//! Rule of thumb when porting a sketch: only move pure numeric loops here.
//! Anything that touches p5.js, the DOM, or per-frame object allocation stays
//! in JS.

use wasm_bindgen::prelude::*;

/// Escape-time Julia set on an n×n grid.
///
/// Mirrors `juliaIter` in `src/sketches/complex-dynamics.js`:
///   z -> z^2 + c, starting from each grid point z0, up to `max_iter` steps.
///
/// Returns a row-major `Vec<u16>` of length `n*n`.
/// `u16::MAX` marks a point that did not escape ("bounded"); the JS version
/// signals the same case with -1.
#[wasm_bindgen]
pub fn julia_set(
    c_re: f64,
    c_im: f64,
    cx: f64,
    cy: f64,
    span: f64,
    n: usize,
    max_iter: u32,
) -> Vec<u16> {
    let mut out = vec![0u16; n * n];
    let inv_n = 1.0 / n as f64;
    for py in 0..n {
        let zi0 = cy + span * (0.5 - py as f64 * inv_n);
        let row = py * n;
        for px in 0..n {
            let zr0 = cx + span * (px as f64 * inv_n - 0.5);
            let (mut zr, mut zi) = (zr0, zi0);
            let mut k = 0u32;
            while k < max_iter {
                let zr2 = zr * zr;
                let zi2 = zi * zi;
                if zr2 + zi2 > 16.0 {
                    break;
                }
                zi = 2.0 * zr * zi + c_im;
                zr = zr2 - zi2 + c_re;
                k += 1;
            }
            out[row + px] = if k >= max_iter { u16::MAX } else { k as u16 };
        }
    }
    out
}

/// Escape-time Mandelbrot set over an explicit complex rectangle.
///
/// `re0/re1`, `im0/im1` define the window; returns `w*h` row-major `u16`.
#[wasm_bindgen]
pub fn mandelbrot(
    re0: f64,
    re1: f64,
    im0: f64,
    im1: f64,
    w: usize,
    h: usize,
    max_iter: u32,
) -> Vec<u16> {
    let mut out = vec![0u16; w * h];
    let inv_w = 1.0 / w as f64;
    let inv_h = 1.0 / h as f64;
    for py in 0..h {
        let ci = im1 + (im0 - im1) * py as f64 * inv_h;
        let row = py * w;
        for px in 0..w {
            let cr = re0 + (re1 - re0) * px as f64 * inv_w;
            let (mut zr, mut zi) = (0.0f64, 0.0f64);
            let mut k = 0u32;
            while k < max_iter {
                let zr2 = zr * zr;
                let zi2 = zi * zi;
                if zr2 + zi2 > 4.0 {
                    break;
                }
                zi = 2.0 * zr * zi + ci;
                zr = zr2 - zi2 + cr;
                k += 1;
            }
            out[row + px] = if k >= max_iter { u16::MAX } else { k as u16 };
        }
    }
    out
}

/// Langevin-ish 2D random walk sample, used by brownian-motion / percolation
/// style sketches that currently allocate one array of objects per frame.
///
/// Returns interleaved `[x0, y0, x1, y1, ...]` as `f64` so JS can wrap it in a
/// Float64Array without allocating 10k small objects.
#[wasm_bindgen]
pub fn random_walk_2d(
    x0: f64,
    y0: f64,
    steps: usize,
    step_size: f64,
    seed: u32,
) -> Vec<f64> {
    let mut out = Vec::with_capacity(steps * 2);
    let mut state = seed as u64 | 1;
    let mut x = x0;
    let mut y = y0;
    for _ in 0..steps {
        // xorshift64* — cheap deterministic PRNG so results are reproducible.
        state ^= state >> 12;
        state ^= state << 25;
        state ^= state >> 27;
        let r = (state.wrapping_mul(0x2545F4914F6CDD1D) >> 11) as f64 / (1u64 << 53) as f64;
        let angle = r * std::f64::consts::TAU;
        x += step_size * angle.cos();
        y += step_size * angle.sin();
        out.push(x);
        out.push(y);
    }
    out
}

/// Lorenz trajectory sampled with fixed-step Euler, matching
/// `genTraj` in `src/sketches/lorenz-attractor.js`.
///
/// The JS version builds an array of `{x,y,z}` objects (one per point, ~6000
/// allocations per call, re-run on every slider tick). This returns one flat
/// `Float64Array` of interleaved `[x,y,z,...]` instead: no per-point objects,
/// no GC pressure in the draw loop.
#[wasm_bindgen]
pub fn lorenz_trajectory(
    x0: f64,
    y0: f64,
    z0: f64,
    rho: f64,
    steps: usize,
    dt: f64,
    skip: usize,
) -> Vec<f64> {
    let mut out = Vec::with_capacity(steps.saturating_sub(skip) * 3);
    let (mut xx, mut yy, mut zz) = (x0, y0, z0);
    for i in 0..steps {
        let dx = 10.0 * (yy - xx);
        let dy = xx * (rho - zz) - yy;
        let dz = xx * yy - 8.0 * zz / 3.0;
        xx += dx * dt;
        yy += dy * dt;
        zz += dz * dt;
        if i > skip {
            out.push(xx);
            out.push(yy);
            out.push(zz);
        }
    }
    out
}


// ---------------------------------------------------------------------------
// 1D heat equation (explicit FTCS), matching `solveHeat` in pde.js:
//   u_next[i] = u[i] + k * (u[i+1] - 2*u[i] + u[i-1]),  u[0] = u[n-1] = 0
//
// Two implementations: scalar and SIMD. The SIMD one is the actual experiment:
// WASM SIMD128 gives 2 f64 lanes, so the theoretical ceiling here is 2x.
// ---------------------------------------------------------------------------

/// Scalar reference implementation.
#[wasm_bindgen]
pub fn heat_solve_scalar(init: &[f64], k: f64, steps: usize) -> Vec<f64> {
    let n = init.len();
    let mut u = init.to_vec();
    let mut scratch = vec![0.0f64; n];
    for _ in 0..steps {
        for i in 1..n - 1 {
            scratch[i] = u[i] + k * (u[i + 1] - 2.0 * u[i] + u[i - 1]);
        }
        scratch[0] = 0.0;
        scratch[n - 1] = 0.0;
        std::mem::swap(&mut u, &mut scratch);
    }
    u
}

#[cfg(target_arch = "wasm32")]
use core::arch::wasm32::{f64x2_add, f64x2_mul, f64x2_splat, f64x2_sub, v128, v128_load, v128_store};

/// SIMD (f64x2) implementation. Same math, two lanes at a time.
#[cfg(target_arch = "wasm32")]
#[wasm_bindgen]
pub fn heat_solve_simd(init: &[f64], k: f64, steps: usize) -> Vec<f64> {
    let n = init.len();
    let mut u = init.to_vec();
    let mut scratch = vec![0.0f64; n];
    for _ in 0..steps {
        unsafe { heat_step_simd(&u, &mut scratch, k) };
        scratch[0] = 0.0;
        scratch[n - 1] = 0.0;
        std::mem::swap(&mut u, &mut scratch);
    }
    u
}

#[cfg(target_arch = "wasm32")]
#[target_feature(enable = "simd128")]
unsafe fn heat_step_simd(u: &[f64], out: &mut [f64], k: f64) {
    let n = u.len();
    let kk = f64x2_splat(k);
    let two = f64x2_splat(2.0);
    let mut i = 1usize;
    while i + 1 < n - 1 {
        let u0 = v128_load(u.as_ptr().add(i - 1) as *const v128);
        let u1 = v128_load(u.as_ptr().add(i) as *const v128);
        let u2 = v128_load(u.as_ptr().add(i + 1) as *const v128);
        // out = u1 + k * (u2 - 2*u1 + u0)
        let d = f64x2_add(f64x2_sub(u2, f64x2_mul(two, u1)), u0);
        let r = f64x2_add(u1, f64x2_mul(kk, d));
        v128_store(out.as_mut_ptr().add(i) as *mut v128, r);
        i += 2;
    }
    while i < n - 1 {
        out[i] = u[i] + k * (u[i + 1] - 2.0 * u[i] + u[i - 1]);
        i += 1;
    }
}

// ---------------------------------------------------------------------------
// f32 variant of the heat solver. f32x4 is the native WASM SIMD width
// (4 lanes), unlike f64x2 (2 lanes). Included to test whether the f64x2
// slowdown is a lane-width problem or a general WASM-SIMD problem.
// ---------------------------------------------------------------------------

/// f32 scalar reference (same scheme, lower precision).
#[wasm_bindgen]
pub fn heat_solve_f32_scalar(init: &[f32], k: f32, steps: usize) -> Vec<f32> {
    let n = init.len();
    let mut u = init.to_vec();
    let mut scratch = vec![0.0f32; n];
    for _ in 0..steps {
        for i in 1..n - 1 {
            scratch[i] = u[i] + k * (u[i + 1] - 2.0 * u[i] + u[i - 1]);
        }
        scratch[0] = 0.0;
        scratch[n - 1] = 0.0;
        std::mem::swap(&mut u, &mut scratch);
    }
    u
}

#[cfg(target_arch = "wasm32")]
use core::arch::wasm32::{f32x4_add, f32x4_mul, f32x4_splat, f32x4_sub};

/// f32x4 SIMD implementation (4 lanes).
#[cfg(target_arch = "wasm32")]
#[wasm_bindgen]
pub fn heat_solve_f32_simd(init: &[f32], k: f32, steps: usize) -> Vec<f32> {
    let n = init.len();
    let mut u = init.to_vec();
    let mut scratch = vec![0.0f32; n];
    for _ in 0..steps {
        unsafe { heat_step_f32_simd(&u, &mut scratch, k) };
        scratch[0] = 0.0;
        scratch[n - 1] = 0.0;
        std::mem::swap(&mut u, &mut scratch);
    }
    u
}

#[cfg(target_arch = "wasm32")]
#[target_feature(enable = "simd128")]
unsafe fn heat_step_f32_simd(u: &[f32], out: &mut [f32], k: f32) {
    let n = u.len();
    let kk = f32x4_splat(k);
    let two = f32x4_splat(2.0);
    let mut i = 1usize;
    while i + 3 < n - 1 {
        let u0 = v128_load(u.as_ptr().add(i - 1) as *const v128);
        let u1 = v128_load(u.as_ptr().add(i) as *const v128);
        let u2 = v128_load(u.as_ptr().add(i + 1) as *const v128);
        let d = f32x4_add(f32x4_sub(u2, f32x4_mul(two, u1)), u0);
        let r = f32x4_add(u1, f32x4_mul(kk, d));
        v128_store(out.as_mut_ptr().add(i) as *mut v128, r);
        i += 4;
    }
    while i < n - 1 {
        out[i] = u[i] + k * (u[i + 1] - 2.0 * u[i] + u[i - 1]);
        i += 1;
    }
}
