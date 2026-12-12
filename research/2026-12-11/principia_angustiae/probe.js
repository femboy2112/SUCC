"use strict";
function probe(){
  let checks=0; const ok=(x,msg)=>{if(!x)throw Error(msg);checks++};
  const abs=x=>x<0n?-x:x; const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
  const F=(n,d=1n)=>{if(d===0n)throw Error("zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
  const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]), eq=(a,b)=>a[0]*b[1]===b[0]*a[1], ge=(a,b)=>a[0]*b[1]>=b[0]*a[1];
  const mod=(x,m)=>((x%m)+m)%m;const lcm=(a,b)=>a/gcd(a,b)*b;
  const decimal=(a)=>{const k=10n**12n;return Number(a[0]*k/a[1])/1e12};
  // Exact unnormalized isometry with Schmidt weights 1,...,1. Inner products divided by r.
  let channelCases=0;
  for(const d of [1,2,3,4,7,16])for(const r of [1,2,3,5]){
    const entry=(i,x,e)=>Number(x===i*r+e);
    for(let i=0;i<d;i++)for(let j=0;j<d;j++){
      let dot=0;for(let x=0;x<d*r;x++)for(let e=0;e<r;e++)dot+=entry(i,x,e)*entry(j,x,e);
      ok(dot===(i===j?r:0),"isometry");
      for(let a=0;a<r;a++)for(let b=0;b<r;b++){
        let z=0;for(let x=0;x<d*r;x++)z+=entry(i,x,a)*entry(j,x,b);
        ok(z===Number(i===j&&a===b),"constant complementary channel");
      }
      for(let a=0;a<d;a++)for(let b=0;b<d;b++){
        let z=0;for(let q=0;q<r;q++)for(let e=0;e<r;e++)z+=entry(i,a*r+q,e)*entry(j,b*r+q,e);
        ok(z===r*Number(a===i&&b===j),"receiver decoder");
      }
    }
    channelCases++;
  }
  // Mutation: copying basis labels leaks the diagonal and dephases off-diagonal.
  const copy=(i,x,e)=>Number(i===x&&i===e);let leaked=0,lost=0;
  for(let x=0;x<2;x++)leaked+=copy(0,x,0)**2-copy(1,x,0)**2;
  for(let e=0;e<2;e++)lost+=copy(0,0,e)*copy(1,1,e);
  ok(leaked===1&&lost===0,"copy mutation");
  // Independent exact finite compliance inequalities and saturation.
  let complianceCases=0;
  for(const c of [[1n,1n],[1n,2n,3n],[3n,5n,7n],[2n,7n,19n,31n]]){
    const A=c.reduce((x,y)=>x+y,0n);
    for(let seed=-20;seed<=20;seed++){
      const ds=c.map((_,i)=>BigInt((seed*(i+2)+i*i)%13-6));
      const D=ds.reduce((x,y)=>x+y,0n);
      const energy=ds.reduce((x,y,i)=>add(x,F(y*y,c[i])),F(0n));
      ok(ge(energy,F(D*D,A)),"weighted Cauchy");
      const optimal=c.map(x=>F(D*x,A));
      const optE=optimal.reduce((x,y,i)=>add(x,mul(mul(y,y),F(1n,c[i]))),F(0n));
      ok(eq(optE,F(D*D,A)),"sharp optimizer");
      complianceCases++;
    }
    for(let k=1;k<c.length;k++){
      const a=c.slice(0,k).reduce((x,y)=>x+y,0n),b=A-a;
      ok(ge(add(F(1n,a),F(1n,b)),F(4n,A)),"reset cost");
    }
  }
  // Authentic original-zero source; independent positive split.
  const raw=[F(0n)]; for(let n=1;n<=511;n++){
    const s=BigInt(8*n-7);
    const r=[F(4n,s),F(-2n,s+3n),F(-1n,s+4n),F(-1n,s+5n)].reduce(add,F(0n));
    const r2=[F(6n,s*(s+3n)),F(4n,s*(s+4n)),F(5n,s*(s+5n))].reduce(add,F(0n));
    ok(eq(r,r2),"source split");
    const y=add(mul(F(16n),raw[n-1]),r);raw.push(F(mod(y[0],y[1]),y[1]));
  }
  // Pair tent vs independent integration of origin-bin histograms.
  function defect(xs){
    const B=BigInt(xs.length),D=xs.reduce((x,y)=>lcm(x,y[1]),16n);
    const a=xs.map(x=>mod(x[0]*(D/x[1]),D)),step=D/16n;
    let sum=0n;for(const x of a)for(const y of a){let d=abs(x-y);if(d>D-d)d=D-d;const t=D-16n*d;if(t>0n)sum+=t}
    const pair=F(16n*sum-B*B*D,16n*B*B*D);
    const points=[...new Set([0n,step,...a.map(x=>mod(-x,step))])].sort((a,b)=>a<b?-1:a>b?1:0);
    let integ=0n;
    for(let i=1;i<points.length;i++){
      const lo=points[i-1],hi=points[i],m=lo+hi;
      const count=Array(16).fill(0n);
      for(const x of a){const k=Number(mod(2n*x+m,2n*D)/(2n*step));count[k]++}
      integ+=(hi-lo)*(16n*count.reduce((s,c)=>s+c*c,0n)-B*B);
    }
    const hist=F(integ,16n*B*B*step);ok(eq(pair,hist),"tent vs independent origin quadrature");
    ok(ge(pair,F(0n))&&ge(F(15n,16n),pair),"defect range");return pair;
  }
  const shells=[];
  for(const B of [8,16,32,64,128,256]){
    const native=defect(raw.slice(B,2*B));
    const falseFriend=defect(Array.from({length:B},(_,i)=>F(1n,15n*16n**BigInt(i+1))));
    ok(ge(falseFriend,native),"finite hostile separation");
    const shift=F(7n,37n);
    const rotated=defect(raw.slice(B,2*B).map(x=>add(x,shift)));
    ok(eq(native,rotated),"origin invariance");
    shells.push({B,native:decimal(native),falseFriend:decimal(falseFriend)});
  }
  const lock=defect(Array(32).fill(F(0n)));ok(eq(lock,F(15n,16n)),"locked");
  const grid=defect(Array.from({length:64},(_,i)=>F(BigInt(i),64n)));ok(eq(grid,F(0n)),"uniform grid");
  // Exact telescoping coefficients for alpha=1/2 over paired dyadic windows [4^j,4^(j+1)].
  let total=F(0n);for(let j=0;j<32;j++){const e=F(1n,2n**BigInt(j+1));total=add(total,e);ok(eq(total,F(2n**BigInt(j+1)-1n,2n**BigInt(j+1))),"focusing telescope")}
  // Floating sanity check of exact Einstein-scalar formula and normalized Schr generator.
  let maxResidual=0;
  const approx=(a,b,label)=>{let v=Math.abs(a-b)/Math.max(1e-30,Math.abs(a),Math.abs(b),1);maxResidual=Math.max(maxResidual,v);ok(v<2e-12,label)};
  const omega=2*Math.PI/Math.log(2),kappa=2;
  for(const alpha of [.125,.25,.5,.75,.875])for(let j=0;j<12;j++)for(const t of [0,.125,.25,.5,.75,1]){
    const u=2**(j+t),R=u**alpha,A=Math.sqrt(2*alpha*(1-alpha)/kappa)/omega;
    const phi=omega*Math.log(u),q=[Math.cos(phi),Math.sin(phi)],dq=[-omega*q[1]/u,omega*q[0]/u];
    const curvature=-2*alpha*(alpha-1)*u**(alpha-2)/R,stress=kappa*A*A*(dq[0]**2+dq[1]**2);
    approx(curvature,stress,"Einstein uu");
    approx(q[0]*dq[0]+q[1]*dq[1],0,"zero mean generator");
    approx(dq[0]**2+dq[1]**2,(omega/u)**2,"generator variance");
    if(t===0||t===1)approx(q[1],0,"dark endpoint");
    if(t===.25)approx(q[0],0,"orthogonal marked state");
  }
  return {checks,channelCases,complianceCases,shells,lock:decimal(lock),grid:decimal(grid),maxRelativeOrAbsoluteFloatingResidual:maxResidual,notes:"Exact integer/rational checks except labeled floating Einstein/generator sanity checks. Decimal shell values truncated. No root suite or Lean run. Not an asymptotic estimate."};
}
console.log(JSON.stringify(probe(),null,2));
