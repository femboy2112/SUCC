"use strict";
function schedulingProbe(){
 const g=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n},Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let c=g(a,b);return [a/c,b/c]},add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>{let x=a[0]*b[1]-b[0]*a[1];return x<0n?-1:x>0n?1:0},check=(c,m)=>{if(!c)throw Error(m)},eq=(a,b,m)=>check(cmp(a,b)===0,m),one=Q(1),zero=Q(0);
 let timing=0,delays=0,alias=0,counts=0,merge=0;
 for(const a of [Q(0),Q(1,8),Q(1,2),Q(9,10)])for(const theta of [Q(1,20),Q(1,4),Q(1,3)])for(const t of [Q(8),Q(101),Q(1024)]){
  const D=mul(add(mul(Q(2),a),mul(sub(one,a),theta)),t),S=mul(add(one,a),t),u=div(sub(S,D),sub(one,a)),L=sub(t,u),T=add(u,D);
  eq(sub(T,S),mul(a,u),"outgoing null");eq(sub(S,t),mul(a,t),"ingoing null");eq(L,mul(theta,t),"scale lead");eq(u,mul(sub(one,theta),t),"follower clock");check(cmp(D,S)<=0,"tower after birth");timing+=5;
  for(const overhead of [zero,mul(Q(1,3),mul(sub(one,a),L)),mul(Q(3,2),mul(sub(one,a),L))]){const u2=div(sub(add(S,overhead),D),sub(one,a));eq(sub(t,u2),sub(L,div(overhead,sub(one,a))),"processing budget");delays++;}
 }
 // Coarsening tests for digit-future joint histograms, using exact integer TV.
 const abs=x=>x<0n?-x:x;
 for(const b of [2,3,4,16])for(const D of [17,31,64])for(const seed of [0,1,7]){
  const xs=[];let x=seed%D;for(let n=0;n<40;n++){xs.push(x);x=b*x%D;}
  const eta=(tape,m,L)=>{const C=b**L,tab=new Map();for(let i=0;i<tape.length;i++){let a=Math.floor(b*tape[i]/D),r=i%m,f=Math.floor((b*tape[i]%D)*C/D);const k=r+":"+f;if(!tab.has(k))tab.set(k,Array(b).fill(0));tab.get(k)[a]++}let N=0n;for(const v of tab.values()){let s=v.reduce((x,y)=>x+y,0);for(let a of v)N+=abs(BigInt(b*a-s));}return Q(N,2*b*tape.length);};
  for(const m of [1,2,5]){let last=Q(0);for(let L=0;L<=4;L++){const e=eta(xs,m,L);check(cmp(e,last)>=0,"coarsening monotonic");check(cmp(e,Q(b-1,b))<=0,"TV max");last=e;counts+=2;const ys=xs.slice();for(let i=0;i<3;i++)ys[i]=(ys[i]+1)%D;const e2=eta(ys,m,L);check(cmp([abs(sub(e,e2)[0]),sub(e,e2)[1]],Q(6,40))<=0,"uncertain events budget");merge++;}}
 }
 for(const b of [2,3,4,16])for(const M of [3,5,9]){const p=Array(b).fill(0);p[0]=M;let s=p.reduce((x,y)=>x+Math.abs(b*y-M),0);eq(Q(s,2*b*M),Q(b-1,b),"singleton exact deficit");alias++;}
 return {timing,delays,counts,merge,alias,scope:"Exact rational timing and empirical branch-TV oracle; no physical implementation."};
}
console.log(JSON.stringify(schedulingProbe(),null,2));
