// Run: node observer_probe.js. Exact finite cyclic character histograms and prime-log ledgers.
function observerProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},mod=(a,q)=>((a%q)+q)%q;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return Math.abs(a)}
 function hist(rows,fn){const m=new Map;for(const r of rows){const k=JSON.stringify(fn(r));m.set(k,(m.get(k)||0)+r.w)}return m}
 const Nof=rows=>rows.reduce((s,r)=>s+r.w,0);
 function factors(n,w,m){for(let p=2;p*p<=n;p++)while(n%p===0){m.set(p,(m.get(p)||0n)+w);n/=p}if(n>1)m.set(n,(m.get(n)||0n)+w)}
 function ent(rows,fn){const N=Nof(rows),m=new Map;factors(N,BigInt(N),m);for(const c of hist(rows,fn).values())factors(c,-BigInt(c),m);return m}
 const plus=(a,b)=>{const m=new Map(a);for(const[p,c]of b)m.set(p,(m.get(p)||0n)+c);return m},neg=a=>new Map([...a].map(([p,c])=>[p,-c])),sub=(a,b)=>plus(a,neg(b)),eq=(a,b)=>[...new Set([...a.keys(),...b.keys()])].every(p=>(a.get(p)||0n)===(b.get(p)||0n));
 const lg=(q,N)=>{let z=new Map;factors(q,BigInt(N),z);return z};
 const H0=r=>r.H[0],H1=r=>r.H[1],U=r=>r.u,All=r=>r.H,S=r=>r.s,constant=()=>0;
 const cond=(r,a,b)=>sub(ent(r,x=>[a(x),b(x)]),ent(r,b));
 const mi=(r,a,b)=>sub(plus(ent(r,a),ent(r,b)),ent(r,x=>[a(x),b(x)]));
 const cmi=(r,a,b,c)=>sub(plus(cond(r,a,c),cond(r,b,c)),cond(r,x=>[a(x),b(x)],c));
 let characterChecks=0,zeroChecks=0,balancedChecks=0,pairChecks=0,triples=0,ledger=0,conditional=0,selectors=0,maskMutations=0,aliasChecks=0,adaptive=0;
 const results=[];
 const configurations=[];for(const q of [8,16,32])for(const b of [2,4])configurations.push([q,b]);
 for(const q of [17,19,31])configurations.push([q,65536]);
 for(const [q,b]of configurations){
  const bp=[1,b%q,mod(b*b,q),0];bp[3]=mod(bp[2]*(b%q),q);
  for(const kind of ["haar","lock","mixture"]){
   const rows=[];
   for(let s=0;s<q;s++){let w=kind==="haar"?1:kind==="lock"?(s===0?1:0):(s===0?q+1:1);if(!w)continue;for(let u=0;u<q;u++)rows.push({s,u,w,H:bp.map(z=>mod(z*s+u,q))})}
   const N=Nof(rows),marg=hist(rows,H0),pair=hist(rows,r=>[H0(r),H1(r)]);
   ok(marg.size===q&&[...marg.values()].every(n=>n===N/q),"masked marginal uniform");pairChecks++;
   const target=new Map();
   for(const r of rows){const z=mod((b-1)*r.s,q),k=JSON.stringify(z);target.set(k,(target.get(k)||0)+r.w)}
   for(const [key,c]of pair){let [a,z]=JSON.parse(key);ok(c*q===target.get(JSON.stringify(mod(z-a,q))),"joint torus law after difference");pairChecks++}
   if(kind==="haar"){const g=gcd(b-1,q);ok(pair.size===q*q/g&&[...pair.values()].every(c=>c===g),"finite-grid determinant index");aliasChecks++}
   for(const r of rows){ok(mod(r.H[2]-(b+1)*r.H[1]+b*r.H[0],q)===0,"triple geometric resonance");triples++}
   const vectors=[];for(let a=-2;a<=2;a++)for(let c=-2;c<=2;c++)for(let e=-2;e<=2;e++)vectors.push([a,c,e,0]);
   vectors.push([b,-(b+1),1,0],[0,b,-(b+1),1],[-1,1,0,0],[1,-1,1,-1]);
   for(const h of vectors){
     const L=h.reduce((s,v)=>s+v,0),K=h.reduce((s,v,i)=>s+v*bp[i],0),actual=hist(rows,r=>mod(h.reduce((s,v,i)=>s+v*r.H[i],0),q)),expected=new Map();
     // independent reconstruction of the signed coefficient histogram from the source marginal and uniform common marker.
     const sh=hist(rows,S);for(const [s,c]of sh){ok(c%q===0,"source marginal multiplicity");for(let u=0;u<q;u++){const k=JSON.stringify(mod(K*Number(s)+L*u,q));expected.set(k,(expected.get(k)||0)+c/q)}}
     ok(actual.size===expected.size&&[...actual].every(([k,v])=>expected.get(k)===v),"exact formal characteristic distribution");characterChecks++;
     if(mod(L,q)!==0){
       const z=gcd(L,q);for(const [s]of sh){const bins=new Set;for(let u=0;u<q;u++)bins.add(mod(K*Number(s)+L*u,q));ok(bins.size===q/z,"nontrivial uniform coset");zeroChecks++}
     }else{const v=hist(rows,r=>mod(K*r.s,q));ok(actual.size===v.size&&[...actual].every(([k,c])=>v.get(k)===c),"balanced character source quotient");balancedChecks++}
   }
   const log=lg(q,N),joint=ent(rows,r=>[H0(r),H1(r)]),Hs=ent(rows,S),HU=ent(rows,U),HZ=ent(rows,r=>mod((b-1)*r.s,q));
   ok(eq(HU,log)&&eq(joint,plus(log,HZ))&&eq(mi(rows,H0,H1),sub(log,HZ)),"exact pair entropy");ledger++;
   ok(eq(ent(rows,All),joint),"four readings determined by pair on grid");ledger++;
   // The same observer record gives a conditional defect beyond the global deficit.
   const h1=ent(rows,H1),hc=cond(rows,H1,r=>[H0(r),U(r)]),I=mi(rows,H1,r=>[H0(r),U(r)]);
   ok(eq(sub(log,hc),plus(sub(log,h1),I)),"conditional/global KL decomposition");ledger++;
   if(kind==="haar"&&gcd(b,q)===1&&gcd(b-1,q)===1){
     ok(eq(mi(rows,H0,H1),new Map)&&eq(cmi(rows,H0,H1,U),log)&&eq(cond(rows,H1,r=>[H0(r),U(r)]),new Map),"subjective perfect defect, objective Haar pair");conditional++;
   }
   // Explicit branch selection on current result: selecting a branch by output changes its law even on uniform marginals.
   const chosen=rows.filter(r=>H0(r)<q/2),other=rows.filter(r=>H0(r)>=q/2);
   const c1=hist(chosen,H0),c2=hist(other,H0);
   ok([...marg].every(([k,v])=>(c1.get(k)||0)+(c2.get(k)||0)===v),"recompose actual branch weights");selectors++;
   ok(c1.size<q&&c2.size<q,"selected branch not uniform on global alphabet");selectors++;
   // A fixed unequal multiplicity pullback can be corrected by its ledger, not by unweighted averaging.
   const mapped=Array.from({length:q},(_,i)=>Math.floor(i/2)*2);
   const count=new Map;for(const j of mapped)count.set(j,(count.get(j)||0)+1);
   ok(count.size<q&&mapped.length===q,"adaptive clock map loses support");adaptive++;
   let recovered=0;for(const j of mapped)recovered+=q/count.get(j);
   ok(recovered===q*count.size,"inverse multiplicity recovers reached support only");adaptive++;
   // Independent mask mutation no longer obeys the triple law.
   const trial=[0,0,1];ok(mod(trial[2]-(b+1)*trial[1]+b*trial[0],q)!==0,"unpaired mask destroys structural resonance");maskMutations++;
   results.push({q,b,kind,weight:N,pairCells:pair.size,allCells:hist(rows,All).size,pairUniform:pair.size===q*q&&[...pair.values()].every(c=>c===N/(q*q)),subjectiveConditionalMIbits:[...cmi(rows,H0,H1,U)].reduce((s,[p,c])=>s+Number(c)*Math.log2(p),0)/N});
  }
 }
 return {characterChecks,zeroChecks,balancedChecks,pairChecks,triples,ledger,conditional,selectors,maskMutations,aliasChecks,adaptive,results};
}
console.log(JSON.stringify(observerProbe(),null,2));
