"use strict";
function run(){
  const counts={},rows=[];function ok(k,v){if(!v)throw Error("FAIL "+k);counts[k]=(counts[k]||0)+1}
  const abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
  const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}let g=gcd(n,d);return [n/g,d/g]};
  const add=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),le=(a,b)=>a[0]*b[1]<=b[0]*a[1],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],turn=a=>Q(mod(a[0],a[1]),a[1]),sum=a=>a.reduce(add,Q(0)),str=a=>a.map(String).join("/");
  // The controller sees a prefix state, clock, and the known source rule. No terminal chart.
  function source(n){let x=8n*BigInt(n);return sum([Q(6n,(x-7n)*(x-4n)),Q(4n,(x-7n)*(x-3n)),Q(5n,(x-7n)*(x-2n))])}
  function literal(n){let x=8n*BigInt(n);return sum([Q(4,x-7n),Q(-2,x-4n),Q(-1,x-3n),Q(-1,x-2n)])}
  const tau=n=>Q(1,BigInt(8*n+1)*BigInt(8*n+2));
  const pow=n=>16n**BigInt(n);
  function tail(n,K){let lo=Q(0);for(let j=1;j<=K;j++)lo=add(lo,mul(Q(1,pow(j)),source(n+j)));return [lo,add(lo,mul(Q(1,pow(K)),tau(n+K)))]}
  function certificate(n,u,charges,K){
    // k is the unreduced integer charge for a continuous phase. The constant is the future forcing contraction.
    let k=0n,constant=Q(0),offsets=[Q(0)],forecast=[u];
    for(let j=1;j<charges.length;j++){offsets.push(add(mul(Q(16),offsets.at(-1)),source(n+j)));forecast.push(add(mul(Q(16),forecast.at(-1)),source(n+j)))}
    for(let j=0;j<charges.length;j++){k+=charges[j]*pow(j);constant=add(constant,mul(Q(charges[j]),offsets[j]))}
    let centre=add(mul(Q(k),u),constant),lo=centre,hi=centre,width0=Q(0);
    for(let j=0;j<charges.length;j++){
      let h=charges[j],[a,b]=tail(n+j,K);if(h<0n)[a,b]=[b,a];
      lo=add(lo,mul(Q(h),a));hi=add(hi,mul(Q(h),b));
      width0=add(width0,mul(Q(abs(h),pow(K)),tau(n+j+K)));
    }
    return {k,constant,centre,lo,hi,width0,forecast}
  }
  // Independent full chronological literal recurrence used only as evaluation oracle.
  let horizon=560,raw=[Q(0)];for(let n=1;n<=horizon;n++){let r=literal(n),t=source(n);ok("literal_positive_rewrite",eq(t,r)&&r[0]>0n);ok("tail_term_upper",le(r,Q(15,BigInt(8*n-7)*BigInt(8*n-6))));raw.push(add(mul(Q(16),raw.at(-1)),r))}
  // Construct prefix independently with no access to raw or any terminal chart. Forecast on later clocks.
  let checkpoints=[32,64,128,256,512],state=Q(0),clock=0;
  for(let n of checkpoints){while(clock<n){clock++;state=add(mul(Q(16),state),source(clock))}
   ok("prefix_authentication",eq(state,raw[n]));
   let local=0,maxWidth=Q(0);
   for(let d of [1,2,4,8,16,32])for(let h of [1n,3n,-5n])for(let kind of ["echo","terminal","mixed"]){
    let ch=Array(d+1).fill(0n);ch[d]=h;if(kind==="echo")ch[0]=-h;else if(kind==="mixed"){ch[0]=2n*h;ch[Math.floor(d/2)]+=3n}
    let c=certificate(n,state,ch,8);
    let exact=Q(0);for(let j=0;j<=d;j++){exact=add(exact,mul(Q(ch[j]),raw[n+j]));ok("heldout_state_forecast",eq(c.forecast[j],raw[n+j]))}
    ok("heldout_compiled_word",eq(c.centre,exact));ok("certificate_exact_width",eq(sub(c.hi,c.lo),c.width0));
    // independent deep-tail enclosures from literal source directly, at each port.
    let lo=exact,hi=exact;
    for(let j=0;j<=d;j++){
     let hj=ch[j],s=Q(0);for(let l=1;l<=16;l++)s=add(s,mul(Q(1,pow(l)),literal(n+j+l)));
     let a=s,b=add(s,mul(Q(1,pow(16)),tau(n+j+16)));if(hj<0n)[a,b]=[b,a];
     lo=add(lo,mul(Q(hj),a));hi=add(hi,mul(Q(hj),b));
    }
    ok("deep_tail_nested_certificate",le(c.lo,lo)&&le(hi,c.hi)&&le(lo,hi));
    ok("eight_step_interval_tight",le(c.width0,Q(1,1000000000000n)));
    if(kind==="echo")ok("echo_unreduced_charge",c.k===h*(pow(d)-1n));
    let mutant=certificate(n,add(state,Q(1,19)),ch,8);
    ok("changed_seed_transport",eq(sub(mutant.centre,c.centre),Q(c.k,19)));
    if(le(maxWidth,c.width0))maxWidth=c.width0;local++;
   }
   // Raw phase error propagation is k delta; reducing k mod conductor is valid only on discrete lattice.
   for(let M of [3n,5n,15n,17n]){let x=Q(1,M),xPert=add(x,Q(1,2n*M));ok("lattice_charge_constant",eq(turn(mul(Q(M),x)),Q(0)));ok("off_lattice_charge_alias",eq(turn(mul(Q(M),xPert)),Q(1,2)));}
   rows.push({prefix:n,forecasts:local,maximum_interval_width:str(maxWidth),width_upper_decimal:Number((maxWidth[0]*10n**24n+maxWidth[1]-1n)/maxWidth[1])/1e24});
  }
  return {scope:"Chronological prefix-only finite forecasts using authenticated future forcing evaluations; held-out clocks are independent implementation comparisons, not stochastic validation or an infinite proof. Exact rational intervals for completed character turns, not exact completed pi digits.",counts,rows};
}
console.log(JSON.stringify(run(),null,2));
