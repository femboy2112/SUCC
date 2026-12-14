// Independent forward gap enumeration and exhaustive residue-cover verification.
function portCertificate(){
 const need=(b,m)=>{if(!b)throw Error(m)};
 const P=Array.from({length:13},(_,i)=>3**i);
 let pending=[1,2],cells=[],levels=[],words=0;
 for(let t=1;t<=11;t++){
  pending=pending.flatMap(y=>[y,y+P[t],y+2*P[t]]);
  if(t===1)continue;
  const M=P[t+1],budget=Math.floor(Math.log2(128*P[t])),want=new Set(pending),inv=[1];
  need(2**budget<=128*P[t]&&2**(budget+1)>128*P[t],"budget");
  for(let k=1;k<=budget;k++)inv[k]=(inv[k-1]+(inv[k-1]%2)*M)/2;
  let found=new Map();
  // Forward gap enumeration: first two shortened bits odd means first gap one.
  function visit(i,K,B,gaps){
   if(i===t){
    words++;const y=(B*inv[K])%M;
    if(want.has(y)&&!found.has(y))found.set(y,{t,y,gaps:[...gaps]});
    return;
   }
   const next=(3*B+2**K)%M;
   for(let a=1;a<=budget-K-(t-i-1);a++)visit(i+1,K+a,next,[...gaps,a]);
  }
  visit(1,1,1,[1]);
  cells.push(...found.values());pending=pending.filter(y=>!found.has(y));
  levels.push({t,budget,covered:found.size,remaining:pending.length});
 }
 need(pending.length===0&&cells.length===108,"complete port cover");
 const top=P[12],seen=new Uint8Array(top);let checks=0,branches=0,maxK=0,maxNumer=0,maxDenom=1;
 for(const c of cells){
  const K=c.gaps.reduce((a,b)=>a+b,0),G=P[c.t],M=3*G,X=2**K;
  need(c.gaps[0]===1&&c.gaps.length===c.t&&X<120*G,"slope");
  if(X*maxDenom>maxNumer*G){maxNumer=X;maxDenom=G}
  maxK=Math.max(K,maxK||K);
  for(let y=c.y;y<top;y+=M){need(y%3!==0&&!seen[y],"disjoint unit cells");seen[y]=1}
  for(const h of [0n,1n,7n,117n,123456789n]){
   const y=BigInt(c.y)+BigInt(M)*h;let x=y;
   for(let i=c.t-1;i>=0;i--){let v=(x<<BigInt(c.gaps[i]))-1n;need(v%3n===0n,"integral inverse");x=v/3n;need(x>0n&&x%2n===1n,"positive odd");}
   need(x%12n===3n&&x*BigInt(G)<BigInt(X)*y,"lane and height");
   let z=x;
   for(const a of c.gaps){need(z%2n===1n,"odd branch");z=(3n*z+1n)/2n;for(let j=1;j<a;j++){need(z%2n===0n,"even branch");z/=2n}branches+=a;}
   need(z===y,"endpoint");checks++;
  }
 }
 for(let y=0;y<top;y++)need(seen[y]===Number(y%3!==0),"complete finite cover");
 return {levels,cells,words,checks,branches,fullResidues:2*top/3,maxK,maxNumer,maxDenom};
}
console.log(JSON.stringify(portCertificate(),null,2));
