"use strict";
function mirrorSwap(){
 const ck=(p,m)=>{if(!p)throw Error(m)},gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],neg=a=>[-a[0],a[1]];
 const fs=[1n];for(let i=1;i<=64;i++)fs.push(BigInt(i)*fs[i-1]);
 let contraction=0,anti=0,swaps=0,channels=0,gammaDepths=0,noMessage=0;
 for(let N of [8,16,24,32]){
  const maps=[n=>n+1,n=>2*n,n=>3*n,n=>5*n];
  for(let f of maps){
   let left=Array.from({length:N},()=>Array.from({length:N},()=>Q(0))),right=left.map(r=>r.slice());
   for(let n=1;n<=N;n++)if(f(n)<=N){let m=f(n);
    left[m-1][n-1]=add(left[m-1][n-1],Q(1n,fs[n]));
    right[m-1][n-1]=add(right[m-1][n-1],mul(Q(1n,fs[m]),Q(fs[m],fs[n])));
   }
   for(let i=0;i<N;i++)for(let j=0;j<N;j++){ck(eq(left[i][j],right[i][j]),"factorial EPR coefficient");contraction++}
   for(let g of maps)for(let n=1;n<=N;n++){let a=g(n),b=f(a);if(a>N||b>N)continue;
    ck(eq(mul(Q(fs[b],fs[a]),Q(fs[a],fs[n])),Q(fs[b],fs[n])),"opposite composition");anti++;
   }
  }
 }
 // Explicit contraction of four Bell basis inputs over the two measured middle bits.
 for(let e1 of [0,1])for(let e2 of [0,1])for(let x of [0,1])for(let z of [0,1]){
  let raw=[0,0,0,0],correct=[0,0,0,0];
  for(let A of [0,1])for(let B of [0,1])for(let C of [0,1])for(let D of [0,1]){
   if(A!==B||C!==D||C!==(B^x))continue;
   raw[2*A+D]+=(-1)**(e1*A+e2*C+z*B);
  }
  for(let A of [0,1])for(let D of [0,1])correct[2*A+(D^x)]+=raw[2*A+D]*(-1)**(z*(D^x));
  ck(raw.reduce((s,x)=>s+x*x,0)===2,"uniform Bell outcome");
  ck(correct[1]===0&&correct[2]===0&&correct[0]**2===1&&correct[3]===correct[0]*(-1)**(e1^e2),"swap parity");
  swaps++;
 }
 for(let p of [2,3,5,7,11])for(let d=1;d<=8;d++){
  const C=Q(1n,2n**BigInt(d)),a=mul(Q(1,2),add(Q(1),C)),b=mul(Q(1,2),add(Q(1),neg(C)));
  let state=[Q(1),Q(0)];
  for(let i=0;i<p;i++)state=[add(mul(state[0],a),mul(state[1],b)),add(mul(state[0],b),mul(state[1],a))];
  ck(eq(add(state[0],neg(state[1])),Q(1n,2n**BigInt(p*d))),"exact Gamma depth composition");gammaDepths++;
  ck(eq(add(state[0],state[1]),Q(1)),"channel normalization");channels++;
 }
 // Without Bell outcome/correction, partial trace of middle sites gives I/4 for all Bell phase bits.
 for(let e1 of [0,1])for(let e2 of [0,1]){
  let outer=Array.from({length:4},()=>Array(4).fill(0));
  for(let A of [0,1])for(let D of [0,1])for(let A2 of [0,1])for(let D2 of [0,1])if(A===A2&&D===D2)outer[2*A+D][2*A2+D2]+=(-1)**(e1*(A+A2)+e2*(D+D2));
  ck(outer.every((r,i)=>r.every((v,j)=>v===(i===j?1:0))),"no-message marginal");noMessage++;
 }
 return {scope:"Exact integer/rational finite Gamma-Schmidt contractions and Bell-outcome swapping; no actual quantum hardware or continuum certification",contraction,anti,swaps,gammaDepths,channels,noMessage};
}
console.log(JSON.stringify(mirrorSwap(),null,2));
