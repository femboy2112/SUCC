// XB track independent second check (Node.js, BigInt only for acceptance).
// Independent of xb_probe.py in algorithm and language:
//  (1) hex digits of alpha = pi/16 via MACHIN's formula pi = 16 atan(1/5) - 4 atan(1/239)
//      (BigInt fixed point with a rigorous floor-error bound), not via the BBP clock;
//  (2) BBP digit extraction at sampled positions (modular exponentiation + fixed point);
//  (3) Green energies by the naive O(B^2) pair sum (not the sorted formula), literal and
//      rationally mutated shells, and AP-energy invariance;
//  (4) lock depths by naive forward scanning (not the backward run-length recursion);
//  (5) Shallit Thm 8 counts by BigInt Euclid; the exact D=2 masking constant by a 16-term sum.
// Run: timeout 1800 nice -n 10 node xb_check.mjs     (after xb_probe.py; reads RECEIPT.json)
import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const T0 = Date.now();
const checks = [];
function check(name, ok, detail) {
  checks.push(detail === undefined ? { name, ok: !!ok } : { name, ok: !!ok, detail });
  console.log((ok ? 'PASS ' : 'FAIL ') + name + (detail === undefined ? '' : ' ' + JSON.stringify(detail)));
  return !!ok;
}
const sha = (s) => createHash('sha256').update(s).digest('hex');
const babs = (x) => (x < 0n ? -x : x);
function gcd(a, b) { a = babs(a); b = babs(b); while (b) { [a, b] = [b, a % b]; } return a; }
function red(n, d) { if (d < 0n) { n = -n; d = -d; } const g = gcd(n, d) || 1n; return [n / g, d / g]; }
function parseFrac(s) { const [n, d] = s.split('/').map(BigInt); return red(n, d); }
const feq = (a, b) => a[0] === b[0] && a[1] === b[1];

const receipt = JSON.parse(readFileSync(join(HERE, 'RECEIPT.json'), 'utf8'));
const NPY = receipt.B_digits.N_cert;
const pyDigits = readFileSync(join(HERE, 'alpha_hex_digits.txt'), 'utf8').trim();

// ---------------------------------------------------------------- (1) Machin
function atanInvScaled(m, S) {
  // returns [A, J]: S*atan(1/m) in (A - J - 1, A + J + 1)
  const M = BigInt(m), M2 = M * M;
  let p = S / M, A = 0n, j = 0n, sign = 1n, J = 0n;
  while (p > 0n) {
    const t = p / (2n * j + 1n);
    A += sign * t;
    p /= M2; j += 1n; sign = -sign; J += 1n;
  }
  return [A, J];
}
const Gp = 33100;
const S = 16n ** BigInt(Gp);
const [A5, J5] = atanInvScaled(5, S);
const [A239, J239] = atanInvScaled(239, S);
const center = 16n * A5 - 4n * A239;
const err = 16n * (J5 + 1n) + 4n * (J239 + 1n);
const lo = center - err, hi = center + err; // pi*16^G' in (lo, hi);  pi*16^G' = alpha*16^(G'+1)
const hl = lo.toString(16), hh = hi.toString(16);
let Nm = 0; while (Nm < hl.length && hl[Nm] === hh[Nm]) Nm++;
const mDigits = hl.slice(0, Nm);
check('N1 Machin-certified digits cover the BBP-certified range', Nm >= NPY, { N_machin: Nm, N_bbp_probe: NPY });
check('N2 Machin digits == BBP-clock digits (alpha_hex_digits.txt) on all common positions',
  mDigits.slice(0, NPY) === pyDigits.slice(0, NPY));
check('N3 sha256 of first N_cert Machin digits == receipt sha256', sha(mDigits.slice(0, NPY)) === receipt.B_digits.sha256_digits);
const D = mDigits.slice(0, NPY); // all later steps use the independently computed digits

