// Independent aggregated endpoint recurrence. Counts and collision identities exact; entropy diagnostics floating point.
function recurrenceProbe(){
 const ck=(v,m)=>{if(!v)throw Error(m)};
 const U=s=>s===0?1:2*3**(s-1);
 const binom=(m,s)=>{let n=1;for(let i=1;i<=s;i++)n=n*(m-i+1)/i;return Math.round(n)};
 let rows=[new Map([[0,1]])],checks=0,collisionChecks=0,entropyChecks=0;
 const central=[];
 const stats=map=>{let N=0,S=0,Q=0;for(let a of map.values()){N+=a;Q+=a*a;S+=a*Math.log(a)}return {N,Q,entropy:N?Math.log(N)-S/N:0}};
 for(let m=0;m<20;m++){
  const next=Array.from({length:Math.min(m+1,10)+1},()=>new Map());
  const even=next.map(()=>new Map()),odd=next.map(()=>new Map());
  for(let s=0;s<rows.length;s++){
   const G=3**s;
   for(let [z,k] of rows[s])for(let b=0;b<2;b++){
    const x=z+G*b,e=x%2,t=s+e;if(t>10)continue;
    const y=(e?3*x+1:x)/2;
    const dest=e?odd[t]:even[t];
    ck(!dest.has(y),"each branch injective");
    dest.set(y,k);next[t].set(y,(next[t].get(y)||0)+k);checks++;
   }
  }
  for(let s=0;s<next.length;s++){
   const a=stats(even[s]),b=stats(odd[s]),c=stats(next[s]);
   ck(c.N===binom(m+1,s)&&a.N+b.N===c.N,"binomial count");
   let cross=0,amb=0;
   for(let [z,d] of next[s]){
    let v=even[s].get(z)||0,w=odd[s].get(z)||0;
    cross+=v*w;
    if(v&&w)amb+=(d*Math.log(d)-v*Math.log(v)-w*Math.log(w))/c.N;
   }
   ck(c.Q===a.Q+b.Q+2*cross,"quadratic pressure recurrence");collisionChecks++;
   const pi=s/(m+1),h=pi===0||pi===1?0:-pi*Math.log(pi)-(1-pi)*Math.log(1-pi);
   const lhs=Math.log(U(s))-c.entropy;
   const rhs=(a.N?(1-pi)*(Math.log(U(s))-a.entropy):0)+(b.N?pi*(Math.log(U(s-1))-b.entropy+Math.log(U(s)/U(s-1))):0)-h+amb;
   ck(Math.abs(lhs-rhs)<1e-9,"entropy ledger numerical check");entropyChecks++;
   if((m+1)%2===0&&s===(m+1)/2)central.push({m:m+1,s,N:c.N,occupied:next[s].size,C2:c.Q,deficit:lhs,normalizedCollision:U(s)*c.Q/(c.N*c.N),lastBitConditionalEntropy:amb});
  }
  rows=next;
 }
 return {checks,collisionChecks,entropyChecks,central};
}
console.log(JSON.stringify(recurrenceProbe(),null,2));
