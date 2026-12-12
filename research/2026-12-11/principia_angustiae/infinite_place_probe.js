"use strict";
function probe(){
  let checks=0;const ok=(x,msg)=>{if(!x)throw Error(msg);checks++};
  const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
  const F=(n,d=1n)=>{if(d===0n)throw Error("zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return[n/g,d/g]};
  const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]*b[1]===b[0]*a[1],ge=(a,b)=>a[0]*b[1]>=b[0]*a[1],mod=(x,m)=>((x%m)+m)%m;
  const decimal=a=>Number(a[0]*10n**10n/a[1])/1e10;
  function partition(B,r){
    let m=1;while(m<B&&BigInt(m+1)**2n*r[1]<=BigInt(B)*r[0])m++;
    const k=Math.ceil(B/m),l=Math.floor(B/k),extra=B%k;
    const sizes=Array.from({length:k},(_,i)=>l+Number(i<extra));
    ok(sizes.reduce((s,x)=>s+x,0)===B&&Math.max(...sizes)<=m&&Math.min(...sizes)>0,"partition coverage");
    ok(BigInt(m)**2n*r[1]<=BigInt(B)*r[0],"compliance cap");
    ok(ge(mul(r,F(BigInt(B),BigInt(m)**2n)),F(1n)),"uniform gain");
    if(m>=4)ok(4*Math.min(...sizes)>=m,"balanced partition floor");
    return {m,sizes};
  }
  function tent(xs){
    const B=BigInt(xs.length),D=xs.reduce((x,y)=>x/gcd(x,y[1])*y[1],16n);
    const a=xs.map(x=>mod(x[0]*(D/x[1]),D));
    let s=0n;for(const x of a)for(const y of a){let d=abs(x-y);if(d>D-d)d=D-d;const t=D-16n*d;if(t>0n)s+=t}
    return F(16n*s-B*B*D,16n*B*B*D);
  }
  function histogram(xs,D){
    const B=BigInt(xs.length),step=D/16n;
    const a=xs.map(x=>mod(x[0]*(D/x[1]),D));
    let s=0n;for(let j=0n;j<D;j++){const c=Array(16).fill(0n);for(const x of a)c[Number(mod(x+j,D)/step)]++;s+=16n*c.reduce((s,x)=>s+x*x,0n)-B*B}
    return F(s,16n*D*B*B);
  }
  let cases=0;
  function check(xs,r,grid){
    const B=xs.length,{m,sizes}=partition(B,r);
    const full=tent(xs);if(grid)ok(eq(full,histogram(xs,64n)),"pair vs independent discrete origin quadrature");
    let off=0,weighted=F(0n),cost=F(0n);
    for(const len of sizes){
      const p=tent(xs.slice(off,off+len));off+=len;
      if(grid)ok(eq(p,histogram(xs.slice(off-len,off),64n)),"subblock quadrature");
      ok(ge(p,F(0n)),"positive defect");
      weighted=add(weighted,mul(p,F(BigInt(len),BigInt(B))));
      cost=add(cost,mul(r,mul(p,F(1n,BigInt(len)))));
    }
    ok(ge(weighted,full),"convexity");
    ok(ge(cost,weighted)&&ge(cost,full),"weighted focusing charge");
    cases++;return {m,blocks:sizes.length,p:decimal(full),cost:decimal(cost)};
  }
  for(const B of [1,2,3,5,8,13,16,31,32,64,128]){
    for(const r of [F(1n),F(3n,2n),F(3n),F(BigInt(B)),F(3n*BigInt(B))]){
      for(const type of [0,1,2,3]){
        const xs=Array.from({length:B},(_,i)=>F(BigInt(type===0?0:type===1?i%64:type===2?(i*17+i*i*3)%64:(i%5===0?i%64:0)),64n));
        check(xs,r,true);
      }
    }
  }
  // Actual selected BBP shell, exact rational arithmetic, no digit oracle.
  const raw=[F(0n)];
  for(let n=1;n<=255;n++){
    const s=BigInt(8*n-7),r=[F(4n,s),F(-2n,s+3n),F(-1n,s+4n),F(-1n,s+5n)].reduce(add,F(0n));
    const y=add(mul(F(16n),raw[n-1]),r);raw.push(F(mod(y[0],y[1]),y[1]));
  }
  const native=[];
  for(const B of [8,16,32,64,128]){
    const r=F(BigInt(Math.floor(Math.sqrt(B))));
    native.push({B,r:Number(r[0]),native:check(raw.slice(B,2*B),r,false),lock:check(Array(B).fill(F(0n)),r,false)});
  }
  // IID expected normalized lower-charge benchmark exactly from diagonal terms.
  const benchmarks=[];
  for(let j=2;j<=32;j++){
    const B=2**j;
    // Avoid allocating large blocks; use integer square-root and balanced lengths analytically.
    for(const r of [1n,BigInt(2**Math.floor(j/2)),BigInt(B),3n*BigInt(B)]){
      const x=BigInt(B)*r;
      let l=0n,h=BigInt(B)+1n;while(h-l>1n){const mid=(l+h)/2n;if(mid*mid<=x)l=mid;else h=mid}
      const m=l,k=(BigInt(B)+m-1n)/m,a=BigInt(B)/k,t=BigInt(B)%k;
      const expectation=mul(F(15n*r,16n),add(F(k-t,a*a),F(t,(a+1n)**2n)));
      ok(ge(F(256n,m),expectation),"summable balanced IID envelope");
      if(j===8||j===16||j===24||j===32)benchmarks.push({B,r:String(r),m:String(m),expectedLowerCharge:decimal(expectation)});
    }
  }
  // Cylinder restrictions and fixed-normalization Cuntz norm test.
  let cylinderCases=0;
  for(const b of [2,3,4,16]){
    const weights=Array.from({length:b},()=>F(1n,BigInt(b)));
    const biased=weights.map((_,i)=>F(BigInt(i+1),BigInt(b*(b+1)/2)));
    for(const probs of [weights,biased]){
      const words=[[]];for(let k=0;k<Math.min(3,Math.ceil(6/Math.log2(b)));k++){const previous=words.filter(w=>w.length===k);for(const w of previous)for(let a=0;a<b;a++)words.push([...w,a])}
      const p=w=>w.reduce((s,a)=>mul(s,probs[a]),F(1n));
      let all=true;
      for(const w of words)for(let a=0;a<b;a++){
        const base=p(w),lhs=mul(F(BigInt(b)),p([a,...w]));
        const same=eq(lhs,base);
        ok(same===eq(mul(F(BigInt(b)),probs[a]),F(1n)),"Cuntz calibration");
        all&&=same;cylinderCases++;
      }
      ok(all===(probs===weights),"uniform vs biased branch law");
    }
  }
  // Exact positive block capital on biased controls (integer exponent, rational gain).
  const gains=[];
  for(const [M,hit,total,sign] of [[16,4,16,1],[16,0,16,-1],[4,3,8,1],[4,0,8,-1]]){
    const eps=F(BigInt(sign),8n),g1=add(F(1n),eps),g0=add(F(1n),mul(eps,F(-1n,BigInt(M-1))));
    const pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n));
    ok(eq(add(g1,mul(F(BigInt(M-1)),g0)),F(BigInt(M))),"fair block bets");
    const gain=mul(pow(g1,hit),pow(g0,total-hit));ok(ge(gain,F(1n))&&!eq(gain,F(1n)),"positive capital");
    gains.push({M,hit,total,sign,gain:decimal(gain)});
  }
  return {checks,cases,cylinderCases,native,benchmarks,gains,notes:"All assertions exact BigInt rational arithmetic; displayed decimals truncated. IID expectations are analytic finite calculations, not a Monte Carlo simulation or a reacting geometry."};
}
console.log(JSON.stringify(probe(),null,2));
