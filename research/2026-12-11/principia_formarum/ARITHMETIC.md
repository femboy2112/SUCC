# FM-06 — The actual BBP form is not an optimized branching probability

Use the selected zero-seed cofactor v_n of the canonical proof spine on shell n in [B,2B). For shared origin u, digit label j_n(u)=floor(16 {v_n+u}). Set b=16, |+>=b^-1/2 sum |j>, D=I-|+><+|, and define a bounded linear feature map

    F_u |n> = B^-1/2 D|j_n(u)>,
    Q_u=F_u†F_u,  (Q_u)_nm=(delta_(j_n,j_m)-1/b)/B.

It is a positive form; tr Q_u=1-1/b, hence 0<=Q_u<=I. Average over the shared origin:

    Q_B=int Q_u du,
    (Q_B)_nm=[(1-b||v_n-v_m||)_+-1/b]/B.

The canonical marked clock vector is |s_B>=B^-1/2 sum_n |n>. Exactly

    <s_B|Q_B|s_B>=p_B=A_v(1)/b,

the RC-01/CH-01 full primitive tent. The canonical proof spine supplies completion errors and fixed-width equivalence to normality on covering dyadic shells. Therefore for the actual source

    pi base-16 normal <=> <s_B|Q_B|s_B> ->0
                        <=> ||Q_B s_B|| ->0,

since ||Q_B s||²<=<s|Q_B|s><=||Q_B s|| for normalized s. This is a statement of selected spectral orientation, not small operator norm or small trace. A bright eigendirection can survive even if the canonical clock is perfectly dark.

Explicit exact control: choose B multiple of b and synthetic cofactor cloud repeating the b equally spaced points j/b equally often (not a chronological normal orbit and not an authenticated BBP shell). For any shared origin labels are merely cyclically permuted, Q_B is the fixed Gram of the b equally sized digit groups. Constant clock lies in its kernel; on vectors constant within each digit group and with sum zero, Q_B acts as 1/b I (dimension b-1), all other modes zero. In particular optimizing the quadratic form over coherent clock weights returns 1/b despite canonical zero. Conversely the constant lock has Q_B=(1-1/b)|s_B><s_B|; any normalized vector orthogonal to the canonical clock is artificially dark. Thus path-amplitude optimization or branch collapse can falsify the statistic in both directions. Do not anneal/select the actual source chronology to a preferred eigenvector. Carrier selection may act on the TRANSPORT channel, but the authenticated selected history itself must retain its marks and equal chronological weights. No asymptotic arithmetic improvement from this identity.

If a faithful marked rail transmits F_u with common label-independent efficiency eta_B, calibrated phase/record Gram, and no source reweighting, its observed dark probability is eta_B p_B (plus the independently bounded phase error of CH-03/FL-08). Without eta_B bounded away from zero and a vanishing absolute transport error, the dark limit may be a false friend. Even exactly pure local path selection for a receiver is compatible with either bias or normality of the transmitted source. If the virtual field has path-dependent forms, the arithmetic obligation is to derive native bounds on actual off-diagonal selected phases, not to assume a free energy preference for the Haar law.

Discriminating next tests: compare authentic four-pole history, same-forcing wrong seed and deleted-winding lock under one declared path form and the same preselected chronological marks; rotate common-basis phase while retaining diagonals; swap path basis and transport the metric; vary J across the threshold independently of BBP values; check exact symmetric initial states, zero damping and zero mixing. Pass for transport if stable non-fading selected source statistic, controls remain bright; fail if native source is reweighted or lock becomes dark; finite success is ambiguous for cofinal selection. For the asymptotic arithmetic target TARGET PS remains OPEN; the new model does not identify the actual A,Q_a,H0 from BBP, nor establish regularity of selected weak limits.