// ---------------------------------------------------------------- (2) BBP digit extraction
function modpow(b, e, m) { // Numbers; m < 2^20 so products < 2^40 exact
  let r = 1 % m, x = b % m;
  while (e > 0) { if (e & 1) r = (r * x) % m; x = (x * x) % m; e = Math.floor(e / 2); }
  return r;
}
function bbpDigits(n, W = 160n, ndig = 16) {
  // frac(16^n alpha) = frac( sum_{k<=n} 16^(n-k) r(k) + T_n ), r(k) = 4/(8k-7)-2/(8k-4)-1/(8k-3)-1/(8k-2)
  const ONE = 1n << W;
  let X = 0n, errU = 0n;
  const parts = [[4n, 7], [-2n, 4], [-1n, 3], [-1n, 2]];
  for (const [c, off] of parts) {
    for (let k = 1; k <= n; k++) {
      const den = 8 * k - off;
      const rr = modpow(16, n - k, den);
      X += c * ((BigInt(rr) << W) / BigInt(den));
    }
    errU += babs(c) * BigInt(n);
  }
  // explicit tail k = n+1 .. n+40 (positive terms), floor each
  for (let k = n + 1; k <= n + 40; k++) {
    const m = BigInt(k - 1);
    const num = 120n * m * m + 151n * m + 47n;
    const den = 512n * m ** 4n + 1024n * m ** 3n + 712n * m * m + 194n * m + 15n;
    X += (num << W) / (den * 16n ** BigInt(k - n));
    errU += 1n;
  }
  errU += 2n; // remaining tail < r(n+41)/(15*16^40) < 2^-160 * (small) -> < 2 ulps at W=160
  X = ((X % ONE) + ONE) % ONE;
  const loX = X - errU, hiX = X + errU;
  if (loX < 0n || hiX >= ONE) return null;
  const sh = W - 4n * BigInt(ndig);
  const a = loX >> sh, b = hiX >> sh;
  if (a !== b) return null;
  return a.toString(16).padStart(ndig, '0');
}
const samples = [0, 1000, 11804, 20000, 32000];
const bbpRes = {};
let bbpOk = true;
for (const n of samples) {
  const s = bbpDigits(n);
  const ref = D.slice(n, n + 16);
  bbpRes[n] = { bbp: s, machin: ref };
  bbpOk = bbpOk && s !== null && s === ref;
}
check('N4 BBP digit extraction (16 hex digits at 5 positions) == Machin digits', bbpOk, bbpRes);

// ---------------------------------------------------------------- (3) naive O(B^2) Green energies
const ELL = 8, L = 16n ** 8n;
function cellsAt(start, len) { const out = []; for (let n = start; n < start + len; n++) out.push(BigInt('0x' + D.slice(n, n + ELL))); return out; }
function Jnaive(pts, Lw) {
  // J = (1/B^2) sum_{i,j} B2({(x_i-x_j)/Lw}),  B2(t) = (6T^2 - 6T Lw + Lw^2)/(6 Lw^2)
  const B = BigInt(pts.length);
  let s = 0n;
  const L2 = Lw * Lw;
  for (let i = 0; i < pts.length; i++) {
    const xi = pts[i];
    for (let j = 0; j < pts.length; j++) {
      let T = xi - pts[j]; if (T < 0n) T += Lw;
      s += 6n * T * T - 6n * T * Lw + L2;
    }
  }
  return red(s, 6n * L2 * B * B);
}
function mutatePts(cl, start, a, q) {
  const Q = BigInt(q), Lp = L * Q;
  let v = BigInt(modpow(16, start, q)) * BigInt(a) % Q;
  const out = [];
  for (const x of cl) { out.push((x * Q + L * v) % Lp); v = (v * 16n) % Q; }
  return [out, Lp];
}
function addF(a, b) { return red(a[0] * b[1] + b[0] * a[1], a[1] * b[1]); }
function mulF(a, b) { return red(a[0] * b[0], a[1] * b[1]); }
const greenRes = {};
let greenOk = true;
for (const [B, qs, Ps] of [[1024, [17, 7, 257], [2, 3, 4]], [4096, [], []]]) {
  const cl = cellsAt(B, B);
  const J0 = Jnaive(cl, L);
  const recPy = receipt.D_energies[String(B)];
  const ok0 = feq(J0, parseFrac(recPy.J_literal));
  greenOk = greenOk && ok0;
  const entry = { J_literal_matches: ok0 };
  for (const q of qs) {
    const [mp, Lp] = mutatePts(cl, B, 1, q);
    const Jm = Jnaive(mp, Lp);
    const okm = feq(Jm, parseFrac(recPy.mutations[String(q)].J_mut));
    greenOk = greenOk && okm;
    entry['J_mut_q' + q + '_matches'] = okm;
  }
  for (const P of Ps) {
    // E_P literal and mutated (q with ord_q(16) = P) by naive sub-cloud sums
    const qq = { 2: 17, 3: 7, 4: 257 }[P];
    const [mp, Lp] = mutatePts(cl, B, 1, qq);
    let EL = [0n, 1n], EM = [0n, 1n];
    for (let j = 0; j < P; j++) {
      const gl = cl.filter((_, i) => (B + i) % P === j);
      const gm = mp.filter((_, i) => (B + i) % P === j);
      const w = red(BigInt(gl.length), BigInt(B));
      EL = addF(EL, mulF(w, Jnaive(gl, L)));
      EM = addF(EM, mulF(w, Jnaive(gm, Lp)));
    }
    const okE = feq(EL, EM) && feq(EL, parseFrac(recPy.AP[String(P)].E_P));
    greenOk = greenOk && okE;
    entry['E_' + P + '_invariant_and_matches'] = okE;
  }
  greenRes[B] = entry;
}
check('N5 naive pair-sum Green energies == sorted-formula values (literal, mutated, AP energies; exact)', greenOk, greenRes);

