// Exact BigInt research checks. Run: node verify_analytic_collatz.js
function verifyAnalyticCollatz() {
  const assert=(x,msg)=>{if(!x)throw Error(msg)};
  const trim=p=>{while(p.length>1&&p[p.length-1]===0n)p.pop();return p};
  const add=(p,q)=>trim(Array.from({length:Math.max(p.length,q.length)},(_,i)=>(p[i]||0n)+(q[i]||0n)));
  const scale=(p,a)=>trim(p.map(x=>x*a));
  const sub=(p,q)=>add(p,scale(q,-1n));
  const mul=(p,q)=>{let r=Array(p.length+q.length-1).fill(0n);for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)r[i+j]+=p[i]*q[j];return trim(r)};
  const at=(p,x)=>p.reduceRight((v,c)=>v*x+c,0n);
  const der1=p=>p.reduce((v,c,i)=>v+BigInt(i)*c,0n);
  const eq=(p,q)=>p.length===q.length&&p.every((v,i)=>v===q[i]);
  const eqPair=(p,q)=>eq(p[0],q[0])&&eq(p[1],q[1]);
  const unit=[[1n],[0n]], rot=[[0n,1n],[1n]], w2=[1n,0n,-1n];
  function times([p,q],[r,s]){return [sub(mul(p,r),mul(w2,mul(q,s))),add(mul(p,s),mul(q,r))]}
  function power(a,k){let r=unit;k=BigInt(k);while(k){if(k&1n)r=times(r,a);k>>=1n;if(k)a=times(a,a);}return r}
  function undoT2(p) {
    assert(p.every((v,i)=>i%2===0||v===0n),"not in even polynomial subring");
    let j=Math.floor((p.length-1)/2),r=[p[2*j]],d=1n;
    while(j--){r=mul(r,[1n,1n]);d*=2n;r[0]+=d*(p[2*j]||0n);r=trim(r)}
    assert(r.every(x=>x%d===0n),"nonintegral exact polynomial decimation");
    return trim(r.map(x=>x/d));
  }
  function dec2([p,q]){
    assert(q.every((v,i)=>i%2===1?v%2n===0n:v===0n),"sine not in doubled subring");
    return [undoT2(p),undoT2(q.length===1?[0n]:trim(q.slice(1).map(v=>v/2n)))];
  }
  // Only polynomial operations and evaluation at the antipode enter the analytic step.
  function step(P){
    const a=at(P[0],-1n);
    assert(a===1n||a===-1n,"invalid character antipode");
    const b=Number((1n-a)/2n);
    return [dec2(b?times(power(P,3n),rot):P),b];
  }
  // Independent reference: three-term Chebyshev recurrences, and integer Collatz.
  const cache=[unit,rot];
  function reference(n){
    assert(n>=0n&&n<=1000n,"reference size guard");
    while(cache.length<=Number(n)){
      const k=cache.length,u=cache[k-1],v=cache[k-2];
      cache.push([sub(mul([0n,2n],u[0]),v[0]),sub(mul([0n,2n],u[1]),v[1])]);
    }
    return cache[Number(n)];
  }
  const intStep=n=>n%2n?(3n*n+1n)/2n:n/2n;
  let steps=0,capped=0,completed=0,signalChecks=0,phaseChecks=0;
  const seeds=[...Array.from({length:64},(_,i)=>i+1),73,97,127,211];
  for(const seed of seeds){
    let n=BigInt(seed),P=power(rot,n),m=0,s=0,c=0n,q=0n,clock=1n;
    // A sparse exact Laurent character carries its integer exponent. Separately check
    // the full real-polynomial phase pair below for the small 5-tick trace.
    let signal=0n,bitSignal=0n;
    assert(eqPair(P,reference(n)),"initial Chebyshev recurrence");
    for(;m<16;m++){
      if(P[0].length-1>160){capped++;break}
      const [next,b]=step(P);
      assert(b===Number(n%2n),"parity");
      n=intStep(n);
      assert(eqPair(next,reference(n)),"literal next Chebyshev pair");
      assert(at(next[1],1n)===n&&der1(next[0])===n*n,"seam jets");
      P=next;steps++;
      // Two arithmetic signal implementations: streamed affine coefficient and
      // sparse phase multiplication, independently checked against relative phase.
      c=(b?3n*c:c)+BigInt(b)*clock;q+=BigInt(b)*clock;
      signal=(b?signal*3n:signal)+BigInt(b)*clock;
      bitSignal+=BigInt(b)*clock;s+=b;clock*=2n;
      assert(clock*n===3n**BigInt(s)*BigInt(seed)+c,"literal affine identity");
      assert(signal===c&&bitSignal===q&&signal===clock*at(P[1],1n)-3n**BigInt(s)*BigInt(seed),"relative signal character");
      signalChecks++;
    }
    if(m===16)completed++;
  }
  // Independent small full polynomial signal comparison, not only exponent arithmetic.
  for(const seed of [1,2,3,5,7,9,11]){
    let P=power(rot,BigInt(seed)),initial=P,R=unit,K=rot;
    let s=0,m=0;
    for(;m<3;m++){
      const [next,b]=step(P);P=next;s+=b;
      R=times(b?power(R,3):R,b?K:unit);K=times(K,K);
      const lhs=power(P,2n**BigInt(m+1));
      const rhs=times(power(initial,3n**BigInt(s)),R);
      assert(eqPair(lhs,rhs),"full polynomial relative signal");phaseChecks++;
    }
  }
  const mod=(a,m)=>(a%m+m)%m;
  const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a<0n?-a:a};
  function inv(a,m){if(m===1n)return 0n;let r=m,s=a,t=0n,u=1n;while(s){const k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}assert(r===1n,"inverse");return mod(t,m)}
  // Signal polynomial coefficient support, grouped by exact odd count.
  // The recurrence is multiplication by a monomial plus composition z -> z^3.
  let bank=[new Set([0n])],N=1n,words=0,terminating=0;
  const basinCounts=[];
  for(let m=0;m<=12;m++){
    const residues=new Set(),hits=new Set();
    for(let s=0;s<bank.length;s++){
      const d=3n**BigInt(s);
      for(const c of bank[s]){
        words++;
        const r=mod(-inv(d,N)*c,N);
        assert(!residues.has(r),"parity-cylinder collision");residues.add(r);
        let x=r||N,z=x,actualC=0n,pow2=1n,actualS=0;
        // Check the analytic output against literal chronological branches.
        for(let j=0;j<m;j++){const b=z%2n;actualS+=Number(b);actualC=(b?3n*actualC:actualC)+b*pow2;pow2*=2n;z=intStep(z);}
        assert(actualC===c&&actualS===s&&N*z===d*x+c,"generated signal not a literal word");
        // Decode all bits from only the fixed s and additive signal.
        let cc=c,ss=s,zz=x;
        for(let j=0;j<m;j++){const b=Number(cc%2n);assert(ss>=b&&BigInt(b)===zz%2n,"word decoder");ss-=b;cc=(cc-BigInt(b)*3n**BigInt(ss))/2n;zz=intStep(zz);}
        assert(cc===0n&&ss===0,"word tail");
        if(c<N&&(N-c)%d===0n){
          const v=(N-c)/d;assert(v>0n&&!hits.has(v),"nonunique inverse seed");hits.add(v);
        }
      }
    }
    assert(BigInt(residues.size)===N,"incomplete parity partition");
    const direct=new Set();
    for(let x=1n;x<=N;x++){let y=x;for(let j=0;j<m;j++)y=intStep(y);if(y===1n)direct.add(x)}
    assert(direct.size===hits.size&&[...direct].every(x=>hits.has(x)),"inverse basin filter");
    basinCounts.push(hits.size);terminating+=hits.size;
    if(m===12)break;
    const next=Array.from({length:bank.length+1},()=>new Set());
    for(let s=0;s<bank.length;s++)for(const c of bank[s]){
      assert(!next[s].has(c),"even signal collision");next[s].add(c);
      const v=3n*c+N;assert(!next[s+1].has(v),"odd signal collision");next[s+1].add(v);
    }
    bank=next;N*=2n;
  }
  // The full curvature product decodes paired bits from highest positions.
  let jets=0;
  for(let m=0;m<=10;m++)for(let w=0;w<2**m;w++){
    const bits=Array.from({length:m},(_,j)=>(w>>j)&1);
    const ex=Array(Math.ceil(m/2)).fill(0n);let suffix=0,c=0n;
    for(let j=m-1;j>=0;j--){if(bits[j]){ex[Math.floor(j/2)]+=2n**BigInt(j%2)*3n**BigInt(suffix);c+=2n**BigInt(j)*3n**BigInt(suffix);suffix++}}
    const got=Array(m).fill(0);suffix=0;
    for(let k=ex.length-1;k>=0;k--){
      const p=3n**BigInt(suffix);assert(ex[k]%p===0n,"factor multiplicity scale");
      const v=Number(ex[k]/p),pair=({0:[0,0],1:[1,0],2:[0,1],5:[1,1]})[v];
      assert(!!pair,"invalid jet multiplicity");
      got[2*k]=pair[0];if(2*k+1<m)got[2*k+1]=pair[1];else assert(pair[1]===0,"padding");
      suffix+=pair[0]+pair[1];
    }
    assert(got.every((b,j)=>b===bits[j])&&ex.reduce((t,e,k)=>t+e*4n**BigInt(k),0n)===c,"jet factor recovery");jets++;
  }
  // Sharp finite observation conductor: paired lift difference for a fixed cylinder.
  let conductors=0;
  for(let m=0;m<=6;m++)for(let x=1n;x<=2n**BigInt(m);x++){
    let y=x,s=0;for(let j=0;j<m;j++){s+=Number(y%2n);y=intStep(y)}
    const A=2n**BigInt(m),B=3n**BigInt(s);
    for(const M of [2n,3n,4n,6n,9n,12n,15n,16n,27n]){
      const t=M/gcd(M,B);let v=x+A*t,ss=0;
      for(let j=0;j<m;j++){ss+=Number(v%2n);v=intStep(v)}
      assert(ss===s&&v-y===B*t&&mod(v-y,M)===0n,"sharp conductor sufficiency");
      if(t>1n)assert(mod(B*(t-1n),M)!==0n,"shorter lift period");
      conductors++;
    }
  }
  // A coarse even circle misses division, an odd circle misses parity.
  assert(2n%4n===6n%4n&&intStep(2n)%4n!==intStep(6n)%4n,"even circle alias");
  assert(1n%5n===6n%5n&&1n%2n!==6n%2n,"odd circle alias");
  let rejected=0;
  try{dec2(rot)}catch(e){rejected++}
  try{undoT2([0n,1n])}catch(e){rejected++}
  assert(rejected===2,"bad decimations accepted");
  return {seeds:seeds.length,analytic_steps:steps,completed_16_tick_runs:completed,degree_capped_runs:capped,signal_clock_checks:signalChecks,full_polynomial_relative_checks:phaseChecks,all_generated_words:words,inverse_basin_count_by_depth:basinCounts,total_inverse_basin_occurrences:terminating,jet_factor_recoveries:jets,finite_conductor_checks:conductors,alias_controls:2,rejected_decimations:rejected};
}
console.log(JSON.stringify(verifyAnalyticCollatz(),null,2));
