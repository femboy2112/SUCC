"use strict";
function run(){
 const counts={},shells=[],controls={};function ok(k,v){if(!v)throw Error("FAIL "+k);counts[k]=(counts[k]||0)+1}function reject(k,f){let pass=false;try{f()}catch(e){pass=true}ok(k,pass)}
 const abs=a=>a<0n?-a:a,mod=(a,m)=>(a%m+m)%m,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const inv=(a,m)=>{if(m===1n)return 0n;let x=mod(a,m),y=m,u=1n,v=0n;while(y){let q=x/y;[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}if(x!==1n)throw Error("nonunit");return mod(u,m)};
 const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("denominator");if(d<0n){n=-n;d=-d}let g=gcd(n,d);return [n/g,d/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],turn=a=>Q(mod(a[0],a[1]),a[1]),sum=a=>a.reduce(add,Q(0)),lcm=(a,b)=>a/gcd(a,b)*b;
 const str=x=>x.toString();
 // Knowledge state: all compatible x in Z/M are exactly a mod L, L|M.
 function check(s){if(s.M<=0n||s.L<=0n||s.M%s.L||s.a<0n||s.a>=s.L)throw Error("invalid knowledge state")}
 function observe(s,k,y){check(s);const {M,L,a}=s,g=M/L,k0=mod(k,M),r=mod(y-k0*a,M);if(r%L)throw Error("inconsistent phase evidence");let d=gcd(g,k0);if((r/L)%d)throw Error("inconsistent phase evidence");let step=g/d,j=mod(inv(k0/d,step)*(r/L/d),step);return {M,L:L*step,a:mod(a+L*j,L*step)}}
 function decode(s,k){check(s);const g=s.M/s.L;if(k%g)throw Error("unresolved character");return mod(k*s.a,s.M)}
 function ambiguity(s,k){check(s);const g=s.M/s.L;return g/gcd(g,k)}
 function push(s,M2,A,b){check(s);if(M2<=0n||mod(A*s.M,M2))throw Error("map not well-defined");const L=gcd(M2,A*s.L);return {M:M2,L,a:mod(A*s.a+b,L)}}
 function members(s){return Array.from({length:Number(s.M/s.L)},(_,i)=>s.a+s.L*BigInt(i))}
 function equalList(a,b){return a.length===b.length&&a.every((x,i)=>x===b[i])}
 // Minimality and online observation: exact enumeration on every small cyclic model.
 for(let M=1n;M<=40n;M++)for(let x=0n;x<M;x++){
   let s={M,L:1n,a:0n},cand=members(s);
   for(let k of [0n,2n,3n,5n,16n,7n]){
    let y=mod(k*x,M);s=observe(s,k,y);cand=cand.filter(v=>mod(k*v,M)===y);ok("coset_matches_bruteforce",equalList(members(s),cand));ok("actual_state_retained",mod(x,s.L)===s.a);
    for(let h of [0n,1n,2n,3n,5n,7n,16n,30n]){
      let vals=new Set(cand.map(v=>str(mod(h*v,M))));ok("phase_ambiguity_cardinality",BigInt(vals.size)===ambiguity(s,h));
      if(vals.size===1)ok("unique_decode",str(decode(s,h))===[...vals][0]);else reject("reject_unresolved",()=>decode(s,h));
    }
   }
 }
 // Transition exact coset image and nonwell-defined arrow guard.
 for(let M=1n;M<=24n;M++)for(let L=1n;L<=M;L++)if(M%L===0n)for(let a=0n;a<L;a++)for(let m of [1n,2n,3n])for(let a0 of [0n,1n,2n,16n]){
   let s={M,L,a},M2=m*M,A=m*a0,b=m+1n,v=push(s,M2,A,b),br=[...new Set(members(s).map(x=>str(mod(A*x+b,M2))))].map(BigInt).sort((a,b)=>a<b?-1:a>b?1:0);
   ok("affine_image_coset",equalList(members(v),br))
 }
 reject("reject_bad_conductor_arrow",()=>push({M:3n,L:1n,a:0n},5n,1n,0n));
 reject("reject_inconsistent_observation",()=>observe({M:12n,L:6n,a:0n},2n,1n));
 // Typed finite-character diagrams: backward covector compiler vs forward evaluator.
 function validate(diag){
  if(diag.reader!=="finite_character"||diag.orientation!=="forward_clock"||typeof diag.passport!=="string"||!diag.passport||!diag.reference)throw Error("reader/passport/reference");
  if(!Array.isArray(diag.nodes)||diag.nodes.length===0)throw Error("nodes");
  for(let i=0;i<diag.nodes.length;i++){
   let n=diag.nodes[i];if(n.M<=0n||!Number.isSafeInteger(n.clock)||typeof n.h!=="bigint")throw Error("node");
   if(i){let a=diag.nodes[i-1];if(n.clock!==a.clock+1||typeof n.A!=="bigint"||typeof n.b!=="bigint"||n.A*a.M%n.M!==0n)throw Error("bad arrow")}
  }
 }
 function compile(diag){validate(diag);let n=diag.nodes.at(-1),k=mod(n.h,n.M),phase=Q(0);
  for(let i=diag.nodes.length-1;i>=1;i--){let y=diag.nodes[i],x=diag.nodes[i-1];phase=turn(add(phase,Q(k*y.b,y.M)));k=mod(x.h+k*y.A*x.M/y.M,x.M)}
  return {reader:diag.reader,passport:diag.passport,orientation:diag.orientation,reference:diag.reference,start:diag.nodes[0].clock,end:diag.nodes.at(-1).clock,M:diag.nodes[0].M,k,phase}
 }
 function forward(diag,s){validate(diag);let x=mod(s,diag.nodes[0].M),v=Q(diag.nodes[0].h*x,diag.nodes[0].M);
  for(let n of diag.nodes.slice(1)){x=mod(n.A*x+n.b,n.M);v=add(v,Q(n.h*x,n.M))}return turn(v)}
 function evalCompiled(diag,codec){if(diag.reader!==codec.reader||diag.passport!==codec.passport||diag.orientation!==codec.orientation||diag.reference!==codec.reference||diag.start!==codec.clock||diag.M!==codec.state.M)throw Error("interface mismatch");return turn(add(Q(decode(codec.state,diag.k),diag.M),diag.phase))}
 function costDP(M,start,goal,menu){let memo=new Map();function rec(g){if(goal%g===0n)return {cost:0,actions:[]};if(memo.has(g))return memo.get(g);let best={cost:Infinity,actions:[]};for(let a of menu){let next=gcd(g,a.k);if(next===g)continue;let r=rec(next);if(a.cost+r.cost<best.cost)best={cost:a.cost+r.cost,actions:[a.k,...r.actions]}}memo.set(g,best);return best}return rec(start)}
 // Enumerate every nonadaptive subset; compare with DP, then replay actual outcomes.
 for(let M of [6n,12n,15n,16n,24n,60n,120n])for(let goal0 of [1n,2n,3n,5n,15n]){
   let goal=gcd(M,goal0),menu=[{k:2n,cost:1},{k:3n,cost:2},{k:5n,cost:3},{k:7n,cost:7},{k:16n,cost:1},{k:1n,cost:9}];
   let dp=costDP(M,M,goal,menu),br=Infinity;for(let mask=0;mask<(1<<menu.length);mask++){let g=M,c=0;menu.forEach((a,i)=>{if(mask>>i&1){g=gcd(g,a.k);c+=a.cost}});if(goal%g===0n&&c<br)br=c}
   ok("minimum_query_cost",dp.cost===br);
   for(let x=0n;x<M;x++){let s={M,L:1n,a:0n};for(let k of dp.actions)s=observe(s,k,mod(k*x,M));ok("planned_target_decodes",decode(s,goal)===mod(goal*x,M))}
 }
 ok("unreachable_plan",costDP(15n,15n,1n,[{k:15n,cost:1}]).cost===Infinity);
 const r=n=>{let a=BigInt(8*n);return sum([Q(4,a-7n),Q(-2,a-4n),Q(-1,a-3n),Q(-1,a-2n)])};
 let src=[Q(0)],U=[Q(0)],D=[1n];
 for(let n=1;n<=513;n++){src.push(r(n));U.push(add(mul(Q(16),U.at(-1)),src[n]));D.push(lcm(D.at(-1),src[n][1]));ok("odd_native_conductor",D[n]%2n===1n)}
 ok("source_first",eq(src[1],Q(47,15)));ok("source_second",eq(src[2],Q(106,819)));
 let xs=U.map((u,i)=>mod(u[0]*(D[i]/u[1]),D[i]));
 const PASSPORT="BBP-original-four-pole/U0=0/unscaled";
 function diagram(start,hs){let nodes=hs.map((h,j)=>{let n=start+j,M=D[n],m=j?M/D[n-1]:1n;return {clock:n,M,h:BigInt(h),...(j?{A:16n*m,b:src[n][0]*(M/src[n][1])}:{})}});return {reader:"finite_character",orientation:"forward_clock",passport:PASSPORT,reference:"controlled_phase",nodes}}
 for(let n=0;n<=512;n++){
  let s={M:D[n],L:D[n],a:xs[n]},M2=D[n+1],m=M2/D[n],b=src[n+1][0]*(M2/src[n+1][1]),v=push(s,M2,16n*m,b);
  ok("native_birth_state_update",v.L===M2&&v.a===xs[n+1]);let empty=push({M:D[n],L:1n,a:0n},M2,16n*m,b);
  ok("birth_known_offset_no_new_ambiguity",empty.M/empty.L===D[n]);
 }
 for(let start of [1,2,3,8,16,32,64,128,256,480]){
  for(let len of [1,2,4,8,16]){
   let hs=Array.from({length:len+1},(_,j)=>BigInt((j*j+3*start+j)%11-5));
   let d=diagram(start,hs),c=compile(d),codec={reader:c.reader,passport:c.passport,orientation:c.orientation,reference:c.reference,clock:c.start,state:{M:c.M,L:c.M,a:xs[start]}};
   ok("native_forward_backward",eq(evalCompiled(c,codec),forward(d,xs[start])));
   let phase=turn(sum(hs.map((h,j)=>mul(Q(h),U[start+j]))));ok("native_direct_rational_character",eq(phase,forward(d,xs[start])));
   let g=gcd(c.k,c.M),L=c.M/g,compressed={...codec,state:{M:c.M,L,a:mod(xs[start],L)}};
   ok("minimal_charge_codec",eq(evalCompiled(c,compressed),phase));ok("codec_alias_allows_requested",eq(forward(d,xs[start]+L),phase));
   if(g>1n)ok("full_phase_can_separate_alias",mod(xs[start]+L,c.M)!==xs[start]);
   if(c.M>1n){let mut={...codec,clock:codec.clock+1};reject("reject_wrong_clock",()=>evalCompiled(c,mut));reject("reject_wrong_passport",()=>evalCompiled(c,{...codec,passport:"changed_seed"}));reject("reject_wrong_reference",()=>evalCompiled(c,{...codec,reference:"none"}));}
   // Different admissible seeds of this finite residue continuation, not claimed original zero.
   for(let x of [0n,1n,c.M-1n,mod(1729n,c.M)])ok("all_input_symbolic_pullback",eq(forward(d,x),turn(add(Q(c.k*x,c.M),c.phase))));
  }
 }
 let bad=diagram(1,[1n,1n]);reject("reject_reader_cast",()=>compile({...bad,reader:"wick"}));reject("reject_unmarked_phase",()=>compile({...bad,reference:""}));
 let d1=diagram(1,[1n,2n]),d2=diagram(1,[2n,1n]);ok("clocked_charge_order_matters",!eq(forward(d1,xs[1]),forward(d2,xs[1])));
 // Exact native CRT complementary winding of R=15U, terminal packet preloaded.
 for(let B of [8,16,32,64,128,256]){
  let N=2*B+1,[A,q]=mul(Q(15),U[N]),E=q,Qp=1n;
  for(let prime of [3n,5n])while(E%prime===0n){E/=prime;Qp*=prime}
  let c=mod(A*inv(E,Qp),Qp),u=mod(A*inv(Qp,E),E),z=(A-c*E-u*Qp)/q,W=16n**BigInt(B),w=mod(z+c*inv(Qp,W),W),wlock=mod(c*inv(Qp,W),W);
  ok("terminal_crt_passport",A===q*z+c*E+u*Qp);
  let checked=0,sep=0,locks=0;for(let t=1;t<=B;t++){
   let b=16n**BigInt(t),M=Qp*b,pt=mod(c*inv(b,Qp),Qp),ft=mod(w,b),fl=mod(wlock,b),v=mod(pt*b+ft*Qp,M),vl=mod(pt*b+fl*Qp,M);
   ok("native_joint_packet",v===mod(z*Qp+c,M));ok("native_lock_packet",vl===mod(c,M));
   // Current exact joint echo d=1 identifies x modulo M/gcd(M,15).
   let g=gcd(M,15n),L=M/g,s=observe({M,L:1n,a:0n},15n,mod(15n*v,M));
   ok("echo_minimal_register",s.L===L&&s.a===mod(v,L));ok("echo_blind_torsion",M/s.L===g);
   let alias=mod(v+L,M);
   if(g>1n){ok("echo_alias_ordinary_phase_differs",alias!==v);sep++;reject("echo_cannot_decode_ordinary",()=>decode(s,1n));let repaired=observe(s,1n,v);ok("ordinary_phase_repairs",repaired.L===M&&repaired.a===v)}
   // Complementary fundamental phase has numerator ft mod b; the echo kernel is entirely primary.
   ok("binary_rail_survives_echo",mod(alias*inv(Qp,b),b)===ft);
   ok("binary_readout_via_echo",decode(s,Qp)===mod(Qp*v,M)); // Qp multiple of g.
   if(t>1){let b2=b/16n,M2=M/16n,s2=push(s,M2,1n,0n),v2=mod(v,M2);
    let pp=mod(c*inv(b2,Qp),Qp),ff=mod(w,b2);
    ok("native_restriction_step",v2===mod(pp*b2+ff*Qp,M2));
    ok("echo_codec_natural_update",s2.L===M2/g&&s2.a===mod(v2,s2.L));
   }
   for(let d=1;d<=Math.min(8,t);d++)for(let h of [1n,3n,5n,16n]){
     let k=h*(16n**BigInt(d)-1n);ok("all_lag_echo_decodes",decode(s,k)===mod(k*v,M));
     if(g>1n)ok("all_lag_echo_alias",mod(k*alias,M)===mod(k*v,M));
     let target=mod(k*vl,M);if(target!==mod(k*v,M))locks++;checked++;
   }
  }
  // Fundamental port plus past shift d0: exact size of delayed-only observation quotient.
  for(let d0=0;d0<=B;d0++){let M=Qp*W,k=16n**BigInt(d0),g=gcd(M,k);ok("delayed_only_memory",M/g===Qp*16n**BigInt(B-d0));}
  shells.push({B,N,primary_conductor:str(Qp),echo_kernel:str(gcd(Qp,15n)),packet_conductor_bits:(Qp*W).toString(2).length,echo_register_bits:(Qp*W/gcd(Qp,15n)).toString(2).length,echo_tests:checked,ordinary_phase_aliases:sep,selected_vs_lock_distinct_echoes:locks});
 }
 // Character polynomial support cancellation, checked by an exact finite-field DFT analogue.
 // p prime, M|p-1, omega of exact order M. Complex proof is independent.
 for(let [M,P,omega] of [[4n,17n,4n],[6n,13n,4n],[8n,17n,2n],[12n,13n,2n]]){
  function power(a,k){let v=1n;while(k){if(k&1n)v=mod(v*a,P);a=mod(a*a,P);k>>=1n}return v}
  ok("finite_field_root_order",power(omega,M)===1n&&Array.from({length:Number(M-1n)},(_,i)=>BigInt(i+1)).every(k=>power(omega,k)!==1n));
  for(let terms of [[[1n,1n],[1n,-1n]],[[2n,1n],[4n,2n]],[[1n,1n],[-1n,1n]],[[0n,4n],[M+2n,1n],[2n,-1n]],[[3n,1n],[5n,-2n]]]){
   let co=new Map();for(let [k,v] of terms){let h=mod(k,M);co.set(h,mod((co.get(h)??0n)+v,P))}
   let g=M;for(let [h,v] of co)if(v)g=gcd(g,h);let L=M/g;
   const val=x=>mod(terms.reduce((s,[k,v])=>s+v*power(omega,mod(k*x,M)),0n),P);
   for(let x=0n;x<M;x++)for(let y=0n;y<M;y++){let translated=Array.from({length:Number(M)},(_,i)=>BigInt(i)).every(t=>val(x+t)===val(y+t));ok("translated_polynomial_quotient",translated===(mod(x,L)===mod(y,L)))}
  }
 }
 // Non-translation-closed aggregate e(x)+e(-x) can identify x and -x, despite full Fourier support.
 controls.cosine_alias={modulus:8,states:[1,7],support_gcd:1,reason:"equal cosine, distinct fundamental character; translate by one separates"};
 controls.phase_seed_alias="Integer-shifted unwrapped seed has same fixed residue diagram; source passport is separate.";
 return {scope:"Exact BigInt/rational finite-character codec, exhaustive small cyclic comparison families and source-specific native replay. No numerical phase approximation, no full native suite or asymptotic proof.",counts,shells,controls};
}
console.log(JSON.stringify(run(),null,2));