// ---------------------------------------------------------------- (4) naive lock depths
const lockRes = {};
let lockOk = true, boundOk = true;
for (let P = 1; P <= 8; P++) {
  const N = D.length;
  const ks = [];
  let mx = -1;
  for (let n = 0; n < N - P; n++) {
    let t = 0;
    while (n + 1 + t + P <= N && D[n + t] === D[n + t + P]) t++;
    const k = P + t;
    ks.push(k);
    const censored = n + 1 + t > N - P;
    if (!censored) {
      if (k - P > mx) mx = k - P;
      const ok = n >= 1 ? k < 41 * n + 42 * P - 41 : k <= 42 * P;
      boundOk = boundOk && ok;
    }
  }
  const h = sha(ks.join(','));
  const same = h === receipt.C_locks.sha256_by_P[String(P)] && mx === receipt.C_locks[String(P)].max_excess_k_minus_P;
  lockOk = lockOk && same;
  lockRes[P] = { max_excess: mx, hash_matches: same };
}
check('N6 naive forward-scan lock depths: k-array sha256 and max excess match probe (P=1..8)', lockOk, lockRes);
check('N7 XB-03 effective bound holds on Machin-certified digits (P=1..8)', boundOk);

// ---------------------------------------------------------------- (5) Shallit counts, masking constant
function cfBig(n, d) { const out = []; while (d) { const a = n / d; out.push(a); [n, d] = [d, n - a * d]; } return out; }
let shOk = true;
for (let v = 2; v <= 10; v++) {
  const den = 16n ** (2n ** BigInt(v));
  let num = 0n;
  for (let k = 0; k <= v; k++) num += den / (16n ** (2n ** BigInt(k)));
  const c = cfBig(num, den);
  const cnt = {};
  for (const a of c) cnt[a] = (cnt[a] || 0) + 1;
  const want = { 0: 1, 14: 2 ** (v - 2) - 1, 15: 2, 16: 2 ** (v - 1) - 1, 18: 2 ** (v - 2) };
  for (const k of Object.keys(want)) if (want[k] === 0) delete want[k];
  shOk = shOk && JSON.stringify(Object.keys(cnt).sort()) === JSON.stringify(Object.keys(want).sort()) &&
    Object.keys(want).every((k) => cnt[k] === want[k]);
}
check('N8 Shallit Thm 8 counts for B(16,v), v=2..10 by BigInt Euclid', shOk);
// D=2 masking: nu - Haar = -eps^2 sigma, sigma = (d0-d1)x(d0-d1) on cells a = 16 d1 + d2 of M = 256;
// J(nu) = eps^4 * sum_{a,b} sigma_a sigma_b Kcell(a-b), Kcell(dl) = (M^2/12)[B4({(dl+1)/M}) - 2B4({dl/M}) + B4({(dl-1)/M})]
function B4f(n, d) { // B4(n/d) with 0<=n<d, as fraction
  const N = n, Dd = d;
  return red(30n * N ** 4n - 60n * N ** 3n * Dd + 30n * N * N * Dd * Dd - Dd ** 4n, 30n * Dd ** 4n);
}
function Kcell(dl, M) {
  const m = (x) => ((x % M) + M) % M;
  const a = B4f(m(dl + 1n), M), b = B4f(m(dl), M), c = B4f(m(dl - 1n), M);
  const s = addF(addF(a, mulF([-2n, 1n], b)), c);
  return mulF(s, [M * M, 12n]);
}
const cellsS = [[0n, 1n], [1n, -1n], [16n, -1n], [17n, 1n]];
let Qs = [0n, 1n];
for (const [a, sa] of cellsS) for (const [b, sb] of cellsS) Qs = addF(Qs, mulF([sa * sb, 1n], Kcell(a - b, 256n)));
check('N9 D=2 masking constant J(pooled)/eps^4 = 1/96 by direct 16-term sum', feq(Qs, [1n, 96n]), { value: Qs.map(String).join('/') });

