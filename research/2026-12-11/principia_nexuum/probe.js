// ES2020: node probe.js. Exact source and independent origin/pair checks.
// Numeric entropy/thermal checks are finite illustrations, not interval proofs.
'use strict';
let count=0;
function ck(ok,label){if(!ok)throw Error(label);count++}
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
const lcm=(a,b)=>a/gcd(a,b)*b;
const f=(a,b)=>{const g=gcd(a,b);return [a/g,b/g]};
const add=([a,b],[c,d])=>f(a*d+b*c,b*d);
const mod=(a,b)=>(a%b+b)%b;
const val=([a,b])=>Number(a)/Number(b);
const equal=([a,b],[c,d])=>a*d===c*b;
function tape(N,mut=false){let x=[0n,1n],H=1n,o={};
 for(let n=1n;n<=BigInt(N);n++){
  const r=[[4n,8n*n-7n],[-2n,8n*n-4n],[mut?1n:-1n,8n*n-3n],[-1n,8n*n-2n]].reduce(add);
  x=add([16n*x[0],x[1]],r);x=f(mod(x[0],x[1]),x[1]);H=lcm(lcm(H,3n),2n*n-1n);
  const k=H*x[0]/x[1];ck(k*x[1]<=H*x[0]&&H*x[0]<(k+1n)*x[1],"cofactor floor");o[Number(n)]=[k,H];
 }return o}
function common(c){const D=c.reduce((h,v)=>lcm(h,v[1]),1n);return [D,c.map(([k,h])=>mod(k*(D/h),D))]}
function pair(c){const [D,a]=common(c);let G=0n;for(const u of a)for(const v of a){let d=mod(u-v,D);if(2n*d>D)d=D-d;const z=D-16n*d;if(z>0n)G+=z}
 const n=BigInt(a.length),S=f(16n*G-D*n*n,2n*D*n*n);ck(S[0]>=0n&&2n*S[0]<=15n*S[1],"positive tent bound");return S}
function origin(c){const [D,a]=common(c);const e=[...new Set([0n,D,...a.map(k=>mod(-16n*k,D))])].sort((a,b)=>a<b?-1:a>b?1:0);let v=0n;const n=BigInt(a.length);
 for(let j=1;j<e.length;j++){const h=Array(16).fill(0n);for(const k of a){const d=Number(((32n*k+e[j]+e[j-1])/(2n*D))%16n);h[d]++}const s=h.reduce((s,k)=>s+k*k,0n);v+=(e[j]-e[j-1])*(16n*s-n*n)}
 return f(v,2n*D*n*n)}
const h=p=>p<=0||p>=1?0:-p*Math.log(p)-(1-p)*Math.log1p(-p);
const t=tape(255),tm=tape(31,true);
const clouds=[...[4,8,16,32,64,128].map(B=>["BBP_"+B,Array.from({length:B},(_,i)=>t[B+i])]),["lock",[[0n,1n]]],["grid16",Array.from({length:16},(_,i)=>[BigInt(i),16n])],["false_friend",Array.from({length:8},(_,i)=>[1n,15n*16n**BigInt(i+4)])],["pole_mutant_16",Array.from({length:16},(_,i)=>tm[16+i])]];
let totalP=0,totalS=0,totalF=0;const rows=[];
for(const [name,c] of clouds){
 const s=pair(c);ck(equal(s,origin(c)),"independent origin vs pair");
 const pr=f(s[0],s[0]+s[1]),p=val(pr),S=val(s);ck(17n*pr[0]*s[1]>=2n*s[0]*pr[1],"gap lower bound");ck(p<=15/17+1e-14,"p bound");
 if(name==="lock")ck(equal(s,[15n,2n]),"lock");if(name==="grid16")ck(s[0]===0n,"grid");
 const cases=[];
 for(const lam of [0,.01,.25,.5,.9,1]){
  const a=1-p*lam,d=p*lam,b=p*Math.sqrt(lam*(1-lam));
  const det=a*d-b*b,D=p*(1-p)*lam;
  ck(Math.abs(det-D)<1e-13,"density determinant");
  const lo=2*D/(1+Math.sqrt(Math.max(0,1-4*D)));
  const eigen=(a+d-Math.hypot(a-d,2*b))/2;
  ck(Math.abs(lo-eigen)<1e-12,"independent eigenvalue");
  ck(h(lo)+1e-13>=2*p*lam/17,"entropy lower bound");
  const vac=-Math.log1p(-p*lam);
  ck(vac<=Math.log1p(S)+1e-12&&vac+1e-12>=lam*p,"partial vacuum score");
  if(lam===1){ck(Math.abs(h(lo)-h(p))<1e-12,"orthogonal flag entropy");ck(Math.abs(vac-Math.log1p(S))<1e-12,"curvature vacuum score")}
  cases.push({lambda:lam,entropy:h(lo),recordEnergy:p*lam,vacuumScore:vac});
 }
 if(name.startsWith("BBP")){totalP+=p;totalS+=h(p);totalF+=Math.log1p(S)}
 rows.push({name,exactNorm:s.map(String),S,p,orthogonalEntropy:h(p),vacuumScore:Math.log1p(S),cases});
}
let fac=1n;const D=[0n];for(let n=1;n<=12;n++){fac*=BigInt(n);D.push(fac*fac)}
for(let N=1;N<=12;N++){let sum=[0n,1n];for(let n=1;n<=N;n++)sum=add(sum,f(D[n],BigInt(N)*D[n]));ck(equal(sum,[1n,1n]),"Gamma exact macro normalization")}
let lf=0;const E=[0];for(let n=1;n<=4096;n++){lf+=Math.log(n);E[n]=2*lf}
function thermo(N,beta,alpha){
 const a=Array.from({length:N},(_,i)=>E[i+1]*(1-beta)-beta*alpha*Math.log(i+1)),m=Math.max(...a),w=a.map(x=>Math.exp(x-m)),z=w.reduce((s,x)=>s+x,0),logZ=m+Math.log(z);
 let U=0,S=0;for(let i=0;i<N;i++){const p=w[i]/z,energy=E[i+1]+alpha*Math.log(i+1);U+=p*energy;if(p>0)S+=p*(E[i+1]-Math.log(p))}
 ck(Math.abs(S-beta*U-logZ)<=1e-8*Math.max(1,Math.abs(S)),"independent microentropy vs Gibbs identity");
 return {N,beta,alpha,logZ,U,S}
}
const thermal=[];for(const N of [16,64,256,1024,4096]){for(const [beta,alpha] of [[1.2,0],[1,0],[.8,0],[1,1.5],[1,2.5]])thermal.push(thermo(N,beta,alpha));const q=thermal[thermal.length-4];ck(Math.abs(q.logZ-Math.log(N))<1e-10,"critical partition N")}
let debt=0,entropy=0;const sparse=[];for(let j=3;j<=1e6;j++){const p=1/(j*Math.log(j)**2);debt+=p;entropy+=h(p);if([100,10000,1000000].includes(j))sparse.push({j,debt,entropy})}
ck(debt<1.5&&entropy>sparse[0].entropy,"finite-prefix sparse illustration");
const receipt={assertions:count,rows,totals:{sixShellP:totalP,sixShellEntropy:totalS,sixShellVacuumScore:totalF},thermal,sparse,note:"Exact finite rational controls and floating illustrations; no physical implementation or asymptotic source proof."};
console.log(JSON.stringify(receipt,null,2));