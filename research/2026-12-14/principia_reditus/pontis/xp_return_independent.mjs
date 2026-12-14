// XP independent check (method B, Node.js): native PONTIS radial reflection phase and Wigner delay.
//
// Independent of the Python probe (method A) in every numerical ingredient except the definition
// of V_l(y) itself (which the Python probe re-derives symbolically from the metric):
//   * independent variable z = log(y-h) instead of the tortoise s;
//   * linear real ODE for (psi, psi_s, s, J) instead of the nonlinear Pruefer/variational system;
//   * fixed-step classical RK4 with one step halving (Richardson) instead of adaptive DOP853;
//   * tortoise origin (Kruskal convention s - log(x)/(4h) -> 0) by its own Simpson quadrature,
//     not the closed form used by method A;
//   * delay tau from the exact dwell-time (Wronskian) identity
//         tau = 2 s_L + (4/N^2) int_{s_L}^inf psi^2 ds - sin(2 theta_L)/k
//     AND, separately, from a centred finite difference of the phase;
//   * branch of delta fixed by continuous unwrapping of atan2(k psi, psi_s) from the recessive start
//     (convention theta(s_R) in (-pi/2,0), equivalently delta(0+) = pi);
//   * calibration on the exponential wall V = lam^2 e^{2s} against Im lnGamma(ik), Re psi(ik)
//     computed from their Weierstrass series (no special-function library).
// Status of every number produced: NUMERICAL (IEEE double, no interval bounds).
import { writeFileSync, readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';

const EG = 0.57721566490153286; // Euler-Mascheroni constant

function geom(d, mu, l) {
  const h = d - 0.5, C = d * (d - 1);
  const beta = 1 / (16 * C * h * h + 3); // satisfies the PO-07 constraint 1/beta > 16 C h^2 + 2
  const V = (z) => { // V_l as a function of z = log(y-h); D = y^2 - C = 1/4 + 2 h e + e^2 (no cancellation)
    const e = Math.exp(z), y = h + e, D = 0.25 + 2 * h * e + e * e;
    return 2 * e * (mu * mu + l * (l + 1) / (beta * y)) + e * e / D + 2 * y * e * (0.25 + h * e) / (D * D);
  };
  const S = (z) => { const e = Math.exp(z), y = h + e; return Math.sqrt(0.25 + 2 * h * e + e * e) / (2 * y); }; // ds/dz
  const cm = 2 * mu * mu + 2 * l * (l + 1) / (beta * h) + 8 * h; // V ~ cm (y-h) at the horizon
  return { d, mu, l, h, C, beta, V, S, cm, cinf: 1 + 2 * l * (l + 1) / beta };
}

// Kruskal-convention tortoise coordinate at z: s(z) = (z - log 2h)/(4h) + int_{-inf}^z (S - 1/(4h)) dz'
const sCache = new Map();
function sOfZ(G, z) {
  const key = `${G.d}|${G.mu}|${G.l}|${z}`;
  if (sCache.has(key)) return sCache.get(key);
  const z0 = -45, n = 400000, H = (z - z0) / n; let acc = 0;
  const f = (u) => G.S(u) - 1 / (4 * G.h);
  for (let i = 0; i < n; i += 2) { const a = z0 + i * H; acc += (H / 3) * (f(a) + 4 * f(a + H) + f(a + 2 * H)); }
  const s = (z - Math.log(2 * G.h)) / (4 * G.h) + acc;
  sCache.set(key, s); return s;
}
function zForV(G, Vt) { let lo = -60, hi = 60; for (let i = 0; i < 200; i++) { const m = 0.5 * (lo + hi); if (G.V(m) < Vt) lo = m; else hi = m; } return 0.5 * (lo + hi); }

// One RK4 sweep from zR (deep in the forbidden region) down to zL (free region).
// State (psi, psi_s, s, J), J = int_s^inf psi^2 ds' (tail beyond s_R included by leading WKB).
function sweep(k, zR, zL, sR, H, Vz, Sz) {
  const VR = Vz(zR), q = Math.sqrt(VR - k * k);
  const dz = 1e-6, Vs = (Vz(zR + dz) - Vz(zR - dz)) / (2 * dz) / Sz(zR);
  let p = -1, dp = q + Vs / (4 * q * q), s = sR, J = 1 / (2 * q); // recessive start, theta in (-pi/2,0)
  const n = Math.ceil((zR - zL) / H), hh = -(zR - zL) / n, k2 = k * k;
  let z = zR, prev = Math.atan2(k * p, dp), ang = prev;
  for (let i = 0; i < n; i++) {
    let sz = Sz(z), v = Vz(z);
    const a1 = sz * dp, b1 = sz * (v - k2) * p, d1 = -sz * p * p;
    const zm = z + 0.5 * hh; sz = Sz(zm); v = Vz(zm);
    let p2 = p + 0.5 * hh * a1, dp2 = dp + 0.5 * hh * b1;
    const a2 = sz * dp2, b2 = sz * (v - k2) * p2, d2 = -sz * p2 * p2;
    let p3 = p + 0.5 * hh * a2, dp3 = dp + 0.5 * hh * b2;
    const a3 = sz * dp3, b3 = sz * (v - k2) * p3, d3 = -sz * p3 * p3, c23 = sz;
    const ze = z + hh; const sze = Sz(ze), ve = Vz(ze);
    let p4 = p + hh * a3, dp4 = dp + hh * b3;
    const a4 = sze * dp4, b4 = sze * (ve - k2) * p4, d4 = -sze * p4 * p4;
    const c1 = Sz(z);
    p += (hh / 6) * (a1 + 2 * a2 + 2 * a3 + a4);
    dp += (hh / 6) * (b1 + 2 * b2 + 2 * b3 + b4);
    s += (hh / 6) * (c1 + 4 * c23 + sze);
    J += (hh / 6) * (d1 + 2 * d2 + 2 * d3 + d4);
    z = ze;
    const m = Math.abs(p) + Math.abs(dp) / Math.max(k, 1);
    if (m > 1e100) { p /= m; dp /= m; J /= m * m; }
    const a = Math.atan2(k * p, dp);
    let da = a - prev; da -= 2 * Math.PI * Math.round(da / (2 * Math.PI));
    ang += da; prev = a;
  }
  const N2 = p * p + (dp * dp) / k2;
  const delta = Math.PI - 2 * (ang - k * s);
  const tau = 2 * s + (4 / N2) * J - Math.sin(2 * ang) / k;
  return { delta, tau, sL: s };
}
function richardson(fn, H) {
  const a = fn(H), b = fn(H / 2);
  return { delta: b.delta + (b.delta - a.delta) / 15, tau: b.tau + (b.tau - a.tau) / 15,
    errDelta: Math.abs(b.delta - a.delta), errTau: Math.abs(b.tau - a.tau), sL: b.sL };
}
function solveNative(G, k, H) {
  const zR = Math.ceil(zForV(G, 4 * k * k + 2500) * 4) / 4; // grid-aligned start: shared by k and k +- e
  const zL = Math.log(1e-20 / G.cm);
  const sR = sOfZ(G, zR);
  return richardson((hh) => sweep(k, zR, zL, sR, hh, G.V, G.S), H);
}
// zero-energy intercept s_*: recessive solution of psi'' = V psi, s_* = s_L - psi/psi_s in the free region
function sStar(G, H) {
  const run = (hh0) => {
    const zR = Math.ceil(zForV(G, 2500) * 4) / 4, zL = Math.log(1e-20 / G.cm), sR = sOfZ(G, zR);
    const q = Math.sqrt(G.V(zR));
    let p = 1, dp = -q, s = sR; const n = Math.ceil((zR - zL) / hh0), hh = -(zR - zL) / n; let z = zR;
    const f = (zz, P, DP) => { const sz = G.S(zz); return [sz * DP, sz * G.V(zz) * P, sz]; };
    for (let i = 0; i < n; i++) {
      const [a1, b1, c1] = f(z, p, dp);
      const [a2, b2, c2] = f(z + hh / 2, p + hh / 2 * a1, dp + hh / 2 * b1);
      const [a3, b3, c3] = f(z + hh / 2, p + hh / 2 * a2, dp + hh / 2 * b2);
      const [a4, b4, c4] = f(z + hh, p + hh * a3, dp + hh * b3);
      p += hh / 6 * (a1 + 2 * a2 + 2 * a3 + a4); dp += hh / 6 * (b1 + 2 * b2 + 2 * b3 + b4); s += hh / 6 * (c1 + 2 * c2 + 2 * c3 + c4);
      z += hh;
      const m = Math.abs(p) + Math.abs(dp); if (m > 1e100) { p /= m; dp /= m; }
    }
    return s - p / dp;
  };
  const a = run(H), b = run(H / 2);
  return { sstar: b + (b - a) / 15, err: Math.abs(b - a) };
}
// ---- exponential-wall calibration (exact: delta = 2 arg Gamma(ik) - 2k log(lam/2), tau = 2 Re psi(ik) - 2 log(lam/2))
function imLogGammaI(y) { let s = 0; const N = 2000000; for (let n = 1; n <= N; n++) s += y / n - Math.atan(y / n); s += y ** 3 / (6 * N * N); return -EG * y - Math.PI / 2 + s; }
function reDigammaI(y) { let s = 0; const N = 2000000; for (let n = 1; n <= N; n++) s += (y * y) / (n * (n * n + y * y)); s += (y * y) / (2 * N * N); return -EG + s; }
function calibration() {
  const lam = 1.0, rows = [];
  for (const k of [0.05, 0.3, 1, 3, 10]) {
    const Vz = (s) => lam * lam * Math.exp(2 * s), Sz = () => 1;
    const sR = Math.log(Math.sqrt(4 * k * k + 2500) / lam), sL = -25;
    const r = richardson((hh) => sweep(k, sR, sL, sR, hh, Vz, Sz), 2e-4);
    const dEx = 2 * imLogGammaI(k) - 2 * k * Math.log(lam / 2);
    const tEx = 2 * reDigammaI(k) - 2 * Math.log(lam / 2);
    rows.push({ k, delta: r.delta, delta_exact_principal: dEx, winding_2pi: (r.delta - dEx) / (2 * Math.PI),
      tau: r.tau, tau_exact: tEx, tau_err: r.tau - tEx, rk4_err_tau: r.errTau });
  }
  return rows;
}
function nativeTable() {
  const out = [];
  for (const d of [2, 3, 5]) for (const mu of [0.3, 1.0]) for (const l of [0, 1]) {
    const G = geom(d, mu, l);
    const H = 4e-4;
    const ss = sStar(G, H);
    const rows = [];
    for (const k of [0.01, 0.05, 0.2, 0.5, 1, 2, 5, 10, 20, 40]) {
      const r = solveNative(G, k, H);
      const e = 1e-3 * k;
      const rp = solveNative(G, k + e, H), rm = solveNative(G, k - e, H);
      rows.push({ k, delta: r.delta, tau_dwell: r.tau, tau_fd: (rp.delta - rm.delta) / (2 * e),
        rk4_err_delta: r.errDelta, rk4_err_tau: r.errTau });
    }
    out.push({ d, mu, l, beta: G.beta, cinf: G.cinf, sstar: ss.sstar, sstar_rk4_err: ss.err, rows });
    console.log(`done d=${d} mu=${mu} l=${l} s*=${ss.sstar.toFixed(10)}`);
  }
  return out;
}
// ---- revision 2 (audit response): incident-return interference at a free-region point probe (XP-13).
// Var_X = int N(w)|1 + R e^{-2 i w s_c}|^2 / int N, N(w) = exp(-w^2/(2 sig^2)), even in w; on w >= 0 this is
// 2 + 2 E_w[cos(delta - 2 w s_c)].  Independent of the Python probe: composite Simpson on a uniform grid
// (160 intervals on [0, 0.4]) instead of Gauss-Legendre, method-B phases, delta(0) = pi (XP-03a).
function interference(nat) {
  const G = geom(2, 0.3, 0), sig = 0.05, sc = -3.0, wmax = 0.4, n = 160, hw = wmax / n;
  const sstar = nat.find((b) => b.d === 2 && b.mu === 0.3 && b.l === 0).sstar;
  let Z = 0, E = 0;
  for (let i = 0; i <= n; i++) {
    const w = i * hw, c = (i === 0 || i === n) ? 1 : (i % 2 ? 4 : 2);
    const wt = c * Math.exp(-w * w / (2 * sig * sig));
    const dl = i === 0 ? Math.PI : solveNative(G, w, 4e-4).delta;
    Z += wt; E += wt * Math.cos(dl - 2 * w * sc);
  }
  E /= Z;
  const D = sstar - sc;
  return { d: 2, mu: 0.3, l: 0, sigma: sig, s_c: sc, sstar, quadrature: 'composite Simpson, 160 intervals on [0,0.4]',
    Var_no_return: 1, Var_with_R: 2 + 2 * E, Var_with_minus_R: 2 - 2 * E,
    Var_mirror_closed_form: 2 * (1 - Math.exp(-2 * sig * sig * D * D)) };
}
const t0 = Date.now();
const cal = calibration();
console.log('calibration', JSON.stringify(cal.map((r) => ({ k: r.k, w: r.winding_2pi, tau_err: r.tau_err }))));
const nat = nativeTable();
const interf = interference(nat);
console.log('interference', JSON.stringify(interf));
const self = readFileSync(new URL(import.meta.url));
const receipt = {
  script: 'xp_return_independent.mjs', sha256: createHash('sha256').update(self).digest('hex'),
  node: process.version, seconds: (Date.now() - t0) / 1000,
  method: 'B: RK4 in z=log(y-h) with one step halving (Richardson); branch by angle unwrapping from recessive start; tau by dwell identity and by centred finite difference of delta; tortoise origin by Simpson quadrature',
  conventions: 'psi ~ e^{iks} + R e^{-iks} as s->-inf, R=e^{i delta}, tau=d delta/dk, Kruskal tortoise origin (y-h ~ 2h e^{4hs}), beta=1/(16Ch^2+3)',
  status: 'NUMERICAL (IEEE double, no interval bounds)',
  calibration_exponential_wall: cal, native: nat, interference: interf };
writeFileSync(new URL('./receipt_node.json', import.meta.url), JSON.stringify(receipt, null, 1));
console.log(JSON.stringify({ seconds: receipt.seconds, sha256: receipt.sha256 }));
