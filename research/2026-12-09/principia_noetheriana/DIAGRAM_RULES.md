# Arithmetic diagram rules with the selected source retained

These rules are finite algebraic instruments. Every phase has a declared
character, orientation, or radix transport. The deterministic recurrence has
one path after its initial state is fixed; a Fourier resolution introduces
internal summation labels without adding random source histories.

## 1. Native driven diagram

Choose a finite conductor $K_0$ and the exact common-denominator source
integers $j_n$. All sums below are finite.

| Object | Rule | What it preserves |
|---|---|---|
| Initial boundary | $y_0=s$, fixed | The actual selected seed |
| Directed propagator | ${\bf1}_{y_n-by_{n-1}=j_n\bmod K_0}$ | The original forced recurrence |
| Fourier propagator | $K_0^{-1}\sum_\kappa e_{K_0}(\kappa(y_n-by_{n-1}-j_n))$ | Exact delta normalization |
| External probe at $n$ | $e_{K_0}(\ell_ny_n)$ | Signed observation charge |
| Backward internal charge | $\mathcal P_n=\ell_n+b\mathcal P_{n+1}$ | Radix-weighted vertex balance |
| Source Wilson factor | $e_{K_0}(\sum j_n\mathcal P_n)$ | Retarded signed source |
| Boundary factor | $e_{K_0}(s\mathcal Q)$, $\mathcal Q=\sum b^n\ell_n$ | Charge that leaves through the selected boundary |

The complete contraction is the product of the last two factors.
Summing $s$ uniformly instead selects $\mathcal Q=0$, which changes the
boundary problem. Dressing with the inverse of the source's own Wilson
factor removes all source dependence. Neither change proves selected
arithmetic cancellation.

```mermaid
flowchart TD
    B["Selected boundary s"] --> V1["Driven vertex 1"]
    J1["Source j₁"] --> V1
    H1["Probe ℓ₁"] --> V1
    V1 --> V2["Driven vertex 2"]
    J2["Source j₂"] --> V2
    H2["Probe ℓ₂"] --> V2
    V2 --> O["Signed source and boundary amplitude"]
```

The backward charge rule in the table is the algebraic contraction of this
forward causal graph. The probe charges do not replace the source.

## 2. Actual carry vertex

The allowed vertex is

$$
a_t+f_t+c_{t-1}=z_t+16c_t.
$$

Use the constraint tensor of this equation, with output carry weight 16.
Its continuous diagonal phase covariance is exact. Independent vertex
rotations leave the internal edge term
$(16\theta_t-\theta_{t+1})c_t$ and endpoint flux. A transported phase
$\theta_{t+1}=16\theta_t$ telescopes these terms.

Keep the input records if a reversible computational implementation is
claimed. The many-to-one addition constraint by itself is not a unitary.
Integer carries are invisible inside $e(hx)$ at integer $h$; changing
their names does not create a new Weyl phase.

## 3. Selected digit diagrams

The external primary line is $A_h(t)=e(hP_t)$. The digit at lag $r$
has finite-character vertex

$$
\gamma_{r,h}(\nu)=16^{-1}\sum_{d=0}^{15}
e(hd/16^{r+1}-\nu d/16).
$$

For a lag word $\boldsymbol\nu$, use weight
$\prod_r\gamma_{r,h}(\nu_r)$ and the actual joint-source contraction

$$
B^{-1}\sum_t A_h(t)e\!\left(\sum_r\nu_rd_{t-r}/16\right).
$$

The newest vertex has charge $h\bmod16$. A frequency divisible by 16
first becomes charged at lag $v_{16}(h)$. Missing the newest available
charged vertex is a source of false neutrality.

The sum of absolute weights is bounded independently of the lag cutoff.
The discarded lag tail costs at most $2\pi|h|16^{-L}$; the transfer to
the completed arithmetic orbit has the additional explicit error (NW).
No independent digit or carry law is assumed.

## 4. What the force-shaped instruments contribute

| Instrument | Exact structure used | Task it can perform | Additional claim still needed |
|---|---|---|---|
| Electromagnetic-shaped | Finite $X,Z$ character/translation algebra and oriented Wilson phases | Transport and compare charge without dropping orientation | A source-derived signed correlation estimate |
| Weak-shaped | Prime-power depth changes and admitted charge transitions | Identify when new character sectors become observable | Dynamics or rates beyond a selection rule |
| Strong-shaped | Nonproduct carry vertices and source-weighted multi-digit contractions | Measure joint interaction and its controlled memory tail | Decay of the selected charged projection or coherent sum |
| Noether I | Real action, finite-parameter variational symmetry | Identify the conserved adjoint quantity and its boundary restriction | A connection between that quantity and the desired signed return |
| Noether II | Arbitrary-node source covariance and Euler identities | Remove redundant descriptions while accounting for sources and endpoints | Source-dependent weights; the identity holds for hostile sources too |

No SU(3) color multiplet, Yang--Mills action, physical confinement scale,
Maxwell field equation, heat-production law, or Lorentz field completion is
derived here. Those would require a separately specified model. The current
mathematical use is already concrete: exact charge rules, calibrated boundary
tests, convergent signed diagrams, and a raw thermal error certificate.

## 5. A source-preserving evaluation procedure

1. Reconstruct $R_N$ from the original four poles and $R_0=0$, then obtain
   $Q,E,c,u,z,w$ by exact rational arithmetic.
2. Choose the measured frequencies, thermal cutoff $D$, and digit cutoff
   $L$. Record the geometric and source-tail budgets before inspecting data.
3. Contract the actual joint digit/primary moments, retaining their complex
   signs. Compute the charged projection separately as a sufficient norm bound.
4. Apply the same instrument to the binary-boundary near-lock and the
   deliberate newest-digit-averaging mutation. The latter must be recognized
   as a changed experiment even if its measured amplitude is zero.
5. Use (THERMAL) for the raw observable. Report finite calibration and the
   all-shell asymptotic obligation separately.
