// node probe.js — standalone ES2020; all assertions exact BigInt.
// Probe only; no universal termination claim.
'use strict';
let checks=0;
function ck(x,m){if(!x)throw Error(m);checks++}
const mod=(a,b)=>(a%b+b)%b;
const T=x=>x%2n===0n?x/2n:(3n*x+1n)/2n;
function v(x,p){if(x===0n)throw Error('zero valuation');let k=0;while(x%p===0n){x/=p;k++}return k}
function word(x,n){let w=[];for(let j=0;j<n;j++){w.push(Number(mod(x,2n)));x=T(x)}return {w,x}}
function poly(w,z){let c=0n,d=1n,s=0;for(const b of w){c=(b?z:1n)*c+BigInt(b)*d;d*=2n;s+=b}return {c,s,d}}
function qcode(w){let q=0n;for(let j=0;j<w.length;j++)q+=BigInt(w[j])*(1n<<BigInt(j));return q}
function centered(w){return (1n<<BigInt(w.length))-1n-2n*qcode(w)}
function V(n){return (4n**BigInt(n)-1n)/3n}
const rows=[];
for(let n=0;n<=12;n++){
 const B=1n<<BigInt(n),seen=new Set();let sumD=0n,sumD2=0n,sumC=0n,sumC2=0n;
 for(let x=0n;x<B;x++){
  const {w,x:y}=word(x,n),p=poly(w,3n),q=qcode(w),d=centered(w);
  ck(p.c+3n**BigInt(p.s)*x===B*y,'actual affine composition');
  ck(poly(w,1n).c===q,'forget 3 evaluation');seen.add(String(q));
  sumD+=d;sumD2+=d*d;sumC+=p.c;sumC2+=p.c*p.c;
  if(n){
   const tail=w.slice(1),b=w[0];
   ck(d===2n*centered(tail)+BigInt(1-2*b),'signed signal peel');
   ck((d+BigInt(2*b-1))/2n===centered(tail),'literal unwrapping');
   for(const z of [0n,1n,3n,4n]){const a=poly(w,z),t=poly(tail,z);ck(a.c===BigInt(b)*z**BigInt(t.s)+2n*t.c,'formal first-bit unwrap')}
   const j=Math.floor(n/2),a=poly(w.slice(0,j),3n),b2=poly(w.slice(j),3n);
   ck(p.c===3n**BigInt(b2.s)*a.c+a.d*b2.c,'concatenation');
  }
 }
 ck(BigInt(seen.size)===B,'classical parity permutation');
 ck(sumD===0n&&sumD2===B*V(n),'centered variance rail');
 ck(4n*sumC===BigInt(n)*B*B,'real mean of convolution');
 ck(4n**BigInt(n+1)*sumC2===(14n*(5n**BigInt(n)-4n**BigInt(n))-3n*BigInt(n)*4n**BigInt(n))*B**3n,'real second moment of convolution');
 rows.push({n,B:String(B),variance:String(V(n)),sumC:String(sumC),sumC2:String(sumC2)});
}
const rail=[];
for(let n=1;n<=128;n++){
 const a=V(n),D=4n**BigInt(n),G=3n**BigInt(n),w=Array.from({length:2*n},(_,j)=>1-j%2);
 ck(3n*a+1n===D&&V(n+1)===4n*a+1n,'inverse Collatz rail');
 ck(v(3n*a+1n,2n)===2*n,'exact accelerated valuation');
 ck(qcode(w)===a&&poly(w,1n).c===a,'cycle journal = variance');
 ck(poly(w,3n).c===D-G&&poly(w,4n).c===BigInt(n)*4n**BigInt(n-1),'two cycle signal realizations');
 ck(word(1n,2*n).x===1n&&qcode(word(1n,2*n).w)===a,'literal trivial cycle');
 ck(v(G,3n)===n&&v(D,2n)===2*n,'local contraction depths');
 for(const t of [0n,1n,2n,17n]){const x=1n+D*t,actual=word(x,2*n);ck(qcode(actual.w)===a&&actual.x===1n+G*t,'alternating suffix fiber')}
 if(n<=8)rail.push({n,variance:String(a),collatzSignal:String(D-G),realizedNumerator:String(D-G),realizedDenominator:String(D)});
}
const cycles=[];
for(let k=1;k<=8;k++){
 const M=3n**BigInt(k),seen=new Set();let a=0n;
 for(let n=0n;n<M;n++){ck(!seen.has(String(a)),'full 3-adic variance orbit');seen.add(String(a));a=mod(4n*a+1n,M)}
 ck(a===0n&&BigInt(seen.size)===M,'exact period 3^k');
 for(let n=1;n<=40;n++)for(let m=0;m<n;m++)ck(v(V(n)-V(m),3n)===v(BigInt(n-m),3n),'LTE isometry');
 cycles.push({k,period:String(M)});
}
const periodic=[];
for(let l=1;l<=7;l++)for(let j=0;j<2**l;j++){
 const w=Array.from({length:l},(_,i)=>(j>>i)&1),a=poly(w,3n),q=qcode(w),d=a.d,g=3n**BigInt(a.s);
 for(const r of [1,2,3,5]){const wr=Array.from({length:r},()=>w).flat(),dr=d**BigInt(r),gr=g**BigInt(r);
  ck(poly(wr,1n).c*(d-1n)===q*(dr-1n),'periodic binary signal');
  ck(poly(wr,3n).c*(d-g)===a.c*(dr-gr),'periodic Collatz signal');
 }
 if(a.c%(d-g)===0n){const x=a.c/(d-g),r=word(x,l);ck(qcode(r.w)===q&&r.x===x,'integer periodic fiber');periodic.push({l,q:String(q),x:String(x)})}
}
let seed=123456789n;function rand(n){seed=(1103515245n*seed+12345n)%2147483648n;return Number(seed%BigInt(n))}
const couplings=[];
for(const n of [1,2,3,4,5,6,7,8,9,10]){
 const b=2**n,B=BigInt(b),id=Array.from({length:b},(_,j)=>j),sh=id.slice();
 for(let i=b-1;i>0;i--){const j=rand(i+1);[sh[i],sh[j]]=[sh[j],sh[i]]}
 for(const [label,p] of [['matched',id],['reflected',id.map(j=>b-1-j)],['cyclic',id.map(j=>(j+1)%b)],['shuffle',sh]]){
  let plus=0n,minus=0n;for(let j=0;j<b;j++){const x=BigInt(j+p[j]-b+1),y=BigInt(j-p[j]);plus+=x*x;minus+=y*y}
  ck(plus+minus===B*V(n),'coupling-independent variance trace');
  if(label==='matched')ck(minus===0n,'perfect pin');
  if(label==='reflected')ck(plus===0n,'reflected pin');
  if(n===8)couplings.push({label,plusNumerator:String(plus),minusNumerator:String(minus),denominator:String(B)});
 }
}
let p=[1n,0n,0n];const mod3=[];
for(let n=1;n<=24;n++){let a=[0n,0n,0n];for(let x=0;x<3;x++){a[2*x%3]+=p[x];a[2]+=p[x]}p=a;
 ck(p[0]===1n&&p[0]+p[1]+p[2]===2n**BigInt(n),'mod3 initial survival');
 ck(3n*p[1]===2n**BigInt(n)-(n%2?2n:1n),'non-Haar limit');
 if(n%4===0)mod3.push({n,counts:p.map(String)});
}
const receipt={assertions:checks,parityDepth:12,railDepth:128,ternaryDepth:8,rows,rail,cycles,periodicIntegerWords:periodic,couplings,mod3,note:'Exact finite BigInt checks. Reference parity ensemble is not a selected positive orbit. No Collatz or pi-normality proof.'};
console.log(JSON.stringify(receipt,null,2));