# Worked thought experiments and hostile controls

These are higher syntax examples, not accepted input to an implemented parser. The finite Boolean and exact numerical/algebraic controls are executable in gedanken_probe.js.

## GC-05A. Einstein's train: distinguish event time and information arrival

    gedanken RelativityOfSimultaneity {
        carrier Minkowski<1,1>
        import SpecialRelativity
        observer Platform = inertial()
        observer Train = inertial(v relativeTo Platform)
        require L > 0, 0 < v < c
        event Rear  = at(Platform, t=0, x=-L)
        event Front = at(Platform, t=0, x= L)
        require Train.origin crosses Platform.origin at (0,0)
        emit vacuum_light inward from Rear and Front
        ask simultaneous(Rear,Front,frame=Platform)
        ask simultaneous(Rear,Front,frame=Train)
        ask reception_order(Train)
        ask invariant_interval(Rear,Front)
        distill
    }

Declare signature (+,-), Einstein-synchronized inertial charts, future-directed null signals, train observer at its midpoint and platform observer at x=0. L is HALF the platform-frame separation at t=0, not the train proper half-length. No actual physical lightning measurement is asserted. With gamma=(1-v^2/c^2)^-1/2,

    t'=gamma(t-vx/c^2), x'=gamma(x-vt)
    t'_Front=-gamma vL/c^2, t'_Rear=+gamma vL/c^2.
    Delta s^2=c^2 Delta t^2-Delta x^2=-4L^2.

In platform chart train x=vt, light from front x=L-ct, from rear x=-L+ct. Reception times are t_F=L/(c+v), t_R=L/(c-v); train proper times tau_F=t_F/gamma, tau_R=t_R/gamma. Platform midpoint receives both at L/c. Train receives front first for v>0; if reverse v, order reverses; v=0 simultaneous. These are distinct receptions on ONE timelike worldline, so their chronological order is invariant across future-oriented inertial charts. The strikes are spacelike; their coordinate order can change with frame, neither can causally influence the other. No contradiction in reality. Merely knowing reception order without calibrated geometry and propagation assumptions is insufficient to infer remote simultaneity.

Exact check c=1, L=4 light-seconds, beta=3/5, gamma=5/4: train coordinates for front/rear strikes -3,+3 s, proper receptions 2,8 s. Probe sweeps 57 rational boost fixtures (repeated values allowed) and five separations, including negative/zero controls. Uses rational beta=2q/(1+q^2), gamma=(1+q^2)/(1-q^2), |q|<1. Checks interval, on-worldline reception, null equations, proper time and both event/reception order.

## GC-05B. Light-speed car and headlights: invalid premise is not a paradox

    gedanken LightSpeedCar {
        import SpecialRelativity
        construct Car : MassiveBody
        observer Driver : TimelikeObserver attachedTo Car
        assume velocity(Car)==c
        action activate(Headlights)
        ask speed(EmittedLight, frame=Driver)
    }

Reject construction under SR: a massive body has timelike worldline and normalized timelike four-velocity; |v|=c is null and cannot define the required rest frame. The requested rest-frame readout is undefined, not 0 or c at that exact boundary. Distinguish ill-typed observer term from inconsistent well-typed hypothesis. No photon rest frame.

    repair LightSpeedCar as NearLightSpeedCar {
        replace velocity(Car)==c with v=beta*c
        require 0<=beta<1
        derive speed(EmittedLight, relativeTo=Driver)
        limit beta -> 1 from below
    }

For admissible inertial boosts along light direction, u'=(u-v)/(1-uv/c^2), with u=c gives u'=c for all |v|<c. Hence limit c. At v=c formula is 0/0; limiting scalar readout does not create an observer at the null boundary. Exact backward-light -c control also passes. Arbitrary massive-energy acceleration to c cannot be inferred from the limit. This is a general idealization/limit typing rule.

## GC-02. GENIE — loss of source dictionary

    gedanken Genie {
        parameter x : Bit
        parameter dictionary : {identity, flip}
        observer Self with report = dictionary(x)
        ask source_value(x)
        available probe calibrate(reference=0)
        distill
    }

Each model alone has an invertible decoder, but report 0 means x=0 with identity and x=1 with flip. A common decoder fails across worlds; exact counterpair. Independently labeled reference 0 reports the dictionary and resolves ambiguity IF dictionary persists between calibration and target. Without lawful reference access, no inference by more of the same observations. Source-map adequacy is separate from toolkit-relative inference. See GENIE #57 for stable/unstable dictionary, symmetry and general calibration results.

