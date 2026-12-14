"use strict";
function bankProbe(){
 function gcd(a,b){while(b){let t=a%b;a=b;b=t}return a<0n?-a:a}
 class Q{constructor(a=0,b=1){a=BigInt(a);b=BigInt(b);if(!b)throw Error("den");if(b<0){a=-a;b=-b}let g=gcd(a,b);this.a=a/g;this.b=b/g}add(q){return new Q(this.a*q.b+q.a*this.b,this.b*q.b)}sub(q){return new Q(this.a*q.b-q.a*this.b,this.b*q.b)}mul(q){return new Q(this.a*q.a,this.b*q.b)}div(q){return new Q(this.a*q.b,this.b*q.a)}pow(k){return new Q(this.a**BigInt(k),this.b**BigInt(k))}eq(q){return this.a===q.a&&this.b===q.b}le(q){return this.a*q.b<=q.a*this.b}}
 const z=new Q(),o=new Q(1),two=new Q(2),sum=xs=>xs.reduce((a,b)=>a.add(b),z);
 function ok(x,m){if(!x)throw Error(m)}
 function odd(y,a=3n){let v=a*y+1n,k=0;while(v%2n===0n){v/=2n;k++}return [v,k]}
 function hist(n,a=3n){let y=BigInt(n);while(y%2n===0n)y/=2n;let xs=[],seen=new Map();while(!seen.has(y)&&xs.length<10000){seen.set(y,xs.length);xs.push(y);y=odd(y,a)[0]}ok(seen.has(y),"unresolved");return {T:seen.get(y),p:xs.length-seen.get(y),xs}}
 function at(h,j){return h.xs[j<h.T?j:h.T+(j-h.T)%h.p]}
 function B(rho,L,T){let t=rho.pow(L),m=Math.floor(T/L),u=T%L;return t.pow(2*m).mul(o.add(t).mul(rho.pow(u)).sub(t))}
 function lag(t,d){return o.sub(t).mul(t.pow(d-1)).div(o.sub(t.pow(d)))}
 const rhos=[new Q(1,4),new Q(1,2),new Q(4,5),new Q(19,20)];
 let factor=0,tail=0;
 for(let L=1;L<=8;L++)for(let rho of rhos){
  let t=rho.pow(L),A=two.mul(t).div(o.add(t));
  for(let j=0;j<=17;j++)for(let ell=1;ell<=6;ell++){
   let r=j%L,k=Math.floor(j/L);
   let p=o.sub(rho).mul(rho.pow(r)).div(o.sub(t));
   let original=p.mul(two).mul(o.sub(t).pow(2)).mul(t.pow(2*k+ell)).div(A);
   let f=o.sub(rho).mul(o.add(t)).mul(rho.pow(r+2*L*k)).mul(o.sub(t)).mul(t.pow(ell-1));
   ok(original.eq(f),"conditional lag/min independence");factor++;
  }
  for(let J=1;J<=17;J++){
   let m=sum(Array.from({length:J},(_,j)=>o.sub(rho).mul(o.add(t)).mul(rho.pow(j%L+2*L*Math.floor(j/L)))));
   ok(o.sub(m).eq(B(rho,L,J))&&o.sub(m).le(rho.pow(J)),"minimum truncation");tail++;
  }
 }
 // Finite inverse cycle bank, exact positive odd integer gate.
 let comp=0,gate=0,cycles=0;
 function cycleBank(a,k){
  let ans=new Map(),max=(a===3n?2:3)*k;
  function rec(as,K,C){
   if(as.length===k){
    comp++;let D=(1n<<BigInt(K))-a**BigInt(k);
    if(D<=0n||C%D!==0n)return;
    let y=C/D;if(y<=0n||y%2n===0n)return;
    let v=y;for(let q of as){let [u,h]=odd(v,a);gate++;if(h!==q)return;v=u}
    ok(v===y,"cycle closure");ok(!ans.has(y.toString()),"unique cycle word");ans.set(y.toString(),as);cycles++;return;
   }
   let remain=k-as.length-1;
   for(let q=1;K+q+remain<=max;q++)rec([...as,q],K+q,a*C+(1n<<BigInt(K)));
  }
  rec([],0,0n);return ans;
 }
 let cycleDirect=0;const banks=new Map();
 for(let a of [3n,5n])for(let k=1;k<=6;k++){
  let b=cycleBank(a,k);banks.set(`${a},${k}`,b);
  for(let y=1;y<=999;y+=2){let v=BigInt(y);for(let j=0;j<k;j++)v=odd(v,a)[0];ok(b.has(String(y))===(v===BigInt(y)),"finite cycle bank oracle");cycleDirect++}
 }
 // Compile n<=15, j<=5 from shortened parity words, no selected forward step.
 const H=15,Jmax=5;let words=[[1n,0n,0]],decoded=new Map(),wordCount=0;
 for(let m=0;m<=Math.floor(Math.log2(H))+2*Jmax;m++){
  let A=1n<<BigInt(m),M=2n*A;
  for(let [B0,C,j] of words){wordCount++;for(let n=1;n<=H;n++){let x=B0*BigInt(n)+C;if(x%M===A){let k=`${n},${j}`;ok(!decoded.has(k),"unique endpoint");decoded.set(k,x/A)}}}
  let next=[];for(let [B0,C,j] of words){next.push([B0,C,j]);if(j<Jmax)next.push([3n*B0,3n*C+A,j+1])}words=next;
 }
 ok(decoded.size===H*(Jmax+1),"complete compiled bank");
 let histories=Array.from({length:H},(_,i)=>hist(i+1)),weights=Array.from({length:H},(_,i)=>new Q(1,(2*i+1)**2)),Z=sum(weights);
 let endpoint=0;for(let n=1;n<=H;n++)for(let j=0;j<=Jmax;j++){ok(decoded.get(`${n},${j}`)===at(histories[n-1],j),"selected endpoint oracle");endpoint++}
 let returnChecks=0,intervals=0;
 for(let rho of rhos)for(let [L,J,K] of [[1,3,3],[2,2,2],[3,3,1],[4,2,1]]){
  let t=rho.pow(L),R=z,D=z,exact=z;
  for(let n=1;n<=H;n++){
   let h=histories[n-1],w=weights[n-1].div(Z),d=h.p/Number(gcd(BigInt(h.p),BigInt(L)));
   exact=exact.add(w.mul(o.sub(B(rho,L,h.T).mul(lag(t,d)))));
   for(let j=0;j<J;j++)for(let ell=1;ell<=K;ell++){
    let f=w.mul(o.sub(rho)).mul(o.add(t)).mul(rho.pow(j%L+2*L*Math.floor(j/L))).mul(o.sub(t)).mul(t.pow(ell-1));
    let y=decoded.get(`${n},${j}`),v=decoded.get(`${n},${j+ell*L}`),bank=banks.get(`3,${ell*L}`);
    ok(bank.has(y.toString())===(y===v),"return from cycle gate");returnChecks++;
    if(y===v)R=R.add(f);else D=D.add(f);
   }
  }
  ok(D.le(exact)&&exact.le(o.sub(R)),"positive paired bracket");
  let gap=o.sub(R).sub(D);
  ok(gap.eq(o.sub(o.sub(B(rho,L,J)).mul(o.sub(t.pow(K))))),"exact rectangle omission");
  ok(gap.le(rho.pow(J).add(t.pow(K))),"tail bound");intervals++;
 }
 return {conditional_pair_factor_checks:factor,minimum_tail_checks:tail,cycle_compositions:comp,cycle_valuation_checks:gate,integer_cycle_word_count:cycles,cycle_direct_oracle_checks:cycleDirect,inverse_word_entries:wordCount,compiled_labels:endpoint,paired_return_gate_checks:returnChecks,normalized_finite_mixture_brackets:intervals,exact:true};
}
console.log(JSON.stringify(bankProbe(), null, 2));
