// Run: node alias_probe.js. Exact finite anchor collision with exact derivative preservation.
function aliasProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},mod=(x,m)=>((x%m)+m)%m;
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,m)}
 function anchor(w,m,bits,c){const M=1n<<BigInt(bits);let z=0n;for(let j=0; m*j/2<bits;j++)for(let i=0;i<w.length;i++)if(w[i]){
  let d=BigInt(m*j+m-1-i),v=0;while(d%2n===0n){d/=2n;v++}ok(v<=c,"scaled integral");
  z=mod(z-w[i]*(1n<<BigInt(m*j/2+c-v))*inv(d,M),M);
 }return z}
 let rows=[],subsets=0,coefficientChecks=0;
 for(const [k,K] of [[2,4],[4,6],[8,8],[16,8]]){
  const m=8*k,c=Math.log2(m)-1,L=K+c,J=L+1,M=1n<<BigInt(L);
  ok(L<m-5,"available complement");
  const bank=Array.from({length:J},(_,j)=>{const w=Array(j+3).fill(0n);w[j]=1n;w[j+1]=-2n;w[j+2]=1n;return w});
  const a=bank.map(w=>anchor(w,m,L,c)),seen=new Map();let pair=null;
  for(let mask=0;mask<=2**L;mask++){
   let s=0n;for(let j=0;j<J;j++)if(mask&(1<<j))s+=a[j];
   const key=String(mod(s,M));subsets++;
   if(seen.has(key)){pair=[mask,seen.get(key)];break}seen.set(key,mask)
  }
  ok(pair&&pair[0]!==pair[1],"pigeonhole collision");
  let w=Array(J+2).fill(0n);
  for(let j=0;j<J;j++){
   const e=BigInt(Number(!!(pair[0]&(1<<j)))-Number(!!(pair[1]&(1<<j))));
   if(e){w[j]+=e;w[j+1]-=2n*e;w[j+2]+=e;}
  }
  while(w.length&&w.at(-1)===0n)w.pop();
  ok(w.length>0&&w.length-1<=m-4&&w.reduce((s,v)=>s+v,0n)===0n&&w.reduce((s,v,i)=>s+BigInt(i)*v,0n)===0n,"nonkernel degree and exact derivatives");
  for(const v of w){ok(v>=-4n&&v<=4n,"coefficient bound");coefficientChecks++}
  ok(anchor(w,m,L,c)===0n,"finite zero alias");
  let reject=null;for(let bits=L+1;bits<=L+128;bits++){if(anchor(w,m,bits,c)!==0n){reject=bits-c;break}}
  ok(reject!==null,"deeper discrimination");
  rows.push({k,K,scaledBits:L,collisionMasks:pair,degree:w.length-1,coefficients:w.map(String),firstRejectUnscaledBits:reject})
 }
 return{subsets,coefficientChecks,rows};
}
console.log(JSON.stringify(aliasProbe(),null,2));
