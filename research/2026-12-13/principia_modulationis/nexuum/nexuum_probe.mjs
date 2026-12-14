"use strict";
function nexuumProbe(){
  function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const t=a%b;a=b;b=t}return a}
  class Q{
    constructor(a=0,b=1){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);this.a=a/g;this.b=b/g}
    add(q){return new Q(this.a*q.b+q.a*this.b,this.b*q.b)}
    sub(q){return new Q(this.a*q.b-q.a*this.b,this.b*q.b)}
    mul(q){return new Q(this.a*q.a,this.b*q.b)}
    div(q){return new Q(this.a*q.b,this.b*q.a)}
    pow(k){return new Q(this.a**BigInt(k),this.b**BigInt(k))}
    eq(q){return this.a===q.a&&this.b===q.b}
    le(q){return this.a*q.b<=q.a*this.b}
    str(){return `${this.a}/${this.b}`}
  }
  const z=new Q(0),one=new Q(1),two=new Q(2),sum=xs=>xs.reduce((a,b)=>a.add(b),z);
  function ok(b,m){if(!b)throw Error(m)}
  function put(map,y,v){map.set(y,(map.get(y)||z).add(v))}
  function norm(m){return sum([...m.values()].map(v=>v.pow(2)))}
  function diffNorm(a,b){let keys=new Set([...a.keys(),...b.keys()]);return sum([...keys].map(k=>(a.get(k)||z).sub(b.get(k)||z).pow(2)))}
  function step(y,a=3n){let t=a*y+1n,k=0;while(t%2n===0n){t/=2n;k++}return [t,k]}
  function history(n,a=3n,cap=10000){let y=BigInt(n);while(y%2n===0n)y/=2n;const seen=new Map(),xs=[];while(!seen.has(y)&&xs.length<cap){seen.set(y,xs.length);xs.push(y.toString());y=step(y,a)[0]}if(!seen.has(y))throw Error("unresolved finite history");let tau=seen.get(y);return {xs,tau,p:xs.length-tau}}
  function at(h,j){return h.xs[j<h.tau?j:h.tau+(j-h.tau)%h.p]}
  function residueMass(rho,L,r){return one.sub(rho).mul(rho.pow(r)).div(one.sub(rho.pow(L)))}
  function direct(h,rho,L,r){
    let t=rho.pow(L),T=Math.max(0,Math.ceil((h.tau-r)/L)),p=h.p/Number(gcd(BigInt(h.p),BigInt(L))),m=new Map();
    for(let k=0;k<T;k++)put(m,at(h,r+L*k),one.sub(t).mul(t.pow(k)));
    for(let k=T;k<T+p;k++)put(m,at(h,r+L*k),one.sub(t).mul(t.pow(k)).div(one.sub(t.pow(p))));
    ok(sum([...m.values()]).eq(one),"conditional mass");
    return m;
  }
  function formula(h,rho,L,r){
    let t=rho.pow(L),base=one.sub(t).div(one.add(t));
    if(!h)return base;
    let T=Math.max(0,Math.ceil((h.tau-r)/L)),p=h.p/Number(gcd(BigInt(h.p),BigInt(L)));
    return base.mul(one.add(two.mul(t.pow(2*T+p)).div(one.sub(t.pow(p)))));
  }
  function defect(h,rho,L){return one.sub(sum(Array.from({length:L},(_,r)=>residueMass(rho,L,r).mul(formula(h,rho,L,r)))))}
  let periodic=0,positive=0,escape=0,haar=0,dyadic=0,finiteGate=0,source=0,bankWords=0,bankLabels=0,causal=0;
  const rhos=[new Q(1,2),new Q(4,5),new Q(19,20)],Ls=[1,2,3,4,6,12,24];
  let models=[];
  for(let p=1;p<=9;p++)for(let tau of [0,1,5])models.push({p,tau,xs:Array.from({length:p+tau},(_,i)=>`s${i}`)});
  for(let n=1;n<=63;n++)models.push(history(n));
  for(let n of [1,3,13,33,83])models.push(history(n,5n));
  for(let idx=0;idx<models.length;idx++){
    let h=models[idx];
    for(let rho of rhos){
      for(let L of Ls){
        for(let r=0;r<L;r++){
          ok(norm(direct(h,rho,L,r)).eq(formula(h,rho,L,r)),"periodic collision formula");
          periodic++;if(idx>=27)positive++;
        }
      }
      for(let [L,M] of [[1,2],[2,6],[6,24]]){
        let energy=z;
        for(let r=0;r<M;r++){
          energy=energy.add(residueMass(rho,M,r).mul(diffNorm(direct(h,rho,M,r),direct(h,rho,L,r%L))));
        }
        ok(energy.eq(defect(h,rho,L).sub(defect(h,rho,M))),"Haar refinement");
        haar++;
      }
      if(h.p>=2){
        ok(two.mul(rho).div(one.add(rho).pow(2)).le(defect(h,rho,1)),"bad-cycle finite gate");
        finiteGate++;
      }
    }
  }
  // Exact shift control: all samples distinct, tail geometric.
  for(let rho of rhos)for(let L of Ls){
    let t=rho.pow(L),b=one.sub(t).div(one.add(t));
    ok(defect(null,rho,L).eq(two.mul(t).div(one.add(t))),"shift defect");
    for(let K of [1,3,10]){
      let trunc=sum(Array.from({length:K},(_,k)=>one.sub(t).mul(t.pow(k)).pow(2)));
      ok(trunc.add(b.mul(t.pow(2*K))).eq(b),"shift finite-tail collision");
      escape++;
    }
    ok(two.mul(rho).div(one.add(rho).pow(2)).le(defect(null,rho,1)),"escape finite gate");
  }
  for(let p of [3,5,7,9])for(let L of [1,2,4,8,16,32,64]){
    let h={p,tau:0,xs:Array.from({length:p},(_,i)=>`p${i}`)};
    ok(gcd(BigInt(p),BigInt(L))===1n,"odd period not resolved");
    // p distinct conditional labels; normalized mass tends to 1/p as t->1.
    for(let rho of rhos){let d=direct(h,rho,L,0);ok(d.size===p,"dyadic control support");dyadic++}
  }
  // Finite full-source packet matrix. Exact probability law, raw half-cell weights
  // normalized on the finite source; finite geometric clock normalized on 0..J-1.
  const H=15,J=12,rho=new Q(4,5);
  let raw=Array.from({length:H},(_,i)=>new Q(1,(2*i+1)**2)),Z=sum(raw),samples=[];
  for(let n=1;n<=H;n++){
    let h=history(n);
    for(let j=0;j<J;j++)samples.push({n,j,y:at(h,j),w:raw[n-1].div(Z).mul(one.sub(rho).mul(rho.pow(j)).div(one.sub(rho.pow(J))))});
  }
  function cells(key){
    let m=new Map();
    for(let s of samples){let k=key(s);if(!m.has(k))m.set(k,{w:z,a:new Map()});let c=m.get(k);c.w=c.w.add(s.w);put(c.a,s.y,s.w)}
    for(let c of m.values())c.mean=new Map([...c.a].map(([y,v])=>[y,v.div(c.w)]));
    return m;
  }
  function power(m){return sum([...m.values()].map(c=>c.w.mul(norm(c.mean))))}
  let key=s=>"all",m=cells(key),global=m.get("all").mean,pg=norm(global),b=global.get("1")||z;
  ok(two.mul(b).mul(one.sub(b)).le(one.sub(pg))&&one.sub(pg).le(two.mul(one.sub(b))),"anchored purity bounds");
  let nCells=cells(s=>String(s.n)),within=one.sub(power(nCells)),between=power(nCells).sub(pg);
  ok(within.add(between).eq(one.sub(pg)),"source/time decomposition");source++;
  let energies=[];
  let keys=[s=>"all",s=>`${s.n%2}`,s=>`${s.n%4}`,s=>`${s.n%8}`,s=>`${s.n%16}`,s=>`${s.n},${s.j%2}`,s=>`${s.n},${s.j%6}`,s=>`${s.n},${s.j%24}`];
  for(let k=1;k<keys.length;k++){
    let old=cells(keys[k-1]),now=cells(keys[k]),parent=new Map();
    for(let s of samples){let c=keys[k](s),p=keys[k-1](s);if(parent.has(c))ok(parent.get(c)===p,"nested cells");parent.set(c,p)}
    let e=sum([...now].map(([c,v])=>v.w.mul(diffNorm(v.mean,old.get(parent.get(c)).mean))));
    ok(e.eq(power(now).sub(power(old))),"joint packet energy");ok(z.le(e),"nonnegative packet");
    energies.push(e);source++;
  }
  ok(sum(energies).eq(one.sub(pg)),"complete joint Parseval");
  // Shortened parity words are an injective residue labelling, not independent bits.
  function parityWord(n,d){let x=BigInt(n),v=0n;for(let j=0;j<d;j++){let b=x&1n;v|=b<<BigInt(j);x=(b?3n*x+1n:x)/2n}return v.toString()}
  for(let d=1;d<=10;d++){let set=new Set();for(let n=1;n<=2**d;n++){let a=parityWord(n,d);ok(a===parityWord(n+2**d,d),"parity residue transport");set.add(a);causal++}ok(set.size===2**d,"parity residue bijection")}
  // Inverse bank: independently enumerate shortened affine words and odd endpoint gates.
  let words=[[1n,0n,0]],data=new Map(),HH=31,JJ=4;
  for(let m=0;m<=Math.floor(Math.log2(HH))+2*JJ;m++){
    let A=1n<<BigInt(m),mod=2n*A;
    for(let [B,C,j] of words){bankWords++;for(let n=1;n<=HH;n++){let u=B*BigInt(n)+C;if(u%mod===A){let k=`${n},${j}`;ok(!data.has(k),"unique odd label");data.set(k,{y:(u/A).toString(),m})}}}
    let next=[];for(let [B,C,j] of words){next.push([B,C,j]);if(j<JJ)next.push([3n*B,3n*C+A,j+1])}words=next;
  }
  bankLabels=data.size;ok(bankLabels===HH*(JJ+1),"complete bank");
  for(let n=1;n<=HH;n++){let y=BigInt(n),m=0;while(y%2n===0n){y/=2n;m++}for(let j=0;j<=JJ;j++){let d=data.get(`${n},${j}`);ok(d.y===y.toString()&&d.m===m,"bank oracle");let v=step(y);y=v[0];m+=v[1]}}
  // Finite source pair measurement: identical source, residue, independent conditional times.
  let raw2=Array.from({length:HH},(_,i)=>new Q(1,(2*i+1)**2)),Z2=sum(raw2),pairs=0;
  for(let a of [new Q(1,2),new Q(4,5)])for(let L of [1,2,3,4]){
    let t=a.pow(L),trunc=z,expected=z;
    for(let n=1;n<=HH;n++){
      let wn=raw2[n-1].div(Z2),h=history(n);
      expected=expected.add(wn.mul(defect(h,a,L)));
      for(let j=0;j<=JJ;j++)for(let k=0;k<=JJ;k++)if(j%L===k%L){
        let coeff=wn.mul(residueMass(a,L,j%L)).mul(one.sub(t).pow(2)).mul(t.pow(Math.floor(j/L)+Math.floor(k/L)));
        let unequal=data.get(`${n},${j}`).y!==data.get(`${n},${k}`).y;
        ok(unequal===(at(h,j)!==at(h,k)),"pair oracle");
        if(unequal)trunc=trunc.add(coeff);pairs++;
      }
    }
    ok(trunc.le(expected)&&expected.le(trunc.add(two.mul(a.pow(JJ+1)))),"pair tail");
  }
  return {periodic_collision_checks:periodic,actual_or_mutant_collision_checks:positive,haar_refinement_checks:haar,shift_tail_checks:escape,odd_period_dyadic_checks:dyadic,finite_nontrivial_cycle_gates:finiteGate,joint_packet_checks:source,joint_samples:samples.length,parity_residue_checks:causal,inverse_bank_entries:bankWords,inverse_bank_labels:bankLabels,source_pair_oracle_checks:pairs,exact_rational:true,finite_source_global_defect:one.sub(pg).str(),finite_source_within_clock:within.str(),finite_source_between_seed:between.str()};
}
console.log(JSON.stringify(nexuumProbe(), null, 2));