## GC-06A. Causal intervention versus conditioning

Two causal models share fair U in {0,1}:
- A: X=U, Y=X.
- B: X=U, Y=U.

Natural joint law is identical: (0,0),(1,1) each probability 1/2. In both, condition Y on X=a yields Y=a. But do(X=a) replaces X's equation. Model A gives Y=a always, B leaves Y=U. Thus the observational law alone cannot distinguish causal mechanism; a lawful intervention with outcome reports can (a single outcome may be ambiguous; distribution or paired exogenous intervention must be declared). No automatic real-world causal identification from correlations. Exact finite controls enumerate both exogenous values.

## GC-06B. Bell-state phase: distinguish report law, single report and preparation

    gedanken BellPhase {
        import FiniteQuantum
        prepare state in { (|00>+|11>)/sqrt(2),
                           (|00>-|11>)/sqrt(2) }
        observer A with local_qubit_only
        compare measurement Z_tensor_Z and X_tensor_X
        ask identify(relative_phase)
        distill
    }

Both states have Z-basis joint probability (1/2,0,0,1/2); both local density matrices equal I/2, hence any local POVM has identical probabilities under these two preparations. Joint X-basis measurement (both parties in Hadamard basis with later classical record comparison) distinguishes parity: plus has equal outcomes, minus opposite, each allowed outcome probability 1/2. Derive using amplitude for labels a,b in {0,1}: [1 +/- (-1)^(a+b)]/(2 sqrt(2)); square gives exact integer numerators over 8. The two joint laws have disjoint support. Local observation cannot learn the phase; correlation comparison needs a lawful classical communication channel or joint access. A report law is not an acquired event, entanglement is not signaling. No actual quantum preparation or hardware claimed. Do not copy the unmeasured alternatives as classical independent histories.

## GC-08. SUCC's source-authenticated pi-normality proof-gedanken

    gedanken ArithmeticObserver {
        carrier ExactFourPoleBBP
        seed original_zero
        observer SUCC : EmbeddedObserver
        instrument Talisman<BBP> : AuthenticatedProbePolicy
        hidden FUCC : OppositeRepresentation
        target all_fixed_nonzero_h(
          shell_limit signed_coherent_amplitude(h)==0)
        compare SameForcingChangedSeed
        distill preserving source, seed, clock, signs, access
    }

Literal r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), U_n=16U_(n-1)+r(n), U_0=0. U_n+T_n=16^n pi/16, T_n->0. Weyl means W_B,h=(1/B)sum_[B,2B) exp(2pi i h U_n). Actual normality equivalent to W_B,h->0 for every fixed h!=0 (Weyl and tail). Diagrammatica DG-07 gives exact finite coherent phase gate; Talisman #746 retains joint source and observer access. No entropy, geometric positivity, Haar reference or probe policy itself proves this limit.

Hostile same-forcing seed s=1/5-pi/16 (distinct source boundary; not a literal alternative zero seed) completes to 16^n/5; phases tend to exp(2pi i h/5), nonzero. It obeys the same generic forced recurrence and affine Jacobian, not the selected zero seed. Any alleged proof using only generic propagation/coarse geometry and omitting the seed cannot distinguish this lock. Preserve actual primary/complementary winding and uniform tail budgets. Refuted generic inference; target remains OPEN. This is a theoretical distillation, not a new computational normality run.

## GC-07. Hidden memory: distinguish static equivalence and causal equivalence

Use Compressionis #844: finite linear network x(t+1)=A x(t)+s(t), retained B, hidden I, zero hidden initial state/input. Delay-marked transfer K_B(z)=z A_BB+z^2 A_BI(I-zA_II)^-1 A_IB. It sums first-return hidden walks with explicit powers of delay. A single edge of weight 1 from input to output and a two-edge path through hidden memory have identical static transfer at z=1 but different z vs z^2 and different reception times. Thus static equivalence is not causal equivalence. Preserving a target at one fixed observation does not certify future probe closure. The Gedanken compiler must demand delay/initial-state marks when target is timing or feedback. Minimal linear hidden memory under full delay readout is Hankel rank (CO-03), not a universal smallest model.

## Acceptance principle

For each example the valid output separates (1) object existence, (2) model-conditional derivation, (3) lawful access, (4) representation invariance, (5) source adequacy, (6) outstanding empirical/analytic work. This makes paradox resolution a checkable certificate rather than rhetorical narrative.
