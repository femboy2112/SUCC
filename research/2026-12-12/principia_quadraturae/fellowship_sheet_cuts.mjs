// Exhaustive finite capacity cuts and deterministic integer assignment controls.
function cutProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 function allCuts(nb,P,Q){
  const n=nb.length,S=1<<n,out=[];
  for(let mask=0;mask<S;mask++){
   let p=0,y=0;for(let i=0;i<n;i++)if(mask>>i&1){p+=P[i];y|=nb[i]}
   let q=0;for(let j=0;j<Q.length;j++)if(y>>j&1)q+=Q[j];
   out.push({d:p-q,y});
  }
  return out;
 }
 let sheets=0,pairs=0,mutants=0,integer=0,allAssignments=0,improvements=0;
 for(let mask=0;mask<512;mask++){
  const nb=Array.from({length:3},(_,i)=>(mask>>(3*i))&7);if(nb.some(a=>!a))continue;
  for(let [P,Q] of [[[1,1,1],[1,1,1]],[[2,1,3],[1,2,3]],[[3,2,1],[2,2,2]],[[2,1,3],[1,1,2]],[[2,1,3],[2,4,4]]]){
   let cuts=allCuts(nb,P,Q),D=Math.max(...cuts.map(c=>c.d));
   for(let a=0;a<8;a++)for(let b=0;b<8;b++){
    ck(cuts[a].d+cuts[b].d<=cuts[a|b].d+cuts[a&b].d,"supermodularity");
    if(cuts[a].d===D&&cuts[b].d===D)ck(cuts[a|b].d===D&&cuts[a&b].d===D,"maximizer lattice");
    pairs++;
   }
   for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(!(nb[i]>>j&1)){
    let newNb=nb.slice();newNb[i]|=1<<j;
    let D2=Math.max(...allCuts(newNb,P,Q).map(c=>c.d));
    const hit=cuts.every((c,S)=>c.d!==D||((S>>i&1)&&!(c.y>>j&1)&&Q[j]>0));
    ck((D2<D)===(D>0&&hit),"every old maximizing cut hit");mutants++;if(D2<D)improvements++;
   }
   sheets++;
  }
 }
 // Distinct unit histories, integer slot capacity, enumerate every lawful assignment.
 for(let N of [1,2,3,4]){
  const total=7**N;
  for(let code=0;code<total;code++){
   let q=code,nb=[];for(let i=0;i<N;i++){nb.push(1+q%7);q=Math.floor(q/7)}
   for(let cap of [[1,1,1],[0,1,2],[2,0,2]]){
    const D=Math.max(...allCuts(nb,Array(N).fill(1),cap).map(c=>c.d));let best=N,occ=[0,0,0];
    function walk(i){if(i===N){let z=occ.reduce((a,k,j)=>a+Math.max(0,k-cap[j]),0);best=Math.min(best,z);allAssignments++;return}
     for(let j=0;j<3;j++)if(nb[i]>>j&1){occ[j]++;walk(i+1);occ[j]--}
    }
    walk(0);ck(best===D,"integer routing overflow");integer++;
   }
  }
 }
 return {sheets,pairs,mutants,integer,allAssignments,improvements};
}
console.log(JSON.stringify(cutProbe(),null,2));
