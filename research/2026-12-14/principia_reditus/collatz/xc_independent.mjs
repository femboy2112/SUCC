// xc_independent.mjs -- independent second check for the XC track (different language and
// different algorithms from xc_probe.py):
//   (1) seed-side summation of the original weights omega over all odd x < X (Python uses words/nu),
//   (2) word enumeration by the APPEND recursion r_{wa} = r_w + 2^{K+1} t (Python uses the closed
//       formula and the 3-adic convolution),
//   (3) backward predecessor trees for P_{j,2}(y) (Python uses the forward 3-adic convolution),
//   (4) BigInt control searches (cycles found by search, not entered by hand),
//   (5) audit response: nu_n by the PREPEND recursion Z = 2^-b (1 + 3 Z') (Python uses the append
//       recursion with periodic-class weights) and Tao's oscillation Osc_{m,n} both directly and by the
//       typical-set lower bound 2 max_k (top-k atom mass - k 3^(m-n)) used in the proof of XC-14,
//   (6) audit response: positive rational anchors with a fixed odd denominator D = 2^K - 3^j (BigInt
//       numerators only; Python uses Fractions): states < 3 and the GA defect gap over one period.
// Floating-point fields are NUMERICAL; BigInt fields are exact.  Writes xc_independent_out.json.
// Usage: node xc_independent.mjs [--fast]
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const FAST = process.argv.includes('--fast');
const OUT = { _meta: { script: 'xc_independent.mjs', node: process.version, fast: FAST } };
const t0 = Date.now();
const log = (...a) => console.log(`[${((Date.now() - t0) / 1000).toFixed(1)}s]`, ...a);
const P2 = []; for (let k = 0; k <= 1100; k++) P2.push(2 ** k);
const P3 = []; for (let k = 0; k <= 64; k++) P3.push(3 ** k);
const LIM = 2 ** 53;

function kahan() { return { s: 0, c: 0 }; }
function kadd(acc, v) { const y = v - acc.c; const t = acc.s + y; acc.c = (t - acc.s) - y; acc.s = t; }

// ---------------- (1) seed side ----------------
function omega(x) {   // (8/pi^2) sum_{l>=0} (2^{l+1} x - 1)^{-2}
  let s = 0; for (let l = 0; l < 40; l++) { const d = P2[l + 1] * x - 1; s += 1 / (d * d); }
  return 8 / (Math.PI * Math.PI) * s;
}
function gatePass(M, i, K, x) {   // M^{i+1} 2^{K} <= (3M+1)^i x, exact via BigInt when close
  const lhs = (i + 1) * Math.log(M) + K * Math.LN2, rhs = i * Math.log(3 * M + 1) + Math.log(x);
  if (Math.abs(lhs - rhs) > 1e-9 * Math.max(1, Math.abs(rhs))) return lhs < rhs;
  return BigInt(M) ** BigInt(i + 1) * (1n << BigInt(K)) <= BigInt(3 * M + 1) ** BigInt(i) * BigInt(x);
}
function seedSide() {
  const LOGX = FAST ? 20 : 24, X = 2 ** LOGX, JS = 40, Ms = [3, 5, 7, 9];
  const A = [], U3 = [], V3 = []; for (let j = 0; j <= JS; j++) { A.push(kahan()); U3.push(kahan()); V3.push(kahan()); }
  let pairs = 0, viol = 0, tauViol = 0, monoViol = 0, overflow = 0;
  const gfail = { 3: 0, 5: 0, 7: 0, 9: 0 };
  for (let x = 1; x < X; x += 2) {
    const w = omega(x); const bl = Math.floor(Math.log2(x)) + 1;
    let y = x, K = 0, tau = 0, prevMin = false;
    const gate = { 3: x >= 3, 5: x >= 5, 7: x >= 7, 9: x >= 9 };
    for (let j = 1; j <= JS; j++) {
      let t = 3 * y + 1; if (t >= LIM) { overflow++; break; }
      let a = 0; while (t % 2 === 0) { t /= 2; a++; }
      y = t; K += a;
      for (const M of Ms) if (gate[M] && !gatePass(M, j, K, x)) gate[M] = false;
      const minimal = x < P2[K + 1];
      if (minimal !== (y < 2 * P3[j])) viol++;
      if (prevMin && !minimal) monoViol++;
      if (minimal && tau === 0) tau = j;
      prevMin = minimal; pairs++;
      if (!minimal) { kadd(A[j], w); for (const M of Ms) if (!gate[M]) gfail[M]++; }
      if (gate[3]) { kadd(U3[j], w); if (minimal) kadd(V3[j], w); }
    }
    if (tau === 0 || tau > Math.max(1, bl - 1)) tauViol++;
  }
  // rigorous-in-exact-arithmetic tail of all odd seeds > X (evaluated in floats): c(1-1/(2X))^-2 / (2(X-1))
  const c = 8 / (3 * Math.PI * Math.PI);
  const tail = c * (1 - 1 / (2 * X)) ** -2 / (2 * (X - 1));
  const rows = [];
  for (let j = 1; j <= JS; j++) rows.push({ j, A_seed: A[j].s, three_j_A_seed: A[j].s * 3 ** j, U3: U3[j].s, V3: V3[j].s,
    U3_minus_V3_minus_A: U3[j].s - V3[j].s - A[j].s });
  return { status: 'NUMERICAL sums (float64, Kahan); identity checks exact', seeds: `odd x < 2^${LOGX}`, seed_tail_bound: tail,
           pairs_checked: pairs, xc01_violations: viol, monotone_violations: monoViol, tau_bound_violations: tauViol,
           overflow, nonminimal_gate_failures: gfail, rows };
}

