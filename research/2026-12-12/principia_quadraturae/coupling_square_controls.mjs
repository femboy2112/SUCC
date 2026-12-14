// Exact finite positive marginal / indefinite coupling controls.
function jointSquareProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 // Scaled integer symmetric matrices, determinant by exact Bareiss elimination.
 function det(A){const M=A.map(r=>r.slice());let d=1n,sgn=1n;for(let i=0;i<M.length-1;i++){let p=i;while(p<M.length&&!M[p][i])p++;if(p===M.length)return 0n;if(p!==i){[M[p],M[i]]=[M[i],M[p]];sgn=-sgn}
  const a=M[i][i];for(let j=i+1;j<M.length;j++)for(let k=i+1;k<M.length;k++){let x=M[j][k]*a-M[j][i]*M[i][k];ck(x%d===0n,"exact Bareiss division");M[j][k]=x/d}for(let j=i+1;j<M.length;j++)M[j][i]=0n;d=a;
 }return sgn*M[M.length-1][M.length-1]}
 let local=0,boosts=0,schur=0,coherent=0;
 // G=(1+c)I-c11^T, c=2/(2k-1). Every <=k principal
 // restriction is strictly positive, whole (k+1) matrix is indefinite.
 for(let k=2;k<=24;k++){
  const d=BigInt(2*k-1),c=2n;
  for(let n=1;n<=k+1;n++){
   let M=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?d:-c));
   let D=det(M),expected=(d+c)**BigInt(n-1)*(d-c*BigInt(n-1));
   ck(D===expected&&((D>0n)===(n<=k)),"local-vs-global principal family");local++;
  }
 }
 for(let a=2n;a<=20n;a++)for(let k=1;k<=12;k++){
  let x=a**BigInt(k),den=x;
  // cosh eta=(x+x^-1)/2; sinh eta=(x-x^-1)/2.
  let C=x*x+1n,S=x*x-1n;
  ck(C*C-S*S===4n*den*den,"exact mass shell");
  // Gram with v0=(1,0), veta=(cosh,sinh); scaled by 2 den.
  const M=[[2n*den,C],[C,2n*den]];
  ck(det(M)===-S*S&&det(M)<0n,"positive observers negative coupling");boosts++;
 }
 // All entries of B=(q/d) J are individually <1, its singular value
 // is n q/d. Evaluate full determinant and signed Schur form exactly.
 for(let n=2;n<=10;n++)for(let d=2;d<=8;d++)for(let q=1;q<d;q++){
  const D=BigInt(d),C=BigInt(q),N=BigInt(n);
  let M=Array.from({length:2*n},(_,i)=>Array.from({length:2*n},(_,j)=>i===j?D:(i<n)!==(j<n)?C:0n));
  let delta=D*D-(N*C)**2n;
  ck(det(M)===D**BigInt(2*n-2)*delta,"Schur rank-one determinant");
  // The contrast (+1 on first side,-1 on second side) has energy 2n(d-nq).
  let v=Array.from({length:2*n},(_,i)=>i<n?1n:-1n);
  let value=M.reduce((s,row,i)=>s+row.reduce((p,x,j)=>p+v[i]*x*v[j],0n),0n);
  ck(value===2n*N*(D-N*C),"coherent coupling witness");schur++;
  if(delta<0n){ck(value<0n&&D*D-C*C>0n,"pairwise pass/global fail");coherent++}
 }
 return {local,boosts,schur,coherent};
}
console.log(JSON.stringify(jointSquareProbe(),null,2));
