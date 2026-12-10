"use strict";
function probe(){
 const ck=(x,m)=>{if(!x)throw Error(m)};
 const abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function f(a,b=1n){a=BigInt(a);b=BigInt(b);ck(b!==0n,"denominator");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]}
 const z=f(0),o=f(1),add=(a,b)=>f(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>f(a[0]*b[0],a[1]*b[1]),div=(a,b)=>f(a[0]*b[1],a[1]*b[0]),sc=(a,k)=>f(a[0]*BigInt(k),a[1]),sq=a=>mul(a,a),sum=a=>a.reduce(add,z),prod=a=>a.reduce(mul,o),cmp=(a,b)=>{let v=a[0]*b[1]-b[0]*a[1];return v===0n?0:v>0n?1:-1},eq=(a,b)=>cmp(a,b)===0,fr=a=>f(mod(a[0],a[1]),a[1]),invf=a=>div(o,a);
 function fact(k){let n=1n;for(let i=2;i<=k;i++)n*=BigInt(i);return n}
 const binom=(n,k)=>fact(n)/(fact(k)*fact(n-k));
 function laplace(j,a){
  const q=[[0,4],[3,-2],[4,-1],[5,-1]];
  const direct=[0,1,2].map(k=>sum(q.flatMap(([s,c])=>Array.from({length:j+1},(_,l)=>{let v=add(a,f(s+8*l)),d=prod(Array(k+1).fill(v));return div(f(BigInt(c)*binom(j,l)*BigInt(l%2?-1:1)*fact(k)),d)}))));
  const beta=[z,z,z];
  for(const [s,c] of q){
   const v=Array.from({length:j+1},(_,l)=>invf(add(a,f(s+8*l))));
   const b=sc(prod(v),8n**BigInt(j)*fact(j)*BigInt(c)),s1=sum(v),s2=sum(v.map(sq));
   beta[0]=add(beta[0],b);beta[1]=add(beta[1],mul(b,s1));beta[2]=add(beta[2],mul(b,add(sq(s1),s2)));
  }
  for(let k=0;k<3;k++)ck(eq(direct[k],beta[k]),"independent beta product vs pole sums");
  return sub(div(direct[2],direct[0]),sq(div(direct[1],direct[0])));
 }
 const C={posteriorMomentIdentities:0,FisherBounds:0,subcriticalFocusingBounds:0,explicitSupercriticalWitnesses:0,sourceSteps:0,phaseIdentities:0,dilationLabels:0,FejerOverlapChecks:0,bandEnergyChecks:0,finiteOrbitSparsity:0};
 for(const j of [0,1,2,4,7,10]){
  const r=j+2,c=f(r*(r-1)),h=f(2*r-1,2),smax=f(8*j+5),weight=f(1,32*r*(r+1));
  for(const y of [h,add(h,f(1,7)),add(h,f(2)),sc(h,2),sc(h,100)]){
   const A=laplace(j,y);C.posteriorMomentIdentities+=3;
   ck(cmp(A,div(f(r),sq(add(y,smax))))>=0&&cmp(A,div(f(r*(r+1)),sq(y)))<=0,"Fisher mixture bounds");C.FisherBounds++;
   let D=sub(sq(y),c),q=div(mul(weight,mul(A,sq(y))),sc(D,2));
   ck(cmp(sc(D,4),sq(add(o,sub(y,h))))>=0,"radius coordinate bound");
   for(const kappa of [f(1,2),f(1),f(3,2)]){
    ck(cmp(mul(mul(q,kappa),sq(add(o,sub(y,h)))),f(7,64))<=0,"Hardy supersolution envelope");C.subcriticalFocusingBounds++;
   }
  }
  const Y=sc(add(add(smax,h),div(c,h)),10),A=laplace(j,Y),D=sub(sq(Y),c);
  const xl=sub(sub(Y,h),div(c,h));ck(cmp(mul(div(mul(A,sq(Y)),sc(D,2)),sq(xl)),f(1,4))>0,"explicit lower stress witness for unnormalized kappa*s=1");C.posteriorMomentIdentities+=3;C.explicitSupercriticalWitnesses++;
 }
 function inv(x,m){if(m===1n)return 0n;let a=m,b=mod(x,m),u=0n,v=1n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}ck(a===1n,"modular unit");return mod(u,m)}
 function phase(q,r){let d=q[1],two=1n,odd=d;while(odd%2n===0n){two*=2n;odd/=2n}
  const r2=mod(r[0]*inv(r[1],two),two);
  const residue=odd*mod(r2*inv(odd,two),two);
  return fr(sc(div(sub(r,f(residue)),f(d)),q[0]));
 }
 function orbit(q){let x=q,k=0;ck(x[0]!==0n,"nonzero orbit");while(abs(x[0])<x[1]){x=sc(x,16);k--}while(abs(x[0])>=16n*x[1]){x=div(x,f(16));k++}return [x,k]}
 const frequencies=[f(1),f(1,2),f(1,3),f(-7,5),f(11,48),f(16,3),f(1,257),f(289,2)],R=[z],G=[z];
 for(let n=1;n<=32;n++){
  let t=BigInt(n),g=sc(sum([f(4,8n*t-7n),f(-2,8n*t-4n),f(-1,8n*t-3n),f(-1,8n*t-2n)]),15),gg=sc(sum([f(4,8n*t-7n),f(-1,8n*t-3n),f(1n-3n*t,(2n*t-1n)*(4n*t-1n))]),15);
  ck(eq(g,gg)&&g[1]%2n===1n,"source");G.push(g);R.push(add(sc(R[n-1],16),g));C.sourceSteps++;
  for(const q of frequencies){
   ck(eq(phase(q,R[n]),fr(add(phase(q,g),phase(sc(q,16),R[n-1])))),"signed moving-frame covariance");C.phaseIdentities++;
   const [x,k]=orbit(q),[y,l]=orbit(div(q,f(16)));ck(eq(x,y)&&l===k-1,"dilation to Fourier shift");C.dilationLabels++;
  }
 }
 ck(!eq(phase(f(1),G[1]),phase(f(1),G[2])),"changing source is not one autonomous step");
 for(const L of [0,1,15,64,255])for(const d of [1,3,30])for(const a of [-17,-3,0,1,9])for(const n of [0,1,2,4]){
  const k=BigInt(a)*16n**BigInt(n);let overlaps=0n;
  for(let m=0;m<=L;m++){const j=BigInt(m)+k;if(j>=0n&&j<=BigInt(L))overlaps++}
  const expected=abs(k)>BigInt(L)?0n:BigInt(L+1)-abs(k);
  ck(overlaps===expected,"Fejer autocorrelation");
  C.FejerOverlapChecks++;
 }
 // Uniform frequency bands, in units pi*hbar/Delta, compare to minimal sum N^2.
 for(let N=1;N<=64;N++){
  let exact=0;for(let j=0;j<N;j++)exact+=2*j+1;
  ck(exact===N*N,"sharp N channel energy");
  for(const shift of [0,1,7]){let sum=0;for(let j=0;j<N;j++)sum+=2*(j+shift)+1;ck(sum>=N*N&&(sum===N*N)===(shift===0),"band assignment")}
  C.bandEnergyChecks++;
 }
 // Finite orbit sparsity on exact translated integer lattices (finite tests only).
 const reps=[f(1),f(-3),f(7,5),f(11,3)];
 for(const M of [1,2,8,16,32,64,128])for(const start of [f(-16),f(-1,3),f(0),f(2,5),f(7),f(100)]){
  let hits=0;
  for(let a=1;a<=M;a++){let x=add(start,f(a));if(x[0]===0n){hits++;continue}const [r,k]=orbit(x);if(reps.some(v=>eq(v,r)))hits++}
  ck(hits<=1+reps.length*(2+Math.floor(Math.log(M)/Math.log(16)+1e-12)),"finite orbit density");C.finiteOrbitSparsity++;
 }
 return {status:"PASS",counts:C,scope:"exact rational posterior, Hardy and signed phase checks; finite Fourier combinatorics. Math.log only finite orbit bound in test. No numerical ODE/scattering simulation or empirical gravitational calibration."};
}
console.log(JSON.stringify(probe(),null,2));
