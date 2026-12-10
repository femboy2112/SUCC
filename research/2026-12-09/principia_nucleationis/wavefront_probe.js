function wavefrontProbe(){
 const A=(v,s)=>{if(!v)throw Error(s)},b=16n;
 const mod=(a,m)=>(a%m+m)%m;
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const inv=(a,m)=>{if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}A(r===1n,"inverse");return mod(x,m)};
 const ceil=(a,d)=>(a+d-1n)/d;
 const phase=(a,d)=>2*Math.PI*Number((mod(a,d)<<52n)/d)/2**52;
 const nlog=x=>{let s=x.toString(2),l=s.length,k=Math.min(l,53);return (l-1)*Math.LN2+Math.log(Number("0b"+s.slice(0,k))/2**(k-1))};
 const rnd=x=>Math.round(x*1e9)/1e9;
 const val=(a,p)=>{if(a<0n)a=-a;A(a>0n,"valuation zero");let e=0;while(a%p===0n){a/=p;e++}return e};
 const primes=(q,max)=>{let f=[];for(let p=3n;p<=BigInt(max)&&q>1n;p+=2n){if(q%p)continue;let Q=1n;while(q%p===0n){q/=p;Q*=p}f.push({p,Q})}A(q===1n,"source factors");return f};
 const phi=f=>f.reduce((s,z)=>s*(z.Q-z.Q/z.p),1n);
 const terms=[[1n,60n],[4n,-30n],[5n,-15n],[6n,-15n]];
 function force(n){
  let d=1n;for(const [j] of terms)d=lcm(d,8n*n-8n+j);
  let a=0n;for(const [j,c] of terms)a+=c*(d/(8n*n-8n+j));
  let g=gcd(a,d);return [a/g,d/g];
 }
 const counts={cofinal:0,source:0,activation:0,births:0,ambientBackward:0,alias:0,aliasVertices:0,unitIntervals:0,unitMoments:0,rootFilters:0,reverseMartingale:0,cutoffLip:0};
 for(const p of [3n,5n,7n,11n,13n,17n,31n,101n])for(let k=1;k<=6;k++){
  const n=(p**BigInt(2*k)+7n)/8n,[a,d]=force(n);
  A(val(a,p)-val(d,p)===val(60n,p)-2*k,"cofinal");counts.cofinal++;
 }
 let a=0n,D=1n,oldK=1n;const rows=[],Blist=[32,64,127,256,511,1024];
 for(let n=1;n<=2*Blist.at(-1)+1;n++){
  const [num,den]=force(BigInt(n));A(num>0n&&den%2n===1n,"source");
  const d=lcm(D,den),c=num*(d/den),K=b**BigInt(n)*d;
  a=b*(d/D)*a+c;
  const x=mod(a,K);
  A(K%oldK===0n,"nested");
  if(d>D){A(gcd(c,d/D)===1n,"primitive birth");counts.births++}
  rows.push({n,D:d,K,c,a,x,ell:K/oldK});
  oldK=K;D=d;counts.source++;
 }
 const data=[];
 for(const B of Blist){
  const N=2*B+1,terminal=rows[N-1],KN=terminal.K;
  let x=0n,sourceSum=0n;
  for(const z of rows.slice(0,N)){
   x=mod(x+z.c*(KN/z.K),KN);
   A(x===z.x*(KN/z.K),"ambient translation");counts.activation++;
  }
  for(const h of [-9n,-1n,1n,3n,16n]){
   let k=mod(h*b**BigInt(B),KN),sum=0n;
   for(let j=N-1;j>=0;j--){let z=rows[j];sum+=k*z.c*(KN/z.K);if(j>0)k=mod(k,rows[j-1].K)}
   A(mod(sum-h*b**BigInt(B)*x,KN)===0n,"global path charge");counts.ambientBackward++;
  }
  const g=gcd(terminal.a,terminal.D),q=terminal.D/g,an=terminal.a/g;
  const f=primes(q,8*N),Q=f.filter(z=>z.p===3n||z.p===5n).reduce((x,z)=>x*z.Q,1n),E=q/Q,rest=f.filter(z=>z.p!==3n&&z.p!==5n),ph=phi(rest),err=1n<<BigInt(rest.length);
  const u=mod(an*inv(Q,E),E),c=mod(an*inv(E,Q),Q),K=b**BigInt(N);
  const M=b**BigInt(B),maxk=ceil(E,M);
  A(ph>M*err,"nonvacuous prior cylinder");
  const seedrows=[];
  for(let l=0;l<8;l++){
   let k=BigInt(l)*maxk/8n;
   let tries=0;
   while(k<maxk&&gcd(u+K*k,E)!==1n&&tries<8192){k++;tries++}
   if(k>=maxk||gcd(u+K*k,E)!==1n)continue;
   const a2=an+Q*K*k;
   A(gcd(a2,q)===1n&&mod(a2-an,K)===0n&&mod(a2*inv(E,Q),Q)===c,"fixed screen seed");counts.alias++;
   let r=0,i=0;
   for(let n=B+1;n<=2*B;n++){
    const z=rows[n-1],d=z.D,ss=b**BigInt(n);
    // Compute full changed rational angle in the common denominator d*E.
    const changed=z.a*E+ss*k*d;
    A(mod(changed-z.a*E,ss*d)===0n,"exact homogeneous source shift");
    const p=phase(changed,d*E);
    r+=Math.cos(p);i+=Math.sin(p);counts.aliasVertices++;
   }
   seedrows.push({index:l,tries,mean:rnd(Math.hypot(r,i)/B)});
  }
  data.push({B,oddLogPerClock:rnd(nlog(terminal.D)/N),fullLogPerClock:rnd(nlog(KN)/N),births:rows.slice(0,N).filter(z=>z.ell>b).length,logEPerB:rnd(nlog(E)/B),logPriorLowerPerB:rnd(nlog(ph/M-err)/B),logSamplingErrorExponentPerB:rnd((2*B*Math.log(16)+nlog(err)-nlog(ph))/B),seedDiagnostics:seedrows});
 }
 // Exact hidden Fourier fiber: distinct phases form complete subgroup
 // of roots of unity with uniform multiplicity; sums over a full nontrivial
 // root subgroup vanish. Test delayed sum, not independent redraws.
 for(const K0 of [1,3,5,9,16])for(const M of [2,3,5,16,25]){
  const K=K0*M;
  for(let d=0;d<K;d++){
   const h=Array(M).fill(0);for(let j=0;j<M;j++)h[j*d%M]++;
   const q=M/Number(gcd(BigInt(d),BigInt(M)));
   A(h.filter(x=>x>0).length===q&&h.every(x=>x===0||x===M/q),"hidden root filter");
   A((q===1)===(d%M===0),"active subgroup");counts.rootFilters++;
  }
 }
 // Reverse radix conditional character mean: all b preimages cancel
 // exactly when h is not divisible by b. Use integer root counts.
 for(let h=-64;h<=64;h++)if(h%16!==0){
  const hist=Array(16).fill(0);for(let k=0;k<16;k++)hist[Number(mod(BigInt(h*k),16n))]++;
  const q=16/Number(gcd(BigInt(h),16n));A(q>1&&hist.filter(v=>v>0).length===q&&hist.every(v=>v===0||v===16/q),"reverse radix");counts.reverseMartingale++;
 }
 // Shifted unit sampling interval count, exact inclusion-exclusion.
 // Include nontrivial u and negative endpoints only via clipped [0,E].
 for(const E of [9n,15n,21n,25n,45n,105n,225n,315n,1155n]){
  const f=primes(E,Number(E)),ph=phi(f),err=1n<<BigInt(f.length),ds=[{d:1n,mu:1n}];
  for(const z of f)for(const x of ds.slice())ds.push({d:x.d*z.p,mu:-x.mu});
  for(const u of [0n,1n,E-1n,7n])for(const N of [1,3,7]){
   const c=b**BigInt(N),good=Array.from({length:Number(E)},(_,k)=>gcd(u+c*BigInt(k),E)===1n);
   A(good.filter(Boolean).length===Number(ph),"shifted units");
   for(const den of [1n,16n,32n,81n]){
    for(const lo of [0n,1n,den/2n,den-1n])if(lo<den){
     const hi=lo+1n,start=ceil(lo*E,den),end=ceil(hi*E,den);
     let actual=0n;for(let k=start;k<end;k++)if(good[Number(k)])actual++;
     let ie=0n;
     for(const {d,mu} of ds){
      const r=mod(-u*inv(c,d),d),first=start+mod(r-start,d);
      ie+=mu*(first<end?1n+(end-1n-first)/d:0n);
     }
     A(ie===actual,"unit interval exact");
     A((actual*den-ph<=err*den)&&(ph-actual*den<=err*den),"interval discrepancy");
     counts.unitIntervals++;
    }
   }
  }
 }
 // Numerical validation of exact shifted Ramanujan second moment and
 // global Lipschitz cutoff bound on small reference families.
 for(const E of [315n,1155n,15015n])for(const B of [2,3,4]){
  const f=primes(E,Number(E)),ph=Number(phi(f)),N=2*B+1,u=1n,c=b**BigInt(N),h=1n,rs=rows.slice(B,2*B),good=[];
  for(let k=0n;k<E;k++)if(gcd(u+c*k,E)===1n)good.push(k);
  const pp=rs.map(z=>phase(z.a,z.D)),vals=[];
  for(const k of good){
   let re=0,im=0;for(let j=0;j<B;j++){let v=pp[j]+phase(b**BigInt(B+1+j)*k,E);re+=Math.cos(v);im+=Math.sin(v)}
   vals.push((re*re+im*im)/(B*B));
  }
  const cE=t=>f.reduce((s,z)=>{const p=z.p,Q=z.Q;return s*(t%Q===0n?Q-Q/p:t%(Q/p)===0n?-Q/p:0n)},1n);
  let oracle=0;for(let j=0;j<B;j++)for(let l=0;l<B;l++){
   const t=mod(h*(b**BigInt(B+1+j)-b**BigInt(B+1+l))*inv(c,E),E);
   oracle+=Number(cE(t))/ph*Math.cos(pp[j]-pp[l]-phase(t*u,E));
  }
  oracle/=B*B;const avg=vals.reduce((a,v)=>a+v,0)/vals.length;
  A(Math.abs(avg-oracle)<1e-10,"Ramanujan reference second moment");counts.unitMoments++;
  const eta=.5,cut=x=>Math.max(0,Math.min(1,2*x/eta-1));
  const Lip=4*Math.PI*Number(h)*16**(2*B)/eta;
  for(let j=1;j<Math.min(good.length,200);j++){
   const d=Number(good[j]-good[j-1])/Number(E);
   A(Math.abs(cut(Math.sqrt(vals[j]))-cut(Math.sqrt(vals[j-1])))<=Lip*d+1e-10,"cutoff Lipschitz");counts.cutoffLip++;
  }
 }
 return {schema:1,counts,rows:data,notes:"Exact BigInt cofinality fixtures, native source and ambient translation, preserved terminal denominator/retained primary/binary register, root filters and interval counts. Log capacities, finitely spaced seed diagnostics, small reference Ramanujan moments and cutoff tests use floating arithmetic; not interval certificates or asymptotic validation. Near-seed controls are not the literal zero-seed path."}
}
console.log(JSON.stringify(wavefrontProbe(),null,2));
