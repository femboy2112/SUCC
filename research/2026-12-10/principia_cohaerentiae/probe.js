"use strict";
function probe(){
 const b=16,BIG=16n;let assertions=0,maxError=0;
 function check(x,msg){if(!x)throw Error(msg);assertions++}
 function near(x,y,msg){let e=Math.abs(x-y);maxError=Math.max(maxError,e);check(e<2e-11,msg)}
 const z=()=>Array(b).fill(0), dot=(a,c)=>a.reduce((s,x,i)=>s+x*c[i],0), norm=a=>dot(a,a);
 function stream(labels,signs=labels.map(()=>1)){
  let B=labels.length, r=z(),losses=[],ss=1, release=[];
  for(let i=1;i<=B;i++){
   const rem=B-i+1, a=Math.sqrt((rem-1)/rem),c=1/Math.sqrt(rem);
   const t=z();t[labels[i-1]]=ss*c*signs[i-1];ss*=a;release.push(c);
   const d=Math.sqrt((i-1)/i),e=1/Math.sqrt(i);
   const l=r.map((x,j)=>-e*x+d*t[j]);r=r.map((x,j)=>d*x+e*t[j]);losses.push(l);
  }
  const want=z();labels.forEach((j,i)=>want[j]+=signs[i]/B);for(let j=0;j<b;j++)near(r[j],want[j],"terminal");
  near(norm(r)+losses.reduce((a,l)=>a+norm(l),0)+ss*ss,1,"norm");
  let rr=r.slice(),source=ss;
  for(let i=B;i>=1;i--){
   const d=Math.sqrt((i-1)/i),e=1/Math.sqrt(i),l=losses[i-1];
   const t=rr.map((x,j)=>e*x+d*l[j]);rr=rr.map((x,j)=>d*x-e*l[j]);
   const rem=B-i+1,a=Math.sqrt((rem-1)/rem),c=release[i-1],tv=t[labels[i-1]]*signs[i-1];
   for(let j=0;j<b;j++)if(j!==labels[i-1])near(t[j],0,"undo digit");
   near(-c*source+a*tv,0,"undo emission vacuum");source=a*source+c*tv;
  }
  near(source,1,"reverse source");near(norm(rr),0,"reverse receiver");
  const sum=r.reduce((a,x)=>a+x,0);
  return norm(r)-sum*sum/b;
 }
 const gcd=(a,c)=>{while(c)[a,c]=[c,a%c];return a<0n?-a:a};
 const lcm=(a,c)=>a/gcd(a,c)*c,mod=(a,m)=>(a%m+m)%m;
 function frac(n,d){const g=gcd(n,d);return [n/g,d/g]}
 function add(a,c){return frac(a[0]*c[1]+c[0]*a[1],a[1]*c[1])}
 function rawStates(N){let x=[0n,1n],H=1n,out=[{k:0n,H}];for(let i=1;i<=N;i++){
   let n=BigInt(i);x=[BIG*x[0],x[1]];
   for(const [a,d] of [[4n,8n*n-7n],[-2n,8n*n-4n],[-1n,8n*n-3n],[-1n,8n*n-2n]])x=add(x,[a,d]);
   x=frac(mod(x[0],x[1]),x[1]);H=lcm(lcm(H,3n),2n*n-1n);out.push({k:H*x[0]/x[1],H});
 }return out}
 function pPair(ks,H){let sum=0n,B=BigInt(ks.length);for(let x of ks)for(let y of ks){let d=mod(x-y,H);if(H-d<d)d=H-d;let a=H-BIG*d;if(a>0n)sum+=a}return frac(BIG*sum-H*B*B,BIG*H*B*B)}
 function grid(ks,H,M){let Q=0n,B=BigInt(ks.length);for(let l=0n;l<M;l++){
  let counts=Array(b).fill(0n);
  for(let k of ks){const j=Number((BIG*k*M+l*H)/(H*M)%BIG);counts[j]++}
  Q+=counts.reduce((a,c)=>a+c*c,0n);
 }return frac(BIG*Q-M*B*B,BIG*M*B*B)}
 function eqBound(ks,H,M){let [p,q]=pPair(ks,H),[r,s]=grid(ks,H,M),d=p*s-r*q;if(d<0n)d=-d;check(d*M<=2n*q*s,"grid TV bound");return [p.toString()+"/"+q.toString(),r.toString()+"/"+s.toString()]}
 const controls={locked:stream(Array(64).fill(0)),uniform:stream(Array.from({length:64},(_,i)=>i%b)),phaseFlippedLock:stream(Array(64).fill(0),Array.from({length:64},(_,i)=>i%2? -1:1))};
 near(controls.locked,15/16,"lock bright");near(controls.uniform,0,"uniform dark");near(controls.phaseFlippedLock,0,"phase false darkness");
 let seed=4139;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
 for(let i=0;i<80;i++){let N=1+rng()%97,labels=Array.from({length:N},()=>rng()%b);stream(labels,labels.map(()=>rng()&16?1:-1));let H=BigInt(1+rng()%317),ks=labels.map(()=>BigInt(rng())%H);for(let M of [1n,3n,7n,31n])eqBound(ks,H,M)}
 const source=rawStates(127),selected=[];
 for(let B of [2,4,8,16,32,64]){let rows=source.slice(B,2*B),H=rows[B-1].H,ks=rows.map(x=>x.k*(H/x.H));let [p,grid31]=eqBound(ks,H,31n);for(let M of [1n,2n,7n,64n])eqBound(ks,H,M);stream(ks.map(k=>Number(BIG*k/H)));selected.push({B,exactP:p,grid31})}
 function lock(B,l){let s=B;for(let d=1;d<B;d++)s+=2*(B-d)*l**d;return (1-1/b)*s/(B*B)}
 const fading=[];
 for(let B of [16,32,64,128,256,512,1024]){let fixed=lock(B,.8),scaled=lock(B,1-1/B);check(fixed<=(1-1/b)*(1+.8)/(B*(1-.8))+1e-14,"fixed coherence bound");check(scaled>=(1-1/b)*Math.exp(-2),"scaled lock bright");fading.push({B,fixed,scaled})}
 return {assertions,maxAbsoluteFloatingError:maxError,controls,selected,fading,scope:"Exact rational source/grid and finite floating rotation/reversal checks; paper proofs carry universal claims. No root suite, Lean, field simulation or hosted CI."}
}
console.log(JSON.stringify(probe(), null, 2));
