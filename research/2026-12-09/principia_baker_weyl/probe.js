"use strict";
function probe(){
 const ck=(v,m)=>{if(!v)throw Error(m)}, abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function f(a,b=1n){a=BigInt(a);b=BigInt(b);ck(b!==0n,"den");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]}
 const add=(a,b)=>f(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),sc=(a,k)=>f(a[0]*BigInt(k),a[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sum=a=>a.reduce(add,f(0));
 const floor=a=>(a[0]-mod(a[0],a[1]))/a[1],fr=a=>sub(a,f(floor(a)));
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),u=0n,v=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}ck(r===1n,"inverse");return mod(u,m)}
 const res=(a,m)=>mod(a[0]*inv(a[1],m),m);
 function g(n){let t=BigInt(n);return sc(sum([f(4n,8n*t-7n),f(-2n,8n*t-4n),f(-1n,8n*t-3n),f(-1n,8n*t-2n)]),15)}
 function grouped(n){let t=BigInt(n);return sc(sum([f(4n,8n*t-7n),f(-1n,8n*t-3n),f(1n-3n*t,(2n*t-1n)*(4n*t-1n))]),15)}
 function vp(a,p){a=abs(a);ck(a!==0n,"nonzero valuation");let v=0;while(a%p===0n){a/=p;v++}return v}
 const C={birthClocks:0,actualSourceBirths:0,bruteFirstBirths:0,laneMutationControls:0,rawChartTransitions:0,rawChartInversions:0,affineFourCycles:0,orderedAffineProducts:0,finiteNonresonances:0,finiteResonantControls:0};
 const bank=[7n,11n,13n,17n,19n,23n,29n,31n,37n,73n];
 let first=[];
 for(const p of bank)for(let k=1;k<=8;k++){
  const q=p**BigInt(k),t=q%4n===1n?1n:2n,n=(t*q+7n)/8n;
  const candidates=[7n,4n,3n,2n].map(a=>{let z=mod(a*inv(8n,q),q);return z===0n?q:z});
  const min=candidates.reduce((a,b)=>a<b?a:b);
  ck(n===min,"earliest lane congruence");C.birthClocks++;
  const v=g(n);ck(eq(v,grouped(n))&&vp(v[1],p)-vp(v[0],p)>=k,"source valuation at birth");C.actualSourceBirths++;
  if(n<=500n){
    for(let j=1n;j<n;j++)ck(vp(g(j)[1],p)<k,"brute earlier");
    C.bruteFirstBirths++;
  }
  if(t===2n){ck((q+7n)/8n<n,"first-lane scale mutation");C.laneMutationControls++}
  if(p===37n||p===73n){if(k<=4)first.push({p:String(p),depth:k,clock:String(n)})}
 }
 // Direct raw-solenoid chart of unwrapped rational source. Finite residues at
 // 2^(4K) and at odd modulus 105. Retain exact real fractional coordinate.
 const B=16n,odd=105n;
 const m=16n**8n,big=m*B;
 for(const seed of [f(0),f(1,17),f(-3,7),f(11,45)]){
  let R=seed;
  for(let n=1;n<=80;n++){
   const a=g(n),j=floor(R),x=fr(R),z2=mod(res(R,m)-j,m),zo=mod(-j,odd);
   const d=floor(add(sc(x,B),a)),newx=fr(add(sc(x,B),a));
   const znew2=mod(B*z2+res(a,big)-d,big),znewodd=mod(B*zo-d,odd);
   const Rnew=add(sc(R,B),a),jnew=floor(Rnew);
   ck(eq(newx,fr(Rnew))&&znew2===mod(res(Rnew,big)-jnew,big)&&znewodd===mod(-jnew,odd),"full chart");C.rawChartTransitions++;
   let recovered=null;
   const lo=-floor(sub(newx,a)),hi=lo+B;
   for(let dd=lo;dd<hi;dd++)if(mod(dd-(res(a,big)-znew2),B)===0n)recovered=dd;
   ck(recovered===d,"unique carry");ck(eq(f(sub(add(newx,f(d)),a)[0],sub(add(newx,f(d)),a)[1]*B),x),"inverse real");
   ck(mod((znew2-res(a,big)+d)/B,m)===z2&&mod((znewodd+d)*inv(B,odd),odd)===zo,"inverse residue");C.rawChartInversions++;
   // Four-cycle at a test real coordinate: B T_a B^-1 T_a^-1.
   const cycle=sc(add(f(sub(R,a)[0],sub(R,a)[1]*B),a),B);
   ck(eq(sub(cycle,R),sc(a,B-1n)),"affine holonomy");C.affineFourCycles++;
   R=Rnew;
  }
 }
 let R=f(0),A=1n;
 const compose=(P,Q)=>[P[0]*Q[0],add(sc(Q[1],P[0]),P[1])];
 let mat=[1n,f(0)];
 for(let n=1;n<=80;n++){const a=g(n);R=add(sc(R,B),a);A*=B;mat=compose([B,a],mat);ck(mat[0]===A&&eq(mat[1],R),"ordered affine products");C.orderedAffineProducts++}
 // Rational multiplicative witnesses underlying Baker nonresonance,
 // using exact products, not numerical logarithm testing.
 for(let h=-4;h<=4;h++)for(let k=-4;k<=4;k++)for(let m=-8;m<=8;m++){
   let terms=[[7n,2*h],[37n,2*k],[16n,-m]],num=1n,den=1n;
   for(const [p,e] of terms){if(e>=0)num*=p**BigInt(e);else den*=p**BigInt(-e)}
   if(h!==0||k!==0){ck(num!==den,"distinct-prime log nonresonance");C.finiteNonresonances++}
   else if(m===0){ck(num===den,"zero form");C.finiteResonantControls++}
 }
 // Composite fake bank: 49 and 7 give an exact linear dependence.
 ck(49n===7n**2n,"dependent bank");C.finiteResonantControls++;
 return {status:"PASS",counts:C,examples:first,scope:"Exact integer/rational birth and affine/Baker chart tests; no numerical log-form lower-bound certificate, no quantum-baker semiclassical limit, no selected Weyl decay or root gates."}
}
console.log(JSON.stringify(probe(),null,2));
