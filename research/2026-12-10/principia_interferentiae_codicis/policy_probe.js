"use strict";
const {kernel}=require("./coherent_probe.js");
function runPolicy(kernel){
 const {Q,add,mul,neg,turn,mod,gcd,lcm,reader,sum,inv}=kernel(), R=reader([2n,3n,5n,7n,11n,13n]),counts={},reports=[];
 function ok(k,v){if(!v)throw Error("FAIL "+k);counts[k]=(counts[k]||0)+1}
 function header(M,port="selector",passport="declared-comparison-register"){return {reader:"coherent_character",orientation:"forward_clock",passport,reference:"common_phase",port,M,start:0,end:0}}
 function selector(s,as,M=BigInt(s)*as.reduce((a,b)=>a*b,1n),passport="declared-comparison-register"){
   let S=BigInt(s),m=S*as.reduce((a,b)=>a*b,1n);if(M%m||as.length!==s)throw Error("bad lift");let h=header(M,"selector",passport),terms=[];
   for(let i=0;i<s;i++)for(let j=0;j<s;j++)terms.push({h,mark:`selector/${i}/${j}`,k:M/as[i]+BigInt(j)*M/S,w:Q(1,S),phase:turn(Q(-BigInt(i*j),S))});
   return {h,terms,sp:R.spectrum(h,terms),base:m,menu:[{label:"selector",k:M/S,cost:1},...as.map((a,i)=>({label:"branch/"+i,k:M/a,cost:1}))]}
 }
 function minFixed(sp,menu){let best=Infinity;for(let m=0;m<2**menu.length;m++){let L=1n,c=0;for(let i=0;i<menu.length;i++)if((m>>i)&1){L=lcm(L,sp.h.M/gcd(sp.h.M,menu[i].k));c+=menu[i].cost}if(L%sp.L===0n)best=Math.min(best,c)}return best}
 function policy(sp,menu){let memo=new Map(),M=sp.h.M;
   function rec(a,L){let key=a+"/"+L;if(memo.has(key))return memo.get(key);let d=R.decode(sp,a,L);if(d.status==="DECODED"){let v={cost:0,query:null};memo.set(key,v);return v}
    let best={cost:Infinity,query:null};for(let q of menu){let J=lcm(L,M/gcd(M,q.k));if(J===L)continue;let worst=0;for(let b=a;b<J;b+=L)worst=Math.max(worst,rec(b,J).cost);if(q.cost+worst<best.cost)best={cost:q.cost+worst,query:q.label};}
    memo.set(key,best);return best
   }return {rec,memo}
 }
 // Separate minimax recurrence on explicit candidate sets, no gcd / support / coset decoder.
 function brute(raw,M,menu){
   let vals=Array.from({length:Number(M)},(_,x)=>raw.map(t=>({w:t.w,phase:turn(add(t.phase,Q(t.k*BigInt(x),M)))})));
   let labels=[];for(let v of vals){let k=labels.findIndex(y=>R.equal(y,v));if(k<0){k=labels.length;labels.push(v)}// labels is the explicit equality oracle
   }
   const lab=vals.map(v=>labels.findIndex(y=>R.equal(y,v)));
   let memo=new Map();function go(xs){let key=xs.join(",");if(memo.has(key))return memo.get(key);if(xs.every(x=>lab[x]===lab[xs[0]]))return 0;let best=Infinity;
     for(let q of menu){let parts=new Map();for(let x of xs){let k=String(mod(q.k*BigInt(x),M));if(!parts.has(k))parts.set(k,[]);parts.get(k).push(x)}if(parts.size===1)continue;best=Math.min(best,q.cost+Math.max(...[...parts.values()].map(go)))}
     memo.set(key,best);return best
   }return go(Array.from({length:Number(M)},(_,i)=>i))
 }
 for(let [s,as] of [[2,[3n,5n]],[3,[2n,5n,7n]]]){
   let a=selector(s,as),M=a.h.M;ok("selector_global_support_full",a.sp.L===M);
   let pol=policy(a.sp,a.menu),v=pol.rec(0n,1n),fixed=minFixed(a.sp,a.menu);
   ok("strict_worst_case_adaptive_gap",v.cost===2&&fixed===s+1);ok("adaptive_query_order",v.query==="selector");
   ok("explicit_candidate_set_minimax",brute(a.terms,M,a.menu)===v.cost);
   for(let i=0;i<s;i++){let q=pol.rec(BigInt(i),BigInt(s));ok("conditional_policy_selects_relevant_branch",q.cost===1&&q.query==="branch/"+i)}
   for(let x=0n;x<M;x++){
     let i=Number(mod(x,BigInt(s))),A=as[i],expected=[{w:Q(1),phase:turn(Q(x,A))}];
     ok("selector_fourier_semantics",R.equal(R.evaluate(a.sp,x),expected));
     let L=BigInt(s)*A,ans=R.decode(a.sp,mod(x,L),L);ok("adaptive_branch_decoded",ans.status==="DECODED"&&R.equal(ans.value,expected));
   }
   for(let omit=0;omit<a.menu.length;omit++){let m=a.menu.filter((_,i)=>i!==omit);ok("missing_port_impossible_worst_case",policy(a.sp,m).rec(0n,1n).cost===Infinity);}
   reports.push({selector:s,modulus:String(M),worst_case_adaptive:v.cost,nonadaptive:fixed,states_checked:Number(M),memo_states:pol.memo.size})
 }
 // Further generic controls with unequal costs and coherent cancellations.
 for(let M of [6n,8n,12n,15n])for(let j=0;j<10;j++){
   let h=header(M),terms=Array.from({length:4},(_,i)=>({h,mark:"raw/"+i,k:BigInt(i*i+j*i),w:Q((j+2*i)%5-2),phase:Q(i*j%3,3)})),sp=R.spectrum(h,terms);
   let menu=[{label:"q2",k:2n,cost:1},{label:"q3",k:3n,cost:2},{label:"q5",k:5n,cost:3},{label:"q1",k:1n,cost:7}];
   let v=policy(sp,menu).rec(0n,1n).cost;
   ok("arbitrary_bank_minimax_oracle",v===brute(terms,M,menu));ok("adaptive_never_worse_than_fixed",v<=minFixed(sp,menu));
 }
 // Native packet lift of the same declared comparison experiment: no claim of naturally arising target.
 const forcing=n=>{let a=8n*BigInt(n);return sum([Q(4,a-7n),Q(-2,a-4n),Q(-1,a-3n),Q(-1,a-2n)])};
 let U=[Q(0)];for(let n=1;n<=513;n++)U.push(add(mul(Q(16),U.at(-1)),forcing(n)));
 let native=[];
 for(let B of [8,16,32,64,128,256]){
   let [A,q]=mul(Q(15),U[2*B+1]),E=q,Qp=1n;for(let p of [3n,5n])while(E%p===0n){E/=p;Qp*=p}
   let c=mod(A*inv(E,Qp),Qp),u=mod(A*inv(Qp,E),E),z=(A-c*E-u*Qp)/q;
   let M=Qp*16n**BigInt(B),x=mod(z*Qp+c,M),S=selector(2,[3n,5n],M,"BBP-terminal-packet");
   ok("lifted_native_target_quotient",S.sp.L===30n);let pol=policy(S.sp,S.menu),v=pol.rec(0n,1n);ok("lifted_native_adaptive_gap",v.cost===2&&minFixed(S.sp,S.menu)===3);
   let i=Number(x%2n),m=[3n,5n][i],L=2n*m,ans=R.decode(S.sp,mod(x,L),L);ok("lifted_native_selected_decode",ans.status==="DECODED"&&R.equal(ans.value,[{w:Q(1),phase:turn(Q(x,m))}]));
   native.push({B,Mbits:M.toString(2).length,branch:i,retained_modulus:String(L),worst_case_adaptive:v.cost,fixed:3});
 }
 return {scope:"Constructed coherent selector targets, exact deterministic minimax over declared static character menus. No learned prior or native signed cancellation claim.",counts,reports,native};
}
console.log(JSON.stringify(runPolicy(kernel),null,2));
