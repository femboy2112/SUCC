"use strict";
function probe(){
 let checks=0;const ok=(x,s)=>{if(!x)throw Error(s);checks++};
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a},mod=(a,m)=>((a%m)+m)%m;
 const F=(n,d=1n)=>{if(!d)throw Error("denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return[n/g,d/g]};
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),sq=a=>mul(a,a),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1],eq=(a,b)=>cmp(a,b)===0n,ge=(a,b)=>cmp(a,b)>=0n;
 const dec=a=>Number(a[0]*10n**12n/a[1])/1e12;
 const circ=(x,Q)=>{const t=mod(x,Q);return t<=Q-t?t:Q-t};
 const green=(x,Q)=>{const t=mod(x,Q);return 6n*t*t-6n*t*Q+Q*Q};
 let rotationCases=0;const sectors=[];
 for(let k=1;k<=4;k++){
   const x=16n**BigInt(k),y=4n**BigInt(k),m=x*x-1n,plus=x+1n,minus=x-1n,inv2=(m+1n)/2n;
   let cases=0;
   for(let j=0n;j<1000n;j++){
     const a=mod(j*j*177n+j*521n,m),p=mod(inv2*(1n+x)*a,m),q=mod(inv2*(1n-x)*a,m);
     ok(mod(p+q,m)===a&&mod(minus*p,m)===0n&&mod(plus*q,m)===0n,"fixed and anti-fixed projections");
     ok(mod(x*p,m)===p&&mod(x*q,m)===mod(-q,m),"Frobenius orientations");
     ok(mod(y*y*q,m)===mod(-q,m)&&mod(y**4n*q,m)===q,"quarter turn on anti-fixed");
     ok(mod(y*y*p,m)===p,"fixed half-turn");
     ok(mod((1n+x)*a,m)===mod(2n*p,m)&&mod((1n-x)*a,m)===mod(2n*q,m),"norm and quotient reconstruct");
     cases++;rotationCases++;
   }
   // Exhaustive cycle count at modest aperture.
   if(k<=2){const visited=new Set();let count=0;for(let a=1n;a<plus;a++)if(!visited.has(a)){let v=a,len=0;do{visited.add(v);v=mod(y*v,plus);len++;}while(v!==a);ok(len===4,"nonzero four-cycle");count++;}ok(BigInt(count)===x/4n,"four-cycle multiplicity");}
   sectors.push({k,fixed:String(minus),antiFixed:String(plus),quarterTurn:String(y),eigenvalueOne:String(1n+x/4n),otherThreeMultiplicity:String(x/4n),cases});
 }
 // Explicit GF(256) field computation separate from CRT exponent model.
 const gfMul=(a,b)=>{let c=0;while(b){if(b&1)c^=a;b>>=1;a<<=1;if(a&256)a^=0x11b;}return c;};
 const gfPow=(a,n)=>{let c=1;while(n){if(n&1)c=gfMul(c,a);n>>=1;a=gfMul(a,a);}return c;};
 let fieldCases=0,normOne=0,fixed=0;
 for(let z=1;z<256;z++){
   const N=gfPow(z,17),D=gfPow(z,mod(-15n,255n)===240n?240:240),p=gfPow(N,128),q=gfPow(D,128);
   ok(gfMul(p,q)===z&&gfPow(p,16)===p&&gfPow(q,17)===1,"multiplicative norm-ratio splitting");
   if(gfPow(z,17)===1){normOne++;ok(gfPow(z,16)===gfPow(z,254)&&gfPow(z,256)===z,"norm-one inverse");}
   if(gfPow(z,16)===z)fixed++;
   fieldCases++;
 }
 ok(normOne===17&&fixed===15,"finite field counts");
 // Gaussian integer/rational coefficients: J,R,C and conjugate symmetry.
 const cmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],ceq=(a,b)=>a[0]===b[0]&&a[1]===b[1],neg=a=>[-a[0],-a[1]];
 const cNorm=a=>a[0]*a[0]+a[1]*a[1];
 let fourierCases=0;
 for(let h=1;h<=40;h++)for(let j=-12;j<=12;j++){
   const a=[j,3*j+h],b=[a[0],-a[1]];
   const J=([p,q])=>[cmul([0,-1],p),cmul([0,1],q)],R=([p,q])=>[q,p],C=x=>R(J(x)),s=[a,b];
   const jj=J(J(s)),cc=C(C(s)),rjr=R(J(R(s))),js=J(s);
   ok(ceq(jj[0],neg(a))&&ceq(jj[1],neg(b)),"quarter turn squared");
   ok(ceq(cc[0],a)&&ceq(cc[1],b),"reflected quarter turn involution");
   ok(ceq(rjr[0],neg(js[0]))&&ceq(rjr[1],neg(js[1])),"anticommute");
   ok(cNorm(js[0])===cNorm(a)&&ceq(js[1],[js[0][0],-js[0][1]]),"norm and reality");
   // even and odd reflection sector numerators (factor 2 omitted).
   const plus=[a[0]+b[0],a[1]+b[1]],minus=[a[0]-b[0],a[1]-b[1]];
   const jp=[js[0][0]+js[1][0],js[0][1]+js[1][1]],jm=[js[0][0]-js[1][0],js[0][1]-js[1][1]];
   ok(cNorm(plus)===cNorm(jm)&&cNorm(minus)===cNorm(jp),"exchange chiral parity volumes");fourierCases++;
 }
 // Exact cumulative field and signed bilinear Green form on grids.
 let cumulativeCases=0;
 for(const D of [2,3,4,7,16,17,32,63]){
   const Q=BigInt(D);
   for(let t=0;t<12;t++){
     const w=Array.from({length:D},(_,j)=>BigInt((j*j*7+t*j+3*t)%13-6)),v=Array.from({length:D},(_,j)=>BigInt((j*11+t*t+3*j*t)%17-8));
     w[0]-=w.reduce((a,b)=>a+b,0n);v[0]-=v.reduce((a,b)=>a+b,0n);
     let pair=0n;for(let i=0;i<D;i++)for(let j=0;j<D;j++)pair+=w[i]*v[j]*green(BigInt(i-j),Q);
     let c=0n,d=0n,sc=0n,sd=0n,scd=0n;for(let j=0;j<D;j++){c+=w[j];d+=v[j];sc+=c;sd+=d;scd+=c*d;}
     ok(eq(F(pair,6n*Q*Q),F(2n*(Q*scd-sc*sd),Q*Q)),"signed Green equals rotated cumulative cross Gram");
     if(D%2===0){
       let sum=0n;const half=BigInt(D/2);for(let j=0n;j<Q;j++){const a=j<half?1n:-1n;sum+=a*a;}
       ok(eq(F(sum,2n*Q),F(1n,2n))&&eq(F(2n*(green(0n,Q)-green(half,Q)),6n*Q*Q),F(1n,2n)),"Haar step norm");
     }cumulativeCases++;
   }
 }
 // Exact negative-Hurwitz-profile -> positive hat occupation law.
 function hatCheck(xs,Q,D){
   const d=BigInt(D),L=Q/gcd(Q,d)*d,a=xs.map(x=>mod(x*(L/Q),L)),B=BigInt(a.length),step=L/d;
   const u=Array.from({length:D},(_,j)=>a.reduce((s,x)=>s+green(BigInt(j)*step-x,L),0n));
   let total=F(0n),transport=F(0n);
   for(let j=0;j<D;j++){
     const diff=u[(j+1)%D]-2n*u[j]+u[(j+D-1)%D];
     const recovered=sub(F(1n,d),F(d*diff,12n*B*L*L));
     let h=0n,cost=0n;
     for(const x of a){const dist=circ(x-BigInt(j)*step,L),wt=L-d*dist;if(wt>0n){h+=wt;cost+=wt*dist;}}
     const exact=F(h,B*L);
     ok(eq(recovered,exact)&&ge(exact,F(0n)),"negative profile recovers hat weights");total=add(total,exact);transport=add(transport,F(cost,B*L*L));
   }
   ok(eq(total,F(1n))&&ge(F(1n,2n*d),transport),"partition and half-cell W1 coupling");
   return {D,maxTransport:dec(transport)};
 }
 let profileCases=0;
 for(const Q of [3n,7n,16n,17n,53n,127n])for(const D of [2,3,4,7,16,17,32])for(const t of [0,1,2]){
   const xs=Array.from({length:19},(_,j)=>t===0?0n:mod(BigInt(t*j*j+5*j+1),Q));
   hatCheck(xs,Q,D);profileCases++;
 }
 // Original zero-pinned BBP, exact rational storage via a common denominator.
 const raw=[F(0n)];let U=F(0n),P=F(0n);
 for(let n=1;n<=143;n++){
   const t=BigInt(8*n-7),r=[F(4n,t),F(-2n,t+3n),F(-1n,t+4n),F(-1n,t+5n)].reduce(add,F(0n)),b=16n**BigInt(n);
   U=add(mul(F(16n),U),r);P=add(P,mul(r,F(1n,b)));ok(eq(sub(mul(U,F(1n,b)),P),F(0n)),"zero seed");
   if(n===1)ok(eq(U,F(47n,15n))&&mod(15n*U[0],U[1])===0n,"first clock fixed-sector countermodel");
   raw.push(F(mod(U[0],U[1]),U[1]));
 }
 const Q=raw.reduce((s,x)=>s/gcd(s,x[1])*x[1],1n),a=raw.map(x=>mod(x[0]*(Q/x[1]),Q));
 let coercivityCases=0;const native=[];
 function parityBound(xs,D,B,M){
   const N=BigInt(B),m=BigInt(M),base=6n*D*D;
   let sum=0n,cross=0n;for(let i=B;i<2*B;i++)for(let j=B;j<2*B;j++){sum+=green(xs[i]-xs[j],D);cross+=green(xs[i]+xs[j],D);}
   const J=F(sum,base*N*N),E=F(sum+cross,2n*base*N*N),O=F(sum-cross,2n*base*N*N);
   ok(eq(add(E,O),J)&&ge(E,F(0n))&&ge(O,F(0n)),"positive parity decomposition");
   const bs=Array.from({length:M},(_,j)=>16n**BigInt(j));
   let eps=0n,lipSum=0n,pred=0n,actual=0n;
   for(let j=0;j<M;j++)for(let l=0;l<j;l++)lipSum+=bs[j]-bs[l];
   for(let n=B;n<2*B;n++){
     for(let j=0;j<M;j++){const z=circ(xs[n+j]-bs[j]*xs[n],D);if(z>eps)eps=z;}
     for(let j=0;j<M;j++)for(let l=0;l<M;l++){
       pred+=green((bs[j]-bs[l])*xs[n],D);actual+=green(xs[n+j]-xs[n+l],D);
     }
   }
   const predE=F(pred,base*N*m*m),actualE=F(actual,base*N*m*m),Lip=F(2n*lipSum,m*m),mean=F(1n,6n*m),epsilon=F(eps,D);
   const z=sub(predE,mean);
   ok(ge(F(0n),z)||ge(mul(sq(Lip),mul(E,F(1n,2n))),sq(z)),"reflected Green controls delayed energy");
   ok(ge(mul(F(2n),epsilon),sub(actualE,predE))&&ge(actualE,F(0n)),"raw clock drift");
   const endpoint2=F((m-1n)**2n,8n*N*N),res=sub(sub(J,actualE),endpoint2);
   ok(ge(F(0n),res)||ge(mul(F(4n),mul(actualE,endpoint2)),sq(res)),"endpoint Jensen bound");
   coercivityCases++;return {B,M,total:dec(J),even:dec(E),odd:dec(O),delayed:dec(actualE),clockError:dec(epsilon)};
 }
 for(const B of [4,8,16,32,64]){
   for(const M of [2,3,4,5]){const v=parityBound(a,Q,B,M);if(M===3)native.push(v);}
   for(const D of [4,7,16,32]){hatCheck(a.slice(B,2*B),Q,D);profileCases++;}
   for(const z0 of [0n,1n,4n,7n]){const D=17n,seq=[z0];for(let j=1;j<144;j++)seq.push(mod(16n*seq[j-1],D));for(const M of [2,3,4,5])parityBound(seq,D,B,M);}
   const grid=Array.from({length:144},(_,j)=>BigInt((7*j*j+3*j)%97));parityBound(grid,97n,B,3);
 }
 // Marginal phase blindness: two maximally entangled qubit states with
 // opposite relative signs have same diagonal marginal, but an X-basis
 // conditional measurement distinguishes them.
 const bellPlus=[1,0,0,1],bellMinus=[1,0,0,-1];
 const marg=(x)=>[x[0]**2+x[2]**2,x[0]*x[1]+x[2]*x[3],x[1]*x[0]+x[3]*x[2],x[1]**2+x[3]**2];
 ok(marg(bellPlus).every((v,j)=>v===marg(bellMinus)[j]),"identical negative marginals");
 ok(bellPlus.reduce((s,x,i)=>s+x*bellMinus[i],0)===0,"orthogonal joint phase control");
 return{exactAssertions:checks,rotationCases,fieldCases,fourierCases,cumulativeCases,profileCases,coercivityCases,sectors,native,notes:"Exact integer/rational and GF(2)-polynomial checks; decimal displays truncated. No numerical spectral cutoff used to prove infinite Fourier identities; no selected asymptotic estimate or physical implementation."};
}
console.log(JSON.stringify(probe(),null,2));
