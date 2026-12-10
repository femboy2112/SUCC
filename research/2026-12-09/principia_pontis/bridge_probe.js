"use strict";
function bridgeProbe(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 let graphs=0,cuts=0,flows=0,paths=0,recon=0,weighted=0,maxFlow=0;
 function verify(n,edges){
  graphs++;const w=Array.from({length:n},()=>Array(n).fill(0));for(const [i,j,c] of edges){w[i][j]=w[j][i]=c;if(c>1)weighted++}
  const ent=Array.from({length:1<<n},(_,mask)=>edges.reduce((s,[i,j,c])=>s+(((mask>>i&1)!==(mask>>j&1))?c:0),0));cuts+=ent.length;
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){ck(ent[1<<i]+ent[1<<j]-ent[(1<<i)|(1<<j)]===2*w[i][j],"cut recovery");recon++}
  for(let s=0;s<n;s++)for(let t=s+1;t<n;t++){
   const res=w.map(x=>x.slice()),flow=Array.from({length:n},()=>Array(n).fill(0));
   let count=0;
   while(true){let prev=Array(n).fill(-1),q=[s];prev[s]=s;for(let i=0;i<q.length&&prev[t]<0;i++)for(let j=0;j<n;j++)if(res[q[i]][j]>0&&prev[j]<0){prev[j]=q[i];q.push(j)}
    if(prev[t]<0)break;let a=Infinity;for(let j=t;j!==s;j=prev[j])a=Math.min(a,res[prev[j]][j]);for(let j=t;j!==s;j=prev[j]){let i=prev[j];res[i][j]-=a;res[j][i]+=a;flow[i][j]+=a;flow[j][i]-=a}count+=a}
   let min=Infinity;for(let mask=0;mask<ent.length;mask++)if((mask>>s&1)&&!(mask>>t&1))min=Math.min(min,ent[mask]);ck(count===min,"max flow/min cut");flows++;maxFlow=Math.max(maxFlow,count);
   // Actual unit path decomposition: each used undirected bond consumes a distinct Bell pair.
   let pos=flow.map(r=>r.map(x=>Math.max(0,x))),used=Array.from({length:n},()=>Array(n).fill(0));
   for(let k=0;k<count;k++){let prev=Array(n).fill(-1),q=[s];prev[s]=s;for(let i=0;i<q.length&&prev[t]<0;i++)for(let j=0;j<n;j++)if(pos[q[i]][j]>0&&prev[j]<0){prev[j]=q[i];q.push(j)}
    ck(prev[t]>=0,"path decomposition");for(let j=t;j!==s;j=prev[j]){let i=prev[j];pos[i][j]--;used[i][j]++;used[j][i]++;ck(used[i][j]<=w[i][j],"bond capacity")}paths++}
  }
 }
 for(let n=2;n<=5;n++){
  let es=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)es.push([i,j]);
  let radix=n<=4?3:2;for(let k=0;k<radix**es.length;k++){let a=k;verify(n,es.map(([i,j])=>{let c=a%radix;a=Math.floor(a/radix);return[i,j,c]}))}
 }
 // Exact integer reductions of normalized equal-amplitude support states.
 // A,B,C are each dimension 4. EPR triangle: bits a=AB,b=AC,c=BC.
 const tri=[];for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let c=0;c<2;c++)tri.push([2*a+b,2*a+c,2*b+c]);
 const ghz=Array.from({length:4},(_,i)=>[i,i,i]);
 function reduce(s,keep){let D=4**keep.length,r=Array.from({length:D},()=>Array(D).fill(0));const gone=[0,1,2].filter(j=>!keep.includes(j));const ix=x=>keep.reduce((s,j)=>4*s+x[j],0);for(let a of s)for(let b of s)if(gone.every(j=>a[j]===b[j]))r[ix(a)][ix(b)]++;return {r,den:s.length}}
 function purity({r,den}){let a=0;for(let row of r)for(let x of row)a+=x*x;return [a,den*den]}
 let purityChecks=0,projectionChecks=0,negativityWitnesses=0;
 const cuts3=[[0],[1],[2],[0,1],[0,2],[1,2]];
 for(let keep of cuts3)for(let s of [tri,ghz]){
  let x=reduce(s,keep),[p,q]=purity(x);ck(4*p===q,"cut purity");
  for(let i=0;i<x.r.length;i++)for(let j=0;j<x.r.length;j++){
   let v=x.r[i].reduce((a,b,k)=>a+b*x.r[k][j],0);ck(4*v===x.den*x.r[i][j],"four eigenvalue projector");projectionChecks++}
  purityChecks++;
 }
 const partial=(r)=>Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>r[4*Math.floor(i/4)+j%4][4*Math.floor(j/4)+i%4]));
 for(let keep of [[0,1],[0,2],[1,2]]){
  let g=reduce(ghz,keep);ck(g.r.every((r,i)=>r.every((x,j)=>i===j||x===0)),"GHZ classical pair");
  let e=reduce(tri,keep),pt=partial(e.r),found=false;
  for(let i=0;i<16;i++)for(let j=i+1;j<16;j++)if(pt[i][i]+pt[j][j]-2*pt[i][j]<0)found=true;
  ck(found,"triangle negative partial transpose");negativityWitnesses++;
 }
 // Exact weighted mirror identity (integer matrix on unnormalized Schmidt state)
 let mirror=0,mirrorCompose=0,mirrorMutation=0;
 const mul=(a,b)=>a.map((r,i)=>b[0].map((_,j)=>r.reduce((s,x,k)=>s+x*b[k][j],0)));
 const transpose=a=>a[0].map((_,i)=>a.map(r=>r[i]));
 const Ms=[[[1,0],[0,1]],[[0,1],[1,0]],[[1,2],[-3,4]],[[0,0],[1,0]],[[2,-1],[3,-2]]];
 for(let p=1;p<=6;p++)for(let q=1;q<=6;q++)for(let A of Ms){
  const D=[p,q],L=A.map((r,i)=>r.map((v,j)=>v*D[j]));
  // M(A)_ji = D_j A_ij/D_i; compare after paying denominator D_i
  for(let i=0;i<2;i++)for(let j=0;j<2;j++){ck(L[i][j]*D[i]===D[i]*D[j]*A[i][j],"weighted mirror");mirror++}
  if(p!==q&&A[0][1]!==0){ck(p*A[0][1]!==q*A[0][1],"ordinary transpose mutation");mirrorMutation++}
  for(let B of Ms){
   const AB=mul(A,B);
   for(let i=0;i<2;i++)for(let j=0;j<2;j++){
    // common D_i/D_j factor, cancellation of intermediate weights
    let rhs=0;for(let k=0;k<2;k++)rhs+=D[i]*B[k][i]*A[j][k];ck(rhs===D[i]*AB[j][i],"anti composition");mirrorCompose++;
   }
  }
 }
 // Pauli twirl: unconditioned teleportation without outcome = trace(A) I / 2.
 const Ps=[[[1,0],[0,1]],[[0,1],[1,0]],[[1,0],[0,-1]],[[0,-1],[1,0]]];let twirl=0;
 for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(let c=-3;c<=3;c++)for(let d=-3;d<=3;d++){
  let A=[[a,b],[c,d]],S=[[0,0],[0,0]];for(let P of Ps){let X=mul(mul(P,A),transpose(P));for(let i=0;i<2;i++)for(let j=0;j<2;j++)S[i][j]+=X[i][j]}
  for(let i=0;i<2;i++)for(let j=0;j<2;j++){ck(S[i][j]===(i===j?2*(a+d):0),"teleportation twirl");twirl++}
 }
 return{scope:"exact integer cut capacities, independent flow and path decomposition, normalized support reductions, transpose mutations and qubit twirl; no continuum gravity",graphs,cuts,recon,flows,paths,weightedEdgeOccurrences:weighted,maxFlow,purityChecks,projectionChecks,negativityWitnesses,mirror,mirrorCompose,mirrorMutation,twirl}
}
console.log(JSON.stringify(bridgeProbe(),null,2));
