// Exact BigInt checks; node verify_total_cucc_center.js
function verifyTotalCenter(){
  const assert=(v,msg)=>{if(!v)throw Error(msg)};
  const abs=x=>x<0n?-x:x;
  const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
  const F=(n,d=1n)=>{assert(d!==0n,"zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
  const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
  const neg=a=>[-a[0],a[1]];
  const sub=(a,b)=>add(a,neg(b));
  const mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]);
  const div=(a,b)=>F(a[0]*b[1],a[1]*b[0]);
  const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
  const ge=(a,b)=>a[0]*b[1]>=b[0]*a[1];
  const sq=a=>mul(a,a);
  const power=(a,k)=>F(a[0]**BigInt(k),a[1]**BigInt(k));
  const sum=xs=>xs.reduce(add,F(0n));
  const C=x=>x%2n?(3n*x+1n)/2n:x/2n;
  const valuation=(a,p)=>{assert(a!==0n,"zero valuation");let v=0;while(a%p===0n){v++;a/=p;}return v};
  const norm=(a,p)=>{assert(a[0]!==0n,"zero norm");const k=valuation(a[1],p)-valuation(a[0],p);return k>=0?F(p**BigInt(k)):F(1n,p**BigInt(-k))};
  const binom=(n,k)=>{let c=1n;for(let i=1;i<=k;i++)c=c*BigInt(n-i+1)/BigInt(i);return c};
  let cases=0,oddUpdates=0,evenUpdates=0,noncycle=0,cycle=0,placeChecks=0;
  const snapshots=new Map();
  const depths=new Set([0,1,2,4,8,16,32,64]);
  const cycleExamples=[];
  for(let x=1n;x<=256n;x++){
    let y=x,A=1n,B=1n,c=0n,s=0,signal=F(0n);
    for(let m=0;m<=64;m++){
      const U=F(A*y,B),V=F(c,B),r=F(A,B);
      assert(eq(V,signal)&&eq(sub(U,V),F(x)),"transported source invariant");
      const xi1=sub(r,V),xi2=sub(mul(F(2n),r),V);
      const center=div(add(xi1,xi2),F(2n));
      const internal=div(sq(r),F(4n));
      assert(eq(center,sub(mul(F(3n,2n),r),V)),"cycle center");
      assert(eq(internal,div(add(sq(sub(xi1,center)),sq(sub(xi2,center))),F(2n))),"cycle variance");
      const D=sub(sq(sub(F(x),center)),internal), k=(y-1n)*(y-2n);
      assert(eq(D,mul(sub(F(x),xi1),sub(F(x),xi2))),"quadratic vs product");
      assert(eq(D,mul(sq(r),F(k))),"cycle discriminator");
      assert(eq(div(D,sq(U)),F(k,y*y)),"relative defect");
      if(y>=3n){
        noncycle++;
        assert(ge(D,F(2n*x*x,9n)),"noncycle real gap");
        assert(valuation(D[0],2n)-valuation(D[1],2n)>=2*m+1,"binary convergence");
        const v3=valuation(k,3n),d=3n**BigInt(Math.max(0,2*s-v3));
        assert(D[1]===d&&d*(x+1n)>6n**BigInt(s),"ternary denominator growth");
        assert(3n**BigInt(v3)<=y-1n,"consecutive factor valuation");
        const k6=k/(2n**BigInt(valuation(k,2n))*3n**BigInt(v3));
        assert(eq(mul(mul(D,norm(D,2n)),norm(D,3n)),F(k6)),"three-place product formula");
        assert(gcd(k6,6n)===1n,"remaining prime factors");
        placeChecks++;
      }else{
        cycle++;
        assert(eq(D,F(0n)),"trivial cycle must vanish");
        assert(ge(internal,F(0n))&&internal[0]>0n,"nonvanishing intrinsic width");
      }
      if(x===1n&&m%2===0){
        assert(y===1n&&eq(xi1,F(1n))&&eq(xi2,add(F(1n),r)),"known cycle false COM drift");
        cycleExamples.push(m);
      }
      if(x<=64n&&depths.has(m)){if(!snapshots.has(m))snapshots.set(m,[]);snapshots.get(m).push({x,U,V})}
      cases++;
      if(m===64)break;
      const b=y%2n,delta=b?F(A,3n*B):F(0n);
      const c2=(b?3n*c:c)+b*A,A2=2n*A,B2=b?3n*B:B,y2=C(y);
      assert(eq(sub(F(A2*y2,B2),U),delta)&&eq(sub(F(c2,B2),V),delta),"equal signed-rail increment");
      signal=add(signal,delta);
      if(b){oddUpdates++;s++;}else evenUpdates++;
      A=A2;B=B2;c=c2;y=y2;
    }
  }
  let ensembleCases=0,momentChecks=0;
  for(const [m,rows] of snapshots){
    for(const scheme of [0,1]){
      const weights=rows.map(({x})=>scheme?x*x+1n:1n);
      const total=weights.reduce((a,b)=>a+b,0n);
      const E=f=>sum(rows.map((r,i)=>mul(F(weights[i],total),f(r))));
      const mu=E(r=>F(r.x)),u=E(r=>r.U),v=E(r=>r.V);
      assert(eq(mu,sub(u,v)),"ensemble first moment");
      const Vx=E(r=>sq(sub(F(r.x),mu))),Vu=E(r=>sq(sub(r.U,u))),Vv=E(r=>sq(sub(r.V,v)));
      const cov=E(r=>mul(sub(r.U,u),sub(r.V,v)));
      assert(eq(Vx,sub(add(Vu,Vv),mul(F(2n),cov))),"ensemble covariance ledger");
      assert(ge(mul(Vu,Vv),sq(cov)),"covariance positive semidefinite");
      for(let k=1;k<=4;k++){
        const mixed=sum(Array.from({length:k+1},(_,j)=>mul(F(binom(k,j)*(j%2?-1n:1n)),E(r=>mul(power(r.U,k-j),power(r.V,j))))));
        assert(eq(mixed,E(r=>F(r.x**BigInt(k)))),"full mixed moment contraction");
        momentChecks++;
      }
      ensembleCases++;
    }
  }
  const u=[F(2n),F(10n,3n)],v=[F(0n),F(1n,3n)];
  const mean=xs=>div(sum(xs),F(BigInt(xs.length)));
  const variance=xs=>mean(xs.map(a=>sq(sub(a,mean(xs)))));
  const original=u.map((a,j)=>sub(a,v[j])),shuffled=u.map((a,j)=>sub(a,v[1-j]));
  assert(eq(mean(original),mean(shuffled))&&eq(mean(original),F(5n,2n)),"shuffled mean");
  assert(eq(variance(original),F(1n,4n))&&eq(variance(shuffled),F(25n,36n)),"shuffled covariance failure");
  let weightRatioChecks=0;
  for(let y=1n;y<=1000n;y++){
    const pre=[2n*y];if((2n*y-1n)%3n===0n)pre.push((2n*y-1n)/3n);
    for(const x of pre){assert(C(x)===y&&y<=3n*x&&y**4n<=81n*x**4n,"finite-second-moment weight bound");weightRatioChecks++}
  }
  const preimages=[];
  for(let x=1n;x<=10n;x++)if(C(x)<=2n)preimages.push(Number(x));
  assert(JSON.stringify(preimages)==="[1,2,4]","cycle has incoming transient");
  return {cases,oddUpdates,evenUpdates,noncycle,cycle,placeChecks,ensembleCases,momentChecks,cycleCenterControls:cycleExamples.length,shuffledMeanVarianceControls:1,weightRatioChecks,cyclePreimages:preimages};
}
console.log(JSON.stringify(verifyTotalCenter(),null,2));
