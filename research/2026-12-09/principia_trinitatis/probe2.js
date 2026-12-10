"use strict";
function probe2(){
 const assert=(c,m)=>{if(!c)throw Error(m)};
 const mod=(x,q)=>((x%q)+q)%q;
 let graphs=0,starts=0,maxRatio=0,maxActual=0,maxBound=0,targets=0;
 // All connected undirected graphs n=2..5, three bounded score landscapes.
 for(let n=2;n<=5;n++){
  let es=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)es.push([a,b]);
  for(let mask=0;mask<2**es.length;mask++){
   let E=Array.from({length:n},()=>[]);for(let i=0;i<es.length;i++)if(mask>>i&1){let [a,b]=es[i];E[a].push(b);E[b].push(a)}
   let stack=[0],vis=new Set([0]);for(let k=0;k<stack.length;k++)for(let j of E[stack[k]])if(!vis.has(j)){vis.add(j);stack.push(j)}
   if(vis.size!==n)continue;graphs++;
   const deg=Math.max(...E.map(e=>e.length));
   for(let t=0;t<n;t++){
    let dist=Array(n).fill(-1),queue=[t];dist[t]=0;for(let k=0;k<queue.length;k++)for(let j of E[queue[k]])if(dist[j]<0){dist[j]=dist[queue[k]]+1;queue.push(j)}
    for(let V of [Array(n).fill(0),Array.from({length:n},(_,i)=>i),Array.from({length:n},(_,i)=>((i*7+t*3)%5)-2)]){
     const K=Math.ceil((Math.max(...V)-Math.min(...V))/1);
     let B=[0];for(let i=1;i<n;i++)B.push(1+deg*(B[i-1]+K+1));
     let bound=dist.reduce((a,i)=>a+B[i],0);
     for(let s=0;s<n;s++)if(s!==t){
      let x=s,N=Array(n).fill(0),steps=0;N[x]++;
      while(x!==t){let y=E[x].slice().sort((i,j)=>(V[i]+N[i])-(V[j]+N[j])||i-j)[0];x=y;steps++;N[x]++;assert(steps<=bound,"graph bound");if(x!==t)for(let i=0;i<n;i++)assert(N[i]<=B[dist[i]],"vertex bound");}
      starts++;maxRatio=Math.max(maxRatio,steps/bound);maxActual=Math.max(maxActual,steps);maxBound=Math.max(maxBound,bound);
     }
    }targets++;
   }
  }
 }
 // Independent exact finite shears and their symplectic momentum lift as preservation of the pairing.
 let pairing=0,mutation=0;
 for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(let r=-2;r<=2;r++)for(let m=-2;m<=2;m++)for(let c=-2;c<=2;c++)for(let p=-1;p<=1;p++){
  let R=r,M=m,C=c+a*b*r,pR=2-a*b*p,pM=-3,pC=p;
  assert(pR*R+pM*M+pC*C===2*r-3*m+p*c,"canonical form evaluation");pairing++;
  if(a*b*r*p!==0){assert(2*R+pM*M+pC*C!==2*r-3*m+p*c,"omitted reaction");mutation++}
 }
 // Exact finite-source clock fingerprints, independent modular evaluation via inverse denominator.
 const inv=(a,m)=>{let r=m,s=a,t=0,u=1;while(s){let k=Math.floor(r/s);[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}assert(r===1,"inverse");return mod(t,m)};
 let residue=0;
 for(let k=1;k<=11;k++){
  const q=2**k,S=new Set();
  for(let n=0;n<q;n++){
   let x=mod(15*(4*inv(mod(8*n-7,q),q)-inv(mod(8*n-3,q),q)-(3*n-1)*inv(mod((2*n-1)*(4*n-1),q),q)),q);
   S.add(x);residue++;
  }
  assert(S.size===q,"clock isometry finite");
 }
 // Characteristic polynomial for a positive weighted path via determinant recurrence.
 // H/J=N*I-A, products of neighboring off-diagonals j(N-j+1).
 let spectra=0;
 const polyadd=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0n)+(b[i]??0n));
 for(let N=1;N<=20;N++){
  let prev=[1n],cur=[-BigInt(N),1n];
  for(let j=1;j<=N;j++){let next=polyadd(polyadd([0n,...cur],cur.map(x=>-BigInt(N)*x)),prev.map(x=>-BigInt(j*(N-j+1))*x));prev=cur;cur=next}
  for(let k=0;k<=N;k++){let val=0n;for(let i=cur.length-1;i>=0;i--)val=val*BigInt(2*k)+cur[i];assert(val===0n,"positive clock spectrum");spectra++}
 }
 return {scope:"exact finite graph occupation bounds, integer pairing and mutation, modular clock and determinant recurrence",graphs,starts,targets,maxRatio,maxActual,maxBound,pairing,mutation,residue,spectra};
}
console.log(JSON.stringify(probe2(),null,2));
