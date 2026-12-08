# TO-05 — Exact source composition curvature and its limitation

Continue the original seed program O_n(s)=b^n s+U_n. A reset-clock composition O_m composed with O_n is NOT the actual continuation from n to n+m. The latter uses O_(n+m) composed with O_n^(-1) as its transition. The normalized defect of resetting the program is independent of s:
    C(m,n)=b^-m (b^m U_n+U_m-U_(m+n))
          =sum_(j=1)^m b^-j [r(j)-r(n+j)].              (TO-7)
It is positive for m,n>=1 because the genuine positive forcing is strictly decreasing. It is zero when m=0 or n=0. This is a declared composition comparison, not curvature of physical spacetime.

Use the original source polynomial P(t)=4-2t^3-t^4-t^5, positive for 0<=t<1, with R(t)=P(t)/(b-t^8). The original forcing is r(j)=int_0^1 t^(8(j-1)) P(t) dt. Summing the finite geometric terms gives the exact source-native kernel
    C(m,n)=int_0^1 R(t) [1-(t^8/b)^m] [1-t^(8n)] dt.   (TO-8)
As m,n go to infinity, dominated convergence gives C(m,n)->int R=x=pi/16. The mixed forward discrete derivative is
    b^(m+1) Delta_m Delta_n C(m,n)
        =r(m+n+1)-r(m+n+2)
        =int_0^1 t^(8(m+n)) (1-t^8)P(t) dt.            (TO-9)
In particular the rescaled mixed defect is an exact symmetric Hankel moment matrix, strictly positive definite on every finite set of consecutive indices starting at zero: the quadratic form is the integral of the square modulus of a polynomial in t^8 against a positive weight on (0,1). This derives a genuine positive comparative geometry from the literal source, not a positivity certificate for the selected real Weyl sums. The first row C(1,n) alone identifies the forcing if r(n)->0: its limit is r(1)/b and then each r(n+1) follows from the difference. The full rescaled mixed moment sequence also determines its finite positive measure by polynomial density on a compact interval. No claim that a finite bank of jets identifies all source coefficients.

The unnormalized defect D(m,n)=b^m C(m,n) satisfies the exact associativity cocycle
    D(l,m+n)+b^l D(m,n)=D(l+m,n)+D(l,m).
Both sides come from the same three reset compositions. The order-sensitive commutator is
    D(m,n)-D(n,m)=(b^m-1) U_n-(b^n-1) U_m.
For m>n>=1 this is positive: U_j/(b^j-1) is 1/(b-1) times the average of r(1),...,r(j) under weights b^-i normalized by their sum. Appending strictly smaller forcing decreases this weighted average. These comparison maps distinguish chronological source order; the sign does not survive an arbitrary reduction modulo one.

An important hostile control is the original real coherent seed s=-x, with exactly the same program. It has U_n(s)=-T_n and completed output zero, yet EVERY composition defect above, moment positivity and cocycle identity is unchanged because all compare affine maps before selecting an argument. That seed is irrational and is not a permitted alternative to the authentic rational blank tape. It is an exact counterexample to inferring a selected phase bound from positive source curvature alone. The program's composition geometry can be positive and informative without establishing normality of its particular initial point.

Finite independent rational Green-sum comparisons, associativity and positive Hankel pivots are in composition_receipt.json. The all-dimension assertion follows from the positive measure, not from the first twelve pivots. No original forcing or seed was altered in the canonical source.

