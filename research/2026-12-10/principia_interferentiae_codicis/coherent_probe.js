"use strict";
function kernel(){
 const abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a},lcm=(a,b)=>a/gcd(a,b)*b;
 const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}let g=gcd(n,d);return[n/g,d/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],turn=a=>Q(mod(a[0],a[1]),a[1]),sum=a=>a.reduce(add,Q(0)),str=a=>a.map(String).join("/");
 function inv(a,m){if(m===1n)return 0n;let x=mod(a,m),y=m,u=1n,v=0n;while(y){let q=x/y;[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}if(x!==1n)throw Error("nonunit");return mod(u,m)}
 function prime(p){if(typeof p!=="bigint"||p<2n||p>1000000n)return false;for(let d=2n;d*d<=p;d++)if(p%d===0n)return false;return true}
 function reader(primes){
  if(!Array.isArray(primes)||new Set(primes.map(String)).size!==primes.length||!primes.every(prime))throw Error("invalid prime bank");
  let checked=new Set(["1"]),cache=new Map([["1",Q(1)]]);
  function complete(q){if(q<=0n)throw Error("bad conductor");let key=String(q);if(checked.has(key))return;let r=q;for(let p of primes)while(r%p===0n)r/=p;if(r!==1n)throw Error("unfactored phase conductor");checked.add(key)}
  function ramanujan(q){let key=String(q);if(cache.has(key))return cache.get(key);complete(q);let r=q,v=Q(1);for(let p of primes)if(r%p===0n){r/=p;if(r%p===0n){v=Q(0);break}v=mul(v,Q(-1,p-1n))}cache.set(key,v);return v}
  // Coefficient of a character: list of rational-weight roots of unity. No numerical trigonometry.
  function energy(terms){let C=1n;for(let t of terms){complete(t.phase[1]);C=lcm(C,t.phase[1])}
   let rows=terms.filter(t=>t.w[0]!==0n).map(t=>({w:t.w,a:mod(t.phase[0]*(C/t.phase[1]),C)}));let E=Q(0);
   for(let i=0;i<rows.length;i++){let x=rows[i];E=add(E,mul(x.w,x.w));for(let j=0;j<i;j++){let y=rows[j],q=C/gcd(C,x.a-y.a),r=ramanujan(q);if(r[0])E=add(E,mul(Q(2),mul(mul(x.w,y.w),r)))}}
   if(E[0]<0n)throw Error("negative trace energy");return E
  }
  function header(h){if(!h||h.reader!=="coherent_character"||h.orientation!=="forward_clock"||typeof h.M!=="bigint"||h.M<=0n||!Number.isSafeInteger(h.start)||!Number.isSafeInteger(h.end)||h.end<h.start||typeof h.passport!=="string"||!h.passport||typeof h.reference!=="string"||!h.reference||typeof h.port!=="string"||!h.port)throw Error("typed header");complete(h.M);return h}
  function same(a,b){header(a);header(b);return ["reader","orientation","M","start","end","passport","reference","port"].every(k=>a[k]===b[k])}
  function spectrum(h,terms){header(h);let groups=new Map(),seen=new Set();
   for(let t of terms){if(!same(h,t.h)||typeof t.mark!=="string"||!t.mark||seen.has(t.mark)||typeof t.k!=="bigint")throw Error("path/header mismatch or duplicate mark");seen.add(t.mark);let k=mod(t.k,h.M),phase=turn(Q(...t.phase)),w=Q(...t.w);complete(phase[1]);let key=String(k);if(!groups.has(key))groups.set(key,[]);groups.get(key).push({...t,k,phase,w})}
   let kept=[],cancelled=[],g=h.M;for(let ts of groups.values()){let E=energy(ts);let row={k:ts[0].k,terms:ts,E};if(E[0]){kept.push(row);g=gcd(g,row.k)}else cancelled.push(row)}
   kept.sort((a,b)=>a.k<b.k?-1:a.k>b.k?1:0);return {h,kept,cancelled,rawCount:terms.length,g,L:h.M/g}
  }
  function compile(h,diag){header(h);
   if(!diag||diag.passport!==h.passport||diag.reference!==h.reference||diag.orientation!==h.orientation||diag.reader!=="finite_character"||!Array.isArray(diag.nodes)||!diag.nodes.length)throw Error("wrong diagram boundary");
   let ns=diag.nodes;if(ns[0].M!==h.M||ns[0].clock!==h.start||ns.at(-1).clock!==h.end)throw Error("wrong clock/conductor");for(let i=0;i<ns.length;i++){let n=ns[i];if(typeof n.M!=="bigint"||n.M<=0n||typeof n.h!=="bigint"||n.clock!==h.start+i)throw Error("bad node");complete(n.M);if(i&&(typeof n.A!=="bigint"||typeof n.b!=="bigint"||mod(n.A*ns[i-1].M,n.M)))throw Error("bad arrow")}
   let k=mod(ns.at(-1).h,ns.at(-1).M),phase=Q(0);for(let i=ns.length-1;i>0;i--){let n=ns[i],prev=ns[i-1];phase=turn(add(phase,Q(k*n.b,n.M)));k=mod(prev.h+k*n.A*prev.M/n.M,prev.M)}
   return {h,mark:diag.mark,k,phase:turn(add(phase,diag.phase??Q(0))),w:Q(...diag.w)}
  }
  function evaluate(s,x){return s.kept.flatMap(r=>r.terms.map(t=>({w:t.w,phase:turn(add(t.phase,Q(t.k*x,s.h.M)))})))}
  function restrict(s,a,L){let M=s.h.M;if(typeof L!=="bigint"||L<=0n||M%L||a<0n||a>=L)throw Error("bad coset");let h={...s.h,M:M/L};return spectrum(h,s.kept.flatMap(r=>r.terms.map(t=>({...t,h,k:mod(t.k,h.M),phase:turn(add(t.phase,Q(t.k*a,M)))}))))}
  function decode(s,a,L){let t=restrict(s,a,L);if(t.kept.some(r=>r.k!==0n))return {status:"UNRESOLVED",restricted:t};return {status:"DECODED",value:evaluate(t,0n),restricted:t}}
  function intensity(s){let h={...s.h,port:s.h.port+"/intensity"};let rows=s.kept.flatMap(r=>r.terms),ts=[];for(let i=0;i<rows.length;i++)for(let j=0;j<rows.length;j++){let a=rows[i],b=rows[j];ts.push({h,mark:"pair:"+i+":"+j,k:a.k-b.k,w:mul(a.w,b.w),phase:turn(sub(a.phase,b.phase))})}return spectrum(h,ts)}
  function equal(a,b){return energy([...a,...b.map(t=>({...t,w:neg(t.w)}))])[0]===0n}
  return {complete,ramanujan,energy,spectrum,compile,evaluate,restrict,decode,intensity,equal}
 }
 return {Q,add,neg,sub,mul,eq,turn,sum,str,mod,gcd,lcm,inv,prime,reader}
}
function run(){
 const {Q,add,neg,sub,mul,eq,turn,sum,str,mod,gcd,lcm,inv,prime,reader}=kernel();const counts={},out={};function ok(k,v){if(!v)throw Error("FAIL "+k);counts[k]=(counts[k]||0)+1}function reject(k,f){let b=false;try{f()}catch(e){b=true}ok(k,b)}
 const bank=Array.from({length:2000},(_,i)=>BigInt(i+2)).filter(prime),R=reader(bank),small=reader([2n,3n,5n,7n]);
 // Independent exact polynomial oracle for small cyclotomic conductors.
 const polys=new Map();function divide(a,b){let r=a.slice(),q=Array(Math.max(0,a.length-b.length+1)).fill(0n);for(let i=r.length-1;i>=b.length-1;i--){let v=r[i],j=i-b.length+1;q[j]=v;for(let k=0;k<b.length;k++)r[j+k]-=v*b[k]}return {q,r:r.slice(0,b.length-1)}}
 function phi(n){if(polys.has(n))return polys.get(n);let p=Array(n+1).fill(0n);p[0]=-1n;p[n]=1n;for(let d=1;d<n;d++)if(n%d===0){let a=divide(p,phi(d));if(a.r.some(x=>x))throw Error("oracle nonexact");p=a.q}polys.set(n,p);return p}
 function polyZero(ts){let C=1n,D=1n;for(let t of ts){C=lcm(C,t.phase[1]);D=lcm(D,t.w[1])}if(C>120n)throw Error("oracle aperture");let a=Array(Number(C)).fill(0n);for(let t of ts)a[Number(mod(t.phase[0]*(C/t.phase[1]),C))]+=t.w[0]*(D/t.w[1]);return !divide(a,phi(Number(C))).r.some(x=>x)}
 const term=(w,n,d=1n)=>({w:Q(w),phase:turn(Q(n,d))});
 for(let n=1;n<=60;n++){let M=BigInt(n);for(let j=0;j<37;j++){let ts=Array.from({length:j%8+1},(_,i)=>({w:Q((i*i+3*j*i+j)%9-4,(i+j)%3+1),phase:Q((i*i*(j+1)+j*j+2*i)%n,n)}));ok("trace_vs_cyclotomic_division",(R.energy(ts)[0]===0n)===polyZero(ts))}
  for(let p of bank)if(M%p===0n){let ts=Array.from({length:Number(p)},(_,j)=>term(1,BigInt(j),p));ok("prime_polygon_trace",R.energy(ts)[0]===0n);ok("prime_polygon_oracle",polyZero(ts));ts.pop();ok("missing_polygon_vertex",R.energy(ts)[0]!==0n)}
 }
 reject("unknown_factor_rejected",()=>small.energy([term(1,1n,11n)]));reject("fake_prime_rejected",()=>reader([9n]));
 const head=(M,start=0,end=start,passport="fixture",port="readout")=>({reader:"coherent_character",orientation:"forward_clock",passport,reference:"common_phase",port,M,start,end});
 const path=(h,mark,k,w=Q(1),phase=Q(0))=>({h,mark,k:BigInt(k),w,phase});
 for(let M of [6n,8n,12n,15n,16n,24n,30n]){let h=head(M);for(let j=0;j<15;j++){
  let ts=Array.from({length:j%6+1},(_,i)=>path(h,"p"+i,BigInt((j*i+i*i)%Number(M)),Q((i+2*j)%5-2),Q((i*j+1)%6,6)));let s=R.spectrum(h,ts);
  for(let x=0n;x<M;x++){let raw=ts.map(t=>({w:t.w,phase:turn(add(t.phase,Q(t.k*x,M)))}));let compiled=R.evaluate(s,x);ok("compiled_semantic_equality",polyZero([...raw,...compiled.map(t=>({...t,w:neg(t.w)}))]));}
  for(let a=0n;a<M;a++){let invariant=true;for(let x=0n;x<M&&invariant;x++)invariant=polyZero([...R.evaluate(s,x),...R.evaluate(s,mod(x+a,M)).map(t=>({...t,w:neg(t.w)}))]);ok("minimal_translation_stabilizer",invariant===(a%s.L===0n))}
  for(let L=1n;L<=M;L++)if(M%L===0n)for(let a=0n;a<L;a++){let d=R.decode(s,a,L),v=R.evaluate(s,a),constant=true;for(let x=a+L;x<M&&constant;x+=L)constant=polyZero([...v,...R.evaluate(s,x).map(t=>({...t,w:neg(t.w)}))]);ok("coset_decision_complete",(d.status==="DECODED")===constant);if(constant)ok("decoded_constant_correct",R.equal(d.value,v))}
 }}
 let h=head(12n),s=R.spectrum(h,[path(h,"a",1),path(h,"b",5,Q(-1))]);ok("alias_requires_new_cancellation",s.L===12n&&R.decode(s,0n,3n).status==="DECODED");ok("wrong_coset_not_decoded",R.decode(s,1n,3n).status==="UNRESOLVED");ok("zero_coset_value",R.energy(R.decode(s,0n,3n).value)[0]===0n);
 let i=R.intensity(R.spectrum(h,[path(h,"phase",1)]));ok("intensity_erases_absolute_charge",i.L===1n);let ref=R.intensity(R.spectrum(h,[path(h,"ref",0),path(h,"phase",1)]));ok("reference_restores_charge",ref.L===12n);
 for(let x=0n;x<h.M;x++){let a=R.evaluate(s,x),b=R.evaluate(R.intensity(s),x),raw=a.flatMap(u=>a.map(v=>({w:mul(u.w,v.w),phase:turn(sub(u.phase,v.phase))})));ok("intensity_semantics",R.equal(b,raw))}
 reject("duplicate_mark",()=>R.spectrum(h,[path(h,"p",0),path(h,"p",1)]));reject("wrong_source",()=>R.spectrum(h,[path({...h,passport:"mutant"},"p",0)]));reject("wrong_reference",()=>R.spectrum(h,[path({...h,reference:"other"},"p",0)]));reject("wrong_port",()=>R.spectrum(h,[path({...h,port:"which_path"},"p",0)]));
 // Literal source; no external root/digit input. Factor only using validated small primes.
 const forcing=n=>{let a=8n*BigInt(n);return sum([Q(4,a-7n),Q(-2,a-4n),Q(-1,a-3n),Q(-1,a-2n)])};
 let U=[Q(0)],D=[1n],F=[Q(0)];for(let n=1;n<=513;n++){let r=forcing(n);F.push(r);U.push(add(mul(Q(16),U.at(-1)),r));D.push(lcm(D.at(-1),r[1]));}
 let polygons=[],unavailable=[];
 for(let n=1;n<=64;n++){let r=F[n+1],p=bank.find(p=>r[1]%p===0n&&p<=31n);if(!p){unavailable.push(n);continue}
  let h=head(D[n],n,n+1,"BBP-original-four-pole/U0=0/unscaled","common_port"),a=16n*D[n+1]/D[n],b=r[0]*(D[n+1]/r[1]);
  const mk=(j,k,mark)=>({reader:"finite_character",passport:h.passport,reference:h.reference,orientation:h.orientation,mark,w:Q(1),nodes:[{M:D[n],clock:n,h:k-16n*j},{M:D[n+1],clock:n+1,h:j,A:a,b}]});
  const diags=Array.from({length:Number(p)},(_,j)=>mk(BigInt(j)*(r[1]/p),1n,"polygon/"+j));diags.push(mk(0n,3n,"survivor"));
  let ts=diags.map(d=>R.compile(h,d)),sp=R.spectrum(h,ts);ok("native_polygon_cancels",sp.cancelled.length===1&&sp.cancelled[0].k===1n&&sp.cancelled[0].terms.length===Number(p));ok("native_survivor_support",sp.kept.length===1&&sp.kept[0].k===3n&&sp.L===D[n]/3n);
  let before=R.spectrum(h,ts.slice(1));ok("native_missing_path_restores_full_register",before.L===D[n]);ok("native_resolved_which_path_no_cancellation",ts.slice(0,-1).every(t=>R.spectrum(h,[t]).L===D[n]));
  for(let x of [0n,1n,mod(U[n][0]*(D[n]/U[n][1]),D[n]),D[n]-1n]){
    let raw=diags.map(d=>{let [v,w]=d.nodes,y=mod(w.A*x+w.b,w.M);return {w:d.w,phase:turn(add(Q(v.h*x,v.M),Q(w.h*y,w.M)))}});ok("native_forward_vs_compiled",R.equal(raw,R.evaluate(sp,x)));ok("native_polygon_direct",R.energy(raw.slice(0,-1))[0]===0n)
  }
  polygons.push({n,p:String(p),Mbits:D[n].toString(2).length,raw_paths:diags.length,compression_factor:String(D[n]/sp.L)})
 }
 ok("native_polygon_coverage",polygons.length>40);out.polygons={tested:polygons.length,unavailable,examples:polygons.slice(0,12)};
 // Native joint terminal packet: exact arithmetic, not an online sensor. Compare deleted winding.
 const packetReader=reader([2n,3n,5n]);let shells=[];
 function v2(n){if(!n)return null;let v=0;while(n%2n===0n){v++;n/=2n}return v}
 for(let B of [8,16,32,64,128,256]){
  let N=2*B+1,[A,q]=mul(Q(15),U[N]),E=q,Qp=1n;for(let p of [3n,5n])while(E%p===0n){E/=p;Qp*=p}
  let c=mod(A*inv(E,Qp),Qp),u=mod(A*inv(Qp,E),E),z=(A-c*E-u*Qp)/q,W=16n**BigInt(B),w=mod(z+c*inv(Qp,W),W),lock=mod(c*inv(Qp,W),W);ok("native_crt",A===q*z+c*E+u*Qp);ok("binary_winding_matches",mod((z*Qp+c)*inv(Qp,W),W)===w);
  let row={B,N,Q:String(Qp),w_v2:v2(w),lock_v2:v2(lock),checks:[]};
  for(let [label,num,word] of [["selected",z*Qp+c,w],["deleted",c,lock]]){
   for(let d of [1,2,4,8])for(let h of [1n,3n,5n,16n]){
    let ell=h*(16n**BigInt(d)-1n),ts=[],high=[],low=[],vv=v2(word),ve=v2(ell);
    for(let t=1;t<=B;t++){let M=Qp*16n**BigInt(t),phase=turn(Q(ell*num,M)),v=v2(phase[1]),expected=vv===null?0:Math.max(0,4*t-vv-ve);ok("binary_depth_denominator",v===expected);let a={w:Q(1,B),phase};ts.push(a);(v>=2?high:low).push(a)}
    // Trace orthogonality of high depths, verified both pairwise on adjacent/low and full energy.
    let exact=packetReader.energy(ts),lowE=packetReader.energy(low),pred=add(lowE,Q(high.length,BigInt(B)*BigInt(B)));ok("native_trace_depth_decomposition",eq(exact,pred));if(high.length)ok("native_nonzero_coherent_clock_sum",exact[0]>0n);
    // All terms of signed paired-clock echo with high depth are nonzero exact algebraic components.
    if(d===1&&h===1n)row.checks.push({label,high:high.length,low:low.length,trace_energy:str(exact),low_trace_energy:str(lowE)});
   }
  }
  let M=Qp*W,hdr=head(M,0,0,"BBP-terminal-packet","echo_bank"),terms=[];for(let d=1;d<B;d++)for(let h of [1n,3n,5n,16n])terms.push(path(hdr,"echo/"+h+"/"+d,h*(16n**BigInt(d)-1n)));
  let sp=packetReader.spectrum(hdr,terms);ok("native_echo_bank_distinct_charges",sp.kept.length===terms.length&&sp.cancelled.length===0);ok("native_echo_bank_no_extra_compression",sp.g===gcd(Qp,15n));row.echo_bank_terms=terms.length;row.echo_register_factor=String(sp.g);shells.push(row)
 }
 out.shells=shells;return {scope:"Exact rational weights and rational turns, complete validated prime banks, finite source comparisons. No floating phase or asymptotic assertion.",counts,...out};
}
if(typeof module!=="undefined")module.exports={kernel,run};
if(typeof require==="undefined"||require.main===module)console.log(JSON.stringify(run(),null,2));
