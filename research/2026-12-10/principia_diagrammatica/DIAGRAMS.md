# Diagram grammar and examples

Each diagram has a sector header. A vertex may contain a subdiagram with equal external tensor. Source clock and sign are semantic. Left-to-right is forward computation; backward charge is covector transport, not reverse physical time. Bent wires are rewrites only under correct cap/cup laws.

| Glyph | Reader | Evaluation |
|---|---|---|
| solid arrow | arithmetic/Hilbert | marked map |
| dashed opposite rail | Gamma | M_G(A)=G^-1 A^T G |
| vertex | tensor | actual entries |
| box | operator/subdiagram | matrix elements, declared boundary |
| wavy Delta | regulated field | K^-1_ij, sum site labels |
| stiffness edge L | static geometry | Schur form, not field propagator |
| loop | Wick, trace or state readout | specify normalization and symmetry factor |

## A. Authenticated arithmetic

    |s=0> ---> [V_1] ---> [Z_l1] ---> [V_2] ---> [Z_l2] ---> <1|
                  ^                      ^
                 j_1                    j_2

Reader DG-02. Each forward constraint has exact Fourier resolution. Reverse charge P_n=l_n+16P_(n+1). Contract forward or backward without changing the selected phase. A birth vertex has weight m_n^-1/2 exp(-2pi i k_n c_n/D_n) and constraint k_(n-1)=16 k_n mod D_(n-1), retaining all m_n lifts.

## B. Gamma bending

    SUCC     FUCC            SUCC      FUCC
      |        |               |         |
     [A]       |      =        |      [M_G(A)]
      |        |               |         |
       \__C___/                 \__C____/

DG-03. Cap inverse to C has G, not G^-1. Normalized Omega has inverse cap scaled by sqrt(Z). A dagger cap measures overlap, not identity.

## C. Hidden activation

    1 ---\    /--- 2             1 ------- 2
          \  /                   |\       /|
           (6)       =>          | \     / |
          /  \                   |  \   /  |
    3 ---/    \--- 5             3 ------- 5

DG-05: four original conductances w_6=(6!)^-2, complete K4 with six conductances w_6/4. Static minimization preserves energy. Gaussian integration adds sqrt(2pi/(4w_6)). Effective edge is not a causal shortcut.

## D. Actual connected field diagrams, Euclidean effective action

External J has one mediator leg; quadratic D has two at same site. Wavy line Delta=K^-1. External Z fields already contracted into J=Z^*OZ, D=|Z|^2. Uncontracted local vertices are Z^* Z chi and Z^* Z chi chi. Connected diagrams for minus log normalized Gaussian integral, not raw S-matrix factors:

    J ~~~~~~~~~ J                     D
                                       \___/
    exchange                           tadpole

    J ~~~~~ D ~~~~~ J                  D ===== D
                                         double edge cycle

    J ~~~~~ D ~~~~~ D ~~~~~ J          D ~~~~~ D
                                          \   /
                                            D

| k | chain coefficient before contraction | cycle coefficient before contraction | labeled pairings per topology |
|---|---|---|---|
| 1 | -eta^2/2 | eta^2/(2m^2) | 1 |
| 2 | eta^4/(2m^2) | -eta^4/(4m^4) | 2 |
| 3 | -eta^6/(2m^4) | eta^6/(6m^6) | 8 |
| 4 | eta^8/(2m^6) | -eta^8/(8m^8) | 48 |

All orders from explicit valence/counting proof. Executable graph evaluator enumerates matchings and contracts site-index tensors; separate recurrence and matrix routes reproduce coefficients. No arbitrary wavy line without K or vertex weight.

## E. Computing with diagrams

    |input> --> [A] --> [I=P+Q] --> [B] --> <output|
                       /       \
                      P         Q

Difference between retaining P and both rails exactly PBQAP. The Bohr chart inserts inverse maps on paired ports. The actual BBP echo uses P_n, M_h, P_n^*, compensating M_-h16^n in rightmost-first composition. Phase requires reference. Doubling conjugate clock amplitudes yields selected pair diagram.

## SuccGraph proposed IR

Represent ordered ports (type, dimension/domain, dual, source passport, clock, orientation), tensor reader, regulator, error budget, explicit sums/integrals. Compile same marked IR to LaTeX/bra-ket, SVG/DOT, exact contraction or Lean obligations. Reuse existing Graph QM/lambda adapters. Distinguish graph syntax equality, operator equality, marked observational equivalence and convergence proof.

Proposed declaration (not executable syntax):

    reader finite_character(D_n)
    seed original_zero
    source literal_four_pole
    wire x[n] : residue(D_n)
    vertex V[n] : x[n-1] -> x[n]
        delta(x[n] - 16*m[n]*x[n-1] - c[n])
    insert character(h[n]) after V[n]
    close unnormalized_sum
    rewrite backward_charge requires source_and_clock_preserved

The current executable is a finite integer tensor evaluator plus rational arithmetic and Wick enumeration probe, not general parser, optimiser or Lean proof kernel. Field reader accepts actual finite Delta,J,D; no cast to arithmetic source reader without independently justified intertwiner.