// ---------------- (2) word enumeration by append recursion ----------------
function zeta2(u) {   // zeta(2,1+u), u in [0,1]; Euler-Maclaurin tail (NUMERICAL)
  const N = 16; let s = 0; for (let n = 1; n < N; n++) s += 1 / ((n + u) * (n + u));
  const b = N + u; return s + 1 / b + 1 / (2 * b * b) + 1 / (6 * b ** 3) - 1 / (30 * b ** 5) + 1 / (42 * b ** 7);
}
function wordSide() {
  const JW = FAST ? 7 : 9, KE = 16, rows = [];
  for (let j = 1; j <= JW; j++) {
    const Kmax = j + KE;
    const inv = [];   // inv[d][a] = 3^{-(d+1)} mod 2^a
    for (let d = 0; d < j; d++) { inv.push([]); for (let a = 0; a <= Kmax; a++) {
      if (a === 0) { inv[d].push(0); continue; }
      const m = 1n << BigInt(a); let e = 1n, b = 3n ** BigInt(d + 1) % m, k = (m >> 1n) - 1n; // phi(2^a)=2^{a-1}
      let r = 1n; let base = b; let ex = k; while (ex > 0n) { if (ex & 1n) r = r * base % m; base = base * base % m; ex >>= 1n; }
      inv[d].push(Number(r)); } }
    let mass = 0, E = 0, y3 = 0, leaves = 0, bad = 0;
    const stack = [[0, 0, 1, 1]];   // depth d, K, r (least positive odd), y (its endpoint)
    while (stack.length) {
      const [d, K, r, y] = stack.pop();
      if (d === j) {
        const w = 3 ** j * 4 ** -K; const u = r / P2[K + 1];
        mass += w; E += w * zeta2(u); if (y % 4 === 3) y3 += w; leaves++;
        if (!(y > 0 && y < 2 * P3[j])) bad++;
        continue;
      }
      for (let a = 1; K + a + (j - d - 1) <= Kmax; a++) {
        const m = P2[a]; const h = P2[a - 1] - (3 * y + 1) / 2;
        let t = (inv[d][a] * (((h % m) + m) % m)) % m;
        const Y = y + 2 * P3[d] * t; let s = 3 * Y + 1, v = 0; while (s % 2 === 0) { s /= 2; v++; }
        if (v !== a) { bad++; continue; }
        stack.push([d + 1, K + a, r + P2[K + 1] * t, s]);
      }
    }
    const miss = 1 - mass, z2 = Math.PI ** 2 / 6;
    rows.push({ j, leaves, K_max: Kmax, mass_enumerated: mass, E_bracket: [E + (z2 - 1) * miss, E + z2 * miss],
                P_y_equiv_3_mod_4_enumerated: y3 / mass, append_violations: bad });
    log(' words j', j, rows[rows.length - 1].E_bracket);
  }
  return { status: 'NUMERICAL (float64 weights and zeta; exact integer cylinders)', rows };
}

