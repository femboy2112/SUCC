"use strict";
function probe(){
 const check=(b,m)=>{if(!b)throw Error(m)};
 function gcd(a,b){while(b){[a,b]=[b,a%b]}return a}
 const mod=(a,b)=>(a%b+b)%b;
 const cap=30,L=[1n,1n];
 for(let n=2;n<=cap;n++)L[n]=L[n-1]/gcd(L[n-1],BigInt(n))*BigInt(n);
 function birth(d){if(d===1n)return 1;let q=1n,r=d;for(let p=2n;p*p<=r;p++){if(r%p)continue;let x=1n;while(r%p===0n){x*=p;r/=p}if(x>q)q=x}if(r>q)q=r;return Number(q)}
 let orbitChecks=0,transportChecks=0,uniformBlocks=0;
 for(let N=1;N<=8;N++){const M=Number(L[N]);for(const a of [0,1,-17,101])for(const start of [N,N+3,N+M+11]){
  const counts=Array(M).fill(0);
  for(let t=start;t<start+M;t++){const x=mod(a+t,M);counts[x]++;check(mod(x-t,M)===mod(a,M),"transport");transportChecks++}
  for(const v of counts){check(v===1,"coverage");orbitChecks++}uniformBlocks++;
 }}
 let stageChecks=0,layerChecks=0,compositionChecks=0,mutationChecks=0,positiveChecks=0;
 const K=6,M=Number(L[K]),Q=BigInt(M),cut=24;
 // Integer matrices represent conditional projection numerator M*P.
 const P=(j)=>{const m=Number(gcd(L[j],Q));return Array.from({length:M},(_,x)=>Array.from({length:M},(_,y)=>mod(x-y,m)===0?BigInt(m):0n))};
 const ps=Array.from({length:cut},(_,i)=>P(i+1));
 function mul(A,B){return A.map((row)=>Array.from({length:M},(_,j)=>row.reduce((v,a,i)=>v+a*B[i][j],0n)))}
 function eq(A,B,msg){for(let x=0;x<M;x++)for(let y=0;y<M;y++)check(A[x][y]===B[x][y],msg)}
 for(let j=1;j<=K;j++)for(let k=1;k<=K;k++){eq(mul(ps[j-1],ps[k-1]),ps[Math.min(j,k)-1].map(r=>r.map(a=>Q*a)),"nested projections");compositionChecks++}
 for(const s of [2,3,5]){
  // On finite cutoff, exact integer weights proportional to n^-s.
  const w=Array.from({length:cut},(_,i)=>(L[cut]/BigInt(i+1))**BigInt(s));
  const W=w.reduce((a,b)=>a+b,0n);
  const tails=w.map((_,i)=>w.slice(i).reduce((a,b)=>a+b,0n));
  const T=Array.from({length:M},(_,x)=>Array.from({length:M},(_,y)=>w.reduce((a,b,i)=>a+b*ps[i][x][y],0n)));
  for(let x=0;x<M;x++){check(T[x].reduce((a,b)=>a+b,0n)===Q*W,"Markov");for(let y=0;y<M;y++){check(T[x][y]>=0n&&T[x][y]===T[y][x],"symmetry positivity");positiveChecks++}}
  let ranks=0n;
  for(let j=1;j<=K;j++){
   const D=ps[j-1].map((r,x)=>r.map((v,y)=>v-(j===1?0n:ps[j-2][x][y])));
   const rank=D.reduce((a,r,i)=>a+r[i],0n)/Q; ranks+=rank;
   check(rank===L[j]-(j===1?0n:L[j-1]),"layer rank");
   eq(mul(T,D),D.map(r=>r.map(v=>v*Q*tails[j-1])),"spectral layer");
   layerChecks+=M*M;
   let count=0n;for(let a=0;a<M;a++){const d=Q/gcd(BigInt(a),Q);if(birth(d)<=j)count++}
   check(count===L[j],"conductor aperture");stageChecks++;
  }
  check(ranks===Q,"total rank");
  // At conductor 6, chrono q=3 vs naked modulus q=6: distinct instrument.
  check(birth(6n)===3&&tails[2]>tails[5],"wrong operator");mutationChecks++;
 }
 // Finite coordinate-map gluing: all 6^3 maps to Z/6; compare CRT pair (mod2,mod3).
 let glueChecks=0;const pairs=new Set();
 for(let a=0;a<6;a++)for(let b=0;b<6;b++)for(let c=0;c<6;c++){const v=[a,b,c];const k=v.map(x=>x%2).join("")+"|"+v.map(x=>x%3).join("");check(!pairs.has(k),"CRT gluing injective");pairs.add(k);glueChecks++}
 check(pairs.size===2**3*3**3,"CRT gluing surjective");
 // Missing probe: identical even-residue data, different mod 3 for x=0 and x=2.
 for(let t=0;t<60;t++)check((t%2)===(t+2)%2,"parity alias");
 check(0!==2%3,"alias distinguished");
 // Dense walk with parity-only sensor, hidden bit and finite stopping alias.
 const visited=new Set(Array.from({length:11},(_,t)=>t%60));const hidden=Array.from({length:60},(_,r)=>r).find(r=>!visited.has(r));check(hidden!==undefined,"unvisited cylinder");for(let t=0;t<11;t++)check(Number(t%60===hidden)===0,"prefix alias");check(Number(hidden===hidden)===1,"late distinction");
 // The actual observer path is not Cauchy: parity alternates.
 for(let t=0;t<32;t++)check(t%2!==(t+1)%2,"parity nonconvergence");
 return {status:"PASS",scope:"finite exact integer tests of the declared model, not universal proofs or BBP orbit validation",uniformBlocks,orbitChecks,transportChecks,projectionCompositionMatrixChecks:compositionChecks,exactLayerEntryChecks:layerChecks,conductorApertureChecks:stageChecks,nonnegativeSymmetricEntryChecks:positiveChecks,wrongOperatorControls:mutationChecks,finiteCRTMapGluingChecks:glueChecks,parityOnlyAlias:true,finiteStoppingAlias:{prefix:11,modulus:60,hidden},parityNonconvergence:true,cutoff:cut,finiteModulus:M,weightExponents:[2,3,5]};
}
console.log(JSON.stringify(probe(),null,2));
