"use strict";
function probe(){
 const ck=(v,m)=>{if(!v)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function f(a,b=1n){a=BigInt(a);b=BigInt(b);ck(b!==0n,"den");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]}
 const Z=f(0),I=f(1),N=f(-1),add=(x,y)=>f(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),neg=x=>[-x[0],x[1]],sub=(x,y)=>add(x,neg(y)),mul=(x,y)=>f(x[0]*y[0],x[1]*y[1]),div=(x,y)=>f(x[0]*y[1],x[1]*y[0]),sc=(x,k)=>f(x[0]*BigInt(k),x[1]),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],sum=a=>a.reduce(add,Z),dot=(x,y)=>sum(x.map((v,i)=>mul(v,y[i]))),sq=x=>mul(x,x);
 const idx=[0,1,2,3],vec=fn=>idx.map(fn),mat=fn=>vec(i=>vec(j=>fn(i,j)));
 function j(v,d=vec(()=>Z),h=mat(()=>Z)){return {v,d,h}}
 function c(a){return j(a)}
 function varj(a,k){return j(a,vec(i=>i===k?I:Z))}
 function ja(a,b){return j(add(a.v,b.v),vec(i=>add(a.d[i],b.d[i])),mat((i,k)=>add(a.h[i][k],b.h[i][k])))}
 function jm(a,b){return j(mul(a.v,b.v),vec(i=>add(mul(a.d[i],b.v),mul(a.v,b.d[i]))),mat((i,k)=>sum([mul(a.h[i][k],b.v),mul(a.d[i],b.d[k]),mul(a.d[k],b.d[i]),mul(a.v,b.h[i][k])])))}
 function js(a,b){return jm(a,c(b))}
 function ji(a){const v=div(I,a.v),v2=sq(v),v3=mul(v,v2);return j(v,vec(i=>neg(mul(v2,a.d[i]))),mat((i,k)=>sub(sc(mul(v3,mul(a.d[i],a.d[k])),2),mul(v2,a.h[i][k]))))}
 const C={sourceSteps:0,sourceSeedControls:0,kineticChecks:0,metricInverse:0,ricciComponents:0,einsteinComponents:0,scalarEqs:0,stressDivergence:0,volumeTraceFlux:0,tidalComponents:0,wrongMetricControls:0,retardedAdjoint:0,retardedVariation:0,cyclePolarization:0,causalHessianControls:0,wardChecks:0,projectionNEC:0,fluxShift:0};
 function geom(H,Omega2,ell2,isAdS,E,rates,rates2){
  const base=mat((a,b)=>a===0&&b===0?H:(a===0&&b===1||a===1&&b===0)?c(N):a===b&&a>=2?c(I):c(Z));
  const bi=mat((a,b)=>a===1&&b===1?js(H,N):(a===0&&b===1||a===1&&b===0)?c(N):a===b&&a>=2?c(I):c(Z));
  const g=mat((a,b)=>jm(Omega2,base[a][b])),gi=mat((a,b)=>jm(ji(Omega2),bi[a][b]));
  for(const a of idx)for(const b of idx){ck(eq(sum(idx.map(i=>mul(g[a][i].v,gi[i][b].v))),a===b?I:Z),"metric inverse");C.metricInverse++}
  const Gamma=vec(a=>mat((b,d)=>{let vals=[],der=vec(()=>[]);for(const e of idx){
   const q=sub(add(g[e][d].d[b],g[e][b].d[d]),g[b][d].d[e]);vals.push(mul(gi[a][e].v,q));
   for(const k of idx){const dq=sub(add(g[e][d].h[k][b],g[e][b].h[k][d]),g[b][d].h[k][e]);der[k].push(add(mul(gi[a][e].d[k],q),mul(gi[a][e].v,dq)))}
  }return {v:div(sum(vals),f(2)),d:der.map(x=>div(sum(x),f(2)))} }));
  const Ric=mat((b,d)=>sum(idx.flatMap(a=>[Gamma[a][d][b].d[a],neg(Gamma[a][a][b].d[d]),...idx.flatMap(e=>[mul(Gamma[a][a][e].v,Gamma[e][d][b].v),neg(mul(Gamma[a][d][e].v,Gamma[e][a][b].v))])])));
  const z=Omega2; // expected transverse source is computed outside for constructed waves
  const Lambda=isAdS?div(f(-3),ell2):Z;
  for(const a of idx)for(const b of idx){let expect=add(mul(Lambda,g[a][b].v),a===0&&b===0?E.v:Z);ck(eq(Ric[a][b],expect),"Ricci");C.ricciComponents++}
  const R=sum(idx.flatMap(a=>idx.map(b=>mul(gi[a][b].v,Ric[a][b]))));
  ck(eq(R,sc(Lambda,4)),"scalar");C.ricciComponents++;
  for(const a of idx)for(const b of idx){let G=sub(Ric[a][b],div(mul(g[a][b].v,R),f(2)));ck(eq(add(G,mul(Lambda,g[a][b].v)),a===0&&b===0?E.v:Z),"Einstein");C.einsteinComponents++}
  for(let s=0;s<rates.length;s++){const wave=sum(idx.flatMap(a=>idx.map(b=>mul(gi[a][b].v,sub(a===0&&b===0?rates2[s]:Z,mul(Gamma[0][a][b].v,rates[s]))))));ck(eq(wave,Z),"scalar wave");C.scalarEqs++}
  const T=(a,b)=>a===0&&b===0?E.v:Z;
  for(const v of idx){let dd=sum(idx.flatMap(a=>idx.map(b=>mul(gi[a][b].v,sub(sub(a===0&&b===0&&v===0?E.d[0]:Z,sum(idx.map(e=>mul(Gamma[e][a][b].v,T(e,v))))),sum(idx.map(e=>mul(Gamma[e][a][v].v,T(b,e)))))))));ck(eq(dd,Z),"stress divergence");C.stressDivergence++}
  // coordinate volume density Omega^4, A=u Omega^4 dv^dx^dz, B=-R A.
  // Their exterior derivatives have coefficients Omega^4 and -R Omega^4.
  let vol=sq(Omega2.v),dA=vol,dB=neg(mul(R,vol));ck(eq(add(dB,mul(sc(Lambda,4),dA)),Z),"trace flux");C.volumeTraceFlux++;
  if(!isAdS){for(const i of [2,3]){ck(eq(Gamma[i][0][0].v,neg(div(H.d[i],f(2)))),"tidal acceleration");C.tidalComponents++;}}
  return R;
 }
 // Actual zero-seeded four-lane recurrence, signed characteristic pulse amplitudes.
 const data=[];let R=Z,Ralt=f(1,16),pow=1n;
 for(let n=1;n<=24;n++){let k=BigInt(n),a=sc(add(f(4n,8n*k-7n),f(-2n,8n*k-4n)),15),d=sc(add(f(-1n,8n*k-3n),f(-1n,8n*k-2n)),15),g=add(a,d);
  let g2=sc(sum([f(4n,8n*k-7n),f(-1n,8n*k-3n),f(1n-3n*k,(2n*k-1n)*(4n*k-1n))]),15);
  ck(eq(g,g2),"source");R=add(sc(R,16),g);Ralt=add(sc(Ralt,16),g);pow*=16n;
  ck(eq(sub(Ralt,R),f(pow,16)),"seed");C.sourceSeedControls++;
  data.push({n,g,r:[div(R,f(pow)),a,d]});C.sourceSteps++;
 }
 function energy(r,alpha){return add(dot(r,r),mul(alpha,sum([[0,1],[1,2],[2,0]].map(([i,k])=>sq(sub(r[i],r[k]))))))}
 for(const p of data.slice(0,8)){
  let r=p.r,alpha=f(1,3),E0=energy(r,alpha);ck(E0[0]>0n,"positive energy");C.kineticChecks++;
  // Exact rational jets of a smooth pulse, not claimed samples of a particular bump.
  let w=j(f(2,3),[f(1,5),Z,Z,Z],mat((i,k)=>i===0&&k===0?f(-2,7):Z)),E=js(jm(w,w),E0);
  let x=varj(f(p.n,7),2),z=varj(f(3,2),3),L2=f(9,4);
  let rates=r.map(a=>mul(a,w.v)),rates2=r.map(a=>mul(a,w.d[0]));
  // kappa=1 in these fixtures. Exact ordinary Einstein solution on both backgrounds.
  let H=js(jm(E,ja(jm(x,x),jm(z,z))),f(-1,2));
  geom(H,c(I),I,false,E,rates,rates2);
  let O=js(ji(jm(z,z)),L2),A=jm(E,jm(z,z));
  geom(A,O,L2,true,E,rates,rates2);
  // Free harmonic tidal part in pp-wave, same Ricci/matter.
  let harmonic=js(ja(jm(x,x),js(jm(z,z),N)),f(2,7));
  geom(ja(H,harmonic),c(I),I,false,E,rates,rates2);
  // Omitted matter cross term would give a different field equation.
  ck(!eq(E0,dot(r,r)),"cross-stress mutation");C.wrongMetricControls++;
 }
 // Finite retarded BBP recurrence response. P=I-b S, G=P^-1. Matrix inverse
 // derivative and adjoint tested exactly. This is a discrete test, NOT the wave operator.
 const n=6,b=f(16),zero=Z;
 const mtrx=fn=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,k)=>fn(i,k)));
 const mprod=(A,B)=>mtrx((i,k)=>sum(A[i].map((v,l)=>mul(v,B[l][k]))));
 const mv=(A,x)=>A.map(row=>dot(row,x));
 const tr=A=>mtrx((i,k)=>A[k][i]);
 const bpow=k=>f(16n**BigInt(k));
 const P=mtrx((i,k)=>i===k?I:i===k+1?neg(b):Z),G=mtrx((i,k)=>i>=k?bpow(i-k):Z);
 const S=mtrx((i,k)=>i===k+1?N:Z); // dP/db
 const dG=mtrx((i,k)=>i>k?sc(bpow(i-k-1),i-k):Z),res=mprod(P,G),d=mprod(mprod(G,S),G);
 for(let i=0;i<n;i++)for(let k=0;k<n;k++){ck(eq(res[i][k],i===k?I:Z),"inverse");ck(eq(dG[i][k],neg(d[i][k])),"inverse variation");C.retardedVariation+=2}
 const v=data.slice(0,n).map(p=>p.g),u=data.slice(1,n+1).map(p=>p.g);
 ck(eq(dot(u,mv(G,v)),dot(mv(tr(G),u),v)),"adjoint");C.retardedAdjoint++;
 ck(eq(dot(u,mv(dG,v)),neg(dot(mv(tr(G),u),mv(S,mv(G,v))))),"advanced-retarded variation");C.retardedVariation++;
 const Q=a=>div(dot(a,mv(G,a)),f(2)),uv=u.map((a,i)=>add(a,v[i]));
 ck(eq(sub(sub(Q(uv),Q(u)),Q(v)),div(add(dot(u,mv(G,v)),dot(v,mv(G,u))),f(2))),"four corner");C.cyclePolarization++;
 ck(eq(G[0][1],Z)&&!eq(G[1][0],Z)&&!eq(div(add(G[0][1],G[1][0]),f(2)),Z),"advanced leak");C.causalHessianControls++;
 // Independent finite algebra check of the flat off-shell Ward identity
 // for three scalar fields plus one mediator with J=linear in the three.
 const eta=[N,I,I,I],Nf=4,fi=[f(1,3),f(-2,5),f(7,6),f(3,4)],Zk=[I,I,I,f(1,2)],m2=f(2),coup=[f(2),f(-1),f(3)];
 for(let k=0;k<10;k++){
  let dphi=Array.from({length:Nf},(_,i)=>vec(j=>f((i+1)*(j+2)+k,5+i))),hess=Array.from({length:Nf},(_,i)=>mat((a,b)=>f((a+1)*(b+1)+i+k,7)));
  let J=dot(coup,fi.slice(0,3)),chi=fi[3],dJ=vec(v=>sum(coup.map((a,i)=>mul(a,dphi[i][v]))));
  let Ugrad=[...coup.map(a=>neg(mul(chi,a))),sub(mul(mul(Zk[3],m2),chi),J)];
  let E=Array.from({length:Nf},(_,i)=>sub(mul(Zk[i],sum(idx.map(a=>mul(eta[a],hess[i][a][a])))),Ugrad[i]));
  for(const v0 of idx){
   let dV=sum(Ugrad.map((a,i)=>mul(a,dphi[i][v0])));
   let dL=add(sum(Zk.map((a,i)=>mul(a,sum(idx.map(j=>mul(eta[j],mul(dphi[i][j],hess[i][v0][j]))))))),dV);
   let divT=sub(sum(Zk.map((a,i)=>mul(a,sum(idx.map(j=>mul(eta[j],add(mul(hess[i][j][j],dphi[i][v0]),mul(dphi[i][j],hess[i][j][v0])))))))),dL);
   ck(eq(divT,sum(E.map((a,i)=>mul(a,dphi[i][v0])))),"Ward");C.wardChecks++;
  }
 }
 // Trace-only raw NEC saturation; retarded divergence correction may fail NEC.
 // At a point take compact u with Hessian_tt=2, other entries 0; f=Box u=-2.
 let q=f(-2),hess=mat((i,k)=>i===0&&k===0?f(2):Z),etaM=mat((i,k)=>i===k?eta[i]:Z),kvec=[I,I,Z,Z];
 let S0=mat((i,k)=>mul(q,etaM[i][k])),S1=mat((i,k)=>sc(sub(S0[i][k],hess[i][k]),2));
 let nullEval=A=>dot(kvec,A.map(row=>dot(row,kvec)));
 ck(eq(nullEval(S0),Z)&&eq(nullEval(S1),f(-4)),"NEC obstruction");C.projectionNEC++;
 // General trace flux relation and vacuum shift.
 for(const a of [f(1,2),f(3,4),f(5,7)])for(const l of [f(-2),Z,f(3)])for(const T of [f(-9),f(5,2)]){
  let kap=div(I,sc(a,2)),Lam=mul(kap,l),R0=sub(sc(Lam,4),mul(kap,T)),vol=f(7),A=vol,B=neg(mul(R0,vol)),rho=f(4,3);
  ck(eq(add(B,mul(sc(Lam,4),A)),mul(mul(kap,T),vol)),"integrated trace");
  ck(eq(sub(sc(mul(kap,sub(l,rho)),4),mul(kap,sub(T,sc(rho,4)))),R0),"vacuum shift");
  C.fluxShift+=2;
 }
 return {status:"PASS",method:"exact BigInt rational jets, explicit metric inverse and all Ricci components; discrete selected-source retarded matrix, local scalar Ward identity, NEC counterexample and flux algebra",counts:C,scope:"finite rational jet and matrix tests of declared models; not a continuum proof, actual physical calibration, BBP normality, or full repository validation"};
}
console.log(JSON.stringify(probe(),null,2));
