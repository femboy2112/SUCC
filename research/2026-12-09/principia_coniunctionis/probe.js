"use strict";
function probe(){
 const ok=(v,m)=>{if(!v)throw Error(m)},abs=x=>x<0n?-x:x,mod=(a,m)=>(a%m+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function f(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"denominator");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]}
 const Z=f(0),I=f(1),N=f(-1),add=(a,b)=>f(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>f(a[0]*b[0],a[1]*b[1]),div=(a,b)=>f(a[0]*b[1],a[1]*b[0]),sc=(a,k)=>mul(a,f(k)),pow=(a,k)=>f(a[0]**BigInt(k),a[1]**BigInt(k)),sq=a=>pow(a,2),sum=xs=>xs.reduce(add,Z),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],pos=a=>a[0]>0n,nn=a=>a[0]>=0n;
 const idx=[0,1,2,3],mat=fn=>idx.map(i=>idx.map(j=>fn(i,j))),zeros=()=>mat(()=>Z),dot=(a,b)=>sum(a.map((v,i)=>mul(v,b[i])));
 const counts={nativePosteriorFixtures:0,shadowDiscriminations:0,metricInverseEntries:0,warpedRicciEntries:0,localEinsteinEntries:0,localPositiveMatter:0,globalPositiveMatter:0,globalRadialFlux:0,globalTangentialFlux:0,traceRecoveries:0,wrongCouplingControls:0,horizonControls:0,sourceSteps:0,seedControls:0,koopmanPhases:0,koopmanInversePhases:0};
 function binom(n,k){let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);return v}
 function fac(k){let v=1n;for(let i=2;i<=k;i++)v*=BigInt(i);return v}
 function logjets(z){let a=z.slice(1).map(v=>div(v,z[0])),[u,v,w,x]=a;return [u,sub(v,sq(u)),sum([w,sc(mul(v,u),-3),sc(pow(u,3),2)]),sum([x,sc(mul(w,u),-4),sc(sq(v),-3),sc(mul(v,sq(u)),12),sc(pow(u,4),-6)])]}
 function posterior(a,j,shadow){
  const q=shadow?[[0,f(23,6)],[3,f(-1,3)],[4,f(-7,2)]]:[[0,f(4)],[3,f(-2)],[4,N],[5,N]];
  const terms=[];for(let i=0;i<=j;i++)for(const [k,v] of q)terms.push([k+8*i,sc(v,(i%2?-1n:1n)*binom(j,i))]);
  const m=Array.from({length:5},(_,k)=>sum(terms.map(([d,w])=>div(sc(w,(-1n)**BigInt(k)*fac(k)),f(BigInt(a+d)**BigInt(k+1))))));
  const p=Array.from({length:5},(_,k)=>sum(terms.map(([d,w])=>mul(w,f((-BigInt(d))**BigInt(k),2n**BigInt(d))))));
  ok(pos(m[0])&&pos(p[0]),"positive source");
  const l=logjets(m),r=logjets(p),A=l[1],C=neg(r[1]),det=sub(mul(A,C),I);
  ok(pos(A)&&pos(C)&&pos(neg(det)),"Lorentzian patch");
  return {A,C,Ap:l[2],Cp:neg(r[2]),App:l[3],Cpp:neg(r[3]),det,R2:div(mul(l[2],neg(r[2])),sc(sq(det),2))};
 }
 function testLocal(v,k,L,eps,delta){
  const {A,C,Ap,Cp,App,Cpp,det,R2}=v,rs=sq(eps),tr=div(add(A,C),det);
  const g=mat((i,j)=>i===0&&j===0?A:i===1&&j===1?C:i<2&&j<2?I:i===j&&i>=2?rs:Z);
  const gi=mat((i,j)=>i===0&&j===0?div(C,det):i===1&&j===1?div(A,det):i<2&&j<2?div(N,det):i===j&&i>=2?div(I,rs):Z);
  const dg=idx.map(()=>zeros()),dd=idx.map(()=>idx.map(()=>zeros()));
  dg[0][0][0]=Ap;dg[1][1][1]=Cp;dd[0][0][0][0]=App;dd[1][1][1][1]=Cpp;
  for(let a=0;a<2;a++)for(let i=2;i<4;i++)dd[a][a][i][i]=sc(mul(rs,delta),-4);
  dd[2][2][3][3]=sc(rs,-2);
  for(let a of idx)for(let b of idx){ok(eq(sum(idx.map(i=>mul(g[a][i],gi[i][b]))),a===b?I:Z),"inverse");counts.metricInverseEntries++}
  const dgi=idx.map(k=>mat((a,b)=>neg(sum(idx.flatMap(i=>idx.map(j=>mul(mul(gi[a][i],dg[k][i][j]),gi[j][b])))))));
  const low=(e,b,d)=>sub(add(dg[b][e][d],dg[d][e][b]),dg[e][b][d]);
  const dlow=(k,e,b,d)=>sub(add(dd[k][b][e][d],dd[k][d][e][b]),dd[k][e][b][d]);
  const G=idx.map(a=>mat((b,d)=>div(sum(idx.map(e=>mul(gi[a][e],low(e,b,d)))),f(2))));
  const dG=idx.map(k=>idx.map(a=>mat((b,d)=>div(sum(idx.map(e=>add(mul(dgi[k][a][e],low(e,b,d)),mul(gi[a][e],dlow(k,e,b,d))))),f(2)))));
  const Ric=mat((b,d)=>sum(idx.flatMap(a=>[dG[a][a][d][b],neg(dG[d][a][a][b]),...idx.flatMap(e=>[mul(G[a][a][e],G[e][d][b]),neg(mul(G[a][d][e],G[e][a][b]))])])));
  const H=div(sc(delta,4),k),Rang=add(div(I,rs),sc(mul(delta,tr),2)),Rhalf=div(R2,f(2));
  const e=div(sub(Rang,Rhalf),sc(k,2)),V=div(sub(add(Rang,Rhalf),sc(L,2)),sc(k,2));
  ok(pos(H)&&pos(e)&&pos(V),"positive matter");counts.localPositiveMatter++;
  const X=mul(H,tr),T=mat((a,b)=>a<2&&b<2?sub(a===b?H:Z,mul(g[a][b],sum([div(X,f(2)),V,e]))):a>=2&&b>=2?mul(g[a][b],sub(e,add(div(X,f(2)),V))):Z);
  const R=sum(idx.flatMap(a=>idx.map(b=>mul(gi[a][b],Ric[a][b]))));
  for(let a of idx)for(let b of idx){
   let expected=a<2&&b<2?add(mul(Rhalf,g[a][b]),a===b?mul(k,H):Z):a>=2&&b>=2?mul(Rang,g[a][b]):Z;
   ok(eq(Ric[a][b],expected),"warp Ricci");counts.warpedRicciEntries++;
   ok(eq(add(sub(Ric[a][b],mul(g[a][b],div(R,f(2)))),mul(L,g[a][b])),mul(k,T[a][b])),"local Einstein");counts.localEinsteinEntries++;
  }
  return {R2,H,e,V};
 }
 for(let j of [0,1,2,3])for(let a of [4,9,17,32]){
  let v=posterior(a,j,false),fake=posterior(a,j,true),k=f(2,3),L=f(-1,7),eps=f(1,100),del=f(1,2);
  testLocal(v,k,L,eps,del);counts.nativePosteriorFixtures++;
  ok(!eq(v.R2,fake.R2),"matched coordinate source change");counts.shadowDiscriminations++;
 }
 for(let rank of [2,3,5,7]){
  const c=f(rank*(rank-1)),h=f(2*rank-1,2),beta=div(I,add(sc(mul(c,sq(h)),32),f(4))),k=f(3,7),L=f(-2,5),q=f(5,3),records=[];
  for(const offset of [Z,f(1,100),f(1,3),I,f(10),f(100)]){
   const y=add(h,offset),D=sub(sq(y),c),F=sc(offset,2),rho2=mul(beta,y),K=div(add(sq(y),c),sc(mul(mul(k,sq(y)),D),2)),Zg=div(sub(mul(beta,y),div(mul(mul(mul(sq(beta),c),h),sq(y)),sq(D))),mul(k,sq(q)));
   const Rt=div(mul(y,sub(sq(y),sc(c,2))),sq(D)),S=sub(div(I,rho2),div(mul(c,h),sq(D))),V=div(sub(sub(div(S,f(2)),Rt),L),k);
   ok(pos(K)&&pos(Zg)&&pos(V)&&pos(S),"global DEC coefficients");counts.globalPositiveMatter++;
   const yprime2=div(sq(y),D),rad=div(add(sq(y),c),sc(sq(D),2));
   ok(eq(rad,mul(mul(k,K),yprime2)),"radial null flux");counts.globalRadialFlux++;
   ok(eq(S,div(mul(mul(k,Zg),sq(q)),sq(rho2))),"angular flux");counts.globalTangentialFlux++;
   ok(!eq(div(rad,mul(sc(K,2),yprime2)),div(S,div(mul(Zg,sq(q)),sq(rho2)))),"wrong kinetic calibration");counts.wrongCouplingControls++;
   const R2=div(sc(mul(c,y),2),sq(D));
   const R4=sum([R2,div(f(2),rho2),neg(div(sc(y,4),D)),div(mul(F,add(sq(y),c)),sq(D)),neg(div(F,sc(D,2)))]);
   const trace=neg(add(mul(mul(K,F),yprime2),sc(V,4)));
   ok(eq(add(R4,mul(k,trace)),sc(L,4)),"trace law");
   records.push({b:neg(R4),t:trace});
   if(eq(offset,Z)){ok(eq(D,f(1,4))&&eq(rad,sc(add(sq(h),c),8)),"regular horizon focusing");counts.horizonControls++}
  }
  const a=records[0],b=records[5],kr=div(sub(a.b,b.b),sub(a.t,b.t)),lr=div(sub(mul(kr,a.t),a.b),f(4));ok(eq(kr,k)&&eq(lr,L),"two-point calibration");counts.traceRecoveries++;
 }
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),u=0n,v=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}ok(r===1n,"unit");return mod(u,m)}
 const res=(a,m)=>mod(a[0]*inv(a[1],m),m),frac=a=>f(mod(a[0],a[1]),a[1]);
 function force(n){let t=BigInt(n);return sc(sum([f(4,8n*t-7n),f(-2,8n*t-4n),f(-1,8n*t-3n),f(-1,8n*t-2n)]),15)}
 function group(n){let t=BigInt(n);return sc(sum([f(4,8n*t-7n),f(-1,8n*t-3n),f(1n-3n*t,(2n*t-1n)*(4n*t-1n))]),15)}
 const lift=a=>[a,a,0n],plus=(x,y)=>[add(x[0],y[0]),add(x[1],y[1]),x[2]+y[2]],scale=(x,b)=>[sc(x[0],b),sc(x[1],b),x[2]*b];
 function phase(x,q){let d=q[1],tw=1n,o=d;while(o%2n===0n){tw*=2n;o/=2n}let a=mod(x[2],o),r=res(x[1],tw),z=a+o*mod((r-a)*inv(o,tw),tw);return frac(mul(q,sub(x[0],f(z))))}
 const seeds=[lift(Z),lift(f(1,17)),[f(3,5),f(2,3),7n],[Z,I,0n]],freq=[f(1),f(-7,3),f(1,16),f(3,40),f(1,105),f(17,256)];
 let R=Z,Ralt=f(1,17),b=1n,X=seeds.slice();
 for(let n=1;n<=40;n++){
  let g=force(n);ok(eq(g,group(n))&&g[1]%2n===1n,"actual source");R=add(sc(R,16),g);Ralt=add(sc(Ralt,16),g);b*=16n;counts.sourceSteps++;
  ok(eq(sub(Ralt,R),f(b,17)),"seed sensitivity");counts.seedControls++;
  X=X.map(x=>plus(scale(x,16n),lift(g)));
  for(let i=0;i<X.length;i++)for(const q of freq){
    let observed=phase(X[i],q),expected=frac(add(phase(seeds[i],sc(q,b)),phase(lift(R),q)));
    ok(eq(observed,expected),"multi-step Heisenberg transport");counts.koopmanPhases++;
    const qinv=div(q,f(b));
    ok(eq(frac(sub(phase(X[i],qinv),phase(lift(R),qinv))),phase(seeds[i],q)),"inverse transported phase");counts.koopmanInversePhases++;
  }
 }
 return {status:"PASS",method:"exact BigInt rational arithmetic; native posterior Laplace and log derivatives, independent direct four-dimensional metric jet curvature at finite native patches, global coefficient and trace controls, signed BBP affine character transport",counts,scope:"finite exact fixtures, not an independent matter measurement, actual coupled quantum gravity or asymptotic normality"};
}
console.log(JSON.stringify(probe(),null,2));
