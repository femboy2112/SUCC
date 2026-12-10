"use strict";
function bandProbe(){
 const abs=a=>a<0n?-a:a,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a||1n},Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]},add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),cmp=(a,b)=>{const z=a[0]*b[1]-b[0]*a[1];return z<0n?-1:z>0n?1:0},eq=(a,b,m)=>assert(cmp(a,b)===0,m),mod=(a,b)=>(a%b+b)%b,assert=(x,m)=>{if(!x)throw Error(m)},num=a=>Number(a[0]*1000000000000n/a[1])/1e12,aq=a=>[abs(a[0]),a[1]];
 const pow=n=>16n**BigInt(n),inv=(a,m)=>{if(m===1n)return 0n;let b=m,x=1n,y=0n;a=mod(a,m);while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}assert(a===1n,"inverse");return mod(x,m)};
 let split=0,tel=0,br=0,proj=0,transport=0,step=0,counts=0,charge=0;const rows=[];
 const ms=[1,2,3,5,8],W0=14400n,weights=ms.map(m=>W0/BigInt(m*m)),W=weights.reduce((a,b)=>a+b,0n);
 const k=Array.from({length:121},(_,l)=>ms.reduce((s,m,i)=>s+(l%m===0?weights[i]:0n),0n));
 function green(x,D){x=mod(x,D);return 6n*x*x-6n*x*D+D*D;}
 function energies(xs,D,b=16){
  let full=0n,future=0n;const l=BigInt(xs.length),B=BigInt(b);
  for(let i=0;i<xs.length;i++)for(let j=0;j<xs.length;j++){
   const d=xs[i]-xs[j],w=k[Math.abs(i-j)];full+=w*green(d,D);future+=w*green(B*d,D);
  }
  const den=6n*D*D*l*l*W;
  const p=Q(B*B*full-future,B*B*den),f=Q(full,den),g=Q(future,den);
  assert(cmp(p,Q(0))>=0,"positive primitive");eq(f,add(p,mul(Q(1,b*b),g)),"energy split");split++;
  return {full:f,primitive:p,future:g};
 }
 function signedNorm(at,D,den){
  let z=0n;for(const a of at)for(const b of at)z+=a.w*b.w*k[Math.abs(a.n-b.n)]*green(a.x-b.x,D);return Q(z,6n*D*D*den*den*W);
 }
 for(const b of [2,3,4,16])for(const D0 of [17,32,45])for(const seed of [0,1,7]){
  const D=BigInt(D0),B=BigInt(b),xs=[BigInt(seed)%D];for(let i=1;i<=12;i++)xs.push(mod(B*xs[i-1],D));
  const x=xs.slice(0,5),r=energies(x,D,b),at=[];
  for(let j=0;j<x.length;j++){at.push({n:j,x:x[j]*B,w:B});for(let a=0;a<b;a++)at.push({n:j,x:mod(B*x[j],D)+BigInt(a)*D,w:-1n});}
  eq(signedNorm(at,D*B,BigInt(x.length)*B),r.primitive,"actual signed inverse defect");proj++;
  for(let L=1;L<=5;L++){
   let s=Q(0);for(let j=0;j<L;j++)s=add(s,mul(Q(1,BigInt(b)**BigInt(2*j)),energies(xs.slice(j,j+5),D,b).primitive));
   s=add(s,mul(Q(1,BigInt(b)**BigInt(2*L)),energies(xs.slice(L,L+5),D,b).full));
   eq(s,r.full,"orthogonal relay telescoping");tel++;
  }
 }
 const g=n=>[[60,8*n-7],[-30,8*n-4],[-15,8*n-3],[-15,8*n-2]].map(([a,b])=>Q(a,b)).reduce(add,Q(0));const R=[Q(0)];
 for(let n=1;n<=133;n++){R.push(add(mul(Q(16),R[n-1]),g(n)));step++;}
 for(const B of [16,32,64]){
  const N=2*B+1,[A,q]=R[N];let E=q;for(let p of [3n,5n])while(E%p===0n)E/=p;const C=q/E,c=mod(A*inv(E,C),C),u=mod(A*inv(C,E),E),z=(A-c*E-u*C)/q,S=pow(B),w=mod(z+c*inv(C,S),S),want=mod(c*inv(C,S),S),s=Q(mod(want-w,S),pow(N));
  for(const [name,seed]of [["literal",Q(0)],["lock",s]]){
   const M=2*B+5,rm=add(R[M],mul(Q(pow(M)),seed)),D=rm[1]*pow(M-(B+1)),tape=[];let x=mod(rm[0],D);for(let j=0;j<B+4;j++){tape.push(x);x=mod(x*16n,D);}
   const r=energies(tape.slice(0,B),D);let z=Q(0);for(let j=0;j<3;j++)z=add(z,mul(Q(1,pow(2*j)),energies(tape.slice(j,j+B),D).primitive));z=add(z,mul(Q(1,pow(6)),energies(tape.slice(3,3+B),D).full));eq(z,r.full,"selected relay");tel++;
   const M0=2*B+2,rm0=add(R[M0],mul(Q(pow(M0)),seed)),D0=rm0[1]*pow(M0-(B+1));let y=mod(rm0[0],D0);const xs=[];for(let i=0;i<B;i++){xs.push(y);y=mod(y*16n,D0);}
   const old=energies(xs,D0),tau=Q(15,(8*M0+1)*(8*M0+2)),budget=mul(Q(32,15*B*16*16),tau);
   assert(cmp(aq(sub(old.full,r.full)),budget)<=0,"paid Green transport");assert(cmp(aq(sub(old.primitive,r.primitive)),mul(Q(17,16),budget))<=0,"paid primitive transport");transport+=2;
   for(const L of [0,1,2,3]){const qL=pow(L),m=3,cells=new Map();for(let i=0;i<B;i++){const a=Number(16n*tape[i]/D),c=mod(16n*tape[i],D)*qL/D,key=`${(B+1+i)%m}:${c}`;if(!cells.has(key))cells.set(key,Array(16).fill(0));cells.get(key)[a]++;counts++;}
    let tv=0n;for(const cell of cells.values()){const total=cell.reduce((a,b)=>a+b,0);for(const n of cell)tv+=abs(16n*BigInt(n)-BigInt(total));}
    assert(tv<=30n*BigInt(B),"finite conditional deficit upper");charge++;rows.push({B,case:name,L,bandEnergy:num(r.full),primitive:num(r.primitive),coarseTV:num(Q(tv,32*B))});
   }
  }
 }
 for(const b of [2,3,4,16])for(const L of [0,1,2]){const n=b**(L+1),cells=b**L,counts=Array(cells).fill(0).map(()=>Array(b).fill(0));for(let j=0;j<n;j++)counts[j%cells][Math.floor(j/cells)]++;
 assert(counts.every(c=>c.every(x=>x===1)),"uniform branch");br++;const lock=Array(b).fill(0);lock[0]=n;assert(lock.reduce((s,x)=>s+Math.abs(b*x-n),0)===2*n*(b-1),"locked branch");br++;
 }
 return {split,tel,br,proj,transport,step,counts,charge,rows,scope:"Exact integer pair numerators with common denominators, finite divisor-weight kernel and exact coarsened counts. Decimal display only; no asymptotic or RH test."};
}
console.log(JSON.stringify(bandProbe(),null,2));
