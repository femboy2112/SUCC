# FW-04–07 — Exact inverse-seam defect form, information cost and cross-radix gluing

The author's revised intuition is about a wrong internal model repeatedly meeting its boundary, not an influx of independent information from outside the carrier. The following statements concern classical invariant probability measures and an explicitly declared comparison law. They do not establish a quantum or gravitational firewall. Use natural logarithms here unless specified. The selected BBP stationary limit mu is the original completed stride-four return from #738/#737. It is invariant under T_b for b=16^4; it is NOT known to be Haar. The canonical digit map uses half-open bins and the terminating expansion at radix seams.

## FW-04. The actual correction required to glue a uniform inverse model

For any probability mu on the circle and integer b>=2, define the uniform inverse-branch operator R_b by

    int f d(R_b mu)= int (1/b) sum_(a=0)^(b-1) f((y+a)/b) dmu(y).

Then (T_b)_* R_b mu=mu, T_b x=bx mod 1. Assume mu invariant under T_b. Under mu, given the future phase y=T_b x, let p_a(y) be the conditional law of the discarded digit a=floor(bx). This is a regular conditional distribution of a finite variable. Under R_b mu the same future phase has law mu and its discarded digit is conditionally uniform. Thus mu is absolutely continuous with respect to R_b mu (not necessarily with respect to Haar), and the exact correction factor is

    f_b(x)=dmu/d(R_b mu)(x)=b p_(floor(bx))(T_b x).      (FW-6)

On mu-almost every x it is positive, and it is <=b on the reference support. Write eta_b=mu-R_b mu. This is the additive signed defect of the uniform inverse seam. Its Fourier coefficients satisfy

    hat eta_b(h)=0 if b|h,
    hat eta_b(h)=hat mu(h) otherwise.

Indeed hat(R_b mu)(h) is hat mu(h/b) if b divides h and zero otherwise by summing the b branches. Invariance cancels the divisible modes. Hence the primitive frequency defect is EXACTLY the error of the uniform inverse-branch model. In particular eta_b=0 iff mu=Haar: a nonzero coefficient would reduce to a primitive coefficient by stripping powers of b, and Fourier uniqueness then applies.

R_b^L mu tends weakly to Haar because its test integral is an average on b^L evenly spaced points translated by the future phase/b^L; continuous functions admit uniform Riemann-sum convergence. Telescoping yields the precise stationary observer's "reference + defect form":

    mu-Haar = sum_(j>=0) R_b^j eta_b                   (FW-7)

in the weak sense of partial sums. Each term is supported spectrally in exactly its own possible nonzero frequency band b^j r with b not dividing r. Distinct bands are disjoint. The total variation norm of each term is the same as that of eta_b: R_b is a contraction on signed measures, with pushforward left inverse also contractive. Each term tends weakly to zero, while its matched frequency coefficient is unchanged. There is no convergent sum of independent physical energies here; these are finite signed measures with a weak telescoping sum. The common-source probability and the explicitly chosen inverse reference are essential.

## FW-05. The entropic wall is paid at every uniform reverse seam

Let A_0,... be the canonical base-b digit process under mu. It is stationary. Its entropy rate h_mu satisfies

    H(A_0 | A_1,A_2,...)=h_mu,

because H(A_0|A_1,...,A_k)=H(A_0,...,A_k)-H(A_1,...,A_k), stationarity identifies the second entropy with the length-k word, and the differences decrease to the entropy rate. The infinite future digits determine y=T_b x. From the likelihood formula,

    D(mu||R_b mu) = int D(p(y)||Uniform_b) dmu(y)
                  = log b - h_mu = Delta.

More generally, R_b^L=R_(b^L) and conditioning on the entire future at depth L gives

    D(mu||R_b^L mu)
       = L log b - H(A_0,...,A_(L-1)|A_L,A_(L+1),...)
       = L Delta.                                     (FW-8)

The last equality follows by the reverse conditional chain rule and stationarity. The correction factors compose exactly:

    dmu/d(R_b^L mu)(x)=prod_(j=0)^(L-1) f_b(T_b^j x)   (FW-9)

on reference-almost every x, with the usual zero factor convention. One proof is the chain rule of successive reverse digit conditional probabilities. Another uses R_b(g nu)=(g∘T_b) R_b nu and the nested Radon-Nikodym factorizations. Thus under the true mu the accumulated log-likelihood defect is a sum of the SAME local correction form evaluated at advancing clocks. Its expected cost is L Delta. No assumption of independent new information is needed.

If mu is ergodic and non-Haar, Delta>0. The local expected defect l(y)=D(p(y)||Uniform_b) lies in [0,log b], with mean Delta. In particular mu(l>=Delta/2)>=Delta/(2 log b-Delta). Birkhoff gives positive chronological density of such conditional model walls at typical states in that ergodic component. The log likelihood log f_b is integrable under mu (expected negative part controlled by finite digit entropy), and Birkhoff applied to FW-9 gives L^-1 log(dmu/d R_b^L mu)->Delta mu-a.s. On the typical region with likelihood >=exp(L Delta/2), reference probability is <=exp(-L Delta/2), whereas true probability tends to 1. This is a quantitative classical failure of the uniform reset model, not an instantaneous physical singularity or a universal theorem about a deterministic observer's experience.

For any invariant mu (no ergodicity assumption), write mu=a Haar+(1-a)nu_s as in FW-03. Then TV(mu,R_b^L mu)->1-a: the upper bound is immediate since the Haar components cancel, and lower semicontinuity of TV under weak convergence R_b^L mu->Haar gives the reverse liminf bound TV(mu,Haar)=1-a. Thus the wrong reverse reference may converge in every fixed continuous test and yet remain macroscopically distinguishable in total variation. This complements #726's weak escape and the #723 fixed-model likelihood ledger. It does not claim that all stationary models with a deficit have a physically discontinuous boundary.

