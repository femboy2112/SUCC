/* Exact arithmetic vacuum controls. Run: node probe.js */
const run = function run(){
  const C={};function ck(v,k){if(!v)throw Error(k);C[k]=(C[k]||0)+1}
  const abs=x=>x<0n?-x:x;
  const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a||1n};
  class Q{
    constructor(a,b=1n){a=BigInt(a);b=BigInt(b);if(b===0n)throw Error("zero");if(b<0n){a=-a;b=-b}let d=gcd(a,b);this.a=a/d;this.b=b/d}
    add(v){v=q(v);return new Q(this.a*v.b+this.b*v.a,this.b*v.b)}
    sub(v){v=q(v);return this.add(new Q(-v.a,v.b))}
    mul(v){v=q(v);return new Q(this.a*v.a,this.b*v.b)}
    div(v){v=q(v);return new Q(this.a*v.b,this.b*v.a)}
    pow(n){return new Q(this.a**BigInt(n),this.b**BigInt(n))}
    eq(v){v=q(v);return this.a===v.a&&this.b===v.b}
    le(v){v=q(v);return this.a*v.b<=this.b*v.a}
    lt(v){return !q(v).le(this)}
    floor(){let x=this.a/this.b;return this.a<0n&&this.a%this.b!==0n?x-1n:x}
    frac(){return this.sub(this.floor())}
    toString(){return this.b===1n?String(this.a):`${this.a}/${this.b}`}
  }
  const q=(a,b)=>a instanceof Q?a:new Q(a,b),min=(a,b)=>a.le(b)?a:b,max=(a,b)=>a.le(b)?b:a;
  const r=n=>q(4,8*n-7).sub(q(2,8*n-4)).sub(q(1,8*n-3)).sub(q(1,8*n-2));
  const pos=n=>{let s=BigInt(8*n-7);return q(6n,s*(s+3n)).add(q(4n,s*(s+4n))).add(q(5n,s*(s+5n)))};
  const f=n=>r(n).div(15);
  const vv=x=>x.mul(q(1).sub(x));
  const sum=xs=>xs.reduce((a,b)=>a.add(b),q(0));
  for(let n=1;n<=512;n++){ck(r(n).eq(pos(n)),"four poles to positive gates");ck(q(0).lt(f(n))&&f(n).lt(q(1,2)),"acceptance range");ck(r(n+1).lt(r(n)),"monotone force")}
  // Exact finite one-attempt fair-bit integer sampler. Repeating rejection gives uniformity.
  for(let m=1;m<=128;m++){let d=2**Math.ceil(Math.log2(m)),freq=Array(m).fill(0),reject=0;for(let k=0;k<d;k++)if(k<m)freq[k]++;else reject++;
    ck(freq.every(x=>x===1)&&reject===d-m,"uniform integer rejection")}
  let H=96,powers=Array.from({length:H+2},(_,i)=>16n**BigInt(i)),tail=Array(H+1).fill(q(0));
  for(let n=H-1;n>=0;n--)tail[n]=r(n+1).add(tail[n+1]).div(16);
  let U=q(0),acc=q(0),alph=tail[0];let rows=[];
  for(let n=0;n<=H;n++){
    if(n){U=U.mul(16).add(r(n));acc=acc.add(r(n).div(powers[n]));}
    ck(acc.mul(powers[n]).eq(U),"causal head");
    ck(U.add(tail[n]).eq(alph.mul(powers[n])),"exact finite BBP conservation");
    if(n<H)ck(tail[n].eq(f(n+1).mul(q(15,16)).add(tail[n+1].div(16))),"vacuum martingale tower");
    if(n<=H-16){
      let upper=tail[n].add(r(H+1).div(15n*powers[H-n]));
      let a=BigInt(8*n+1),beta=q(1n,a*(a+1n)),lower=beta.sub(q(4n,a*(a+1n)*(a+2n)));
      ck(tail[n].le(beta)&&lower.le(upper),"beta tail bracket");
      ck(tail[n].lt(upper),"positive omitted mass");
      if([0,1,2,4,8,16,32,64].includes(n))rows.push({n,lower:tail[n].toString().slice(0,120),upperBound:beta.toString()});
    }
  }
  // Disjoint accepted/rejected rank packing of truncated K intervals at rational t.
  let packing=0;
  for(let den=2;den<=13;den++)for(let num=1;num<den;num++){
    let t=q(num,den),g=q(4).sub(t.pow(3).mul(2)).sub(t.pow(4)).sub(t.pow(5)),total=g.div(q(16).sub(t.pow(8)));
    let A=q(0),R=q(0),left=q(0);
    for(let k=0;k<12;k++){
      let w=q(15,16n**BigInt(k+1)),a=g.mul(t.pow(8*k)).div(16n**BigInt(k+1)),rr=w.sub(a);
      ck(q(0).lt(a)&&a.lt(w),"positive packing intervals");
      // Forward and inverse at midpoints, preserves interval length.
      let y=left.add(a.div(2)),v=A.add(y.sub(left));
      ck(left.add(v.sub(A)).eq(y),"accepted rank inverse");
      let y2=left.add(a).add(rr.div(2)),v2=total.add(R).add(y2.sub(left).sub(a));
      ck(left.add(a).add(v2.sub(total).sub(R)).eq(y2),"rejected rank inverse");
      A=A.add(a);R=R.add(rr);left=left.add(w);
      ck(A.add(R).eq(left),"packing mass conservation");
      ck(total.sub(A).eq(total.mul(t.pow(8*(k+1))).div(16n**BigInt(k+1))),"exact geometric accepted tail");
      packing++;
    }
  }
  // Full prefix conditional variance vs single active cell; and inverse-branch identity.
  let prefix=0,transfer=0,overlap=0;
  for(let b of [2,3,4,16])for(let n=0;n<=3;n++){
    let D=b**n;
    for(let den=2;den<=19;den++)for(let a=1;a<den;a++){
      let alpha=q(a,den),x=alpha.mul(D),z=x.frac(),mass=q(0),varSum=q(0);
      for(let k=0;k<D;k++){
        let w=min(q(1),max(q(0),x.sub(k)));
        mass=mass.add(w);varSum=varSum.add(vv(w));
      }
      ck(mass.eq(x)&&varSum.eq(vv(z)),"threshold conditional variance");
      prefix++;
      for(let j=0;j<7;j++){
        let y=q(2*j+1,14),count=0;
        for(let k=0;k<D;k++)if(y.add(k).div(D).lt(alpha))count++;
        let lhs=q(count).sub(x),rhs=q(y.lt(z)?1:0).sub(z);
        ck(lhs.eq(rhs),"threshold inverse radix transfer");transfer++;
      }
    }
  }
  // Sharp packing overlap via exhaustive tiny non-native profiles, using rational q_max.
  // For arbitrary fractional profiles, optimum of integer+one partial is sorted largest first.
  for(let a=1;a<=4;a++)for(let b=1;b<=4;b++)for(let c=1;c<=4;c++)for(let d=1;d<=4;d++){
    let ps=[q(a,5),q(b,5),q(c,5),q(d,5)],tot=sum(ps),m=Number(tot.floor()),z=tot.frac();
    let best=q(0);
    for(let mask=0;mask<16;mask++){let ids=[0,1,2,3].filter(i=>mask>>i&1);if(ids.length!==m)continue;
      let base=sum(ids.map(i=>ps[i]));
      if(z.eq(0)){best=max(best,base);continue;}
      for(let i=0;i<4;i++)if(!(mask>>i&1))best=max(best,base.add(min(z,ps[i])));
    }
    let sorted=ps.slice().sort((a,b)=>a.eq(b)?0:a.le(b)?1:-1);
    let predicted=sum(sorted.slice(0,m));if(!z.eq(0))predicted=predicted.add(min(z,sorted[m]));
    ck(predicted.eq(best),"optimal threshold event overlap");overlap++;
  }
  // Exact covariance and centered threshold mean energy vs Bernoulli kernel.
  const B2=x=>{x=x.frac();return x.mul(x).sub(x).add(q(1,6))};
  function cov(x,y){return min(x,y).sub(x.mul(y))}
  function rawEnergy(xs){let s=0;let n=xs.length;let c=q(0);for(let x of xs)for(let y of xs)c=c.add(cov(x,y));
    return c.div(n*n).sub(sum(xs.map(vv)).div(n)).add(q(1,12))}
  function kernelEnergy(xs){let c=q(0);for(let x of xs)for(let y of xs)c=c.add(B2(x.sub(y)));return c.div(2*xs.length**2)}
  function piecewise(xs){let n=xs.length,points=[q(0),...xs,q(1)].sort((a,b)=>a.eq(b)?0:a.le(b)?-1:1),zbar=sum(xs).div(n),res=q(0);
    for(let i=0;i<points.length-1;i++){let a=points[i],b=points[i+1];if(a.eq(b))continue;let mid=a.add(b).div(2),m=xs.filter(z=>mid.lt(z)).length;
      let c=q(m,n).sub(zbar).sub(q(1,2));
      res=res.add(b.pow(3).sub(a.pow(3)).div(3)).add(c.mul(b.pow(2).sub(a.pow(2)))).add(c.pow(2).mul(b.sub(a)));
    }return res;
  }
  let sources=[];
  U=q(0);let raw=[U];
  for(let n=1;n<=128;n++){U=U.mul(16).add(r(n)).frac();raw.push(U)}
  for(let B of [2,4,8,16,32,64]){
    let xs=raw.slice(B,2*B),energy=rawEnergy(xs),shift=xs.map(x=>x.mul(16).frac());
    ck(energy.eq(kernelEnergy(xs))&&energy.eq(piecewise(xs)),"actual BBP threshold mean Green identity");
    let p=energy.sub(rawEnergy(shift).div(256));ck(q(0).le(p),"actual primitive projection energy");
    sources.push({B,energyApprox:Number(energy.a*100000000n/energy.b)/1e8,primitiveApprox:Number(p.a*100000000n/p.b)/1e8});
  }
  for(let b of [2,3,16])for(let den=2;den<=15;den++)for(let a=0;a<den;a++){
    let z=q(a,den),w=z.mul(b).frac();ck(cov(z,z).eq(vv(z)),"centered step norm");
    ck(cov(z,z).add(cov(w,w)).sub(cov(z,w).mul(2)).eq(vv(z.sub(w).frac())),"circular centered-step distance");
  }
  // A non-Haar invariant two-fixed-point law matching exactly the first vacuum moment.
  ck(q(75,112).mul(vv(q(7,15)).mul(4)).eq(q(2,3)),"scalar vacuum-energy false friend");
  // Truncated positive-gate source with rational acceptance has nonnormal deterministic carry.
  ck(q(47,240).mul(16).frac().eq(q(2,15)),"one-gate rational counterfeit");
  return {checks:Object.values(C).reduce((a,b)=>a+b,0),counts:C,packing,prefix,transfer,overlap,rawSourceDiagnostics:sources,tailClocks:rows.map(x=>({n:x.n,betaUpper:x.upperBound}))}
};
console.log(JSON.stringify(run(),null,2));
