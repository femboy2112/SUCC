// Exact BigInt and finite incidence checks for Gandalf IX. Run: node verify_objective_limit.js
function verifyObjectiveLimit(){
 const assert=(c,m)=>{if(!c)throw Error(m)};
 const C=x=>x%2n?(3n*x+1n)/2n:x/2n;
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const mod=(a,m)=>(a%m+m)%m;
 let words=[{w:"",s:0,c:0n}],A=1n,rescues=0,alias=0;
 for(let m=0;m<=8;m++){
   const residues=new Set();
   for(const {w,s,c} of words){
     const B=3n**BigInt(s);
     let y=1n,e=0;
     while(mod(A*y-c,B)!==0n){y*=2n;e++;assert(e<=2*Number(B),"missing ternary rescue");}
     const x=(A*y-c)/B;assert(x>0n,"positive lift");
     assert(!residues.has(mod(x,A)),"duplicate parity cylinder");residues.add(mod(x,A));
     let u=x,ww="";for(let j=0;j<m;j++){ww+=String(u%2n);u=C(u)}
     assert(ww===w&&u===y&&y===2n**BigInt(e),"literal terminating lift");rescues++;
     if(w==="1".repeat(m)&&m>0){assert(mod(x+1n,A)===0n,"negative boundary residue");alias++}
   }
   assert(BigInt(residues.size)===A,"incomplete cylinder bank");
   if(m===8)break;
   words=words.flatMap(({w,s,c})=>[{w:w+"0",s,c},{w:w+"1",s:s+1,c:3n*c+A}]);A*=2n;
 }
 let completion=0,noncycle=0,terminal=0,denomChecks=0,monotone=0,isolated=0;
 for(let x=1n;x<=256n;x++){
   let y=x,A=1n,B=1n,c=0n,s=0,oldNum=x,oldDen=1n;
   for(let m=0;m<=64;m++){
     assert(A*y===B*x+c,"affine identity");
     let r=x%A||A;
     assert((x-r)%A===0n,"positive residue");
     if(A>=x){assert(r===x,"finite height separation");isolated++}
     for(const t of [1n,2n]){
       const num=A*t-c,err=B*x-num;
       assert(err===A*(y-t)&&err%A===0n,"exact 2-adic completion");
       const den=B/gcd(B,num);
       assert(den===B/gcd(B,y-t),"ternary denominator identity");denomChecks++;
       if(y>=3n){
         assert(err>0n&&3n*err>=B*x,"real gap");
         assert(den*(x+1n)>2n**BigInt(s),"denominator debt");
       }
       if(y===t)assert(num===B*x&&den===1n,"cycle completion");
     }
     if(y>=3n)noncycle++;else terminal++;
     assert(A*y*oldDen>=oldNum*B,"monotone lifted action");monotone++;
     oldNum=A*y;oldDen=B;completion++;
     if(m===64)break;
     const b=y%2n;c=(b?3n*c:c)+b*A;A*=2n;if(b){B*=3n;s++}y=C(y);
   }
 }
 let normDefects=0;
 for(let T=1;T<=128;T++){
   let x=2n**BigInt(T+1)-1n,y=x;
   for(let j=0;j<T;j++){assert(y%2n===1n,"long odd control");const z=C(y);assert(z>y,"descent control");y=z}
   normDefects++;
 }
 // Independent finite induced graphs, not assertions about their infinite components.
 function graph(N,mutate=false){
   const p=Array.from({length:N},(_,i)=>i),find=i=>p[i]===i?i:(p[i]=find(p[i]));
   const join=(i,j)=>{p[find(i)]=find(j)};
   let edges=[];
   for(let i=1;i<=N;i++){let y=Number(C(BigInt(i)));if(mutate&&i===3)y=3;if(y<=N){edges.push([i-1,y-1]);join(i-1,y-1)}}
   const labels=Array.from({length:N},(_,i)=>find(i));
   // Incidence rank by independent exact elimination modulo a prime.
   const prime=101,md=x=>((x%prime)+prime)%prime;
   const inv=x=>{for(let k=1;k<prime;k++)if(md(k*x)===1)return k;throw Error("inv")};
   const mat=edges.map(([i,j])=>{let a=Array(N).fill(0);a[i]=md(a[i]+1);a[j]=md(a[j]-1);return a});
   let rank=0;for(let j=0;j<N&&rank<mat.length;j++){
     let r=rank;while(r<mat.length&&!mat[r][j])r++;if(r===mat.length)continue;
     [mat[r],mat[rank]]=[mat[rank],mat[r]];let c=inv(mat[rank][j]);for(let k=j;k<N;k++)mat[rank][k]=md(mat[rank][k]*c);
     for(let i=rank+1;i<mat.length;i++)if(mat[i][j]){let v=mat[i][j];for(let k=j;k<N;k++)mat[i][k]=md(mat[i][k]-v*mat[rank][k])}rank++;
   }
   const components=new Set(labels);assert(rank===N-components.size,"incidence kernel dimension");
   let matrixUnits=0;
   const adj=Array.from({length:N},()=>[]);for(const [i,j] of edges){adj[i].push(j);adj[j].push(i)}
   for(let i=0;i<N;i++){
     const seen=new Set([i]),q=[i];for(let k=0;k<q.length;k++)for(const j of adj[q[k]])if(!seen.has(j)){seen.add(j);q.push(j)}
     for(let j=0;j<N;j++)assert(seen.has(j)===(labels[i]===labels[j]),"matrix-unit reachability");
     matrixUnits+=seen.size;
   }
   for(const a of components){let f=labels.map(l=>BigInt(l===a));for(const [i,j] of edges)assert(f[i]===f[j],"central component indicator")}
   let A=1n;while(A<BigInt(N))A*=2n;
   const m=Number(A.toString(2).length-1),seen=new Set();
   for(let x=1n;x<=BigInt(N);x++){let y=x,w="";for(let j=0;j<m;j++){w+=String(y%2n);y=C(y)}assert(!seen.has(w),"full source partition");seen.add(w)}
   return {N,mutate,components:components.size,rank,matrixUnits};
 }
 const graphs=[8,16,32,64,128].flatMap(N=>[graph(N),graph(N,true)]);
 let weightChecks=0;
 for(let y=1n;y<=1000n;y++){
   const pre=[2n*y];if((2n*y-1n)%3n===0n)pre.push((2n*y-1n)/3n);
   for(const x of pre){assert(C(x)===y,"predecessor");assert(y*(y+1n)<=9n*x*(x+1n),"weight ratio");weightChecks++}
 }
 return {rescues,negativeBoundaryPrefixes:alias,completion,noncycle,terminal,denomChecks,monotone,isolated,normDefects,graphs,weightChecks};
}
console.log(JSON.stringify(verifyObjectiveLimit(),null,2));
