"use strict";
function probe(){
 let checks=0;const ok=(v,s)=>{if(!v)throw Error(s);checks++};
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const F=(n,d=1n)=>{if(!d)throw Error("denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return[n/g,d/g]};
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>a[0]*b[1]-a[1]*b[0],eq=(a,b)=>cmp(a,b)===0n,ge=(a,b)=>cmp(a,b)>=0n;
 const mod=(a,d)=>((a%d)+d)%d,fr=a=>F(mod(a[0],a[1]),a[1]),sq=a=>mul(a,a),dec=a=>Number(a[0]*10n**12n/a[1])/1e12;
 const G=x=>{const t=fr(x);return add(sub(sq(t),t),F(1n,6n))};
 const P=x=>{const t=fr(x);return add(sub(mul(F(1n,3n),mul(sq(t),t)),mul(F(1n,2n),sq(t))),mul(F(1n,6n),t))};
 const integ=(c,q)=>q[0]===0n?G(c):div(sub(P(add(c,q)),P(c)),q);
 function splitIntegral(c,q){
   if(q[0]===0n)return G(c);const t=[F(0n),F(1n)];
   for(let k=-12;k<=12;k++){const z=div(sub(F(BigInt(k)),c),q);if(cmp(z,F(0n))>0n&&cmp(z,F(1n))<0n)t.push(z)}
   t.sort((a,b)=>cmp(a,b)<0n?-1:cmp(a,b)>0n?1:0);
   let S=F(0n);for(let i=1;i<t.length;i++){
     const l=t[i-1],r=t[i],m=mul(F(1n,2n),add(l,r));
     S=add(S,mul(div(sub(r,l),F(6n)),add(add(G(add(c,mul(q,l))),mul(F(4n),G(add(c,mul(q,m))))),G(add(c,mul(q,r))))));
   }return S;
 }
 for(let n=-3;n<=3;n++)for(let d=1;d<=4;d++)for(let k=-3;k<=3;k++)ok(eq(integ(F(BigInt(n),BigInt(d)),F(BigInt(k),2n)),splitIntegral(F(BigInt(n),BigInt(d)),F(BigInt(k),2n))),"Green integral vs split Simpson");
 let covers=0;
 for(const b of [2,3,4,16])for(const n of [0,1,2,3]){
   const q=b**n,D=7*q,counts=Array(7).fill(0);
   for(let s=0;s<D;s++){const y=(q*s+3*q)%D;ok(y%q===0,"projection grid");counts[y/q]++}
   ok(counts.every(c=>c===q),"cover degree");covers++;
 }
 const raw=[F(0n)];for(let n=1;n<=31;n++){
  const s=BigInt(8*n-7),r=[F(4n,s),F(-2n,s+3n),F(-1n,s+4n),F(-1n,s+5n)].reduce(add,F(0n));
  raw.push(fr(add(mul(F(16n),raw[n-1]),r)));ok(raw[n][1]%2n===1n,"odd denominator");
 }
 function front(B,K,kind){
  const N=BigInt(B),D=16n**BigInt(K),xs=Array.from({length:B},(_,i)=>kind==="native"?raw[B+i]:kind==="lock"?F(0n):F(BigInt((i*17+3*i*i)%97),97n));
  const a=Array.from({length:B},(_,i)=>F(16n**BigInt(B+i),D));
  const E=Math.min(B,Math.max(0,K-B)),L=B-E;
  let total=F(0n),early=F(0n),late=F(0n),cross=F(0n);
  for(let i=0;i<B;i++)for(let j=0;j<B;j++){
    const c=sub(xs[i],xs[j]),v=integ(c,sub(a[i],a[j]));
    total=add(total,v);if(i<E&&j<E)early=add(early,G(c));if(i>=E&&j>=E)late=add(late,v);if(j<E)cross=add(cross,integ(c,a[i]));
  }
  ok(eq(late,F(BigInt(L),6n)),"late orthogonality");
  const resid=div(add(sub(total,mul(F(2n),cross)),early),F(N*N));
  ok(ge(resid,F(0n))&&ge(F(3n*BigInt(L)+4n,9n*N*N),resid),"Hilbert front residual");
  const energy=div(total,F(N*N)),anchor=div(early,F(N*N));
  if(E===0)ok(eq(energy,F(1n,6n*N)),"full late noise");
  if(kind==="lock")ok(eq(anchor,F(BigInt(E)**2n,6n*N*N)),"locked profile");
  return {B,K,E,L,energy:dec(energy),anchor:dec(anchor),residual:dec(resid)};
 }
 const fronts=[];let frontCases=0;
 for(const B of [4,8,16])for(const K of [0,B,B+1,B+Math.floor(B/2),2*B,2*B+2])for(const kind of ["native","lock","mutant"]){
   const v=front(B,K,kind);frontCases++;if(B===16&&kind!=="mutant"&&K>=B)fronts.push({kind,...v});
 }
 let opticsCases=0;
 for(let n=-20;n<=20;n++)for(let d=1;d<=9;d++){
  const t=F(BigInt(n),BigInt(d)),den=add(F(1n),sq(t)),a=div(sub(F(1n),t),den),b=div(add(F(1n),t),den);
  ok(eq(add(sq(a),sq(b)),add(a,b)),"vacuum Ricci");ok(eq(add(sq(sub(a,F(1n,2n))),sq(sub(b,F(1n,2n)))),F(1n,2n)),"optical disk");
  for(const x of [a,b])ok(ge(F(2n),sq(sub(mul(F(2n),x),F(1n)))),"exponent bound");opticsCases++;
 }
 let scheduleCases=0;let prev=0n;const timing=[];
 for(let j=0;j<=60;j++){
  const B=2n**BigInt(j),m=2n**BigInt(Math.floor(j/2)),k=B/m;
  ok(B%m===0n&&m*m<=B,"block gain");ok(B+m>=prev,"disjoint outputs");prev=2n*B+m;
  const lockCharge=F(15n*k,16n*m),iidCharge=F(15n*k,16n*m*m);
  ok(ge(lockCharge,F(15n,16n)),"lock charge");ok(ge(F(2n,m),iidCharge),"noise");
  if([8,16,32,60].includes(j))timing.push({j,B:String(B),m:String(m),blocks:String(k),lockCharge:dec(lockCharge),iidCharge:dec(iidCharge)});scheduleCases++;
 }
 return {exactAssertions:checks,coverCases:covers,frontCases,opticsCases,scheduleCases,fronts,timing,notes:"Exact BigInt rationals/integer combinatorics; decimals truncated. No Einstein PDE simulation or asymptotic selected estimate."};
}
console.log(JSON.stringify(probe(),null,2));