// ---------------- (3) backward predecessor trees ----------------
function backward() {
  const JB = FAST ? 5 : 6, AB = 24, ys = [1, 5, 7, 11, 13, 17, 23, 25, 29, 31], rows = [];
  for (let j = 1; j <= JB; j++) for (const y0 of ys) {
    let P = 0, leaves = 0;
    const rec = (m, v, wgt) => {   // v known modulo 3^m; m steps remain
      if (m === 0) { P += wgt; leaves++; return; }
      for (let a = 1; a <= AB; a++) {
        const num = P2[a] * v - 1; if (num % 3 !== 0) continue;
        const mod = P3[m - 1]; const v2 = ((num / 3) % mod + mod) % mod;
        rec(m - 1, m - 1 === 0 ? 0 : v2, wgt * 9 * 4 ** -a);
      }
    };
    if (y0 % 3 !== 0) rec(j, y0 % P3[j], 1);
    const bound = j * 2.4 ** (j - 1) * 3 * 4 ** -AB;
    rows.push({ j, y: y0, P_trunc: P, tail_bound: bound, leaves });
  }
  return { status: 'NUMERICAL sum with explicit truncation bound (a<=24)', rows };
}

// ---------------- (4) BigInt controls ----------------
const v2n = (n) => { let a = 0; while ((n & 1n) === 0n) { n >>= 1n; a++; } return a; };
function stepq(y, q) { let t = q * y + 1n; const a = v2n(t); return [t >> BigInt(a), a]; }   // >> floors; exact here
function cycleSearch(q, lo, hi, maxSteps, cap) {
  const found = new Map();
  for (let x0 = lo; x0 <= hi; x0 += 2) {
    let y = BigInt(x0); const seen = new Map(); let k = 0;
    while (k < maxSteps) {
      if (seen.has(y)) { // cycle: collect members
        const start = y; const mem = [start]; let z = stepq(start, q)[0];
        while (z !== start) { mem.push(z); z = stepq(z, q)[0]; }
        const key = mem.reduce((m, v) => (v < m ? v : m), mem[0]).toString();
        if (!found.has(key)) found.set(key, mem.map(String));
        break;
      }
      seen.set(y, k); y = stepq(y, q)[0]; k++;
      if (y > cap || y < -cap) break;
    }
  }
  return [...found.entries()].map(([k, v]) => ({ min: k, members: v, length: v.length }));
}
function controls() {
  const R = {};
  R.cycles_3x1_negative_seeds = cycleSearch(3n, -(FAST ? 20001 : 200001), -1, 2000, 10n ** 30n);
  R.cycles_5x1_positive_seeds = cycleSearch(5n, 1, FAST ? 2001 : 20001, 400, 10n ** 40n);
  // 2^k-1 family
  let famOK = true;
  for (let k = 2; k <= 64; k++) {
    const x = (1n << BigInt(k)) - 1n; let y = x, K = 0, tau = 0;
    for (let j = 1; j <= k + 2; j++) { const [ny, a] = stepq(y, 3n); y = ny; K += a; if (tau === 0 && x < (1n << BigInt(K + 1))) tau = j; }
    if (tau !== k - 1) famOK = false;
  }
  R.all_odd_prefix_tau_eq_k_minus_1 = famOK;
  // 5x+1 orbit of 7
  let y = 7n, K = 0, rep = false; const seen = new Set(['7']); const NS = FAST ? 2000 : 20000; let j = 0;
  for (j = 1; j <= NS; j++) { const [ny, a] = stepq(y, 5n); y = ny; K += a; const s = y.toString(); if (seen.has(s)) { rep = true; break; } seen.add(s); }
  R.fivex_orbit_7 = { odd_steps: Math.min(j, NS), repetition_found: rep, bits_final: y.toString(2).length, mean_gap: K / Math.min(j, NS) };
  // periodic-word census, same window as the Python census (j<=10, K<=ceil(j log2 3)+6)
  const JW = FAST ? 8 : 10; let pos = 0, neg = 0; const posInt = [], negInt = new Set(); let words = 0;
  const comb = (n, k, start, acc, f) => { if (acc.length === k) { f(acc); return; } for (let i = start; i <= n; i++) { acc.push(i); comb(n, k, i + 1, acc, f); acc.pop(); } };
  for (let jj = 1; jj <= JW; jj++) {
    const Kmax = Math.ceil(jj * Math.log2(3)) + 6;
    for (let KK = jj; KK <= Kmax; KK++) {
      const D = (1n << BigInt(KK)) - 3n ** BigInt(jj);
      comb(KK - 1, jj - 1, 1, [], (cuts) => {
        const pts = [0, ...cuts, KK]; let C = 0n, Kc = 0;
        for (let i = 0; i < jj; i++) { C = 3n * C + (1n << BigInt(Kc)); Kc += pts[i + 1] - pts[i]; }
        words++;
        if (D > 0n) { pos++; if (C % D === 0n) posInt.push((C / D).toString()); }
        else { neg++; if (C % D === 0n) negInt.add((C / D).toString()); }
      });
    }
  }
  R.census = { words, positive_anchors: pos, negative_anchors: neg, positive_integral_values: [...new Set(posInt)],
               negative_integral_values: [...negInt].map(Number).sort((a, b) => a - b) };
  return R;
}


