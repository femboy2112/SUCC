"use strict";
function carryAudit(){
 const assert=(c,m)=>{if(!c)throw Error(m)};
 const mod=(x,p)=>(x%p+p)%p,p=1009,pow=(a,n)=>{let r=1;for(;n;n>>=1,a=a*a%p)if(n&1)r=r*a%p;return r};
 function rank(A){let a=A.map(r=>r.map(x=>mod(x,p))),r=0;for(let j=0;j<a[0].length&&r<a.length;j++){let k=a.findIndex((v,i)=>i>=r&&v[j]!==0);if(k<0)continue;[a[r],a[k]]=[a[k],a[r]];let inv=pow(a[r][j],p-2);for(let i=r+1;i<a.length;i++)if(a[i][j]){let f=a[i][j]*inv%p;for(let l=j;l<a[i].length;l++)a[i][l]=mod(a[i][l]-f*a[r][l],p)}r++}return r}
 let fixtures=0,entry=0,union=0,rankChecks=0,comm=0,selection=0;
 for(const P of [5,9,17])for(const H of [7,13,29])for(const L of [1,2,3,4])for(const K of [1,2,4,8]){
  const A=Array.from({length:P},()=>Array(H).fill(1)),D=A.map(r=>r.slice());let unionCount=0;
  for(let l=0;l<L;l++){
   const x=Array.from({length:P},(_,i)=>((i*i+7*i*l+3*l+2)%31)),y=Array.from({length:H},(_,j)=>((3*j*j+5*j*l+2*j+9)%31));
   const cols=Array.from({length:H},(_,j)=>j).sort((a,b)=>y[a]-y[b]),step=Math.ceil(H/K);
   for(let i=0;i<P;i++){const threshold=cols.findIndex(j=>x[i]+y[j]>=31),t=threshold<0?H:threshold,t0=Math.floor(t/step)*step;let mis=0;for(let s=0;s<H;s++){let j=cols[s],a=x[i]+y[j]>=31?-1:1,b=s>=t0?-1:1;assert(a===(s>=t?-1:1),"sort threshold");A[i][j]*=a;D[i][j]*=b;mis+=a!==b;entry++}assert(mis<=step,"row budget");unionCount+=mis;union++}
  }
  let diff=0;for(let i=0;i<P;i++)for(let j=0;j<H;j++)diff+=A[i][j]!==D[i][j];assert(diff<=unionCount&&diff<=L*P*Math.ceil(H/K),"union");const bound=Math.min(P,H,(K+1)**L);assert(rank(D)<=bound,"rank over finite field (rational rank upper proof separate)");rankChecks++;fixtures++;
 }
 for(const P of [3,5,7,11])for(const H of [2,4,7,13]){const c=(a,b)=>a*H+b*P>=P*H?1:0;let nz=0;for(let a=0;a<P;a++)for(let b=0;b<H;b++){let d=c((a+1)%P,b)-c(a,b);if(d)nz++;assert((-1)**d===(-1)**c((a+1)%P,b)*(-1)**c(a,b),"commutator phase");comm++}assert(nz>0,"cross place noncommutativity")}
 // Exact depth selection for local modular charge addition.
 for(const p of [2,3,5,7]){const A=3,M=p**A,depth=x=>{x=mod(x,M);if(!x)return 0;let d=A;while(x%p===0){x/=p;d--}return d};for(let x=0;x<M;x++)for(let j=0;j<M;j++){const a=depth(x),s=depth(j),z=depth(x+j);assert(a!==s?z===Math.max(a,s):z<=a,"order selection");selection++}}
 return {fixtures,entry,union,rankChecks,comm,selection,scope:"Exact integer tests and modular rank diagnostics. Rank upper theorem is constructive over C, not inferred from reduction mod 1009."};
}
console.log(JSON.stringify(carryAudit(),null,2));
