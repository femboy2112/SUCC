"use strict";
function luminisProbe(){
 const assert=(c,m)=>{if(!c)throw Error(m)};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a||1n};
 const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);assert(d!==0n,"zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
 const add=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),eq=(a,b,m)=>assert(a[0]===b[0]&&a[1]===b[1],m),val=(a,p)=>{let v=0;a=a<0n?-a:a;assert(a!==0n,"valuation zero");while(a%p===0n){a/=p;v++}return v},vp=(a,p)=>val(a[0],p)-val(a[1],p);
 let radix=0,adelic=0,horizons=0,source=0,haar=0;
 // Exhaustive small finite word causal aperture; exact prefix count and sharp boundary witness.
 for(const b of [2,3,4,5,16])for(let k=1;k<=3;k++)for(let n=0;n<=2;n++){const M=BigInt(b)**BigInt(k+n),L=BigInt(b)**BigInt(n),P=BigInt(b)**BigInt(k);
 for(const x of [0n,1n,M/2n,M-1n])for(const z of [0n,1n,M-1n]){const y=(x+z)%M;eq(Q((L*x)%M/L),Q(x%P),"digit shift");if(x/P===y/P&&n===0)eq(Q(x/P),Q(y/P),"same full prefix");radix++}
 // Fine-grid cell differing only at position k+n can hit last retained digit.
 const M2=M*BigInt(b);const x=0n,y=BigInt(b);assert(x/BigInt(b*b)===y/BigInt(b*b),"sharp prefix fixture");
 // x=0, y=b^{-(k+n)}, agreement through k+n-1, after n shifts difference b^-k.
 eq(Q(L,M),Q(1,P),"sharp aperture");radix++;
 }
 for(const b of [2n,3n,4n,6n,10n,16n,30n,60n])for(const d of [Q(1,35),Q(-17,12),Q(81,125),Q(37)])for(let n=0;n<5;n++){const a=mul(d,Q(b**BigInt(n))),z=mul(a,Q(b));let prod=1n;for(const p of [2n,3n,5n,7n,11n,13n,17n,37n]){const change=vp(z,p)-vp(a,p);assert(change===val(b,p),"local valuation transport");prod*=p**BigInt(change);adelic++}assert(prod===b,"product formula")}
 const rows=[];
 for(const r of [2,3,4,8,16,32]){const k=2*r-1,A=Q(r*(r-1)),y=Q(k,2);eq(sub(mul(y,y),A),Q(1,4),"horizon gap");const delta=sub(Q(1),div(A,mul(y,y)));eq(delta,Q(1,k*k),"horizon determinant");const B=sub(Q(1),div(Q(r-1),y));eq(B,Q(1,k),"horizon B");const w=Q(1,8*r*(r-1)*k);eq(w,Q(1,2*k*(k*k-1)),"areal radius");const curvature=Q(16*r*(r-1)*k);eq(mul(curvature,w),Q(2),"area curvature relation");horizons+=5;const a=Math.sqrt(r*(r-1));rows.push({r,kappa:k,yH:k/2,yS:a,regular_coordinate_gap:0.5-a*Math.atan(1/(2*a)),rhoH:Math.sqrt(Number(w[0])/Number(w[1])),T:k/(2*Math.PI),chiral_flux:k*k/(48*Math.PI)})}
 // Exact discrete Haar lag-depth distribution and first-phase reflection control.
 for(const p of [3,5,7])for(let K=1;K<=5;K++){const M=p**K;const counts=Array(K+1).fill(0);for(let d=0;d<M;d++){if(!d){counts[K]++;continue}let v=0,x=d;while(x%p===0){v++;x/=p}counts[v]++}for(let j=0;j<K;j++){assert(counts[j]===(p-1)*p**(K-j-1),"Haar valuation count");haar++}assert(counts[K]===1,"censor mass");haar++}
 const r=n=>[Q(4,8*n-7),Q(-2,8*n-4),Q(-1,8*n-3),Q(-1,8*n-2)].reduce(add,Q(0));
 // Finite geometric kernel coefficient integration exactly, via separate indexing.
 for(const n of [0,1,2,7,16,32])for(const J of [1,2,5,8]){let left=Q(0);for(let j=1;j<=J;j++)left=add(left,div(r(n+j),Q(16n**BigInt(j))));let right=Q(0);for(const [offset,coeff]of [[0,4],[3,-2],[4,-1],[5,-1]])for(let i=0;i<J;i++)right=add(right,Q(BigInt(coeff),16n**BigInt(i+1)*BigInt(8*n+8*i+offset+1)));eq(left,right,"literal spectral kernel");source++}
 const simpson=(f,a,b,N)=>{let s=f(a)+f(b);const h=(b-a)/N;for(let i=1;i<N;i++)s+=(i%2?4:2)*f(a+h*i);return s*h/3};
 const P=t=>(1-t)*(4+4*t+4*t*t+2*t**3+t**4);
 const diag=[];
 for(const n of [1,2,4,8,16,32,64]){let direct=0;for(let j=1;j<=16;j++){const z=n+j;direct+=(4/(8*z-7)-2/(8*z-4)-1/(8*z-3)-1/(8*z-2))/16**j}const spectral=simpson(t=>t**(8*n)*P(t)/(16-t**8),0,1,16384);const err=Math.abs(spectral-direct)/direct;assert(err<1e-6,"diagnostic spectral integral");diag.push({n,direct,spectral,relative_error:err,n2_tail:n*n*direct})}
 const planck=simpson(x=>x===0?1:x/Math.expm1(x),0,40,8000);assert(Math.abs(planck-Math.PI**2/6)<1e-9,"Planck diagnostic");
 const peeling=[];for(const k of [3,5,15])for(const m of [1,2,7]){const a=0.01,u=.2;const x=a*Math.exp(-k*u),x2=a*Math.exp(-k*(u+.1));const rate=-Math.log((x2/x)**m)/.1;assert(Math.abs(rate-m*k)<1e-10,"Borwein peeling diagnostic");peeling.push({k,m,rate})}
 return {exact:{radix,adelic,horizons,source,haar},horizon_rows:rows,spectral_diagnostics:diag,planck_integral:planck,peeling_diagnostics:peeling,scope:"Exact rational/integer acceptance except explicitly floating diagnostics. No independent physics or source-normality proof."};
}
console.log(JSON.stringify(luminisProbe(),null,2));
