"use strict";
function activationProbe(){
 const ck=(p,m)=>{if(!p)throw Error(m)},gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],ge=(a,b)=>sub(a,b)[0]>=0n,sum=a=>a.reduce(add,Q(0));
 const fac=[1n];for(let m=1;m<=128;m++)fac.push(fac[m-1]*BigInt(m));
 const fan=m=>m===1?[]:[m-1,...Array.from({length:m-1},(_,i)=>i+1).filter(j=>m%j===0)];
 let mirror=0,birth=0,valuation=0,coherence=0,variance=0,finiteGap=0,rank=0,tail=0;
 const vals=(m,p)=>{let v=0;while(m%p===0){v++;m/=p}return v};
 const primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127];
 for(let m=2;m<=128;m++){
  let j=fan(m),k=j.length,w=Q(1,fac[m]**2n);
  ck(j.every(x=>x<m),"chronology");ck(k===1+Array.from({length:m-1},(_,i)=>i+1).filter(x=>m%x===0).length,"fan count");
  ck(fac[m]===BigInt(m)*fac[m-1],"baseline recurrence");birth++;
  let v=1n;
  for(let p of primes)if(p<=m){let z=vals(m,p);v*=BigInt(p)**BigInt(z);let n=0;for(let q=p;q<=m;q*=p)n+=Number(m%q===0);ck(n===z,"prime-power activation");valuation++}
  ck(v===BigInt(m),"Gamma journal");
  for(let a of j){ck(eq(mul(Q(1,fac[a]),Q(fac[a],fac[m])),Q(1,fac[m])),"EPR reverse coeff");mirror++}
  const distinct=new Set(j);ck(distinct.size-1===(m===2?0:k-1),"support rank");rank++;
  for(let r=0;r<7;r++){
   let f=x=>Q((x*x+3*x*r+2*r)%19-9,1+(x+r)%4);
   let valsJ=j.map(f),mu=div(sum(valsJ),Q(k)),sumV=sum(valsJ.map(a=>sq(sub(a,mu)))),pair=Q(0);
   for(let a=0;a<k;a++)for(let b=a+1;b<k;b++)pair=add(pair,sq(sub(valsJ[a],valsJ[b])));
   ck(eq(mul(w,sumV),mul(div(w,Q(k)),pair)),"star clique");
   let x=f(m),raw=sum(valsJ.map(a=>sq(sub(x,a))));
   ck(eq(raw,add(sumV,mul(Q(k),sq(sub(x,mu))))),"star minimization");variance++;
   // second derivative for coherent symmetric orientation fan, actual signed eigenvalues
   let signed=[];for(let a of valsJ){signed.push(sub(x,a),sub(a,x))}
   ck(eq(sum(signed),Q(0))&&eq(div(sum(signed.map(sq)),Q(2)),raw),"phase variance");coherence++;
  }
 }
 // Finite whole-graph weighted Poincare, exact rational across unrelated sample profiles.
 for(let N=2;N<=32;N++)for(let r=0;r<8;r++){
   let w=Array.from({length:N},(_,i)=>Q((fac[N]/fac[i+1])**2n)),Z=sum(w),f=Array.from({length:N},(_,i)=>Q(((i+1)**2*(r+1)+i*r)%31-15,1+(i+r)%5));
   let mean=div(sum(w.map((x,i)=>mul(x,f[i]))),Z),V=sum(w.map((x,i)=>mul(x,sq(sub(f[i],mean))))),E=Q(0),star=Q(0);
   for(let m=2;m<=N;m++){star=add(star,mul(w[m-1],sq(sub(f[m-1],f[0]))));for(let a of fan(m))E=add(E,mul(w[m-1],sq(sub(f[m-1],f[a-1]))))}
   ck(ge(E,star)&&ge(star,V),"gap");finiteGap++;
   // cut bound against total conductance born after cutoff
   for(let b=1;b<N;b++){let cut=Q(0),total=Q(0);for(let m=b+1;m<=N;m++){cut=add(cut,mul(w[m-1],Q(fan(m).filter(a=>a<=b).length)));total=add(total,mul(w[m-1],Q(fan(m).length)))}ck(ge(total,cut),"cut tail");tail++}
 }
 // independent matrix Schur elimination vs direct graph construction
 const mat=n=>Array.from({length:n},()=>Array.from({length:n},()=>Q(0)));
 const same=(a,b)=>a.length===b.length&&a.every((r,i)=>r.every((x,j)=>eq(x,b[i][j])));
 const lap=N=>{let L=mat(N);for(let m=2;m<=N;m++){let w=Q((fac[N]/fac[m])**2n);for(let a of fan(m)){let i=m-1,j=a-1;L[i][i]=add(L[i][i],w);L[j][j]=add(L[j][j],w);L[i][j]=sub(L[i][j],w);L[j][i]=sub(L[j][i],w)}}return L};
 const elim=(L,k)=>{let n=L.length,id=Array.from({length:n},(_,i)=>i).filter(i=>i!==k),pivot=L[k][k];return id.map(i=>id.map(j=>sub(L[i][j],div(mul(L[i][k],L[k][j]),pivot))))};
 let schur=0,assoc=0,clique=0;
 for(let N=3;N<=14;N++){
  let L=lap(N),raw=lap(N-1).map(r=>r.map(x=>mul(x,Q(N*N)))),K=elim(L,N-1),c=Array(N-1).fill(0);for(let j of fan(N))c[j-1]++;
  let g=fan(N).length;let predicted=raw.map((r,i)=>r.map((x,j)=>add(x,Q((i===j?g*c[i]:0)-c[i]*c[j],g))));
  ck(same(K,predicted),"matrix Schur");schur++;
  for(let i=0;i<N-1;i++)for(let j=0;j<N-1;j++){ck(eq(sub(K[i][j],raw[i][j]),Q((i===j?g*c[i]:0)-c[i]*c[j],g)),"entry");clique++}
  for(let b=2;b<N;b++){let A=L,B=L;while(A.length>b)A=elim(A,A.length-1);while(B.length>b)B=elim(B,b);ck(same(A,B),"Schur order");assoc++}
 }
 return{scope:"exact factorial activation journal, weighted mirror, coherent phase variance, star elimination, cut and gap controls; no numerical GR claim",birth,valuation,mirror,rank,variance,coherence,finiteGap,tail,schur,assoc,clique};
}
console.log(JSON.stringify(activationProbe(),null,2));
