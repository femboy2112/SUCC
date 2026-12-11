// Standalone ES2020: node probe.js. Exact arithmetic for source, shadow, CRT, and clock records.
// Floating logs and entropies are illustrative; no interval or asymptotic certificate.
'use strict';
let checks=0;
function ck(ok,label){if(!ok)throw Error(label);checks++}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
const lcm=(a,b)=>a/gcd(a,b)*b;
function f(a,b=1n){if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]}
const add=([a,b],[c,d])=>f(a*d+b*c,b*d);
const neg=([a,b])=>[-a,b],sub=(a,b)=>add(a,neg(b));
const mul=([a,b],k)=>f(a*k,b),div=([a,b],k)=>f(a,b*k);
const mod=(a,b)=>(a%b+b)%b;
const floor=([a,b])=>(a-mod(a,b))/b;
const cmp=([a,b],[c,d])=>a*d-c*b;
const eq=(a,b)=>cmp(a,b)===0n;
const frac=([a,b])=>f(mod(a,b),b);
function force(n){n=BigInt(n);return [[4n,8n*n-7n],[-2n,8n*n-4n],[-1n,8n*n-3n],[-1n,8n*n-2n]].reduce(add)}
function pow(a,n,p){let v=1;for(;n;n=Math.floor(n/2),a=a*a%p)if(n%2)v=v*a%p;return v}
function inv(a,p){return pow(a,p-2,p)}
function residue([a,d],p){const P=BigInt(p);if(d%P!==0n)return 0;ck(d%(P*P)!==0n,"simple pole");return Number(mod(a,P))*inv(Number((d/P)%P),p)%p}
function sieve(N){const a=new Uint8Array(N+1);let ps=[];for(let p=2;p<=N;p++)if(!a[p]){ps.push(p);for(let j=p*p;j<=N;j+=p)a[j]=1}return ps}
const primes=sieve(16384);
const birth=p=>p%8===1?(p+7)/8:(p+3)/8;
const predicted=(p,n)=>n<birth(p)?0:(p%8===1?4:p-1)*pow(16,n-birth(p),p)%p;
const order=p=>{let r=16%p,h=1;while(r!==1){r=r*16%p;h++}return h};
function inverseBig(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ck(r===1n,"CRT invertibility");return mod(x,m)}
function parts([a,d]){let rem=d,out=new Map(),sum=f(0n);
 for(const p of primes){const P=BigInt(p);if(P>rem)break;let q=1n;while(rem%P===0n){rem/=P;q*=P}if(q>1n){const v=f(mod(a*inverseBig(d/q,q),q),q);out.set(p,v);sum=add(sum,v)}if(rem===1n)break}
 ck(rem===1n,"denominator fully factored");ck(eq(frac(sum),frac([a,d])),"CRT exact reconstruction");return out}