## FW-06. Compartmentalized models: distinguish intrinsic entropy deficit from seam mismatch

For a finite word W partitioned into consecutive blocks W_i of lengths L_i, the exact relative entropy identity against iid uniform digits is

    D(P_W||Uniform_b^(sum L_i))
      = sum_i D(P_(W_i)||Uniform_b^L_i)
           + TC(W_1,...,W_m),

where TC=sum_i H(W_i)-H(W). If the compartments are individually calibrated to their true marginal laws but reset independently, the discrepancy against that product model is precisely TC. For two compartments TC is mutual information. Using the authentic conditional law rather than independence gives an exact joint model. No entropy is created by the act of gluing in this probability calculation; the discrepancy measures the wrong comparison assumption.

Important counterexample: a stationary iid biased digit process has nonmaximal entropy and nonzero Fourier modes, but TC is identically zero for disjoint blocks. It does NOT require nontrivial correlations at every boundary between correctly modeled compartments. Its discrepancy against the UNIFORM reverse-branch law is still L Delta. A stationary correlated or locked process may incur additional seam cost when the observer uses independent local models. Thus the user's recurring-boundary intuition is proved relative to the specified uniform reference and on ergodic defective components; the stronger assertion that all nonnormality entails inter-compartment coupling is false. The original BBP recurrence has no missing term: "BBP + defect" denotes the measure/correction relative to an insufficient statistical model, not an alteration of the exact four poles.

On a finite actual BBP shell use certified completed digit words and their observed suffixes (do NOT condition on exact future real state, which can uniquely identify the clock and make an empirical conditional entropy trivially zero). For prefix length L, suffix length k, compare the joint empirical law to the same observed suffix marginal with uniform independent L-symbol prefix. Its KL is exactly L log b-H(prefix|suffix), which also equals D_(L+k)-D_suffix,k. Stationarity of the completed shift makes the empirical suffix marginal differ from the corresponding first k-word law by TV<=L/N, endpoint count only. This is the finite-resolution version of FW-8 and has a paid boundary error; in the stationary limit first take B->infinity at fixed words, then k->infinity. Replacing raw delayed phase by the completed phase requires #738's actual error and seam control. In this packet the source word calibration uses certified completed intervals directly. Tiny samples with all distinct suffixes give the maximal empirical reverse cost even under uniform dynamics; such finite diagnostics cannot establish a true entropy rate.

## FW-07. Cross-radix transport and the precise boundary of the firewall analogy

For integers a,b>=2, R_a R_b=R_ab=R_b R_a, directly by enumerating ab branches. If gcd(a,b)=1, (T_b)_* R_a=R_a (T_b)_*, since multiplication by b permutes the a branches. If a global law mu is invariant under BOTH T_a and T_b, the two reverse seam factors f_a,f_b from FW-6 obey the exact compatibility equation

    f_a(x) f_b(T_a x) = f_b(x) f_a(T_b x)
                         = dmu/d(R_ab mu)(x)          (FW-10)

R_ab mu-almost everywhere. It follows from R_a(g nu)=(g∘T_a) R_a nu, the two factorizations of mu, and commutation. On true support the logs add and agree around the square. This is a precise cross-radix correction cocycle, not a nonzero-curvature assertion from inconsistent coordinates. Even a maximally defective lock mu=delta_0 satisfies it: the two densities on the authentic atom are a and b, so the two products both equal ab. Haar has both densities 1. Thus flat gluing plus recurrence does not by itself eliminate the defect.

There is a powerful classical conditional rigidity bridge: Rudolph (1990), "×2 and ×3 invariant measures and entropy", DOI 10.1017/S0143385700005629, proves that a jointly ergodic probability invariant under multiplication by two relatively prime integers a,b>=2 is Haar if either map has positive measure-theoretic entropy. Johnson extends to multiplicatively independent integers. In the present case a=3 or 5 and b=16^4 are coprime. With both invariances and joint ergodicity, either the uniform branch law is correct (Haar, Delta_b=0), or BOTH maps have entropy zero (Delta_b=log b, Delta_a=log a). For nonergodic laws apply the theorem only with the required ergodic decomposition; a mixture of Haar and delta_0 is invariant and has positive overall entropy but is not Haar. Neither cross-radix invariance of the authentic limit nor exclusion of zero-entropy components has been proved here. Arithmetic 3/5 residue clocks or known 37/73 group actions are not the same as invariance under multiplication by 3 or 5 of the real selected limit. This route names two distinct missing source constraints, rather than importing Furstenberg rigidity as a solution.

The ER=EPR connection is structural analogy only. AMPS, arXiv:1207.3123, concerns an incompatibility of black-hole information, semiclassical and smooth-horizon requirements; Maldacena-Susskind, arXiv:1306.0533, propose relations between entanglement and bridge geometry. Neither proves a fact about this classical digit process. The legitimate SUCC counterpart is that separate observational charts can agree locally while a joint gluing law requires additional conditional information; ignoring it creates a measurable predictive defect. There is no quantum monogamy, geometric spacetime bridge, temperature, or physical energy in FW-6–10. Shannon/KL, spectral energy and physical energy are separate quantities. The exact classical correction cocycle and the countermodels, not the physical analogy, carry the proof.

Next source-specific probe: estimate the actual signed commutator band in FW-5, or bound the genuine conditional reverse seam defect at increasing but paid word resolution. For a cross-radix alternative, prove the actual invariant-law transport under a coprime dilation and exclude all zero-entropy ergodic components from the selected BBP limit; these are independent obligations. Neither infinite mode proliferation nor virtual information conservation alone supplies any such bound.

