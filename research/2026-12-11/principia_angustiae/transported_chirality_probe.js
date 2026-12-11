"use strict";
function probe(){
 let exact=0,numeric=0;const ok=(x,s)=>{if(!x)throw Error(s);exact++},near=(x,y,t,s)=>{if(Math.abs(x-y)>t*Math.max(1,Math.abs(x),Math.abs(y)))throw Error(s+": "+x+" vs "+y);numeric++};
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a},mod=(a,m)=>((a%m)+m)%m;
 const F=(n,d=1n)=>{if(!d)throw Error("denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return[n/g,d/g]};
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]*b[1]===b[0]*a[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
 const K=(j,q)=>{const z=mod(j,q);return 6n*z*z-6n*z*q+q*q};
 const decimal=a=>Number(a[0]*10n**12n/a[1])/1e12;
 function sci(a){if(!a[0])return"0";const n=abs(a[0]).toString(),d=a[1].toString(),ratio=Number(n.slice(0,15))/Number(d.slice(0,15))*10**(Math.min(d.length,15)-Math.min(n.length,15)),e=n.length-d.length;let m=ratio,k=e;while(m<1){m*=10;k--}while(m>=10){m/=10;k++}return m.toFixed(6)+"e"+k;}
 const grids=[];let gridCases=0,chargeCases=0,aliasCases=0;
 for(const Q of [3,5,7,9,15,17,31,63,127,257]){
   const q=BigInt(Q);let total=0n;
   for(let j=0n;j<q;j++){
     const v=K(j,q);total+=v;
     ok(2n*v-K(j-1n,q)-K(j+1n,q)===12n*(j===0n?q-1n:-1n),"finite Green equation");gridCases++;
   }
   ok(total===q,"constant removal");
   for(let seed=0;seed<8;seed++){
     const w=Array.from({length:Q},(_,j)=>BigInt((j*j+17*j*seed+3*seed)%19-9));
     w[0]-=w.reduce((a,b)=>a+b,0n);
     let pair=0n,cs=0n,sc=0n,ss=0n;
     for(let j=0;j<Q;j++){cs+=w[j];sc+=cs;ss+=cs*cs;for(let l=0;l<Q;l++)pair+=w[j]*w[l]*K(BigInt(j-l),q);}
     ok(eq(F(pair,6n*q*q),F(2n*(q*ss-sc*sc),q*q)),"exact cumulative/Green identity");chargeCases++;
   }
   let trace=0;
   for(let h=1;h<Q;h++)trace+=1/(2*Q*Q*Math.sin(Math.PI*h/Q)**2);
   near(trace,(1-1/(Q*Q))/6,1e-12,"finite trace");
   let maxerr=0;
   for(const h of [...new Set([1,Math.max(1,Math.floor(Q/4)),(Q-1)/2])]){
     let sum=0,opposite=0;const M=2048;
     for(let k=-M;k<=M;k++){const n=h+k*Q,w=1/(2*Math.PI*Math.PI*n*n);sum+=w;if(n<0)opposite+=w;}
     const expected=1/(2*Q*Q*Math.sin(Math.PI*h/Q)**2),tail=1/(Math.PI*Math.PI*Q*Q*(M-.5));
     if(!(sum<=expected+1e-13&&expected-sum<=tail+1e-13))throw Error("alias mass tail");numeric++;aliasCases++;
     maxerr=Math.max(maxerr,Math.abs(expected-sum));
     if(h===(Q-1)/2)grids.push({q:Q,trace,nearNyquistOppositeMassLower:opposite/expected,aliasTailBound:tail});
   }
 }
 let rotationCases=0;const rotations=[];
 for(let k=1;k<=4;k++){
   const b=4**k,q=b*b+1;let min=Infinity,max=0;
   for(let h=1;h<q;h++){
     const j=(b*h)%q,ratio=(Math.sin(Math.PI*h/q)/Math.sin(Math.PI*j/q))**2;
     if(ratio<1/(b*b)*(1-1e-10)||ratio>b*b*(1+1e-10))throw Error("metric comparison");
     numeric++;rotationCases++;
     min=Math.min(min,ratio);max=Math.max(max,ratio);
     if(h<=128){ok((b*j)%q===q-h,"arithmetic square");}
   }
   rotations.push({k,q,upperBound:b*b,observedMax:max,observedMin:min,singleModeStretch:(Math.sin(Math.PI*b/q)/Math.sin(Math.PI/q))**2});
 }
 // Exact classification of the admissible half-periods on odd prime powers.
 const powmod=(a,n,m)=>{let x=1n;while(n){if(n&1n)x=x*a%m;a=a*a%m;n>>=1n;}return x;};
 const ord=(a,p)=>{let v=a%p,n=1n;while(v!==1n){v=v*a%p;n++;}return n;};
 const v2=n=>{let v=0;while(n%2n===0n){n/=2n;v++;}return v;};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 let crtCases=0;const orderRows=[];
 for(const p of [3n,5n,7n,11n,13n,17n,19n,23n,41n,73n,97n,257n]){
   const d=ord(16n,p),d2=ord(16n,p*p);
   ok(v2(d)===v2(d2),"prime power order parity");
   for(let k=1n;k<=2n*d;k++)if((2n*k)%d===0n){
     const expect=v2(d)===v2(k)+1?p-1n:1n;
     ok(powmod(16n,k,p)===expect,"fixed/anti-fixed classification");crtCases++;
   }
   orderRows.push({p:String(p),order:String(d),v2:v2(d),orderSquaredPrime:String(d2)});
 }
 for(let k=1n;k<=64n;k++)ok(!(powmod(16n,k,17n)===16n&&powmod(16n,k,257n)===256n),"incompatible anti-fixed periods");
 // Literal source, actual shell denominators, exact steering probability
 // and fresh-pole divisor witness; never instantiate giant carrier grids.
 let U=F(0n),P=F(0n);const raw=[F(0n)],forces=[F(0n)];
 for(let n=1;n<=127;n++){
   const t=BigInt(8*n-7),r=[F(4n,t),F(-2n,t+3n),F(-1n,t+4n),F(-1n,t+5n)].reduce(add,F(0n)),b=16n**BigInt(n);
   U=add(mul(F(16n),U),r);P=add(P,mul(r,F(1n,b)));
   ok(eq(sub(mul(U,F(1n,b)),P),F(0n)),"unwrapped source authentication");
   raw.push(F(mod(U[0],U[1]),U[1]));forces.push(r);
 }
 const isprime=p=>{if(p<2)return false;for(let d=2;d*d<=p;d++)if(p%d===0)return false;return true;};
 let poleCases=0,steeringCases=0;const shells=[];
 for(const B of [2,4,8,16,32,64]){
   const n=BigInt(B),xs=raw.slice(B,2*B),q=xs.reduce((s,x)=>lcm(s,x[1]),1n),a=xs.map(x=>mod(x[0]*(q/x[1]),q)),counts=new Map();
   for(const v of a)counts.set(v,(counts.get(v)||0n)+1n);
   let c2=0n;for(const v of counts.values())c2+=v*v;
   let pair=0n;for(const x of a)for(const y of a)pair+=K(x-y,q);
   const J=F(pair-n*n,6n*q*q*n*n),D=F(q*c2-n*n,n*n),Z=F(q*q-1n,12n*q*q);
   ok(J[0]>0n&&D[0]>0n,"nontrivial target");
   const prob=mul(J,F(Z[1]*D[1],Z[0]*D[0]));
   const bound=F(2n*n,q-n);
   ok(le(prob,F(1n))&&le(prob,bound)&&le(J,mul(F(2n),Z)),"exact steering bound");
   ok(le(F(q,n),F(q*c2,n*n)),"support collision bound");
   let primes=0;
   for(let p=8*B+8;p<16*B-16;p++)if(p%4===1&&isprime(p)){
     const birth=(p+(p%8===1?7:3))/8;
     ok(Number.isInteger(birth)&&birth>B&&birth<2*B,"birth in shell");
     ok(forces[birth][1]%BigInt(p)===0n&&q%BigInt(p)===0n,"actual fresh pole retained");poleCases++;primes++;
   }
   const bits=q.toString(2).length;
   const exp=Math.log2(B)+3-bits;
   if(q>=2n*n&&exp<0)ok(le(bound,F(1n,2n**BigInt(-exp))),"certified binary upper bound");
   shells.push({B,conductorBits:bits,distinct:counts.size,greenDefect:decimal(J),probabilityApprox:sci(prob),upperBoundApprox:sci(bound),upperBoundPowerOfTwo:exp,freshPrimeWitnesses:primes,has17:q%17n===0n,has257:q%257n===0n});
   steeringCases++;
 }
 // Finite diagonal-state steering algebra, entirely rational. For a target
 // with rational squared amplitudes a_i, the optimal effect direction has
 // squared amplitudes proportional to a_i/rho_i. Phases cancel in this norm.
 let steeringToyCases=0;
 for(let d=2;d<=20;d++)for(let seed=1;seed<=9;seed++){
   const a=Array.from({length:d},(_,i)=>BigInt(1+(i*i+seed*i+seed)%17)),r=Array.from({length:d},(_,i)=>BigInt(1+(i*7+seed)%11)),sa=a.reduce((x,y)=>x+y),sr=r.reduce((x,y)=>x+y);
   let s=F(0n);for(let i=0;i<d;i++)s=add(s,F(a[i]*sr,sa*r[i]));
   const p=F(s[1],s[0]);let outcome=F(0n),effect=F(0n);
   for(let i=0;i<d;i++){const e=mul(p,F(a[i]*sr,sa*r[i]));effect=add(effect,e);outcome=add(outcome,mul(F(r[i],sr),e));}
   ok(eq(effect,F(1n))&&eq(outcome,p)&&le(p,F(1n)),"optimal normalized effect");steeringToyCases++;
 }
 return {exactAssertions:exact,numericalChecks:numeric,gridCases,chargeCases,aliasCases,rotationCases,crtCases,poleCases,steeringCases,steeringToyCases,grids,rotations,orderRows,shells,notes:"Exact BigInt rational/CRT/source checks; separate floating trigonometric and truncated alias sums with analytic tail bounds. Scientific displays approximate, not interval certificates. Finite steering algebra not physical simulation."};
}
console.log(JSON.stringify(probe(),null,2));
