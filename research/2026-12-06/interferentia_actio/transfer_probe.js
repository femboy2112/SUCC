// Run: node transfer_probe.js
function transferProbe(){
  const assert=(x,s)=>{if(!x)throw Error(s)};
  function factor(n,w,z){assert(n>0,"log support");for(let p=2;p*p<=n;p++)while(n%p===0){z.set(p,(z.get(p)||0)+w);n/=p}if(n>1)z.set(n,(z.get(n)||0)+w)}
  const plus=(a,b)=>{const z=new Map(a);for(const [k,v] of b)z.set(k,(z.get(k)||0)+v);return z};
  const equal=(a,b)=>[...new Set([...a.keys(),...b.keys()])].every(k=>(a.get(k)||0)===(b.get(k)||0));
  function kl(a,b){const z=new Map;for(let i=0;i<a.length;i++)if(a[i]){factor(a[i],a[i],z);factor(b[i],-a[i],z)}return z}
  let cases=0,stationary=0,deterministic=0,lossless=0,mergers=0,mutationRejected=0;
  for(let p=0;p<=4;p++)for(let q=1;q<=3;q++)for(let k=0;k<=2;k++)for(let l=0;l<=2;l++){
    const P=[p,4-p],Q=[q,4-q],K=[[k,2-k],[l,2-l]];
    const joint=P.flatMap((x,i)=>K[i].map(v=>x*v)),ref=Q.flatMap((x,i)=>K[i].map(v=>x*v));
    const out=[joint[0]+joint[2],joint[1]+joint[3]],r=[ref[0]+ref[2],ref[1]+ref[3]];
    const initial=kl(P.map(x=>2*x),Q.map(x=>2*x)),jointKL=kl(joint,ref),final=kl(out,r),conditional=new Map;
    for(let i=0;i<4;i++)if(joint[i]){const y=i%2,w=joint[i];factor(joint[i],w,conditional);factor(r[y],w,conditional);factor(ref[i],-w,conditional);factor(out[y],-w,conditional)}
    assert(equal(initial,jointKL),"same transfer channel");
    assert(equal(initial,plus(final,conditional)),"KL boundary chain");
    if(r[0]===2*Q[0])stationary++;
    if(k%2===0&&l%2===0){deterministic++;if(k!==l){assert(equal(initial,final)&&equal(conditional,new Map),"bijective no information loss");lossless++}else{assert(equal(final,new Map)&&equal(conditional,initial),"merged report retains no deficit");mergers++}}
    if(!equal(initial,final))mutationRejected++;
    cases++;
  }
  assert(mutationRejected>0,"reject universal conservation of marginal KL");
  return {cases,stationary,deterministic,lossless,mergers,mutationRejected,method:"Exact prime-log coefficient equality for two-state rational channels, both joint and reverse-conditional decompositions"};
}
console.log(JSON.stringify(transferProbe(),null,2));
