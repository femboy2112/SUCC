// Exact local Bose/Fermi carry kernels and normalized negative-zeta jets.
function gammaCarryJetProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)},abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ck(b!==0n,"division");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sum=a=>a.reduce(add,Q(0));
 const pow=(x,n)=>n>=0?Q(x[0]**BigInt(n),x[1]**BigInt(n)):Q(x[1]**BigInt(-n),x[0]**BigInt(-n));
 const fact=[1n];for(let n=1;n<=41;n++)fact.push(fact[n-1]*BigInt(n));const choose=(n,k)=>fact[n]/(fact[k]*fact[n-k]);
 const K=32,bern=[Q(1)],series=[Q(1)];
 // Two independent recurrences: Bernoulli recurrence and formal reciprocal.
 for(let n=1;n<=K;n++){
  bern[n]=div(neg(sum(Array.from({length:n},(_,j)=>mul(Q(choose(n+1,j)),bern[j])))),Q(n+1));
  series[n]=neg(sum(Array.from({length:n},(_,j)=>mul(series[j],Q(1,fact[n-j+1])))));
  ck(eq(series[n],div(bern[n],Q(fact[n]))),"Bernoulli reciprocal");
 }
 let profiles=0,coefficients=0,jets=0;
 for(let d=2;d<=12;d++)for(let a=1;a<d;a++){
  const w=[Q(a,d),Q(d-a,d)];let alpha=[Q(1),...Array(K).fill(Q(0))];
  ck(eq(sum(w),Q(1)),"partition");
  for(let n=0;n<=K;n++){
   // t*k_w(t) from scaled reciprocal series; exponent n corresponds to t^(n-1).
   let c=sub(series[n],sum(w.map(z=>mul(pow(z,1-n),series[n]))));
   const expected=mul(sub(Q(1),sum(w.map(z=>pow(z,1-n)))),div(bern[n],Q(fact[n])));
   ck(eq(c,expected),"scaled Laurent numerator");
   if(n===0)ck(eq(c,Q(0)),"zero pole");
   if(n===1)ck(eq(c,Q(1,2)),"neutral value");
   if(n>=2&&n%2===0){
    let divisor=sub(sum(w.map(z=>pow(z,1-n))),Q(1));
    ck(eq(div(mul(c,Q(fact[n-1])),divisor),div(neg(bern[n]),Q(n))),"common negative zeta jet");
    jets++;
   }
   coefficients++;
  }
  profiles++;
 }
 // Binary identity (exp(t)+1)^-1 = Bose(t)-2 Bose(2t) via multiplication
 // of the regularized series by 1+exp(t), exact polynomial truncation.
 const f=Array.from({length:K},(_,j)=>mul(sub(Q(1),Q(2n**BigInt(j+1))),series[j+1]));
 for(let n=0;n<K;n++){
  let v=sum(Array.from({length:n+1},(_,j)=>mul(f[j],Q(j===n?2:1,fact[n-j]))));
  ck(eq(v,Q(n===0?1:0)),"Fermi exact");
 }
 return {profiles,coefficients,jets,bernoulliChecks:K,fermiChecks:K};
}
console.log(JSON.stringify(gammaCarryJetProbe(),null,2));
