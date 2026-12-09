# RV-09. Oily–Macaroni as a native light-cone clock: boost transport with a paid error

Read-only #766 AFFINE_SEAM, WEYL_METROLOGY and RANK_AND_ACTION, and #751 OILY_LAG. The original positive tail has R(t)=(1-t)G(t), G(t)=1/[4(1-t+t^2/2)(1-t^2/2)]. Fix m positive integer lags a_i (empty allowed), k_i=8a_i, r=m+2, N=8n and native mass
    Z_N=int_0^1 t^N R(t) prod_i(1-t^k_i) dt.
Use v=-log t>0. Its normalized density is p_N(v)=Z_N^-1 e^(-Nv) e^-v R(e^-v) prod_i(1-e^(-k_i v)). The source exponent Nv is exactly the product of two null coordinates. The transformation
    (N,v)->(lambda N,v/lambda), lambda>0
preserves Nv (equivalently (N+v)^2/4-(N-v)^2/4). This is the 1+1 restriction of the boost group D_lambda in RV-07, with the transverse coordinate zero. The common group parameter does not identify v with the rational innovation I. A real clock interpolation is an instrument; actual discrete pairs use lambda=N'/N. No physical unit of time, metric on arithmetic addresses, or speed of light is inferred.

The exponent is invariant but the source measure is not exactly invariant: the non-exponential kernel and Jacobian must be transported. Here is a quantitative native result beyond the untransported Hellinger overlap of WEYL_METROLOGY.

Put y=Nv, g_r(y)=y^(r-1)e^-y/Gamma(r), D=(7+sum k_i)/2. The native density in y is exactly
    g_N(y)=g_r(y) A(y/N)/E_Gamma A(Y/N),
    A(z)=e^-z ((1-e^-z)/z) G(e^-z) prod_i [(1-e^(-k_i z))/(k_i z)].
A(0)=1, 0<A<=1, 0<=1-A(z)<=D z, and A(z)=1-Dz+O(z^2). To verify the linear bound, each factor is in [0,1]; e^-z loses <=z, (1-e^-z)/z loses <=z/2 by integration, G(e^-z) loses <=2z by the donor derivative bound (G<=1, G'<=2), each lag factor loses <=k_i z/2. Add losses. The Taylor coefficient follows from these same factors and G'(1)=2.

Under a lambda boost of p_N the pushforward density on v' is lambda p_N(lambda v'). Compare this with native p_(lambda N)(v') using the SAME resolved endpoint y=lambda N v'. They are precisely g_N,g_(lambda N). If N,lambda N>Dr,
    TV(g_N,g_(lambda N)) <= Dr/(N-Dr)+Dr/(lambda N-Dr).
Proof: TV(g_N,g_r)=E|A-EA|/(2EA)<=(1-EA)/EA<=Dr/(N-Dr). Thus the native positive clock is boost-covariant up to O(1/N) at fixed lambda, uniformly on compact positive lambda intervals.

There is a sharp first-order TV limit and second-order affinity defect. Since N(A(y/N)-1)->-Dy and |N(A(y/N)-1)|<=Dy, dominated convergence gives in L1
    N(g_N-g_r)->-D(y-r)g_r.
For fixed lambda>0 this yields
    lim N TV(g_N,g_(lambda N))
         =D |1-1/lambda| E|Y-r|/2
         =D |1-1/lambda| r^r e^-r/Gamma(r).
The last identity follows by integrating the derivative of y^r e^-y on [r,infinity) and EY=r. For square roots, |sqrt A-1|<=|A-1| and the normalizing factor tends to one, so dominated convergence in L2(g_r dy) gives
    N(sqrt(g_N/g_r)-1)->-D(y-r)/2.
Consequently for the affinity H=int sqrt(g_N g_(lambda N))dy,
    lim N^2(1-H)=r D^2 (1-1/lambda)^2/8.
This compares the two preparations AFTER the explicit Lorentz transport of the endpoint, unlike overlap at the same untransported v. It gives exact leading covariance defects in a declared native instrument.

Validation: finite Simpson quadrature of the normalized Gamma-weighted kernel (y in [0,60], step .01) at B=64,127,256,1024,4096, lambda=1/2,2,3, and lag lists [],[1],[1,3]. The receipt is floating diagnostic only; the theorem is the dominated-convergence argument. The same-forcing locked seed preserves every one of these densities, transports and defects. Therefore no estimate purely of this Oily boost can force the real scalar shuffle equality. To attack normality retain joint signed phase readout, not just its positive preparation. The clock calibration and null rotation use the same boost group but have no established source intertwiner.
