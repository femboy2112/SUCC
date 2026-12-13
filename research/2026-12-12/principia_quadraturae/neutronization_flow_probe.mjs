// Exact BigInt harmonic sheet cuts on native and converted carrier; no terminal labels assumed.
function neutronizationFlowProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 const abs=a=>a<0n?-a:a;
 const rat=(a,b)=>{let g=gcd(abs(a),b);return [a/g,b/g]};
 const add=(a,b)=>rat(a[0]*b[1]+a[1]*b[0],a[1]*b[1]);
 const sub=(a,b)=>add(a,[-b[0],b[1]]);
 const le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
 const fmt=a=>a.join("/");
 const T=x=>x%2?(3*x+1)/2:x/2;
 const C=x=>{x=3*x+1;while(x%2===0)x/=2;return x};
 const core=x=>{while(x%2===0)x/=2;while(x%8===5)x=(x-1)/4;return x};
 const F=x=>core(C(x));
 function weights(H){
  let L=1n;for(let i=1n;i<=BigInt(H);i++)L=L/gcd(L,i)*i;
  let P=new Map(),A=new Map(),Q=new Map(),S=0n,R=0n;
  for(let i=1;i<=H;i++){let a=L/BigInt(i);P.set(i,a);S+=a;let r=core(i);A.set(r,(A.get(r)||0n)+a);if(i===r){Q.set(i,a);R+=a}}
  return {P,A,Q,S,R,error:rat(8n*R-3n*S,8n*R)};
 }
 function delta(P,Q,f,d){
  const ps=[...P.keys()],qs=[...Q.keys()];
  const S=[...P.values()].reduce((a,b)=>a+b,0n),K=[...Q.values()].reduce((a,b)=>a+b,0n),tot=S*K;
  const path=x=>{let a=new Set([x]);for(let k=0;k<d;k++){x=f(x);a.add(x)}return a};
  const a=ps.map(path),b=qs.map(path),off=2+ps.length,N=off+qs.length;
  const adj=Array.from({length:N},()=>[]),edges=[];
  function edge(i,j,c){adj[i].push({j,c,rev:adj[j].length});adj[j].push({j:i,c:0n,rev:adj[i].length-1});edges.push([i,j,c])}
  for(let i=0;i<ps.length;i++){
   edge(0,i+2,P.get(ps[i])*K);
   for(let j=0;j<qs.length;j++)if([...b[j]].some(y=>a[i].has(y)))edge(i+2,off+j,tot);
  }
  for(let j=0;j<qs.length;j++)edge(off+j,1,Q.get(qs[j])*S);
  let flow=0n,seen;
  for(;;){
   const prev=Array(N).fill(null),queue=[0];prev[0]=[-1,-1];
   for(let k=0;k<queue.length&&!prev[1];k++){
    let i=queue[k];for(let j=0;j<adj[i].length;j++){let e=adj[i][j];if(e.c>0n&&!prev[e.j]){prev[e.j]=[i,j];queue.push(e.j)}}
   }
   if(!prev[1]){seen=prev;break}
   let c=tot;
   for(let i=1;i!==0;){let [j,k]=prev[i];c=c<adj[j][k].c?c:adj[j][k].c;i=j}
   for(let i=1;i!==0;){let [j,k]=prev[i],e=adj[j][k];e.c-=c;adj[i][e.rev].c+=c;i=j}
   flow+=c;
  }
  ck(edges.reduce((s,[i,j,c])=>s+(seen[i]&&!seen[j]?c:0n),0n)===flow,"integer cut certificate");
  return rat(tot-flow,tot);
 }
 const rows=[];let cuts=0,comparisons=0;
 for(let [H,K] of [[16,4],[32,8],[64,8],[128,16],[256,16]]){
  const u=weights(H),v=weights(K),err=add(u.error,v.error);
  for(let d of [0,1,2,4,8]){
   let L=H.toString(2).length-1+2*(d+1);
   let native=delta(u.P,v.P,T,d),agg=delta(u.A,v.A,F,d),ideal=delta(u.Q,v.Q,F,d),lift=delta(u.P,v.P,T,L);cuts+=4;
   ck(le(agg,native)&&le(lift,agg),"exact Hall projection and lift");
   ck(le(sub(agg,ideal),err)&&le(sub(ideal,agg),err),"reference replacement");
   comparisons+=4;
   rows.push({H,K,d,L,native:fmt(native),aggregated:fmt(agg),ideal:fmt(ideal),lift:fmt(lift),maxReferenceError:fmt(err),diagnostics:[native,agg,ideal,lift].map(q=>Number(q[0])/Number(q[1]))});
  }
 }
 return {cuts,comparisons,rows};
}
console.log(JSON.stringify(neutronizationFlowProbe(),null,2));
