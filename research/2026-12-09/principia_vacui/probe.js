"use strict";
function run(){
 const ck=(v,m)=>{if(!v)throw Error(m)},abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m;
 function gcd(x,y){x=abs(x);y=abs(y);while(y)[x,y]=[y,x%y];return x}
 function f(a,b=1n){ck(b!==0n,"den");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]}
 const add=(x,y)=>f(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),mul=(x,y)=>f(x[0]*y[0],x[1]*y[1]),scale=(x,k)=>f(x[0]*k,x[1]),sub=(x,y)=>add(x,scale(y,-1n)),div=(x,y)=>f(x[0]*y[1],x[1]*y[0]),pow=(x,k)=>f(x[0]**BigInt(k),x[1]**BigInt(k)),cmp=(x,y)=>{let z=x[0]*y[1]-y[0]*x[1];return z<0n?-1:z>0n?1:0},eq=(x,y)=>cmp(x,y)===0;
 const sum=xs=>xs.reduce(add,f(0n)),zero=f(0n),one=f(1n);
 function inv(x,m){if(m===1n)return 0n;let a=m,b=mod(x,m),u=0n,v=1n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}ck(a===1n,"inverse");return mod(u,m)}
 function g(n){let t=BigInt(n);return scale(sum([f(4n,8n*t-7n),f(-2n,8n*t-4n),f(-1n,8n*t-3n),f(-1n,8n*t-2n)]),15n)}
 function gg(n){let t=BigInt(n);return scale(sum([f(4n,8n*t-7n),f(-1n,8n*t-3n),f(1n-3n*t,(2n*t-1n)*(4n*t-1n))]),15n)}
 const N=264,R=[zero],D=[1n],Bpow=[1n],counts={source:0,clockCells:0,rawPairs:0,compactWeights:0,compactFloorEquality:0,weightedEnergy:0,greenDualBounds:0,steeringBounds:0,tailBounds:0,policyChecks:0};
 for(let n=1;n<=N;n++){const x=g(n);ck(eq(x,gg(n))&&x[1]%2n===1n,"source");D[n]=D[n-1]/gcd(D[n-1],x[1])*x[1];R[n]=add(scale(R[n-1],16n),x);Bpow[n]=16n*Bpow[n-1];counts.source++}
 const reports=[];
 const K=(x,y,d)=>{let r=mod(x-y,d);return d*d-6n*r*(d-r)};
 function rootLE(x,c,y){ // sqrt(x) <= c+sqrt(y), all nonnegative
   ck(cmp(x,zero)>=0&&cmp(c,zero)>=0&&cmp(y,zero)>=0,"positive roots");
   const z=sub(sub(x,pow(c,2)),y);return cmp(z,zero)<=0||cmp(pow(z,2),scale(mul(pow(c,2),y),4n))<=0;
 }
 for(const B of [16,32,64,128]){
  const m=Math.log2(B),BB=BigInt(B),t=Array.from({length:B},(_,i)=>B+i),rawDen=D[2*B-1],raw=t.map(n=>mod(R[n][0]*(rawDen/R[n][1]),rawDen)),u=t.map(n=>Number(mod(R[n][0]*inv(R[n][1],BB),BB)));
  ck(new Set(u).size===B,"clock bijective");const pairs=raw.map(x=>raw.map(y=>{counts.rawPairs++;return K(x,y,rawDen)}));
  const E=[],G=[];
  for(let q=1;q<=B;q*=2){
    const groups=Array.from({length:q},()=>[]);
    for(let i=0;i<B;i++)groups[u[i]%q].push(i);
    ck(groups.every(a=>a.length===B/q),"equal groups");counts.clockCells+=q;
    let num=0n,numGrid=0n;
    for(const a of groups)for(const i of a)for(const j of a){num+=pairs[i][j];numGrid+=K(BigInt(u[i]),BigInt(u[j]),BB)}
    const x=f(BigInt(q)*num,BB**2n*rawDen**2n),z=f(BigInt(q)*numGrid,BB**4n);
    ck(cmp(x,f(BigInt(q*q),BB**2n))>=0&&cmp(x,one)<=0,"finite floor");
    ck(eq(z,f(BigInt(q*q),BB**2n)),"equally spaced simultaneous control");E.push(x);G.push(z);
  }
  ck(eq(E[m],one),"terminal norm");
  const out={B,root6JTruncated6:Number(E[0][0]*1000000n/E[0][1])/1e6,compact:[]};
  for(const a of [f(1n,8n),f(1n,4n),f(1n,3n),f(1n,2n),f(3n,4n)]){
    const v=sum(E.map((x,k)=>mul(pow(a,k),k?sub(x,E[k-1]):x)));
    const tails=add(mul(sub(one,a),sum(E.slice(0,m).map((x,k)=>mul(pow(a,k),x)))),pow(a,m));
    ck(eq(v,tails)&&cmp(v,E[0])>=0&&cmp(v,one)<=0,"compact telescoping");
    const floor=add(mul(div(sub(one,a),f(BB**2n)),sum(Array.from({length:m},(_,k)=>pow(scale(a,4n),k)))),pow(a,m));
    const grid=sum(G.map((x,k)=>mul(pow(a,k),k?sub(x,G[k-1]):x)));
    ck(cmp(v,floor)>=0&&eq(grid,floor),"compact sharp floor");counts.compactWeights++;counts.compactFloorEquality++;
    out.compact.push({gamma:a.join("/"),energyTruncated6:Number(v[0]*1000000n/v[1])/1e6,floorTruncated6:Number(floor[0]*1000000n/floor[1])/1e6});
  }
  // Finite authenticated completion surrogate: beta_N, not the infinite beta.
  const M=2*B+8,beta=div(R[M],f(Bpow[M])),d=beta[1],y=t.map(n=>mod(beta[0]*Bpow[n],d));
  const tailBound=f(15n,BigInt(8*B+1)**2n);
  for(let i=0;i<B;i++){const T=sub(scale(beta,Bpow[t[i]]),R[t[i]]);ck(cmp(T,zero)>0&&cmp(T,tailBound)<=0,"source tail");counts.tailBounds++}
  const sixJ=(pts,den,w)=>{let s=0n,W=w.reduce((a,b)=>a+b,0n);for(let i=0;i<B;i++)for(let j=0;j<B;j++)s+=w[i]*w[j]*K(pts[i],pts[j],den);return f(s,W*W*den*den)};
  const ones=Array(B).fill(1n),root=sixJ(y,d,ones);
  const profiles=[ones,t.map(n=>BigInt(1+n%4)),raw.map(x=>1n+7n*(16n*x/rawDen===0n?1n:0n)),t.map((_,i)=>i<B/2?1n:33n),t.map((_,i)=>i<B/2?0n:1n)];
  for(const w of profiles){
    let W=w.reduce((a,b)=>a+b,0n),e=sixJ(y,d,w),er=sixJ(raw,rawDen,w);
    const diff=sub(e,er);ck(cmp(f(abs(diff[0]),diff[1]),scale(tailBound,12n))<=0,"weighted tail transfer");counts.weightedEnergy++;
    for(const L of [1,2,3,4]){
      let Gnum=0n;
      for(let i=0;i<B;i++){let v=0n;for(let j=0;j<L;j++)for(let k=0;k<L;k++)v+=K(mod(y[i]*16n**BigInt(j),d),mod(y[i]*16n**BigInt(k),d),d);Gnum+=w[i]*v}
      const A=f(Gnum,W*BigInt(L)**2n*d*d),ex=sub(A,f(1n,BigInt(L)));
      ck(cmp(A,zero)>=0&&cmp(A,one)<=0,"average feature norm");
      ck(cmp(ex,zero)<=0||cmp(pow(ex,2),scale(e,16n**BigInt(2*(L-1))))<=0,"Green dual finite bound");counts.greenDualBounds++;
      for(const delta of [f(1n,2n),f(1n,4n),f(1n,16n)]){
        const low=w.filter(z=>cmp(f(BB*z,W),delta)<0).length;
        const c=add(f(BigInt(L-1),BB),f(BigInt(low),BB));
        ck(rootLE(root,c,div(A,delta)),"steering inequality with actual weighted average");counts.steeringBounds++;
      }
    }
  }
  reports.push(out);
 }
 // Exact algebraic tests for the declared policy geometry, not integration of a physical trajectory.
 const qs=[[f(3n,5n),f(4n,5n)],[f(1n,3n),f(2n,3n),f(2n,3n)],[one,zero,zero],[zero,zero,one]];
 const dot=(x,y)=>sum(x.map((a,i)=>mul(a,y[i])));
 for(const q of qs)for(const kappa of [f(1n),f(2n),f(3n,7n)])for(const mass of [f(1n),f(5n,3n)]){
  let a=q.map((_,i)=>f(BigInt(i+1),BigInt(q.length+1))),da=dot(q,q.map((x,i)=>mul(x,a[i])));
  ck(eq(dot(q,q),one),"sphere");let force=q.map((x,i)=>scale(mul(mul(kappa,x),sub(a[i],da)),2n));
  ck(eq(dot(force,q),zero),"tangent force");
  let v0=q.map((_,i)=>f(BigInt(i+1))),v=v0.map((x,i)=>sub(x,mul(dot(q,v0),q[i])));
  let acc=force.map((x,i)=>sub(div(x,mass),mul(dot(v,v),q[i])));
  ck(eq(add(dot(q,acc),dot(v,v)),zero),"sphere acceleration");
  let V=scale(mul(kappa,da),-1n),Kinetic=div(mul(mass,dot(v,v)),f(2n)),sprime=sub(V,Kinetic);
  ck(eq(add(sub(Kinetic,V),sprime),zero),"null lift");
  ck(eq(sub(sprime,scale(V,2n)),scale(add(V,Kinetic),-1n)),"conserved energy momentum");
  ck(eq(sub(mul(mass,dot(v,acc)),dot(v,force)),zero),"mechanical power");
  let mean=div(sum(a),f(BigInt(q.length))),lap=div(scale(mul(kappa,sub(da,mean)),2n*BigInt(q.length)),mass);
  counts.policyChecks+=6;
  if(eq(q[0],one)){ck(cmp(lap,zero)<0,"NEC negative control");counts.policyChecks++;}
  if(eq(q[q.length-1],one)){ck(cmp(lap,zero)>0,"NEC positive control");counts.policyChecks++;}
 }
 return {status:"PASS",method:"exact BigInt rational arithmetic; original/grouped BBP source, Bernoulli kernels, rational root inequalities; policy instantaneous algebra (not a numerical geodesic solver)",counts,reports,scope:"finite checks only, beta_N surrogate explicitly distinct from infinite beta; no physical matter, independent referee, actual all-shell cancellation or normality proof"};
}
console.log(JSON.stringify(run(),null,2));
