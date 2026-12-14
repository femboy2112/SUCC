"use strict";
function calorisProbe(){
  function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a}
  class Q{constructor(a=0,b=1){a=BigInt(a);b=BigInt(b);if(b===0n)throw Error("zero");if(b<0n){a=-a;b=-b}let g=gcd(a,b);this.a=a/g;this.b=b/g}add(q){return new Q(this.a*q.b+q.a*this.b,this.b*q.b)}sub(q){return new Q(this.a*q.b-q.a*this.b,this.b*q.b)}mul(q){return new Q(this.a*q.a,this.b*q.b)}div(q){return new Q(this.a*q.b,this.b*q.a)}pow(k){return new Q(this.a**BigInt(k),this.b**BigInt(k))}eq(q){return this.a===q.a&&this.b===q.b}le(q){return this.a*q.b<=q.a*this.b}str(){return `${this.a}/${this.b}`}}
  const z=new Q(),o=new Q(1),two=new Q(2),four=new Q(4),sum=xs=>xs.reduce((a,b)=>a.add(b),z);
  function ok(x,m){if(!x)throw Error(m)}
  function step(y,a=3n){let z=a*y+1n,k=0;while(z%2n===0n){z/=2n;k++}return [z,k]}
  function hist(n,a=3n){let y=BigInt(n);while(y%2n===0n)y/=2n;let xs=[],seen=new Map();while(!seen.has(y)&&xs.length<10000){seen.set(y,xs.length);xs.push(y);y=step(y,a)[0]}ok(seen.has(y),"finite control unresolved");return {T:seen.get(y),p:xs.length-seen.get(y),xs}}
  function at(h,j){return h.xs[j<h.T?j:h.T+(j-h.T)%h.p]}
  function pResid(rho,L,r){return o.sub(rho).mul(rho.pow(r)).div(o.sub(rho.pow(L)))}
  function B(rho,L,T){let m=Math.floor(T/L),u=T%L,t=rho.pow(L);return t.pow(2*m).mul(o.add(t).mul(rho.pow(u)).sub(t))}
  function lag(t,d){return o.sub(t).mul(t.pow(d-1)).div(o.sub(t.pow(d)))}
  function direct(h,rho,L){let t=rho.pow(L),d=h.p/Number(gcd(BigInt(h.p),BigInt(L))),P=z;
    for(let r=0;r<L;r++){
      let T=Math.max(0,Math.ceil((h.T-r)/L)),v=new Map();
      function put(y,w){v.set(y,(v.get(y)||z).add(w))}
      for(let k=0;k<T;k++)put(at(h,r+L*k),o.sub(t).mul(t.pow(k)));
      for(let k=T;k<T+d;k++)put(at(h,r+L*k),o.sub(t).mul(t.pow(k)).div(o.sub(t.pow(d))));
      ok(sum([...v.values()]).eq(o),"direct normalized");
      P=P.add(pResid(rho,L,r).mul(sum([...v.values()].map(w=>w.pow(2)))));
    }
    return o.sub(P);
  }
  let minChecks=0, minMono=0, minNested=0, factorChecks=0, monotone=0, resolved=0, range=0, lagChecks=0, mixtureChecks=0, native=0;
  const rs=[new Q(1,10),new Q(1,4),new Q(1,2),new Q(3,4),new Q(9,10),new Q(99,100)],Ls=[1,2,3,4,6,12];
  for(let L of Ls)for(let T=0;T<=37;T++){
    let last=z;
    for(let rho of rs){let t=rho.pow(L),val=B(rho,L,T);
      let explicit=sum(Array.from({length:L},(_,r)=>pResid(rho,L,r).mul(t.pow(2*Math.max(0,Math.ceil((T-r)/L))))));
      ok(val.eq(explicit),"minimum closed form");minChecks++;
      ok(last.le(val),"minimum stochastic order");last=val;minMono++;
      ok(rho.pow(2*T).le(val)&&val.le(rho.pow(T)),"minimum bounds");
      ok(val.sub(rho.pow(2*T)).le(o.sub(t).pow(2).div(four)),"quadratic error");
      range++;
      for(let m of [2,3]){ok(val.le(B(rho,m*L,T)),"nested minimum");minNested++}
      for(let d=1;d<=9;d++){let q=lag(t,d);ok(q.eq(t.pow(d-1).div(sum(Array.from({length:d},(_,i)=>t.pow(i))))),"lag factor");ok(q.le(new Q(1,d)),"lag bound");lagChecks++}
    }
  }
  let models=[];
  for(let p=1;p<=8;p++)for(let T of [0,1,3,7,15])models.push({p,T,xs:Array.from({length:p+T},(_,i)=>BigInt(i))});
  let ns=Array.from({length:63},(_,i)=>i+1);for(let n of ns)models.push(hist(n));
  for(let n of [1,3,13,33,83])models.push(hist(n,5n));
  for(let [i,h] of models.entries())for(let L of Ls){
    let last=o;
    for(let rho of rs){let t=rho.pow(L),d=h.p/Number(gcd(BigInt(h.p),BigInt(L))),act=two.mul(t).div(o.add(t));
      let structural=o.sub(B(rho,L,h.T).mul(lag(t,d)));
      let D=direct(h,rho,L);ok(D.eq(act.mul(structural)),"loading/return factorization");factorChecks++;if(i>=40)native++;
      ok(structural.le(last),"normalized cooling");last=structural;monotone++;
      if(d===1){ok(structural.le(o.sub(rho.pow(2*h.T))),"resolved transient bound");resolved++;}
    }
  }
  // Fixed synthetic mixture of actual/mutant/periodic controls and a distinct-label shift.
  // These are not the infinite original source.
  for(let rho of rs)for(let L of Ls){
    let t=rho.pow(L),A=two.mul(t).div(o.add(t)),weights=[new Q(1,7),new Q(2,7),new Q(3,7),new Q(1,7)],hs=[hist(5),hist(13,5n),models.find(h=>h.T===7&&h.p===5),null];
    let D=z,C=z,sourceSurv=z,periodDebt=z;
    for(let i=0;i<hs.length;i++){let h=hs[i],w=weights[i];if(!h){D=D.add(w.mul(A));C=C.add(w);sourceSurv=sourceSurv.add(w);continue}
      let d=h.p/Number(gcd(BigInt(h.p),BigInt(L)));D=D.add(w.mul(direct(h,rho,L)));C=C.add(w.mul(o.sub(B(rho,L,h.T).mul(lag(t,d)))));
      sourceSurv=sourceSurv.add(w.mul(o.sub(rho.pow(2*h.T))));if(d!==1)periodDebt=periodDebt.add(w);
    }
    ok(D.eq(A.mul(C)),"mixture factorization");
    ok(sourceSurv.sub(o.sub(t).pow(2).div(four)).le(C)&&C.le(sourceSurv.add(periodDebt)),"mixture correction");
    ok(weights[3].le(C),"escape lower bound");mixtureChecks++;
  }
  // Exact native inverse ladder of root-hitting times 0..256.
  let y=1n,rootChecks=0,maxBits=1,wallisChecks=0,peakChecks=0,prod=o;
  for(let T=1;T<=256;T++){
    let a=null,z0=null;for(let k=3;k<=8;k++){let N=(1n<<BigInt(k))*y-1n;if(N%3n===0n&&(N/3n)%3n!==0n){a=k;z0=N/3n;break}}
    ok(a!==null&&z0>y&&z0%2n===1n,"inverse root ladder");let [next,k]=step(z0);ok(next===y&&k===a,"actual inverse gate");y=z0;maxBits=Math.max(maxBits,y.toString(2).length);
    let yy=y;for(let j=0;j<T;j++){ok(yy!==1n,"no premature root");yy=step(yy)[0];rootChecks++}ok(yy===1n,"first root");
    prod=prod.mul(new Q(2*T,2*T-1));let bin=1n;for(let j=1;j<=T;j++)bin=bin*BigInt(T+j)/BigInt(j);
    ok(prod.eq(new Q(4n**BigInt(T),bin)),"Wallis finite product");wallisChecks++;
    if(T<=16)for(let rho of rs){
      let D=two.mul(rho).div(o.add(rho)).mul(o.sub(rho.pow(2*T)));
      let expansion=two.mul(sum(Array.from({length:T},(_,i)=>rho.pow(2*i+1).sub(rho.pow(2*i+2)))));
      ok(D.eq(expansion),"heat Frullani polynomial");
      let sign=o.sub(rho.pow(2*T).mul(o.add(new Q(2*T).mul(o.add(rho)))));
      // Direct differentiate each monomial in the polynomial.
      let deriv=two.mul(sum(Array.from({length:T},(_,i)=>new Q(2*i+1).mul(rho.pow(2*i)).sub(new Q(2*i+2).mul(rho.pow(2*i+1))))));
      ok(deriv.eq(two.mul(sign).div(o.add(rho).pow(2))),"heat peak derivative");peakChecks++;
    }
  }
  // Normalized debt across non-resolving refinements is NOT necessarily monotone.
  const rho=new Q(4,5),d=3;
  ok(lag(rho.pow(2),d).le(lag(rho,d))&&!lag(rho.pow(2),d).eq(lag(rho,d)),"odd period normalized scale control");
  return {minimum_closed_form_checks:minChecks,minimum_monotone_checks:minMono,minimum_nested_checks:minNested,minimum_bounds:range,lag_factor_checks:lagChecks,loading_return_factor_checks:factorChecks,actual_or_mutant_factor_checks:native,normalized_cooling_checks:monotone,resolved_cycle_bounds:resolved,mixture_checks:mixtureChecks,root_ladder_exact_steps:rootChecks,root_ladder_depth:256,root_ladder_max_seed_bits:maxBits,wallis_product_checks:wallisChecks,peak_derivative_checks:peakChecks,exact_rational:true};
}
console.log(JSON.stringify(calorisProbe(), null, 2));
