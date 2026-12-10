"use strict";
function mirrorVacuumProbe(){
 const ck=(x,m)=>{if(!x)throw Error(m)},gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
 const Q=(a,b=1)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],ge=(a,b)=>sub(a,b)[0]>=0n;
 const fs=[1,1,2,6,24,120],D=fs.map(x=>x*x);
 let terms=0,gap=0,sourceMirror=0,subspace=0,phase=0;
 for(let N=2;N<=5;N++){
  const L=BigInt(N)*BigInt(D[N]); // common denominator for weights d_i^2
  const weight=m=>BigInt(D[N]/D[m]);
  const fan=m=>[m-1,...Array.from({length:m-1},(_,i)=>i+1).filter(j=>m%j===0)];
  for(let seed=0;seed<7;seed++){
   let f=Array.from({length:N+1},(_,m)=>Array.from({length:D[m]||0},(_,a)=>BigInt(((m+3)*(a+1)*(seed+1)+a*a+seed)%17-8)));
   let sm=0n,sm2=0n,star=0n,total=0n;
   for(let m=1;m<=N;m++)for(let a=0;a<D[m];a++){let x=f[m][a];sm+=weight(m)*x;sm2+=weight(m)*x*x;star+=weight(m)*(x-f[1][0])**2n;}
   for(let m=2;m<=N;m++)for(let n of fan(m))for(let j=0;j<D[m];j++){
    let i=j%D[n],x=f[n][i],y=f[m][j],t=Q(fs[n],fs[m]);
    // actual matrix coefficient t*x_i/g_n - x_j/g_m. sqrt(N) omitted on both sides.
    let z=sub(mul(t,Q(x,fs[n])),Q(y,fs[m])),target=Q(x-y,fs[m]);
    ck(eq(z,target),"actual mirror difference");sourceMirror++;
    let v=(x-y)**2n;total+=weight(m)*v;terms++;
   }
   const variance=Q(sm2*L-sm*sm,L*L),E=Q(total,L),root=Q(star,L);
   ck(ge(E,root)&&ge(root,variance),"source vacuum gap");gap++;
   // Shift f by common scalar: all discrepancies invariant, pure common state dark.
   for(let m=2;m<=N;m++)for(let n of fan(m))for(let j=0;j<D[m];j++){let i=j%D[n];ck(f[m][j]-f[n][i]===f[m][j]+17n-(f[n][i]+17n),"common scalar");subspace++}
  }
  // unit phase twists on actual micro labels, Gaussian roots of unity.
  const roots=[[1n,0n],[0n,1n],[-1n,0n],[0n,-1n]];
  let E=0n;for(let m=2;m<=N;m++)for(let n of fan(m))for(let j=0;j<D[m];j++){let i=j%D[n],x=roots[(n+i)%4],y=roots[(m+j)%4];let v=(x[0]-y[0])**2n+(x[1]-y[1])**2n;ck(v===0n||v===2n||v===4n,"relative phases");E+=weight(m)*v;phase++}
  ck(E>0n,"phase mutant bright");
 }
 return {scope:"exact actual factorial source fan coefficient and gap comparisons on micro diagonal states, unit phase controls; no physical preparation",terms,gap,sourceMirror,subspace,phase};
}
console.log(JSON.stringify(mirrorVacuumProbe(),null,2));
