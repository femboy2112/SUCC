'use strict';
function run(){
"use strict";
const counts={};function check(n,b){if(!b)throw Error("FAIL "+n);counts[n]=(counts[n]||0)+1}
function throws(n,f){let b=false;try{f()}catch(e){b=true}check(n,b)}
// Typed finite Boolean core. AST is data, not executable narrative code.
// Catalogue completeness is guaranteed only for this explicit finite Boolean domain.
const lit=v=>["lit",v], field=n=>["field",n], not=a=>["not",a], and=(a,b)=>["and",a,b], or=(a,b)=>["or",a,b], eq=(a,b)=>["eq",a,b];
function type(t,schema){
 if(!Array.isArray(t))throw Error("AST");
 const [op,a,b]=t;
 if(op==="lit"&&t.length===2&&typeof a==="boolean")return "Bool";
 if(op==="field"&&t.length===2&&schema.includes(a))return "Bool";
 if(op==="not"&&t.length===2&&type(a,schema)==="Bool")return "Bool";
 if(["and","or","eq"].includes(op)&&t.length===3&&type(a,schema)==="Bool"&&type(b,schema)==="Bool")return "Bool";
 throw Error("type");
}
function value(t,w){const [op,a,b]=t;switch(op){case"lit":return a;case"field":return w[a];case"not":return !value(a,w);case"and":return value(a,w)&&value(b,w);case"or":return value(a,w)||value(b,w);case"eq":return value(a,w)===value(b,w);default:throw Error("untyped")}}
function enumerate(schema,premises,target,budget=2**schema.length){
 if(!Array.isArray(schema)||schema.length>12||new Set(schema).size!==schema.length||!schema.every(s=>typeof s==="string"&&/^[A-Za-z][A-Za-z0-9_]*$/.test(s)&&!["constructor","prototype"].includes(s)))throw Error("schema");
 if(!Number.isInteger(budget)||budget<0)throw Error("budget");
 type(target,schema);for(const p of premises)type(p,schema);
 const total=2**schema.length, examined=Math.min(total,budget);let worlds=[],yes=[],no=[];
 for(let i=0;i<examined;i++){const w=Object.fromEntries(schema.map((s,k)=>[s,Boolean((i>>k)&1)]));if(premises.every(p=>value(p,w))){worlds.push(w);(value(target,w)?yes:no).push(w)}}
 const complete=examined===total;
 let verdict=yes.length&&no.length?"CONTINGENT":!complete?"UNRESOLVED":!worlds.length?"INCONSISTENT":yes.length?"NECESSARY":"REFUTED";
 return {complete,examined,total,verdict,worlds,positive:yes[0]??null,negative:no[0]??null};
}
function minimal(schema,premises,target){
 const full=enumerate(schema,premises,target);
 if(full.verdict!=="NECESSARY")return {verdict:full.verdict,cores:[]};
 let cores=[];
 for(let mask=0;mask<2**premises.length;mask++){
  let inds=premises.map((_,i)=>i).filter(i=>mask&(1<<i));
  if(enumerate(schema,inds.map(i=>premises[i]),target).verdict!=="NECESSARY")continue;
  let deletions=inds.map(j=>({removed:j,witness:enumerate(schema,inds.filter(i=>i!==j).map(i=>premises[i]),target).negative}));
  if(deletions.every(d=>d.witness!==null))cores.push({indices:inds,deletions});
 }
 return {verdict:full.verdict,cores};
}
const F=field("F"),G=field("G"),H=field("H"),schema=["F","G","H"];
check("necessity",enumerate(schema,[F],or(F,G)).verdict==="NECESSARY");
check("refuted",enumerate(schema,[F],not(F)).verdict==="REFUTED");
check("contingent",enumerate(schema,[],F).verdict==="CONTINGENT");
check("no_explosion",enumerate(schema,[F,not(F)],G).verdict==="INCONSISTENT");
check("timeout_not_necessity",enumerate(schema,[not(F)],not(F),1).verdict==="UNRESOLVED");
check("timeout_not_impossibility",enumerate(schema,[F],F,1).verdict==="UNRESOLVED");
check("incomplete_countermodel_pair",enumerate(schema,[],F,2).verdict==="CONTINGENT");
throws("reject_bad_literal",()=>enumerate(schema,[],lit(1)));
throws("reject_unknown_field_even_dead_branch",()=>enumerate(schema,[],or(lit(true),field("X"))));
throws("reject_duplicate_schema",()=>enumerate(["F","F"],[],F));
const cores=minimal(schema,[F,G,H],and(or(F,G),H));
check("all_minimal_cores",JSON.stringify(cores.cores.map(c=>c.indices))==="[[0,2],[1,2]]");
for(const c of cores.cores)for(const d of c.deletions)check("deletion_countermodel",!value(and(or(F,G),H),d.witness)&&c.indices.filter(i=>i!==d.removed).every(i=>value([F,G,H][i],d.witness)));
check("empty_core",minimal(schema,[],or(F,not(F))).cores.length===1);
check("inconsistent_core_rejected",minimal(schema,[F,not(F)],G).cores.length===0);
// Finite exact observations as total maps on explicitly declared candidate worlds.
function fibers(xs,report,target){
 const map=new Map();let witness=null;
 for(let x of xs){let r=report(x),t=target(x);if(map.has(r)&&map.get(r).t!==t){witness??=[map.get(r).x,x]}else if(!map.has(r))map.set(r,{x,t})}
 return {identified:xs.length>0&&!witness,witness,map};
}
function local(xs,report,target,r){
 const C=xs.filter(x=>report(x)===r);if(!C.length)return {verdict:"OUT_OF_MODEL"};
 let ts=new Set(C.map(target));return {verdict:ts.size===1?"IDENTIFIED":"AMBIGUOUS",values:[...ts]};
}
function pairs(xs,target,probe=null){let s=0;for(let i=0;i<xs.length;i++)for(let j=i+1;j<xs.length;j++)if(target(xs[i])!==target(xs[j])&&(!probe||probe(xs[i])!==probe(xs[j])))s++;return s}
const X=Array.from({length:8},(_,i)=>i);
// Exhaust all Boolean targets on 8 worlds, all subsets of 3 bit observations.
for(let t=0;t<256;t++){
 const target=x=>(t>>x)&1;
 for(let mask=0;mask<8;mask++){
  const obs=x=>x&mask, f=fibers(X,obs,target), reports=[...new Set(X.map(obs))];
  // Independent oracle: enumerate all Boolean decoders on the actual report image.
  let exists=false;
  for(let code=0;code<2**reports.length;code++)if(X.every(x=>((code>>reports.indexOf(obs(x)))&1)===target(x))){exists=true;break}
  check("decoder_factorization",f.identified===exists);
  if(f.witness)check("fiber_countermodel",obs(f.witness[0])===obs(f.witness[1])&&target(f.witness[0])!==target(f.witness[1]));
  for(let r of reports){
   const C=X.filter(x=>obs(x)===r),pot=pairs(C,target);
   check("local_knowledge",local(X,obs,target,r).verdict===(pot===0?"IDENTIFIED":"AMBIGUOUS"));
   for(let bit=0;bit<3;bit++){
    const p=x=>(x>>bit)&1,s=pairs(C,target,p);
    for(let ans of new Set(C.map(p)))check("probe_pair_bound",pairs(C.filter(x=>p(x)===ans),target)<=pot-s);
   }
  }
 }
}
check("out_of_model_not_false",local(X,x=>x&1,x=>x,3).verdict==="OUT_OF_MODEL");
check("empty_not_identified",!fibers([],x=>x,x=>x).identified);
// GENIE: dictionary is part of the possible world, not just state.
const gen=[];for(let d of [0,1])for(let x of [0,1])gen.push({d,x});
for(let d of [0,1])check("within_dictionary_identified",fibers(gen.filter(w=>w.d===d),w=>w.x^w.d,w=>w.x).identified);
check("cross_dictionary_ambiguous",!fibers(gen,w=>w.x^w.d,w=>w.x).identified);
check("calibration_repairs",fibers(gen,w=>`${w.x^w.d},${w.d}`,w=>w.x).identified);
// Causal countermodel: same observational distribution, differing interventions.
const worlds=[0,1];const natural=(u)=>[u,u];const cause=(u,a)=>[a,a],conf=(u,a)=>[a,u];
check("same_observational_law",worlds.every(u=>natural(u)[1]===u));
for(let a of [0,1]){
 check("condition_vs_intervention",worlds.filter(u=>natural(u)[0]===a).every(u=>natural(u)[1]===a)&&worlds.filter(u=>conf(u,a)[1]===a).length===1);
 check("intervention_splits_causal_models",worlds.every(u=>cause(u,a)[1]===a)&&worlds.some(u=>conf(u,a)[1]!==a));
}
// Exact rational special relativity in units c=1; rational boosts via rapidity chart.
const gcd=(a,b)=>{a=a<0n?-a:a;while(b)[a,b]=[b,a%b];return a};
const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("division by zero");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]};
const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),same=(a,b)=>a[0]===b[0]&&a[1]===b[1],lt=(a,b)=>a[0]*b[1]<b[0]*a[1],sq=a=>mul(a,a),fmt=a=>`${a[0]}/${a[1]}`;
const one=Q(1),zero=Q(0);
function massive(v){if(!lt(sq(v),one))throw Error("no timelike observer");return v}
function speed(u,v){massive(v);return div(sub(u,v),sub(one,mul(u,v)))}
function boost(t,x,v,g){return [mul(g,sub(t,mul(v,x))),mul(g,sub(x,mul(v,t)))]}
let train=null;
for(let a=-9;a<=9;a++)for(let b=10;b<=12;b++){
 let q=Q(a,b),v=div(mul(Q(2),q),add(one,sq(q))),g=div(add(one,sq(q)),sub(one,sq(q)));
 check("boost_normalization",same(mul(sq(g),sub(one,sq(v))),one));
 check("light_speed_forward",same(speed(one,v),one));check("light_speed_backward",same(speed(neg(one),v),neg(one)));
 for(let l=1;l<=5;l++){let L=Q(l),rear=boost(zero,neg(L),v,g),front=boost(zero,L,v,g),dt=sub(front[0],rear[0]),dx=sub(front[1],rear[1]);
  check("invariant_interval",same(sub(sq(dt),sq(dx)),neg(mul(Q(4),sq(L)))));
  let tr=div(L,sub(one,v)),tf=div(L,add(one,v)),rr=boost(tr,mul(v,tr),v,g),rf=boost(tf,mul(v,tf),v,g);
  check("reception_on_train",same(rr[1],zero)&&same(rf[1],zero));
  check("proper_time",same(rr[0],div(tr,g))&&same(rf[0],div(tf,g)));
  check("null_signal",same(sq(tr),sq(add(mul(v,tr),L)))&&same(sq(tf),sq(sub(mul(v,tf),L))));
  check("reception_order",lt(rf[0],rr[0])===lt(zero,v)&&lt(rr[0],rf[0])===lt(v,zero));
  check("coordinate_order",lt(front[0],rear[0])===lt(zero,v)&&lt(rear[0],front[0])===lt(v,zero));
 }}
