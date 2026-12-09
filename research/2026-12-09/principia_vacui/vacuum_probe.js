"use strict";
function vacuumProbe(){
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a||1n};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]},add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),cmp=(a,b)=>{const x=a[0]*b[1]-b[0]*a[1];return x<0n?-1:x>0n?1:0},eq=(a,b,m)=>assert(cmp(a,b)===0,m),mod=(a,b)=>(a%b+b)%b,assert=(a,m)=>{if(!a)throw Error(m)},sum=a=>a.reduce(add,Q(0)),num=a=>Number(a[0]*1000000000000n/a[1])/1e12,dist=(x,d)=>{x=mod(x,d);return x<d-x?x:d-x};
 function energy(xs,D){const N=BigInt(xs.length);let s=0n;for(const x of xs)for(const y of xs){const r=mod(x-y,D);s+=6n*r*r-6n*r*D+D*D;}return Q(s,6n*D*D*N*N)}
 let cover=0,env=0,dual=0,source=0,root=0,variance=0,fixtures=0,controls=0;const rows=[];
 function test(tape,D,b,name){
  const N=tape.length, B=BigInt(N);
  const masks=[tape.map((_,i)=>i%3===2),tape.map((x,i)=>i%5===0||x*3n<D),tape.map((x,i)=>i%11===0&&x*2n<D)];
  for(let mi=0;mi<masks.length;mi++){let mask=masks[mi];if(!mask.some(Boolean))mask[0]=true;const S=tape.filter((_,i)=>mask[i]),J=energy(S,D),Ns=BigInt(S.length);
   for(const G of [0,1,3,7]){
    let next=N,bad=0;const assign=Array(N).fill(-1),b0=BigInt(b);for(let i=N-1;i>=0;i--){if(mask[i])next=i;if(next<N&&next-i<=G)assign[i]=next-i;else bad++}
    for(const a of [0n,D/7n,D/2n]){let lhs=0n,rhs=Q(bad),p=1n;
     // f(x)=1-2d(x,a/D). F_j(y)=1-2d(y,b^j a/D)/b^j.
     for(const x of tape)lhs+=D-2n*dist(x-a,D);
     for(let j=0;j<=G;j++,p*=b0){let en=0n;for(const y of S)en+=p*D-2n*dist(y-p*a,D);rhs=add(rhs,Q(en,p*D));
      const mu=Q(en,p*D*Ns),haar=Q(2n*p-1n,2n*p),err=sub(mu,haar);
      // |integral F_j d(mu-Haar)|^2 <= (J/2) (2/p)^2.
      assert(cmp(mul(err,err),mul(J,Q(2n,p*p)))<=0,"H1 dual bound");dual++;
     }
     assert(cmp(Q(lhs,D),rhs)<=0,"exact forward cover");cover++;
     for(let i=0;i<N;i++)if(assign[i]>=0){const j=assign[i],p=b0**BigInt(j),y=tape[i+j];assert(y===mod(p*tape[i],D),"transport");assert(cmp(Q(D-2n*dist(tape[i]-a,D),D),Q(p*D-2n*dist(y-p*a,D),p*D))<=0,"pointwise envelope");env++}
    }
    if(name==="BBP"&&N===64&&G===3)rows.push({mask:mi,N,samples:S.length,uncovered:bad/N,sampleJ:num(J),fullJ:num(energy(tape,D))});fixtures++;
   }
  }
 }
 for(const b of [2,3,16])for(const d of [17,31,64])for(const seed of [0,1,7]){const D=BigInt(d),t=[];let x=BigInt(seed)%D;for(let j=0;j<24;j++){t.push(x);x=mod(BigInt(b)*x,D)}test(t,D,b,"grid")}
 const g=n=>[[60,8*n-7],[-30,8*n-4],[-15,8*n-3],[-15,8*n-2]].map(([a,b])=>Q(a,b)).reduce(add,Q(0)),R=[Q(0)];
 for(let n=1;n<=263;n++){R.push(add(mul(Q(16),R[n-1]),g(n)));source++}
 for(const B of [16,32,64]){const a=2*B+1,M=4*B+7,P=16n**BigInt(M-a),D=R[M][1]*P,t=[];let x=mod(R[M][0],D);for(let j=0;j<B;j++){t.push(x);x=mod(256n*x,D)}test(t,D,256,"BBP")}
 // Explicit expectation of the tagged exploration estimator across all coin outcomes.
 // Independent fair coins on deterministic vector data, no random source.
 for(let n=1;n<=9;n++){const xs=Array.from({length:n},(_,i)=>BigInt((i*i+3*i)%11-5)),mean=Q(xs.reduce((a,b)=>a+b,0n),n);let v=Q(0),m=Q(0);
  for(let s=0;s<2**n;s++){let y=0n;for(let j=0;j<n;j++)if(s&(1<<j))y+=xs[j];const z=Q(2n*y,n),err=sub(z,mean);m=add(m,z);v=add(v,mul(err,err))}
  eq(mul(m,Q(1,2**n)),mean,"unbiased");eq(mul(v,Q(1,2**n)),Q(xs.reduce((a,b)=>a+b*b,0n),n*n),"exact variance");variance+=2;
 }
 // Clock-averaging preserving DC; arbitrary scalar rational vector and partitions.
 for(let n of [8,16,32])for(let d of [1,2,4,8]){const x=Array.from({length:n},(_,i)=>Q((i*i+7*i)%19-9)),av=mul(sum(x),Q(1,n)),means=Array.from({length:d},(_,j)=>mul(sum(x.filter((_,i)=>i%d===j)),Q(d,n))),out=x.map((_,i)=>means[i%d]);eq(mul(sum(out),Q(1,n)),av,"preserved root");assert(cmp(mul(sum(out.map(a=>mul(a,a))),Q(1,n)),mul(av,av))>=0,"root floor");root+=2;}
 // Positive density but no tight waiting times: exactly half of clocks in zero segments.
 for(const l of [16,32,64,128]){let miss=0;for(let i=0;i<2*l;i++)if(i<l&&l-i>7)miss++;assert(miss===l-7,"long blind stretch");controls++}
 return {cover,env,dual,source,root,variance,fixtures,controls,rows,scope:"Exact rational coverage/envelope/Green tests, tagged-coin enumeration and root preservation. Decimal display truncated. No asymptotic or source-selected decay test."};
}
console.log(JSON.stringify(vacuumProbe(),null,2));
