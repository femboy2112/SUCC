// Run node frame_probe.js. Exact kernel envelopes and stationary phase identities.
function frameProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,b)=>((a%b)+b)%b;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const lcm=(a,b)=>a/gcd(a,b)*b,ceil=(a,b)=>(a+b-1n)/b;
 const Z=[8n,-8n,-4n,-8n,-2n,-2n,1n],d=16,end=530;
 let D=1n;for(let n=1n;n<=8n*BigInt(end);n++)D=lcm(D,n);
 const U=[0n];for(let n=1;n<=end;n++){let r=0n;for(let j=0;j<7;j++)r+=Z[j]*(D/BigInt(8*(n-1)+j+1));U.push(16n*U.at(-1)+r)}
 let rows=0,pairs=0,checks=0;const maxima=[];
 for(const B of [67,257]){
  const ns=Array.from({length:B},(_,i)=>i+B).filter(n=>n%4===0),xx=ns.map(n=>BigInt(B)**2n*(U[n+d]-U[n])),den=BigInt(d)*D;
  for(const M of [1,2,4,8,16])for(const J of [1,4,16,64]){
   const K=BigInt(2*(J+1)),MM=BigInt(M);let mx=0n;
   for(let i=0;i<ns.length;i++){
    let sum=0n,count=0n;
    for(let j=0;j<ns.length;j++)if((ns[i]-ns[j])%(4*M)===0){
     let u=abs(xx[i]-xx[j]);ok(4n*u<den,"arc has no wrap");count++;pairs++;
     if(u===0n){ok(i===j,"distinct marker");sum+=K}
     else {ok(u*512n*BigInt(B)>=BigInt(Math.abs(ns[i]-ns[j]))*den,"spacing lower bound");checks++;
      const val=ceil(den*den,4n*K*u*u);sum+=val<K?val:K;
     }
    }
    ok(sum*MM<=(3n*K+count)*MM+256n*BigInt(B),"ceil Fejer row envelope");rows++;if(sum>mx)mx=sum;
   }
   maxima.push({B,M,J,maxCeilingRow:Number(mx)});
  }
 }
 let stationarity=0,phaseChecks=0;
 function inc(m,k){m.set(k,(m.get(k)||0)+1)}
 for(const beta of [4n,16n,256n])for(const q of [5n,17n,31n]){
  let p=1n,v=mod(beta,q);while(v!==1n){v=v*beta%q;p++;ok(p<=q,"order")}
  for(const M of [2n,4n,8n]){
   const N=lcm(p,M),Q=lcm(q,M);
   for(const h of [1n,3n,7n])for(let chi=0n;chi<M;chi++){
    const a=new Map(),b=new Map();let x=1n;
    for(let n=0n;n<N;n++){
     // coefficient at beta*h is coefficient at h times chi(-1), with the character convention e(+chi*c/M).
     const lhs=mod(beta*h*x*(Q/q)+chi*mod(n,M)*(Q/M),Q);
     const rhs=mod(h*x*(Q/q)+chi*mod(n-1n,M)*(Q/M),Q);
     inc(a,String(lhs));inc(b,String(rhs));x=x*beta%q;phaseChecks++;
    }
    ok(a.size===b.size&&[...a].every(([k,v])=>b.get(k)===v),"exact stationary character shift");stationarity++;
   }
  }
 }
 return{rows,pairs,checks,stationarity,phaseChecks,maxima};
}
console.log(JSON.stringify(frameProbe(),null,2));