// ---------------------------------------------------------------- (6) audit-response checks (v2)
const IA = receipt.I_audit_response;
// N10 (K1): pi > 47/15 from the Machin enclosure pi*16^G' > lo  => U_1(-alpha) = 47/15 - pi < 0
check('N10 K1: Machin enclosure gives pi > 47/15 = U_1(0), so U_1(-alpha) < 0', 15n * lo > 47n * S);
// N11 (K2): |alpha - xi| * 16^(43B-1) < 1/256 for xi = A/(16^P-1), A = first P Machin digits, P = 43B+2, B = 100
{
  const B = 100, P = 43 * B + 2;
  const A = BigInt('0x' + D.slice(0, P)), Q = 16n ** BigInt(P) - 1n, S1 = 16n * S; // alpha in (lo/S1, hi/S1)
  const e1 = lo * Q - A * S1, e2 = hi * Q - A * S1;
  const em = babs(e1) > babs(e2) ? babs(e1) : babs(e2);
  check('N11 K2: literal orbit fully 1/256-locked on [100,4300) to a period-4302 target (Machin enclosure)',
    em * 16n ** BigInt(43 * B - 1) * 256n < S1 * Q && IA.K2.P === P);
}
// N12 (K3): log2 control, ones listed explicitly; forward-scan lock depths; tent t(0) lower enclosure
// computed from the positions of the ones (not from digit windows).
{
  const NL = (1 << 20) + 64;
  const ones = []; const dig = new Uint8Array(NL + 1); // dig[i] = digit at position i (1-based)
  for (let a = 4; a <= NL; a += (a - 1).toString(2).length + 1) { ones.push(a); dig[a] = 1; }
  const clog2 = (n) => (n - 1).toString(2).length; // ceil(log2 n), n >= 2
  let lockOk3 = true; const lres = {};
  for (let P = 1; P <= 8; P++) {
    let viol = 0;
    for (let n = Math.max(4, 1 << (P - 1)); n < NL - P; n++) {
      let t = 0;
      while (n + 1 + t + P <= NL && dig[n + 1 + t] === dig[n + 1 + t + P]) t++;
      if (n + 1 + t > NL - P) continue; // censored
      if (P + t > Math.max(2 * P - 1, clog2(n))) viol++;
    }
    lres[P] = viol; lockOk3 = lockOk3 && viol === 0;
  }
  // t_{B,16}(0) lower enclosure: z_n >= z_lo = sum_{ones a in (n, n+12]} 16^-(a-n),  z_n <= z_lo + 16^-12
  const W = 16n ** 12n; let tentOk = true; const tres = {};
  let ptr = 0;
  for (const e of [10, 13, 16, 19]) {
    const B = 1 << e; let s = 0n; ptr = 0;
    while (ones[ptr] <= B) ptr++;
    for (let n = B; n < 2 * B; n++) {
      while (ones[ptr] <= n) ptr++;
      let v = 0n;
      for (let i = ptr; ones[i] <= n + 12; i++) v += 16n ** BigInt(12 - (ones[i] - n));
      const dmax = (v < W - v ? v : W - v) + 1n; // W*||z_n|| <= dmax
      const f = W - 16n * dmax; s += f > 0n ? f : 0n;
    }
    const mine = red(s, BigInt(B) * W);
    const theirs = parseFrac(IA.K3_log2_control.tent[String(B)].t16_0_lo_exact);
    tres[B] = feq(mine, theirs); tentOk = tentOk && tres[B];
  }
  check('N12 K3 log2 control: lock bound by forward scan (P=1..8, n<2^20) and t_{B,16}(0) lower enclosures match probe',
    lockOk3 && tentOk, { violations_by_P: lres, tent_match: tres });
}
// N13: XB-05(b') non-collapse lemma RHS recomputed independently (literal from Machin digits; controls regenerated)
{
  const Nd = D.length;
  const yD = Array.from({ length: Nd }, () => '0'); for (let p = 1; p + 1 <= Nd; p *= 2) yD[p] = '1';
  const tmD = Array.from({ length: Nd }, (_, i) => ((i + 1).toString(2).split('1').length - 1) % 2 ? '2' : '1');
  const w1D = Array.from({ length: Nd }, () => '0');
  for (let a = 16; a <= Nd; ) { w1D[a - 1] = '1'; let r = Math.floor(Math.sqrt(a - 1)); while (r * r > a - 1) r--; while ((r + 1) * (r + 1) <= a - 1) r++; a = a + (r + 1) + 1; }
  const strs = { literal: D, shallit_y: yD.join(''), W1_zsc05: w1D.join(''), thue_morse_12: tmD.join('') };
  let ok13 = true; const r13 = {};
  for (const [nm, ds] of Object.entries(strs)) {
    for (const B of [1024, 4096, 16384]) {
      // sum_n 16^-l_n with l_n = run length if d_{n+1} in {0,f}, else 0  (q = 16: min(1, 16*16^-(l+1)) = 16^-l)
      const ells = [];
      for (let n = B; n < 2 * B; n++) {
        const d1 = ds[n]; let l = 0;
        if (d1 === '0' || d1 === 'f') { l = 1; while (ds[n + l] === d1) l++; }
        ells.push(l);
      }
      const Lm = Math.max(...ells);
      let num = 0n; for (const l of ells) num += 16n ** BigInt(Lm - l);
      const den = BigInt(B) * 16n ** BigInt(Lm);
      const rhs = red(den - num, den);
      const h = sha(rhs[0].toString(16) + '/' + rhs[1].toString(16));
      const same = h === IA.noncollapse_lemma[nm][String(B)].rhs_exact_sha256;
      r13[nm + '_' + B] = same; ok13 = ok13 && same;
    }
  }
  check('N13 XB-05(b\') lemma right-hand sides recomputed independently (literal via Machin digits; 4 strings x 3 shells)', ok13, r13);
}

const allPass = checks.every((c) => c.ok);
const node = {
  generated_by: 'xb_check.mjs', node: process.version, script_sha256: sha(readFileSync(fileURLToPath(import.meta.url))),
  machin: { G: Gp, N_machin: Nm, terms_atan5: J5.toString(), terms_atan239: J239.toString(), sha256_first_N_cert: sha(D) },
  bbp_extraction: bbpRes, green: greenRes, locks: lockRes, checks, all_pass: allPass,
};
const elapsed = (Date.now() - T0) / 1000; // printed only; receipts are deterministic
writeFileSync(join(HERE, 'RECEIPT_node.json'), JSON.stringify(node, null, 1));
const merged = JSON.parse(readFileSync(join(HERE, 'RECEIPT.json'), 'utf8'));
merged.node_check = node;
writeFileSync(join(HERE, 'RECEIPT.json'), JSON.stringify(merged, null, 1));
console.log((allPass ? 'ALL_PASS ' : 'SOME_FAIL ') + checks.length + ' checks ' + elapsed + ' s (elapsed; not in receipts)');
process.exit(allPass ? 0 : 1);
