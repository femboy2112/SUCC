"use strict";
function probe(){
 let exact=0,numeric=0,maxResidual=0;
 const ck=(c,m)=>{if(!c)throw Error(m);exact++},near=(a,b,t,m)=>{let e=Math.abs(a-b);if(!Number.isFinite(e)||e>t)throw Error(m+": "+e);numeric++;maxResidual=Math.max(maxResidual,e)};
 const abs=x=>x<0n?-x:x,mod=(a,m)=>(a%m+m)%m;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const F=(a,b=1n)=>{if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]},add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],num=a=>Number(a[0])/Number(a[1]),str=a=>a.join("/"),lcm=(a,b)=>a/gcd(a,b)*b;
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}if(r!==1n)throw Error("nonunit");return mod(x,m)}
 let grids=[];
 for(let Q of [3,5,15,17,63,255,1023]){
  let q=BigInt(Q),cases=0;
  for(let p of [2n,3n,4n,5n,16n])if(gcd(p,q)===1n){let pinv=inv(p,q);for(let j=0n;j<q;j++){
   ck(mod(p*(pinv*j+1n),q)===mod(j+p,q),"dilation shift");
   ck(mod(pinv*j,q)===mod(j*pinv,q),"dilation clock exponent");
   let i=mod(j+1n,q);ck(mod(i-j,q)===1n,"Weyl phase");
   ck(mod(p*pinv,q)===1n,"paired phase preserved");cases++;
  }}
  grids.push({Q,cases,phaseAngle:2*Math.PI/Q})
 }
 ck(mod(15n*17n,255n)===0n,"15/17 cross-Weyl commute");
 let fact=[1n];for(let n=1;n<=8;n++)fact.push(fact.at(-1)*BigInt(n));
 let suffix=[];
 for(let [n,m] of [[1,2],[2,3],[1,3],[2,4],[3,5],[4,6]]){
  let R=(fact[m]/fact[n])**2n,r=Number(R),cases=[];
  for(let s=1;s<=r;s++)if(r%s===0){
   let support=0;for(let k=0;k<r;k++){let trivial=(k%s===0);if(trivial)support++;ck((BigInt(k)*BigInt(r/s))%R===0n?trivial:!trivial,"subgroup character");}
   ck(support===r/s,"dual support cardinality");ck(s*support===r,"sharp support product");
   cases.push({s,dual:support})
  }
  let entropy=0;for(let j=n+1;j<=m;j++)entropy+=2*Math.log(j);near(entropy,Math.log(r),1e-12,"Gamma stratification");
  suffix.push({n,m,R:r,entropyNats:entropy,entropyBits:entropy/Math.log(2),subgroups:cases})
 }
 const b=16,bb=16n,zero=F(0n),one=F(1n);
 let U=zero,H=1n,V=[zero];for(let n=1n;n<=127n;n++){U=mul(U,F(bb));for(let [a,d] of [[4n,8n*n-7n],[-2n,8n*n-4n],[-1n,8n*n-3n],[-1n,8n*n-2n]])U=add(U,F(a,d));H=lcm(lcm(H,3n),2n*n-1n);V.push(F(H*mod(U[0],U[1])/U[1],H))}
 function K(x,y){let d=sub(x,y),t=mod(d[0],d[1]);if(2n*t>d[1])t=d[1]-t;return sub(F(d[1]>bb*t?d[1]-bb*t:0n,d[1]),F(1n,bb))}
 function pair(v){let p=zero;for(let x of v)for(let y of v)p=add(p,K(x,y));return mul(p,F(1n,BigInt(v.length*v.length)))}
 const Hprob=p=>-p.reduce((s,x)=>s+(x>0?x*Math.log(x):0),0);
 function packet(q,phase=0){let p=q.reduce((s,x)=>s+(x-1/b)**2,0),a=q.map(Math.sqrt),f=Array.from({length:b},(_,k)=>{let R=0,I=0;for(let j=0;j<b;j++){let t=2*Math.PI*(phase-k)*j/b;R+=a[j]*Math.cos(t)/4;I+=a[j]*Math.sin(t)/4}return R*R+I*I}),d=1-f[0],HF=Hprob(f),HZ=Hprob(q);
  near(f.reduce((s,x)=>s+x,0),1,1e-12,"DFT normalization");
  if(phase===0){near(Math.max(0,p/4-d),0,1e-12,"Hellinger lower");near(Math.max(0,d-b*p),0,1e-12,"Hellinger upper");near(Math.max(0,...f.map(x=>x-f[0])),0,1e-12,"zero maximal");near(Math.max(0,Math.log(b)-HZ-HF),0,1e-12,"entropy uncertainty");near(Math.max(0,d-HF),0,1e-12,"entropy lower")}
  return {p,d,HF,HZ,zero:f[0],peak:f.indexOf(Math.max(...f))}
 }
 function integrate(v,name){let H=1n;for(let x of v)H=lcm(H,x[1]);let k=v.map(x=>mod(x[0]*(H/x[1]),H)),events=[0n,H,...k.map(x=>mod(-bb*x,H))];events=[...new Set(events)].sort((a,b)=>a<b?-1:a>b?1:0);let P=zero,mean={p:0,d:0,HF:0,HZ:0};let B=BigInt(v.length);
  for(let i=0;i+1<events.length;i++){let count=Array(b).fill(0);for(let x of k)count[Number(mod((bb*x+events[i])/H,bb))]++;let w=F(events[i+1]-events[i],H),q=count.map(x=>x/v.length),r=packet(q);let exactP=sub(F(BigInt(count.reduce((s,x)=>s+x*x,0)),B*B),F(1n,bb));P=add(P,mul(w,exactP));for(let x of Object.keys(mean))mean[x]+=num(w)*r[x]}
  ck(eq(P,pair(v)),"independent rational origin mean");
  near(num(P),mean.p,1e-12,"numerical integration");near(Math.max(0,num(P)/4-mean.HF),0,1e-12,"averaged entropy lower");
  return{name,B:v.length,intervals:events.length-1,exactP:str(P),...mean}
 }
 let shells=[];for(let B of [2,4,8,16,32,64])shells.push(integrate(V.slice(B,2*B),"actual"));
 shells.push(integrate(Array(16).fill(zero),"lock"));shells.push(integrate(Array.from({length:16},(_,i)=>F(BigInt(i),16n)),"balanced grid"));
 const phase=packet(Array(b).fill(1/b),3);near(phase.zero,0,1e-12,"phase ramp wrong zero port");ck(phase.peak===3,"phase ramp shifted peak");near(phase.HF,0,1e-12,"entropy-only blind phase");
 return{exactAssertions:exact,numericalComparisons:numeric,maxResidual,grids,suffix,shells,phase,scope:"Exact BigInt finite residue/phase exponents, subgroup cardinalities and rational primitive pair vs origin histogram; floating DFT/entropy checks; no physical gate or selected asymptotic estimate."}
}
console.log(JSON.stringify(probe(),null,2));
