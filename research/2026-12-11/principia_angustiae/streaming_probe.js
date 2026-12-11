"use strict";
function probe(){
  let exact=0,floating=0;const ok=(b,s)=>{if(!b)throw Error(s);exact++},fo=(b,s)=>{if(!b)throw Error(s);floating++};
  const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
  const F=(n,d=1n)=>{if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return[n/g,d/g]};
  const add=(a,b)=>F(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1],ge=(a,b)=>cmp(a,b)>=0n,eq=(a,b)=>cmp(a,b)===0n,mod=(x,m)=>((x%m)+m)%m;
  const decimal=a=>Number(a[0]*10n**12n/a[1])/1e12;
  function tent(xs){
    const B=BigInt(xs.length),D=xs.reduce((x,y)=>x/gcd(x,y[1])*y[1],16n);
    const a=xs.map(x=>mod(x[0]*(D/x[1]),D));let sum=0n;
    for(const x of a)for(const y of a){let d=abs(x-y);if(d>D-d)d=D-d;const t=D-16n*d;if(t>0n)sum+=t}
    return F(16n*sum-B*B*D,16n*B*B*D);
  }
  function histTent(counts,M){
    const D=16*M,B=counts.reduce((s,x)=>s+x,0n);
    let sum=0n;for(let a=0;a<D;a++)for(let b=0;b<D;b++){
      const d=Math.min(Math.abs(a-b),D-Math.abs(a-b));
      if(d<M)sum+=counts[a]*counts[b]*BigInt(M-d);
    }
    const v=F(16n*sum-B*B*BigInt(M),16n*B*B*BigInt(M));
    // independent translated digit bins: exactly M origins suffice on this lattice.
    let ints=0n;
    for(let t=0;t<M;t++){
      const c=Array(16).fill(0n);
      for(let a=0;a<D;a++)c[Math.floor((a+t)%D/M)]+=counts[a];
      ints+=16n*c.reduce((s,x)=>s+x*x,0n)-B*B;
    }
    ok(eq(v,F(ints,16n*BigInt(M)*B*B)),"hist pair vs origin bins");return v;
  }
  let cases=0;
  function compare(xs,M,mode=0){
    const D=BigInt(16*M),counts=Array(Number(D)).fill(0n);
    const snapped=xs.map((x,i)=>{
      const a=mod(x[0],x[1])*D,q=a/x[1],remainder=a%x[1];
      let z=q;
      if(mode===1&&2n*remainder>=x[1])z=q+1n;
      if(mode===2&&i%2&&remainder!==0n)z=q+1n;
      z=mod(z,D);counts[Number(z)]++;
      const actual=mod(x[0]*D-z*x[1],D*x[1]),dist=actual>D*x[1]-actual?D*x[1]-actual:actual;
      ok(dist<=x[1],"certified snap error");return F(z,D);
    });
    const raw=tent(xs),quant=histTent(counts,M),err=F(2n,BigInt(M));
    ok(eq(quant,tent(snapped)),"hist vs raw snapped pair");
    ok(ge(add(raw,err),quant)&&ge(add(quant,err),raw),"uniform Lipschitz error");
    const clipped=ge(quant,err)?sub(quant,err):F(0n);
    ok(ge(raw,clipped)&&ge(add(clipped,mul(F(2n),err)),raw),"safe defect sandwich");
    cases++;return {raw:decimal(raw),quant:decimal(quant),safe:decimal(clipped)};
  }
  for(const M of [1,2,3,4,7,9,16,25])for(const B of [1,2,5,8,16,33])for(const type of [0,1,2,3])for(const mode of [0,1,2]){
    const xs=Array.from({length:B},(_,i)=>type===0?F(0n):type===1?F(BigInt(i),BigInt(B)):type===2?F(BigInt((17*i+3*i*i)%101),101n):F(BigInt((16*M*i+(i%2?1:-1))),BigInt(16*M*B)));
    compare(xs,M,mode);
  }
  const raw=[F(0n)];
  for(let n=1;n<=511;n++){
    const s=BigInt(8*n-7),r=[F(4n,s),F(-2n,s+3n),F(-1n,s+4n),F(-1n,s+5n)].reduce(add,F(0n));
    const y=add(mul(F(16n),raw[n-1]),r);raw.push(F(mod(y[0],y[1]),y[1]));
  }
  const native=[];
  for(let j=3;j<=8;j++){
    const B=2**j,M=(j+1)**2;
    native.push({B,M,source:compare(raw.slice(B,2*B),M),lock:compare(Array(B).fill(F(0n)),M)});
  }
  // Causal rolling block schedule; dyadic m divides B. Exact for monotone
  // model radii including bounded, sublinear, linear and stepped growth.
  let scheduleCases=0;
  for(let type=0;type<5;type++){
    let prevEnd=0n,prevM=0n;
    for(let j=0;j<=60;j++){
      const B=2n**BigInt(j);
      const r=type===0?1n:type===1?2n**BigInt(Math.floor(j/2)):type===2?B:type===3?3n*B:2n**BigInt(3*Math.floor(j/4));
      let m=1n;while(2n*m<=B&&4n*m*m<=B*r)m*=2n;
      ok(B%m===0n&&m*m<=B*r,"divisibility/gain");
      ok(m>=prevM&&B+m>=prevEnd,"disjoint causal output across shells");
      if(m<B)ok(4n*m*m>B*r,"maximal dyadic block");
      const k=B/m,first=B+m,last=2n*B+m;
      ok(last-first===k*m,"schedule duration");
      ok(r*B>=m*m,"uniform charge");prevM=m;prevEnd=last;scheduleCases++;
    }
  }
  // Discrete weighted Cauchy-Schwarz clock tests.
  let clockCases=0;
  for(let j=1;j<=24;j++)for(let type=0;type<4;type++){
    const weights=Array.from({length:j},(_,i)=>BigInt(type===0?1:type===1?i+1:type===2?2*i+3:1+(i*i)%19));
    const dx=weights.map((_,i)=>F(BigInt(1+(i*7+j)%13),BigInt(1+(i+j)%5)));
    const C=weights.reduce((s,w)=>add(s,F(1n,w)),F(0n)),E=dx.reduce((s,d,i)=>add(s,mul(F(weights[i]),mul(d,d))),F(0n)),D=dx.reduce(add,F(0n));
    ok(ge(mul(E,C),mul(D,D)),"clock Cauchy");clockCases++;
  }
  // Exact analytic per-shell propagator, evaluated in floating point.
  // A triangular angle in log u is piecewise smooth; on each complete
  // shell V=c/u^2, including the return half. q is continuous.
  const geom=[];
  for(const kind of ["summable","lock"]){
    let RbyU=1,slope=1,paid=0;const a=.1,kap=1;
    for(let j=0;j<48;j++){
      const p=kind==="summable"?2**(-j-1):15/16;
      const theta=Math.asin(Math.sqrt(p)),c=kap*a*a*2*theta*theta/Math.log(2)**2;
      const rp=(1+Math.sqrt(1-4*c))/2,rm=1-rp;
      const A=(slope-rm*RbyU)/(rp-rm),B=RbyU-A;
      RbyU=(A*2**rp+B*2**rm)/2;slope=A*rp*2**(rp-1)+B*rm*2**(rm-1);paid+=c*Math.log(2);
      fo(RbyU>0&&slope>0&&slope<=1+1e-12,"positive matched null radius");
      if(kind==="summable")fo(slope>=1-paid-1e-12,"small data estimate");
      if([0,7,15,31,47].includes(j))geom.push({kind,j,RbyU,slope,paid});
    }
  }
  return {exactAssertions:exact,floatingAssertions:floating,finitePrecisionCases:cases,scheduleCases,clockCases,native,geometry:geom,notes:"Exact BigInt rational tests except labeled floating evaluations of analytical piecewise inverse-square ODE propagators. Finite selected shells do not establish decay. No full Einstein PDE simulation."};
}
console.log(JSON.stringify(probe(),null,2));