// ---------------- (5) prepend-recursion nu_n, oscillation, typical-set lower bound ----------------
function nuPrepend(N, B) {
  let nu = new Float64Array([1]); const out = [nu];
  for (let n = 1; n <= N; n++) {
    const mod = P3[n], prev = P3[n - 1]; const nw = new Float64Array(mod);
    let inv2 = (mod + 1) / 2; let ib = 1;
    for (let b = 1; b <= B; b++) {
      ib = (ib * inv2) % mod; const pb = 3 * 4 ** (-b);
      for (let z = 0; z < prev; z++) { const v = nu[z]; if (v === 0) continue; nw[((1 + 3 * z) * ib) % mod] += pb * v; }
    }
    nu = nw; out.push(nu);
  }
  return out;
}
function oscillation() {
  const NMAX = FAST ? 9 : 13, rows = [];
  const NU = nuPrepend(NMAX, 40);
  for (const n of [6, 9, 12, 13]) {
    if (n > NMAX) continue;
    const nu = NU[n], N3 = P3[n];
    const sorted = Float64Array.from(nu).sort();  // ascending
    for (const m of [1, 2, 3, 4]) {
      const Pm = P3[m], cls = new Float64Array(Pm);
      for (let z = 0; z < N3; z++) cls[z % Pm] += nu[z];
      const f = 3 ** (m - n); const acc = kahan();
      for (let z = 0; z < N3; z++) kadd(acc, Math.abs(nu[z] - f * cls[z % Pm]));
      let pref = 0, best = 0;
      for (let k = 1; k <= N3; k++) { pref += sorted[N3 - k]; const v = pref - k * f; if (v > best) best = v; }
      rows.push({ n, m, Osc_direct: acc.s, typical_set_lower_bound: 2 * best });
    }
  }
  let mass = 0; for (const v of NU[NMAX]) mass += v;
  return { status: 'NUMERICAL (float64; gaps b<=40, plain truncation)', rows, mass_at_nmax: mass, nmax: NMAX };
}

