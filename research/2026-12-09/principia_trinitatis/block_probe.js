// Node.js BigInt exact block/Hamming replay; run node block_probe.js
console.log(JSON.stringify((function blockProbe(){
 const b=16n, gcd=(a,c)=>{a=a<0n?-a:a;c=c<0n?-c:c;while(c){[a,c]=[c,a%c]}return a}, mod=(a,m)=>((a%m)+m)%m, abs=a=>a<0n?-a:a;
 const lcm=(a,c)=>a/gcd(a,c)*c;
 const inv=(a,m)=>{let [r,s,t,u]=[m,mod(a,m),0n,1n];while(s){const k=r/s;[r,s,t,u]=[s,r-k*s,u,t-k*u]}if(r!==1n)throw Error("nonunit");return mod(t,m)};
 const assert=(x)=>{if(!x)throw Error("assertion failed")};
 let cuts=0, comparisons=0, mutations=0;
 let rows=[];
 for(const [B,H] of [[64,11],[256,23],[1024,63]]){
  let N=BigInt(2*B+1),D=1n,a=0n;
  for(let n=1n;n<=N;n++)for(const z of [8n*n-7n,8n*n-3n,2n*n-1n,4n*n-1n])D=lcm(D,z);
  for(let n=1n;n<=N;n++)a=b*a+60n*(D/(8n*n-7n))-15n*(D/(8n*n-3n))-15n*(3n*n-1n)*(D/((2n*n-1n)*(4n*n-1n)));
  const g=gcd(a,D);a/=g;const q=D/g;let Q=1n,e=q;for(const p of [3n,5n])while(e%p===0n){e/=p;Q*=p}
  const c=mod(a*inv(e,Q),Q),u=mod(a*inv(Q,e),e),z=(a-c*e-u*Q)/q;
  assert(a===z*q+c*e+u*Q);
  const S=b**BigInt(B),w=mod(z+c*inv(Q,S),S),R=Math.floor(B/H),dH=b**BigInt(H),blocks=[];
  for(let i=0;i<R;i++){
   const base=b**BigInt(i*H),s=w%base,v=(w/base)%dH;blocks.push(v);
   for(let j=1;j<=H;j++){const d=b**BigInt(j);assert(w%(base*d)===base*(v%d)+s);cuts++}
  }
  const hamming=(x,y)=>{let k=0;for(let j=0;j<H;j++){if(x%b!==y%b)k++;x/=b;y/=b}return k};
  const certificate=(x,y)=>{let mass=0n;for(let j=1;j<=H;j++){const d=b**BigInt(j);mass+=abs(x%d-y%d)*(dH/d)}return [mass,hamming(x,y)]};
  let maxRatio=0;
  for(const x of blocks)for(const y of blocks){const [mass,k]=certificate(x,y);assert(mass<=BigInt(k)*dH);comparisons++;if(k)maxRatio=Math.max(maxRatio,Number((mass*1000000n)/(BigInt(k)*dH))/1000000)}
  for(const x of blocks){const y=(x+1n)%b+b*(x/b);const [mass,k]=certificate(x,y);assert(k===1&&mass>0n&&mass<=dH);mutations++}
  rows.push({B,H,R,max_ratio_floor_1e6:maxRatio});
 }
 return {exact_block_decompositions:cuts,exact_hamming_certificates:comparisons,one_digit_mutations:mutations,rows};
})(),null,2));
