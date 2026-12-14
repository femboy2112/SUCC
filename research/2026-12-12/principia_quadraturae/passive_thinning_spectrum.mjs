// Exact orthogonal modes for a single binomial thinning component.
function passiveThinningSpectrum(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const f=[1n];for(let j=1;j<=32;j++)f.push(BigInt(j)*f[j-1]);
 const C=(n,k)=>k<0||k>n?0n:f[n]/f[k]/f[n-k],sum=a=>a.reduce((x,y)=>x+y,0n);
 const phi=(n,d,k,a,b)=>sum(Array.from({length:d+1},(_,r)=>C(k,r)*C(n-k,d-r)*(b-a)**BigInt(r)*(-a)**BigInt(d-r)));
 let profiles=0,orthogonal=0,transport=0,adjoint=0,rank=0;
 for(let m=1;m<=18;m++)for(let [a,b] of [[1n,2n],[1n,3n],[2n,5n]]){
  let p=Array.from({length:m+1},(_,k)=>C(m,k)*a**BigInt(k)*(b-a)**BigInt(m-k));
  let F=Array.from({length:m+1},(_,d)=>p.map((_,k)=>phi(m,d,k,a,b)));
  for(let d=0;d<=m;d++)for(let e=0;e<=d;e++){
    ck(sum(p.map((w,k)=>w*F[d][k]*F[e][k]))===(d===e?b**BigInt(m)*C(m,d)*(a*(b-a))**BigInt(d):0n),"orthogonality");orthogonal++;
  }
  for(let l=0;l<=m;l++){
   let G=Array.from({length:m+1},(_,d)=>Array.from({length:l+1},(_,j)=>d<=l?phi(l,d,j,a,b):0n));
   let P=Array.from({length:l+1},(_,j)=>C(l,j)*a**BigInt(j)*(b-a)**BigInt(l-j));
   // Conditioning on first l items: remaining count has Bin(m-l,a/b).
   for(let d=0;d<=m;d++)for(let j=0;j<=l;j++){
     ck(sum(Array.from({length:m-l+1},(_,h)=>C(m-l,h)*a**BigInt(h)*(b-a)**BigInt(m-l-h)*F[d][j+h]))===b**BigInt(m-l)*G[d][j],"conditional centered product");transport++;
   }
   // Adjoint by genuine hypergeometric thinning: T^*f_l = C(l,d)/C(m,d) f_m.
   for(let d=0;d<=l;d++)for(let k=0;k<=m;k++){
     let v=sum(Array.from({length:l+1},(_,j)=>C(k,j)*C(m-k,l-j)*G[d][j]));
     ck(v*C(m,d)===C(m,l)*C(l,d)*F[d][k],"adjoint mode");adjoint++;
   }
   // Hypergeometric row rank l+1 on full support: first l+1 columns triangular.
   for(let j=0;j<=l;j++){ck(C(j,j)*C(m-j,l-j)>0n,"positive rank diagonal");for(let k=0;k<j;k++)ck(C(k,j)===0n,"rank triangle")}
   rank++;
  }
  profiles++;
 }
 return {profiles,orthogonal,transport,adjoint,rank,scope:"Exact integer arithmetic in binomial reference laws; no assertion that genuine zeta sheets are a single binomial law."};
}
console.log(JSON.stringify(passiveThinningSpectrum(),null,2));