// ---------------- (6) positive rational anchors, fixed odd denominator ----------------
function anchors() {
  const JA = FAST ? 5 : 6;
  const c = { positive_anchors: 0, integral: 0, some_odd_state_lt_3: 0, all_odd_states_ge_3_nonintegral: 0,
              defect_gap_fails_within_period: 0, defect_gap_holds_and_all_T_states_ge_3_nonintegral: 0 };
  const comb = (n, k, start, acc, f) => { if (acc.length === k) { f(acc); return; } for (let i = start; i <= n; i++) { acc.push(i); comb(n, k, i + 1, acc, f); acc.pop(); } };
  for (let jj = 1; jj <= JA; jj++) {
    const Kmax = Math.ceil(jj * Math.log2(3)) + 6;
    for (let KK = jj; KK <= Kmax; KK++) {
      const D = (1n << BigInt(KK)) - 3n ** BigInt(jj);
      if (D <= 0n) continue;
      comb(KK - 1, jj - 1, 1, [], (cuts) => {
        const pts = [0, ...cuts, KK]; let C = 0n, Kc = 0;
        for (let i = 0; i < jj; i++) { C = 3n * C + (1n << BigInt(Kc)); Kc += pts[i + 1] - pts[i]; }
        c.positive_anchors++;
        const integral = C % D === 0n; if (integral) c.integral++;
        const p0 = C; let p = C, f = 0n, lt3 = false, fail = false;
        for (let m = 0; m < KK; m++) {
          // D_m = r^2 (y-1)(y-2), r^2 = 4^m / 9^f ; fail iff 9*4^m (p-D)(p-2D) < 2 p0^2 9^f
          if (!fail && 9n * (1n << BigInt(2 * m)) * (p - D) * (p - 2n * D) < 2n * p0 * p0 * 9n ** f) fail = true;
          if (p & 1n) { if (p < 3n * D) lt3 = true; p = (3n * p + D) / 2n; f += 1n; } else { p = p / 2n; }
        }
        if (p !== p0) throw new Error('anchor not periodic');
        if (lt3) c.some_odd_state_lt_3++; else if (!integral) c.all_odd_states_ge_3_nonintegral++;
        if (fail) c.defect_gap_fails_within_period++; else if (!lt3 && !integral) c.defect_gap_holds_and_all_T_states_ge_3_nonintegral++;
      });
    }
  }
  return { status: 'PROVED-FINITE (BigInt)', j_max: JA, counts: c };
}

log('seed side'); OUT.seed_side = seedSide();
log('word side'); OUT.word_side = wordSide();
log('backward trees'); OUT.backward = backward();
log('controls'); OUT.controls = controls();
log('oscillation'); OUT.oscillation = oscillation();
log('anchors'); OUT.anchors = anchors();
OUT._meta.seconds = (Date.now() - t0) / 1000;
const ok = OUT.seed_side.xc01_violations === 0 && OUT.seed_side.monotone_violations === 0 && OUT.seed_side.tau_bound_violations === 0 &&
  OUT.seed_side.overflow === 0 && OUT.seed_side.nonminimal_gate_failures[3] === 0 && OUT.seed_side.nonminimal_gate_failures[5] === 0 &&
  OUT.seed_side.nonminimal_gate_failures[7] === 0 && OUT.seed_side.nonminimal_gate_failures[9] > 0 &&
  OUT.word_side.rows.every((r) => r.append_violations === 0) && OUT.controls.all_odd_prefix_tau_eq_k_minus_1;
OUT.verdict_ok = ok;
fs.writeFileSync(path.join(HERE, 'xc_independent_out.json'), JSON.stringify(OUT, null, 1));
log('wrote xc_independent_out.json; verdict_ok =', ok);
process.exit(ok ? 0 : 2);