for(let v of [Q(1),Q(-1),Q(2)])throws("reject_invalid_timelike",()=>massive(v));
{const v=Q(3,5),g=Q(5,4),L=Q(4),r=boost(zero,neg(L),v,g),f=boost(zero,L,v,g);
 train={beta:fmt(v),L_light_seconds:fmt(L),front_strike:fmt(f[0]),rear_strike:fmt(r[0]),front_reception:fmt(div(L,mul(g,add(one,v)))),rear_reception:fmt(div(L,mul(g,sub(one,v))))};
 check("named_train_fixture",train.front_strike==="-3/1"&&train.rear_strike==="3/1"&&train.front_reception==="2/1"&&train.rear_reception==="8/1");
}
// Quantum finite model: Bell states (+/-), exact integer numerator amplitudes /sqrt(2).
const zprob=s=>[1,0,0,1], xjoint=s=>{let out=[];for(let a=0;a<2;a++)for(let b=0;b<2;b++){let num=1+s*(-1)**(a+b);out.push(num*num)}return out}; // denominator 8
const xp=xjoint(1),xm=xjoint(-1);
check("bell_Z_indistinguishable",JSON.stringify(zprob(1))===JSON.stringify(zprob(-1)));
check("bell_X_joint_distinguishes",JSON.stringify(xp)==="[4,0,0,4]"&&JSON.stringify(xm)==="[0,4,4,0]");
for(let p of [xp,xm])check("bell_local_marginals",p[0]+p[1]===4&&p[2]+p[3]===4&&p[0]+p[2]===4&&p[1]+p[3]===4);
return {scope:"Declared finite Boolean domain and exact rational/finite examples; not full compiler, physical observation, or general decision procedure",counts,cores,train,bell:{z_denominator:2,z_numerators:zprob(1),x_denominator:8,plus:xp,minus:xm}};
}
console.log(JSON.stringify(run(), null, 2));