const N=511,U=[[0n,1n]],Y=[[0n,1n]],D=[[0n,1n]],A=[[0n,1n]],V=[[0n,1n]],H=[1n],K=[0],R=[null];let violations=0;
for(let n=1;n<=N;n++){
 R[n]=force(n);U[n]=add(mul(U[n-1],16n),R[n]);ck(U[n][1]%2n===1n,"odd source denominator");
 H[n]=lcm(lcm(H[n-1],3n),BigInt(2*n-1));const x=frac(U[n]);V[n]=f(floor(mul(x,H[n])),H[n]);A[n]=sub(x,V[n]);
 ck(A[n][0]>=0n&&cmp(A[n],f(1n,H[n]))<0n&&eq(add(A[n],V[n]),x),"exact anchor decomposition");
 // Arbitrary prescribed finite binary precision; this replay uses K_n=2n.
 K[n]=2*n;const two=1n<<BigInt(K[n]);let three=1n;
 while(three<two*BigInt(n+1)**4n)three*=3n;
 const target=neg(div(force(n+1),15n)),step=f(two,three),diff=sub(U[n],target);
 const q=floor(f(diff[0]*three,diff[1]*two));
 D[n]=f(-q*two,three);Y[n]=add(U[n],D[n]);
 ck(cmp(Y[n],target)>=0n&&cmp(Y[n],add(target,step))<0n,"shadow proximity");
 ck(D[n][0]%two===0n,"binary preservation");
 let den=D[n][1];while(den%3n===0n)den/=3n;ck(den===1n,"only 3-primary mutation");
 const rp=sub(Y[n],mul(Y[n-1],16n)),e=sub(rp,R[n]);
 ck(eq(e,sub(D[n],mul(D[n-1],16n))),"reciprocal force residual");
 if(n>=9){
  ck(rp[0]>0n&&Y[n][0]<0n&&cmp(Y[n],f(-1n,16n))>0n,"eventual positive force and locked real digit");
  const abs=[e[0]<0n?-e[0]:e[0],e[1]],nn=BigInt(n);
  ck(cmp(abs,add(f(1n,4n*nn**3n),add(f(16n,nn**4n),f(1n,(nn+1n)**4n))))<=0n,"force error bound");
  if(e[0]!==0n){ck(lcm(3n,BigInt(2*n-1))%e[1]!==0n,"violated local common forcing lattice");violations++}
 }
}
const crtClocks=[1,2,3,7,16,31,64,127,255,511];
for(const n of crtClocks){
 const u=parts(U[n]),y=parts(Y[n]),a=parts(A[n]),v=parts(V[n]);
 for(const p of new Set([...u.keys(),...y.keys()]))if(p!==3)ck(eq(u.get(p)||f(0n),y.get(p)||f(0n)),"all non-3 primary parts preserved");
 for(const p of new Set([...u.keys(),...a.keys(),...v.keys()]))ck(eq(u.get(p)||f(0n),frac(add(a.get(p)||f(0n),v.get(p)||f(0n)))),"primary anchor plus cofactor");
}
function entropy(counts,B){let h=0;for(const k of counts.values()){const q=k/B;h-=q*Math.log(q)}return h}
function logBI(x){const s=x.toString(),k=Math.min(15,s.length);return Math.log10(Number(s.slice(0,k)))+s.length-k}
const logF=([a,b])=>logBI(a)-logBI(b);
const sortF=(a,b)=>{const z=cmp(a,b);return z<0n?-1:z>0n?1:0};
const rows=[],apertures=[];
for(const B of [8,16,32,64,128,256,512,1024]){
 for(const cls of [1,5]){
  const bank=primes.filter(p=>p>4*B&&p%8===cls&&birth(p)<2*B),old=bank.filter(p=>birth(p)<=B),fresh=bank.filter(p=>birth(p)>B);
  const flags=[];for(let i=1;i<8;i++){const lo=B+i*B/8,hi=lo+B/32;const p=fresh.find(p=>birth(p)>=lo&&birth(p)<=hi);if(p)flags.push(p)}
  let unresolved=Array.from({length:Math.floor(B/4)},(_,i)=>i+1),chosen=[],pool=old.map(p=>[p,order(p)]);
  while(unresolved.length&&pool.length){pool.sort((a,b)=>unresolved.filter(h=>h%a[1]===0).length-unresolved.filter(h=>h%b[1]===0).length||a[0]-b[0]);const [p,o]=pool.shift();chosen.push(p);unresolved=unresolved.filter(h=>h%o===0)}
  const keys=new Set(),sparse=new Set();let sumH=0,logActive=0;
  for(let n=B;n<2*B;n++){
   const vals=bank.map(p=>predicted(p,n));keys.add(vals.join(","));
   sparse.add([...chosen.map(p=>predicted(p,n)),...flags.map(p=>Number(n>=birth(p)))].join(","));
   if(2*B-1<=N)for(let i=0;i<bank.length;i++){
    const p=bank[i];ck(residue(U[n],p)===vals[i],"raw exact residue");ck(residue(Y[n],p)===vals[i],"shadow exact residue");ck(residue(A[n],p)===vals[i],"anchor exact residue");ck(residue(V[n],p)===0,"cofactor has no high-prime residue");
    if(n>birth(p))ck(vals[i]===16*predicted(p,n-1)%p,"transport");
   }
   logActive+=bank.filter(p=>birth(p)<=n).reduce((s,p)=>s+Math.log(p),0)/B;
  }
  for(const p of old){const counts=new Map();for(let n=B;n<2*B;n++){const a=predicted(p,n);counts.set(a,(counts.get(a)||0)+1)}sumH+=entropy(counts,B);ck(counts.size===Math.min(B,order(p)),"order support")}
  const logOld=old.reduce((s,p)=>s+Math.log(p),0);
  const clocks=[B,...fresh.map(birth),2*B].sort((a,b)=>a-b),maxGap=Math.max(...clocks.slice(1).map((x,i)=>x-clocks[i]));
  const product=old.reduce((s,p)=>s*BigInt(p),1n);
  if(product>16n**BigInt(maxGap))ck(keys.size===B,"certified full bank injection");
  const flagClocks=[B,...flags.map(birth),2*B].sort((a,b)=>a-b),sparseGap=Math.max(...flagClocks.slice(1).map((x,i)=>x-flagClocks[i]));
  if(!unresolved.length&&sparseGap<=Math.floor(B/4)+1)ck(sparse.size===B,"certified sparse injection");
  rows.push({B,cls,old:old.length,fresh:fresh.length,distinct:keys.size,sparseDistinct:sparse.size,phasePrimes:chosen,flagPrimes:flags,unresolved:unresolved.length,fullMaxGap:maxGap,sparseMaxGap:sparseGap,oldLogProduct:logOld,meanActiveLogWeight:logActive,oldMarginalEntropySum:sumH,rawValidated:2*B-1<=N});
 }
 if(2*B-1<=N){
  const sorted=A.slice(B,2*B).sort(sortF),logs=[];let minGap=null;
  for(let j=1;j<B;j++){const g=sub(sorted[j],sorted[j-1]);ck(g[0]>0n,"distinct exact anchors");if(!minGap||cmp(g,minGap)<0n)minGap=g;logs.push(-logF(g))}
  const span=sub(sorted[B-1],sorted[0]);ck(cmp(span,f(1n,H[B]))<0n,"all anchors inside vanishing aperture");
  ck(cmp(mul(minGap,BigInt(B-1)*H[B]),f(1n))<=0n,"minimum gap pigeonhole");
  const mx=Math.max(...logs),sharp=mx+Math.log10(logs.reduce((s,x)=>s+10**(x-mx),0))+2*Math.log10(Math.PI/2);
  const coarse=logBI(H[B])+2*Math.log10((B-1)*Math.PI/2);
  ck(sharp+1e-9>=coarse,"geometric bound (floating diagnostic)");
  const ys=Y.slice(B,2*B).sort(sortF),yspan=sub(ys[B-1],ys[0]);let absSum=f(0n);
  for(let j=0;j<B;j++)absSum=add(absSum,mul(ys[j],BigInt(2*j-B+1)));
  let shadowTent=null;
  if(cmp(yspan,f(1n,16n))<0n){const score=sub(f(15n),div(mul(absSum,512n),BigInt(B)**2n));ck(cmp(score,sub(f(15n),mul(yspan,256n)))>=0n&&cmp(score,f(15n))<=0n,"exact shadow tent bound");shadowTent=10**logF(score)}
  apertures.push({B,log10H:logBI(H[B]),log10MinimumGap:logF(minGap),log10CoarseQGTLower:coarse,log10SpacingQGTLower:sharp,shadowTent});
 }
}
// Sharp piecewise geodesic equality after removing the common (pi/2)^2 factor.
for(const b of [2,3,8,16,64]){let s=f(0n);for(let j=1;j<b;j++)s=add(s,f(BigInt(b-1)));ck(eq(s,f(BigInt(b-1)**2n)),"equal-spacing geodesic sharpness")}
const receipt={assertions:checks,sourceThrough:N,crtClocks,lateNonzeroShadowForcesViolatingLocalSupport:violations,rows,apertures,note:"Exact rational source, anchors and 3-primary shadows through 511; larger rows use proved prime transport formulas. Entropy/log/QGT numbers are floating illustrations. No normality inference."};
console.log(JSON.stringify(receipt,null,2));