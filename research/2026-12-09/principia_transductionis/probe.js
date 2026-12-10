"use strict";
function probe(){
 const check=(b,m)=>{if(!b)throw Error(m)};
 const abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function F(a,b=1n){a=BigInt(a);b=BigInt(b);check(b!==0n,"denominator");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]}
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),scale=(a,k)=>F(a[0]*BigInt(k),a[1]),sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],lt=(a,b)=>a[0]*b[1]<b[0]*a[1],fr=a=>F(mod(a[0],a[1]),a[1]),sum=a=>a.reduce(add,F(0));
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),u=0n,v=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}check(r===1n,"inverse");return mod(u,m)}
 function split(d){let t=1n,o=d;while(o%2n===0n){t*=2n;o/=2n}return[t,o]}
 function literal(n){let t=BigInt(n);return scale(sum([F(4n,8n*t-7n),F(-2n,8n*t-4n),F(-1n,8n*t-3n),F(-1n,8n*t-2n)]),15)}
 function grouped(n){let t=BigInt(n);return scale(sum([F(4n,8n*t-7n),F(-1n,8n*t-3n),F(1n-3n*t,(2n*t-1n)*(4n*t-1n))]),15)}
 function phaseCRT(q,r){const[t,o]=split(q[1]);const r2=mod(r[0]*inv(r[1],t),t),z=o*mod(r2*inv(o,t),t);return fr(scale(div(sub(r,F(z)),F(q[1])),q[0]))}
 function phaseRegister(q,A,D){const[t,o]=split(q[1]),d=D*o;return F(mod(q[0]*A*inv(t,d),d),d)}
 const C={sourceSteps:0,phasePorts:0,affinePhaseIdentities:0,registerUpdates:0,inverseSteps:0,seedDistinctions:0,parityHolonomies:0,sourceBounds:0,tailBounds:0,quadratureControls:0,energyControls:0,recoilControls:0,massTomography:0,contrastControls:0,frozenRatioControls:0};
 const N=160;let D=1n;
 for(let n=1n;n<=8n*BigInt(N);n++)D=lcm(D,split(n)[1]);
 const qs=[F(1),F(-1),F(1,2),F(15,2),F(5,8),F(7,30),F(11,144),F(-3,257),F(1,1024),F(1,97),F(17,45)];
 let O=1n;for(const q of qs)O=lcm(O,split(q[1])[1]);
 const M=D*O,ib=inv(16n,M);
 let states=[F(0),F(1,17),F(-11,45),F(2,7)],regs=states.map(r=>mod(r[0]*(D/r[1]),M));
 for(let n=1;n<=N;n++){
  let g=literal(n),d=8n*BigInt(n)-7n;
  check(eq(g,grouped(n))&&D%g[1]===0n,"original denominator contract");C.sourceSteps++;
  check(lt(F(0),g)&&!lt(F(225n,d*d),g),"positive Laplace bound");C.sourceBounds++;
  const parity=mod(g[0]*inv(g[1],2n),2n);
  check(parity===BigInt(n%2),"source parity");
  check(eq(phaseCRT(F(15,2),g),fr(add(scale(div(g,F(2)),15),F(n,2)))),"actual hidden four-cycle phase");C.parityHolonomies++;
  for(let i=0;i<states.length;i++){
   let old=states[i],A=regs[i],B=mod(16n*A+g[0]*(D/g[1]),M);
   states[i]=add(scale(old,16),g);regs[i]=B;
   check(B===mod(states[i][0]*(D/states[i][1]),M),"causal register");C.registerUpdates++;
   check(mod((B-g[0]*(D/g[1]))*ib,M)===A,"permutation inverse");C.inverseSteps++;
   for(const q of qs){
    let ref=phaseCRT(q,states[i]);check(eq(ref,phaseRegister(q,B,D)),"odd finite register port vs CRT");C.phasePorts++;
    check(eq(ref,fr(add(phaseCRT(q,g),phaseCRT(scale(q,16),old)))),"signed native affine law");C.affinePhaseIdentities++;
   }
  }
  check(!eq(phaseCRT(F(1),states[0]),phaseCRT(F(1),states[1])),"selected vs changed seed");C.seedDistinctions++;
 }
 // Rigorous rational upper envelope using pi < 22/7, not trigonometric sampling.
 const cc=sq(mul(F(15,2),mul(F(22,7),F(225))));
 const tails=[];
 for(const n of [16,32,64,128,160,256]){
  const d=BigInt(8*n-7),T=mul(cc,add(F(1n,d**4n),F(1n,24n*d**3n)));
  check(lt(T,F(1)),"nonvacuous summable tail");tails.push({N:n,upperRational:T.join("/"),decimalUpperTruncated9:Number(T[0]*1000000000n/T[1])/1e9});C.tailBounds++;
 }
 // Exact phase quadrature controls on rational points of the unit circle.
 for(const [c,s] of [[F(1),F(0)],[F(-1),F(0)],[F(0),F(1)],[F(0),F(-1)],[F(3,5),F(4,5)],[F(3,5),F(-4,5)],[F(-5,13),F(12,13)]]){
  check(eq(add(sq(c),sq(s)),F(1)),"unit phase");
  const p=[c,neg(c),s,neg(s)].map(a=>div(add(F(1),a),F(2)));
  check(p.every(a=>!lt(a,F(0))&&!lt(F(1),a)),"nonnegative probabilities");
  check(eq(sub(p[0],p[1]),c)&&eq(sub(p[2],p[3]),s),"signed quadratures");C.quadratureControls++;
  for(const E of [F(1,7),F(2),F(11,3)]){
   const bright=p.map(a=>mul(E,a)),dark=p.map(a=>mul(E,sub(F(1),a)));
   check(bright.every((a,i)=>eq(add(a,dark[i]),E)),"per gate conserved excitation");
   check(eq(sum(bright),scale(E,2))&&eq(sum(dark),scale(E,2)),"four port budget");C.energyControls++;
   check(eq(div(sub(bright[0],bright[1]),E),c)&&eq(div(sub(bright[2],bright[3]),E),s),"mass contrast normalized");C.contrastControls++;
  }
 }
 // Rest-frame null-emission recoil, exact flat tangent-space four-momentum ledger.
 for(const mi of [F(2),F(5),F(13,3),F(17,2)])for(const frac of [F(1,5),F(1,2),F(4,5),F(1)]){
  const mf=mul(mi,frac),e=div(sub(sq(mi),sq(mf)),scale(mi,2)),ef=sub(mi,e);
  check(eq(sub(sq(ef),sq(e)),sq(mf)),"final mass shell");
  check(eq(add(ef,e),mi)&&!lt(e,F(0)),"energy conservation");
  check((e[0]===0n)===eq(mi,mf),"same-mass obstruction");C.recoilControls++;
 }
 // Synthetic calibrated Vaidya local geodesic inversion; not a measured metric.
 for(const r of [F(1),F(3,2),F(7)])for(const mu of [F(1,8),F(2)])for(const mp of [F(0),F(1,7),F(5,3)])for(const w1 of [F(1,2),F(1)]){
  const w2=add(w1,F(1,3)),B=w=>add(mu,mul(mul(r,mp),sq(w)));
  const gotP=div(sub(B(w2),B(w1)),mul(r,sub(sq(w2),sq(w1)))),gotM=sub(B(w1),mul(mul(r,gotP),sq(w1)));
  check(eq(gotP,mp)&&eq(gotM,mu),"two velocity recovery");C.massTomography++;
 }
 for(const r of [2,3,4,7,11,20]){
  let c=F(r*(r-1)),h=F(2*r-1,2),ratio=y=>div(add(sq(y),c),sub(sq(y),c));
  check(lt(ratio(add(h,F(1))),ratio(h)),"nonconstant frozen-warp condition");C.frozenRatioControls++;
 }
 return {status:"PASS",method:"exact BigInt fractions, direct four-pole and regrouped source, independent CRT and finite odd register phase, rational probability/budget and recoil controls",N,denominatorBits:D.toString(2).length,registerBits:M.toString(2).length,counts:C,tailBounds:tails,scope:"finite algebra checks; tail bounds use paper inequalities and pi<22/7. No physical photon, random outcome experiment, ODE integration, root gates, or normality proof."}
}
console.log(JSON.stringify(probe(),null,2));
