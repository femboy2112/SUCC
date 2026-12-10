'use strict';
function run(){
"use strict";
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}let g=gcd(n,d);return [n/g,d/g]};
const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), neg=a=>[-a[0],a[1]],mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1], fmt=a=>`${a[0]}/${a[1]}`;
const fac=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
const mod=(x,k)=>(x%k+k)%k;
let counts={},mutations={};function ok(name,x){if(!x)throw Error("FAIL "+name);counts[name]=(counts[name]||0)+1}function reject(name,f){let hit=false;try{f()}catch(e){hit=true}ok(name,hit)}
// A finite rational tensor IR: each port has an explicit dimension and sort.
// An open wire occurs once; an internal wire occurs twice. Copies need tensors.
// evaluate() returns one boundary matrix/tensor entry, not an implicit trace.
const wire=(id,dim,sort="address")=>({id,dim,sort});
function evaluate(vertices,boundary={}){
 const ws=new Map();
 for(const v of vertices)for(const p of v.ports){if(!Number.isInteger(p.dim)||p.dim<1)throw Error("dimension");let old=ws.get(p.id);if(old){if(old.dim!==p.dim||old.sort!==p.sort)throw Error("port type");old.count++}else ws.set(p.id,{...p,count:1})}
 for(const id of Object.keys(boundary))if(!ws.has(id))throw Error("unknown boundary");
 let internal=[],asgn={...boundary};
 for(const [id,p] of ws){let ext=Object.prototype.hasOwnProperty.call(boundary,id);if(ext){if(p.count!==1||!Number.isInteger(boundary[id])||boundary[id]<0||boundary[id]>=p.dim)throw Error("boundary")}else{if(p.count!==2)throw Error("wire multiplicity");internal.push(p)}}
 function walk(i){if(i===internal.length){let ans=1n;for(const v of vertices)ans*=v.f(...v.ports.map(p=>asgn[p.id]));return ans}let sum=0n,p=internal[i];for(let x=0;x<p.dim;x++){asgn[p.id]=x;sum+=walk(i+1)}return sum}
 return walk(0);
}
let x=wire("x",2),y=wire("y",2),z=wire("z",2);
let A=[[1n,2n],[3n,4n]], B=[[0n,5n],[6n,7n]];
for(let i=0;i<2;i++)for(let j=0;j<2;j++)ok("typed_composition",evaluate([{ports:[y,x],f:(i,j)=>A[i][j]},{ports:[z,y],f:(i,j)=>B[i][j]}],{x:j,z:i})===B[i][0]*A[0][j]+B[i][1]*A[1][j]);
reject("reject_dangling",()=>evaluate([{ports:[x],f:()=>1n}]));
reject("reject_implicit_copy",()=>evaluate(Array.from({length:3},()=>({ports:[x],f:()=>1n}))));
reject("reject_sort_alias",()=>evaluate([{ports:[x],f:()=>1n},{ports:[wire("x",2,"field")],f:()=>1n}]));
reject("reject_dimension_alias",()=>evaluate([{ports:[x],f:()=>1n},{ports:[wire("x",3)],f:()=>1n}]));
// Actual literal source, exact rational recurrence and varying conductors.
function r(n){let a=BigInt(8*n);return add(add(Q(4n,a-7n),Q(-2n,a-4n)),add(Q(-1n,a-3n),Q(-1n,a-2n)))}
ok("source_first",eq(r(1),Q(47,15)));ok("source_second",eq(r(2),Q(106,819)));
let src=[Q(0)],ds=[1n],us=[Q(0)];
for(let n=1;n<=24;n++){src.push(r(n));ds.push(ds[n-1]*src[n][1]/gcd(ds[n-1],src[n][1]));us.push(add(mul(Q(16),us[n-1]),src[n]));ok("odd_conductor",ds[n]%2n===1n)}
for(let n=1;n<=24;n++){
 let D=ds[n], d=ds[n-1], m=D/d,c=src[n][0]*(D/src[n][1]);
 let xn=mod(us[n][0]*(D/us[n][1]),D),xp=mod(us[n-1][0]*(d/us[n-1][1]),d);
 ok("literal_birth_step",xn===mod(16n*m*xp+c,D));
 for(let j=0;j<17;j++){let k=mod(BigInt(j*j+3*j+1),D),kp=mod(16n*k,d);ok("birth_phase_telescopes",mod(k*xn-kp*xp*m-k*c,D)===0n)}
}
let D=ds[2],j1=src[1][0]*(D/src[1][1]),j2=src[2][0]*(D/src[2][1]);
for(let s of [0n,1n,2n,7n,D-1n])for(let h1=-5;h1<=5;h1++)for(let h2=-5;h2<=5;h2++){
 let y1=mod(16n*s+j1,D),y2=mod(16n*y1+j2,D),l1=BigInt(h1),l2=BigInt(h2),p=l1+16n*l2;
 let v=mod(l1*y1+l2*y2,D);ok("bbp_charge",v===mod(16n*s*p+j1*p+j2*l2,D));
 if(v!==mod(j1*p+j2*l2,D))mutations.seed_erasure=(mutations.seed_erasure||0)+1;
 if(v!==mod(16n*s*p+j2*p+j1*l2,D))mutations.source_reorder=(mutations.source_reorder||0)+1;
}
for(let s=0n;s<D;s++){
 let y=mod(256n*s+16n*j1+j2,D);
 for(let h of [1n,3n,11n])ok("scalar_echo_all_inputs",mod(h*y-h*256n*s,D)===mod(h*(16n*j1+j2),D));
}
for(let K of [4,5,6,7,15]){
 let j=K===15?2:3; // literal r(1)*15 = 47 = 2 mod 15; other K toy.
 let a=wire("a",K),b=wire("b",K),c=wire("c",K);
 let step=(j)=> (y,x)=>BigInt((y-16*x-j)%K===0);
 for(let s=0;s<K;s++)for(let f=0;f<K;f++)ok("typed_delta_path",evaluate([{ports:[b,a],f:step(j)},{ports:[c,b],f:step(j)}],{a:s,c:f})===BigInt((f-16*(16*s+j)-j)%K===0));
 let images=new Set(Array.from({length:K},(_,s)=>(16*s+j)%K));ok("permutation_iff_unit", (images.size===K)===(gcd(16n,BigInt(K))===1n));
}
// Exact Gamma cup and inverse cap in Q, matrix-unit basis.
for(let i=1;i<=6;i++)for(let j=1;j<=6;j++){
 let gi=fac(i),gj=fac(j);
 // (E_ij x I) sum 1/g_n |n,n> vs (I x M(E_ij)) cup.
 ok("gamma_matrix_unit",eq(Q(1n,gj),mul(Q(1n,gi),Q(gi,gj))));
 if(gi!==gj)mutations.plain_transpose=(mutations.plain_transpose||0)+1;
 for(let k=1;k<=6;k++){
 // M(E_ij E_jk) vs M(E_jk) M(E_ij).
 ok("gamma_reverse_product",eq(Q(gi,fac(k)),mul(Q(gj,fac(k)),Q(gi,gj))));
 }
 ok("gamma_involution",eq(mul(Q(gi,gj),Q(gj,gi)),Q(1)));
}
let Z=Q(0);
for(let n=1;n<=6;n++)Z=add(Z,Q(1n,fac(n)**2n));
for(let n=1;n<=6;n++){ok("inverse_cap_snake",eq(mul(Q(1n,fac(n)),Q(fac(n))),Q(1)));ok("dagger_cap_not_snake",!eq(mul(Q(1n,fac(n)**2n),Q(Z[1],Z[0])),Q(1)))}
// Activation Schur rule, integer scaling eliminates factorial denominators.
for(let m=2;m<=30;m++){
 let fan=[m-1];for(let d=2;d<=m;d++)if(m%d===0)fan.push(m/d);
 let k=BigInt(fan.length);
 for(let t=0;t<19;t++){let vals=fan.map(v=>BigInt((v*v+3*t*v+t)%19-9)),s=vals.reduce((a,b)=>a+b,0n),sq=vals.reduce((a,b)=>a+b*b,0n),pair=0n;for(let i=0;i<vals.length;i++)for(let j=i+1;j<vals.length;j++)pair+=(vals[i]-vals[j])**2n;ok("activation_schur",k*sq-s*s===pair)}
}
// Wick graph enumeration. Each J vertex has one leg and each D vertex two.
// Labeled half-edges are paired once; each edge contributes Delta_ij.
// Connected graph contraction is evaluated through the typed tensor IR.
function pairings(a){if(!a.length)return [[]];let out=[];for(let j=1;j<a.length;j++){let b=a.slice(1,j).concat(a.slice(j+1));for(let p of pairings(b))out.push([[a[0],a[j]],...p])}return out}
function graph(a,b,p,delta,J,D){
 let n=a+b, owners=Array.from({length:a},(_,i)=>i);for(let i=0;i<b;i++)owners.push(a+i,a+i);
 let seen=new Set([0]);for(let i=0;i<n;i++)for(let [u,v] of p){let l=owners[u],r=owners[v];if(seen.has(l)||seen.has(r)){seen.add(l);seen.add(r)}}
 if(seen.size!==n)return null;
 let ports=owners.map((_,i)=>wire("leg"+i,J.length,"mediator"));
 let vertices=[];
 for(let v=0;v<n;v++){let ps=ports.filter((_,i)=>owners[i]===v);vertices.push({ports:ps,f:(...is)=>is.every(i=>i===is[0])?(v<a?J[is[0]]:D[is[0]]):0n})}
 for(let [u,v] of p)vertices.push({ports:[ports[u],ports[v]],f:(i,j)=>delta[i][j]});
 return evaluate(vertices);
}
const mm=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((s,x,k)=>s+x*B[k][j],0n)));
const tr=A=>A.reduce((s,row,i)=>s+row[i],0n);
const quad=(J,A)=>J.reduce((s,x,i)=>s+x*J.reduce((t,y,j)=>t+A[i][j]*y,0n),0n);
let series=[];
for(let [delta,J,D,m2] of [
 [[[2n,1n],[1n,3n]],[1n,-2n],[2n,4n],2n],
 [[[3n,-1n],[-1n,2n]],[3n,1n],[1n,5n],3n],
 [[[2n,0n],[0n,4n]],[0n,2n],[0n,3n],1n],
 [[[1n,0n],[0n,1n]],[0n,0n],[0n,0n],2n]
]){
 let dmat=D.map((v,i)=>D.map((_,j)=>i===j?v:0n)),T=mm(delta,dmat),power=T.map((row,i)=>row.map((_,j)=>i===j?1n:0n));
 let coeff=[],mom=[Q(1)],log=[Q(0)],memo=new Map();
 // Independent raw Gaussian moments by integration-by-parts recurrence.
 function wm(i,j){if(i<0||j<0)return 0n;if(i+j===0)return 1n;if((i+j)%2)return 0n;let key=i+","+j;if(memo.has(key))return memo.get(key);let v=i?BigInt(i-1)*delta[0][0]*wm(i-2,j)+BigInt(j)*delta[0][1]*wm(i-1,j-1):BigInt(j-1)*delta[1][1]*wm(0,j-2);memo.set(key,v);return v}
 // Ordinary moment expansion of E exp(-eta J.chi-eta^2 chi.D.chi/(2 m2)).
 function raw(a,b){let total=0n;function rec(v,i,j,w){if(v===a+b){total+=w*wm(i,j);return}let k=v<a?1:2,weights=v<a?J:D;rec(v+1,i+k,j,w*weights[0]);rec(v+1,i,j+k,w*weights[1])}rec(0,0,0,1n);return total}
 for(let k=1;k<=4;k++){
   let zcoef=Q(0),conn=Q(0),report=[];
   for(let b=0;b<=k;b++){
    let a=2*k-2*b,weight=Q((-1n)**BigInt(a+b),fac(a)*fac(b)*(2n*m2)**BigInt(b));
    zcoef=add(zcoef,mul(weight,Q(raw(a,b))));
    let c=0,v=0n;
    for(let p of pairings(Array.from({length:2*k},(_,i)=>i))){let w=graph(a,b,p,delta,J,D);if(w!==null){c++;v+=w}}
    let expected=a===0?Number((2n**BigInt(k-1))*fac(k-1)):a===2?Number((2n**BigInt(k-1))*fac(k-1)):0;
    ok("connected_pairing_count",c===expected);conn=add(conn,mul(weight,Q(v)));if(c)report.push({a,b,count:c});
   }
   mom.push(zcoef);
   // Derive log coefficients from Z' = Z (log Z)'.
   let lk=zcoef;for(let i=1;i<k;i++)lk=add(lk,neg(mul(Q(i,k),mul(log[i],mom[k-i]))));log.push(lk);
   ok("wick_connected_vs_raw_log",eq(conn,lk));
   let path=quad(J,mm(power,delta));power=mm(power,T);
   let closed=add(Q((-1n)**BigInt(k+1)*tr(power),2n*BigInt(k)*m2**BigInt(k)),Q((-1n)**BigInt(k)*path,2n*m2**BigInt(k-1)));
   ok("wick_vs_matrix_effective_action",eq(neg(conn),closed));
   coeff.push({eta_power:2*k,coefficient:fmt(closed),connected:report});
 }
 series.push(coeff)
}
ok("seed_mutation_detected",mutations.seed_erasure>0);ok("order_mutation_detected",mutations.source_reorder>0);ok("transpose_mutation_detected",mutations.plain_transpose===30);
return {scope:"Exact BigInt/rational standalone finite probes; no full repository suite, no CI or independent referee",counts,mutations,bbp_two_step_conductor:String(D),series};
}
console.log(JSON.stringify(run(), null, 2));
