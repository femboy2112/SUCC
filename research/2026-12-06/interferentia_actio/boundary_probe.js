// Exact information ledger calibration. Run: node boundary_probe.js
function boundaryProbe(){
  const assert=(x,s)=>{if(!x)throw Error(s)};
  const plus=(a,b)=>{const z=new Map(a);for(const [k,v] of b)z.set(k,(z.get(k)||0)+v);return z};
  const same=(a,b)=>[...new Set([...a.keys(),...b.keys()])].every(k=>(a.get(k)||0)===(b.get(k)||0));
  function logFactor(n,weight,z){for(let p=2;p*p<=n;p++)while(n%p===0){z.set(p,(z.get(p)||0)+weight);n/=p}if(n>1)z.set(n,(z.get(n)||0)+weight)}
  function counts(table,ids){const a=new Map;for(const [s,w] of table){const key=ids.map(i=>s[i]).join("");a.set(key,(a.get(key)||0)+w)}return a}
  // Unnormalized (total mass times) mutual information represented as an exact
  // integer linear combination of logs of primes, using rational likelihood ratios.
  function likelihood(table,x,y,c){
    const f=counts(table,[...x,...y,...c]),xc=counts(table,[...x,...c]),yc=counts(table,[...y,...c]),cc=counts(table,c),out=new Map;
    const pick=(s,ids)=>ids.map(i=>s[i]).join("");
    for(const [s,w] of table){
      logFactor(f.get(pick(s,[...x,...y,...c])),w,out);
      logFactor(cc.get(pick(s,c)),w,out);
      logFactor(xc.get(pick(s,[...x,...c])),-w,out);
      logFactor(yc.get(pick(s,[...y,...c])),-w,out);
    }
    return out
  }
  function entropy(table,ids){
    const N=table.reduce((s,r)=>s+r[1],0),out=new Map;logFactor(N,N,out);
    for(const n of counts(table,ids).values())logFactor(n,-n,out);return out
  }
  let cases=0,duplicates=0,mutationRejected=0,constantActions=0;
  for(const weights of [[1,1,1,1],[1,2,3,5]])for(let z=0;z<16;z++)for(let f=0;f<16;f++)for(let g=0;g<16;g++){
    const table=weights.map((w,i)=>[[(z>>i)&1,(f>>i)&1,(g>>i)&1],w]);
    const direct=likelihood(table,[0],[1,2],[]),first=likelihood(table,[0],[1],[]),second=likelihood(table,[0],[2],[1]);
    assert(same(direct,plus(first,second)),"conditional chain");
    const signed=(a,b)=>plus(a,new Map([...b].map(([k,v])=>[k,-v])));
    const alternative=signed(plus(entropy(table,[0]),entropy(table,[1,2])),entropy(table,[0,1,2]));
    assert(same(direct,alternative),"independent entropy route");
    if(f===g){assert(same(second,new Map),"duplicate report");duplicates++}
    if(g===0||g===15){assert(same(second,new Map),"deterministic known action");constantActions++}
    if(!same(direct,plus(first,likelihood(table,[0],[2],[]))))mutationRejected++;
    cases++;
  }
  assert(mutationRejected>0,"nonconditional mutation rejected");
  return {cases,duplicates,constantActions,mutationRejected,method:"Prime-exponent exact arithmetic for joint likelihood ratios versus independent weighted entropy formula"};
}
console.log(JSON.stringify(boundaryProbe(),null,2));
