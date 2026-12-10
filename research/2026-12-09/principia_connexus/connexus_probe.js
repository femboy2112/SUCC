"use strict";
function connexProbe(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a||1n};
 const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),mod=a=>Q((a[0]%a[1]+a[1])%a[1],a[1]),abs=a=>a[0]<0n?neg(a):a,cmp=(a,b)=>{const t=sub(a,b)[0];return t<0n?-1:t>0n?1:0},assert=(p,m)=>{if(!p)throw Error(m)},eq=(a,b,m)=>assert(cmp(a,b)===0,m),sum=a=>a.reduce(add,Q(0)),str=a=>a.join("/"),fac=k=>{let v=1n;for(let i=2;i<=k;i++)v*=BigInt(i);return v},choose=(n,k)=>fac(n)/(fac(k)*fac(n-k)),pow=(b,k)=>BigInt(b)**BigInt(k),signed=(a)=>{a=mod(a);return cmp(a,Q(1,2))>0?sub(a,Q(1)):a},num=a=>Number(a[0]*1000000000000000n/a[1])/1e15;
 const g=n=>sum([Q(60,8*n-7),Q(-30,8*n-4),Q(-15,8*n-3),Q(-15,8*n-2)]);
 const diff=(f,n,k)=>sum(Array.from({length:k+1},(_,j)=>mul(Q((k-j)%2?-choose(k,j):choose(k,j)),f(n+j))));
 const N=145,R=[Q(0)],D=[1n],alph=[Q(0)];
 for(let n=1;n<=N;n++){const z=g(n);R.push(add(mul(Q(16),R[n-1]),z));D.push(D[n-1]/gcd(D[n-1],z[1])*z[1]);alph.push(div(R[n],Q(pow(16,n))))}
 let loop=0,high=0,tail=0,rigid=0,divis=0,aperture=0,negative=0;
 for(const n of [0,1,2,7,16,32,64,128])for(const h of [1,2,-3,15])for(const s of [Q(0),Q(1,15),Q(1,7),Q(-11,37)]){
  const a=add(alph[n],s),t=add(a,div(g(n+1),Q(pow(16,n+1))));
  const w=sub(mul(Q(BigInt(h)*pow(16,n+1)),t),mul(Q(BigInt(h)*pow(16,n)),a));
  eq(mod(w),mod(mul(Q(h),add(mul(Q(15),add(R[n],mul(Q(pow(16,n)),s))),g(n+1)))),"route phase");
  eq(mod(sub(w,mul(Q(h),sub(R[n+1],R[n])))),mod(mul(Q(BigInt(h)*15n*pow(16,n)),s)),"seed sensitivity");loop+=2;
 }
 for(const n of [1,2,7,16,32,64,128])for(let k=1;k<=6;k++){
  const a=diff(i=>R[i],n,k),b=diff(i=>sub(R[i+1],R[i]),n,k-1);eq(a,b,"higher loop");high++;
  // finite positive geometric tail; sum binomial differences via lane moments independently.
  const J=8,tailN=i=>sum(Array.from({length:J},(_,j)=>div(g(i+j+1),Q(pow(16,j+1))))),a2=diff(tailN,n,k),b2=sum(Array.from({length:J},(_,j)=>div(diff(g,n+j+1,k),Q(pow(16,j+1)))));eq(a2,b2,"finite tail sum");assert(cmp(mul(Q(k%2?-1:1),a2),Q(0))>0,"tail sign");const bound=Q(15n*fac(k+1),8n*pow(n,k+2));assert(cmp(abs(a2),bound)<=0,"tail bound");tail+=3;
 }
 for(let k=1;k<=4;k++){const L=pow(15,k-1);for(let d=1;d<=3;d++){// modular exponent avoids massive integers
  const m=pow(15,k);let a=16n%m,t=BigInt(d)*L,v=1n;while(t){if(t&1n)v=v*a%m;a=a*a%m;t>>=1n}assert(v===1n,"lifting bank divisibility");divis++;
 }}
 for(const n of [0,3,7])for(const L of [1,2,5,8])for(const j of [0,1,7,14])for(const eps of [Q(1,20),Q(-1,40)]){
  const theta=div(eps,Q(pow(16,L))),s=div(add(Q(j),theta),Q(15n*pow(16,n)));
  for(let t=0;t<=L;t++){const observed=signed(mul(Q(15n*pow(16,n+t)),s));eq(observed,mul(Q(pow(16,t)),theta),"no wrap rigidity");const difference=signed(sub(mul(Q(pow(16,n+t)),s),Q(j,15)));eq(difference,div(observed,Q(15)),"align rotation");rigid+=2;}
 }
 // Test exact native aperture pair bound from TS-01 at several shell sizes.
 const membership=(a,j)=>mul(a,Q(pow(16,j)*D[j]))[1]===1n;
 const cosets=(B,j)=>{const C=new Map();for(let n=B+1;n<=2*B;n++){const key=str(mod(mul(alph[n],Q(pow(16,j)*D[j]))));if(!C.has(key))C.set(key,[]);C.get(key).push(n)}return [...C.values()]};
 const diagnostics=[];
 for(const B of [8,16,32,64]){const aBound=2*Math.max(1,Math.ceil(Math.log(B)/Math.log(16)))-1;
  const phases=Array.from({length:B},(_,i)=>num(mod(sub(R[B+i+2],R[B+i+1]))));
  const lockSeed=neg(alph[2*B+1]),locked=Array.from({length:B},(_,i)=>{const n=B+i+1;return num(mod(add(sub(R[n+1],R[n]),mul(Q(15n*pow(16,n)),lockSeed))))});
  const mean=(p,d=1)=>{let x=0,y=0;for(const t of p){x+=Math.cos(2*Math.PI*d*t);y+=Math.sin(2*Math.PI*d*t)}return Math.hypot(x,y)/p.length};
  const qsqrt=.5,M=12;
  const negFinite=p=>{let v=0;for(let d=1;d<M;d++)v+=qsqrt**d*(1-qsqrt**(2*(M-d)))/(1-qsqrt**(2*M))*mean(p,d);return v};
  const rows=[];for(const j of [B, B+Math.floor(B/2),2*B]){const C=cosets(B,j),early=Math.max(0,j-B),bad=C.reduce((a,c)=>a+c.slice(1).filter(n=>n>j).length,0);assert(bad<=aBound,"late collision bound");let pair=0,earlyPair=0;for(const c of C){for(const n of c)for(const m of c){assert(membership(sub(alph[n],alph[m]),j),"native coset");const f=Math.sin(Math.PI*(phases[n-B-1]-phases[m-B-1]))**2;pair+=f/(B*B);if(n<=j&&m<=j)earlyPair+=f/(B*B);aperture++}}assert(pair-earlyPair<=2*aBound/B+1e-12,"pair bridge bound");if(j===2*B)assert(Math.abs(pair-(1-mean(phases)**2)/2)<1e-10,"pair concurrence mean");rows.push({j,early,bad,pair});}
  diagnostics.push({B,actual_loop_abs:mean(phases),lock_loop_abs:mean(locked),actual_TFD_neg_M12:negFinite(phases),lock_TFD_neg_M12:negFinite(locked),bridge:rows});
 }
 // Exact rational TFD partial-transpose blocks for quarter-turn controls, q=1/4, M=8.
 const roots=[[1,0],[0,1],[-1,0],[0,-1]];
 for(const ps of [[0],[0,2],[0,1,2,3],[0,0,1,3]]){const M=8,q0=Q(1,4),norm=div(sub(Q(1),q0),sub(Q(1),Q(1,pow(4,M))));let trace=Q(0),direct=Q(0),group=Q(0);const moment=d=>{let a=0,b=0;for(const p of ps){const [x,y]=roots[((d*p)%4+4)%4];a+=x;b+=y}assert(a===0||b===0,"axis fixture");return Q(Math.abs(a)+Math.abs(b),ps.length)};
  for(let m=0;m<M;m++){trace=add(trace,mul(norm,Q(1,pow(4,m))));for(let n=m+1;n<M;n++){const v=mul(mul(norm,Q(1,pow(2,m+n))),moment(n-m));direct=add(direct,v);negative++}}
  eq(trace,Q(1),"normalized marginal");for(let d=1;d<M;d++)group=add(group,mul(mul(Q(1,pow(2,d)),div(sub(Q(1),Q(1,pow(4,M-d))),sub(Q(1),Q(1,pow(4,M))))),moment(d)));eq(direct,group,"TFD negativity grouping");negative+=2;
 }
 return {exact:{loop,high,tail,rigid,divis,aperture,negative},diagnostics,scope:"Exact rational and integer checks; actual phase, pair concurrence and TFD numerical diagnostics use rounded phases and ordinary floating trigonometry. The proof, not these finite observations, establishes equivalences."};
}
console.log(JSON.stringify(connexProbe(),null,2));
