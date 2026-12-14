// Exact integer-capacity Hall transport and original-carrier sheet gluing.
function fellowshipSheet(){
 const ck=(v,m)=>{if(!v)throw Error(m)};
 const T=x=>x%2?(3*x+1)/2:x/2;
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 const frac=(a,b)=>{const g=gcd(a,b);return `${a/g}/${b/g}`};
 function flow(N,edges,S,K){
  const a=Array.from({length:N},()=>[]);
  function add(i,j,c){a[i].push({j,rev:a[j].length,c});a[j].push({j:i,rev:a[i].length-1,c:0})}
  for(const [i,j,c] of edges)add(i,j,c);
  let value=0,level=new Int32Array(N),pos=new Int32Array(N),queue=new Int32Array(N);
  function dfs(i,c){if(i===K)return c;for(;pos[i]<a[i].length;pos[i]++){const e=a[i][pos[i]];if(e.c>0&&level[e.j]===level[i]+1){const v=dfs(e.j,Math.min(c,e.c));if(v){e.c-=v;a[e.j][e.rev].c+=v;return v}}}return 0}
  for(;;){level.fill(-1);let q=1,h=0;queue[0]=S;level[S]=0;while(h<q){const i=queue[h++];for(const e of a[i])if(e.c&&level[e.j]<0){level[e.j]=level[i]+1;queue[q++]=e.j}}
   if(level[K]<0)break;pos.fill(0);for(;;){const v=dfs(S,Number.MAX_SAFE_INTEGER);if(!v)break;value+=v}
  }
  ck(edges.reduce((z,[i,j,c])=>z+(level[i]>=0&&level[j]<0?c:0),0)===value,"exact cut");
  return {value,seen:level};
 }
 let rows=[],closureRows=[],wordChecks=0,flowChecks=0,componentChecks=0;
 for(let m of [4,8,12,16,18,20]){
  const s=m/2,G=3**s,X=2**m,Y=Array.from({length:G},(_,i)=>G+i).filter(y=>y%3),U=Y.length;
  // Independently propagate the whole prefix family in triangular source coordinates.
  let cells=[new Map([[0,1]])];
  for(let j=0;j<m;j++){
   let n=Array.from({length:Math.min(s,j+1)+1},()=>new Map());
   for(let k=0;k<cells.length;k++)for(let [z,c] of cells[k])for(let b of [0,1]){
    const x=z+3**k*b,e=x%2;if(k+e>s||k+e+(m-j-1)<s)continue;
    const y=T(x);n[k+e].set(y,(n[k+e].get(y)||0)+c);wordChecks++;
   }
   cells=n;
  }
  const mass=cells[s],N=[...mass.values()].reduce((a,b)=>a+b,0);
  let bin=1;for(let k=1;k<=s;k++)bin=bin*(m-k+1)/k;
  ck(N===Math.round(bin)&&N*U<Number.MAX_SAFE_INTEGER,"exact count");
  for(let [z,c] of mass)ck(z>=0&&z<G&&z%3&&c>0,"unit guard");
  const A=Y.filter(y=>mass.has(y-G));
  for(let d of [0,1,2,4,8,12]){
   let parent=Int32Array.from(Y,(_,i)=>i),size=new Int32Array(U).fill(1),owner=new Map(),paths=[];
   function root(i){while(parent[i]!==i){parent[i]=parent[parent[i]];i=parent[i]}return i}
   function unite(i,j){i=root(i);j=root(j);if(i===j)return;if(size[i]<size[j])[i,j]=[j,i];parent[j]=i;size[i]+=size[j]}
   for(let i=0;i<U;i++){let y=Y[i],set=new Set([y]);for(let k=0;k<d;k++){y=T(y);set.add(y)}
    paths.push(set);for(let h of set){if(owner.has(h))unite(i,owner.get(h));else owner.set(h,i)}
   }
   let cm=new Map();for(let i=0;i<U;i++){const j=root(i);let v=cm.get(j)||[0,0];v[0]+=mass.get(Y[i]-G)||0;v[1]++;cm.set(j,v)}
   const defect=[...cm.values()].reduce((sum,[a,b])=>sum+Math.max(0,a*U-b*N),0);
   ck([...cm.values()].reduce((a,b)=>a+b[0],0)===N,"component mass");componentChecks+=U;
   closureRows.push({m,d,components:cm.size,overflow:frac(defect,N*U),error:defect/(N*U)});
   if(m>16)continue;
   let id=new Map();for(let h of owner.keys())id.set(h,id.size+2+A.length+U);
   const off=2+A.length,edges=[],index=new Map(Y.map((y,i)=>[y,i])),INF=N*U;
   for(let i=0;i<A.length;i++){const y=A[i];edges.push([0,2+i,mass.get(y-G)*U]);for(let h of paths[index.get(y)])edges.push([2+i,id.get(h),INF]);}
   for(let i=0;i<U;i++){edges.push([off+i,1,N]);for(let h of paths[i])edges.push([id.get(h),off+i,INF]);}
   const f=flow(id.size+off+U,edges,0,1),err=INF-f.value;
   ck(err>=defect,"closure relaxation");
   let cutMass=0,cutTargets=0;
   for(let i=0;i<A.length;i++)if(f.seen[2+i]>=0)cutMass+=mass.get(A[i]-G)*U;
   for(let i=0;i<U;i++)if(f.seen[off+i]>=0)cutTargets++;
   ck(cutMass-N*cutTargets===err,"Hall obstruction");
   if(d===0)ck(err===defect,"single map");
   rows.push({m,d,N,U,overflow:frac(err,INF),error:err/INF});flowChecks+=edges.length;
  }
 }
 // Brute-force Hall cuts on every nonempty row support of 3x3 binary sheets.
 let controls=0;
 for(let mask=0;mask<512;mask++){
  const nb=Array.from({length:3},(_,i)=>(mask>>(3*i))&7);if(nb.some(v=>!v))continue;
  for(let P of [[1,1,1],[1,2,3],[3,2,1]])for(let Q of [[1,1,1],[2,2,2],[1,3,2]]){
   const n=P.reduce((a,b)=>a+b),u=Q.reduce((a,b)=>a+b),tot=n*u;let expected=0;
   for(let S=0;S<8;S++){let a=0,B=0;for(let i=0;i<3;i++)if(S>>i&1){a+=P[i]*u;B|=nb[i]}let b=0;for(let j=0;j<3;j++)if(B>>j&1)b+=Q[j]*n;expected=Math.max(expected,a-b)}
   let e=[];for(let i=0;i<3;i++){e.push([0,2+i,P[i]*u]);for(let j=0;j<3;j++)if(nb[i]>>j&1)e.push([2+i,5+j,tot])}for(let j=0;j<3;j++)e.push([5+j,1,Q[j]*n]);
   ck(tot-flow(8,e,0,1).value===expected,"exhaustive Hall subsets");controls++;
  }
 }
 return {rows,closureRows,wordChecks,flowChecks,componentChecks,controls};
}
console.log(JSON.stringify(fellowshipSheet(),null,2));
