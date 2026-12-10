"use strict";
function continuumProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const rows=[],fixed=[],tail=[];
 const profiles=[
  {name:"linear",f:x=>x,local:1,anchor:1/3,pint:p=>(1-1/p)**2/3},
  {name:"quadratic",f:x=>x*x,local:4/3,anchor:1/5,pint:p=>(1-1/p**2)**2/5},
  {name:"cosine",f:x=>Math.cos(Math.PI*x),local:Math.PI**2/2,anchor:1.5},
  {name:"affine-offset",f:x=>3+x,local:1,anchor:1/3,pint:p=>(1-1/p)**2/3}
 ];
 const simp=(f,N=8192)=>{let v=f(0)+f(1);for(let i=1;i<N;i++)v+=(i%2?4:2)*f(i/N);return v/(3*N)};
 for(let N of [128,512,2048,8192,32768,131072]){
  let count=0;for(let d=2;d<=N;d++)count+=Math.floor(N/d);
  for(const pf of profiles){
   const f=Float64Array.from({length:N+1},(_,i)=>pf.f(i/N));let S=0,V=0;
   for(let n=1;n<N;n++)S+=N*(f[n+1]-f[n])**2;
   for(let d=2;d<=N;d++)for(let j=1;j*d<=N;j++)V+=(f[j*d]-f[j])**2;
   let anchor=V/(N*Math.log(N));
   rows.push({N,profile:pf.name,local:S,expectedLocal:pf.local,anchor,expectedAnchor:pf.anchor,anchorError:Math.abs(anchor-pf.anchor),divisorDensity:count/(N*Math.log(N)),unscaledRatio:V/N});
   for(let p of [2,3,5,7]){let V=0;for(let j=1;j*p<=N;j++)V+=(f[j*p]-f[j])**2;
     let expected=(pf.pint?pf.pint(p):simp(x=>(pf.f(x)-pf.f(x/p))**2))/p;
     fixed.push({N,profile:pf.name,p,value:V/N,expected,error:Math.abs(V/N-expected)});
   }
  }
 }
 // For fixed integer n, escaping multiples give divergent unfolded energy on delta_n.
 for(let n of [1,2,7,37])for(let N of [128,512,2048,8192]){
   let outward=0;for(let m=2*n;m<=N;m+=n)outward++;
   ck(outward===Math.floor(N/n)-1,"tail degree");tail.push({n,N,outward});
 }
 // Independent exact finite edge count and integer quadratic numerator for polynomial profiles.
 let exact=0;
 for(let N=2;N<=80;N++){
  let e=0n,t=0n,p=0n,q=0n,edges=0;
  for(let m=2;m<=N;m++)for(let j=1;j<m;j++)if(m%j===0){e+=BigInt(m-j)**2n;p+=(BigInt(m)**2n-BigInt(j)**2n)**2n;edges++}
  let cnt=0;for(let d=2;d<=N;d++)for(let j=1;j*d<=N;j++){t+=BigInt(j*(d-1))**2n;q+=(BigInt(j)**2n*BigInt(d*d-1))**2n;cnt++}
  ck(e===t&&p===q&&edges===cnt,"independent divisor enumeration");exact+=3;
 }
 const last=rows.filter(r=>r.N===131072);
 for(let r of last){ck(Math.abs(r.local-r.expectedLocal)<1e-3,"local convergence");ck(r.anchorError<rows.find(s=>s.N===128&&s.profile===r.profile).anchorError,"anchor improvement")}
 return{scope:"exact small divisor enumeration; floating finite-volume local and nonlocal form values, not interval or convergence proof",exact,rows,fixed,tail};
}
console.log(JSON.stringify(continuumProbe(),null,2));
