// Exact BigInt standalone probe. Run: node probe.mjs
function run(){
 const assert=(p,m)=>{if(!p)throw Error(m)};
 const v2=x=>{assert(x>0n,"v2 domain");let a=0;while(x%2n===0n){x/=2n;a++}return a};
 const pow2=k=>2n**BigInt(k),pow3=k=>3n**BigInt(k);
 const C=n=>{let x=3n*n+1n;return x/pow2(v2(x))};
 const T=n=>n%2n?(3n*n+1n)/2n:n/2n;
 const R=n=>(n-1n)/2n;
 const block=n=>{let r=v2(n+1n),q=(n+1n)/pow2(r),z=pow3(r)*q-1n,s=v2(z);return {r,q,s,m:z/pow2(s)}};
 const bits=n=>{let b=[];while(n){b.push(n%2n);n/=2n}return b};
 const eval2=b=>b.reduceRight((a,x)=>2n*a+x,0n);
 const mulmod=(x,e,m)=>{let a=1n;while(e){if(e%2n)a=a*x%m;x=x*x%m;e/=2n}return a};
 const leastExponent=(m,r)=>{assert(m%3n!==0n,"ternary unit");let e=m%3n===1n?1n:0n,p=2n,mod=3n;for(let j=1;j<r;j++){mod*=3n;let ok=[0n,1n,2n].filter(t=>(mulmod(2n,e+t*p,mod)*m+1n)%mod===0n);assert(ok.length===1,"lifting");e+=ok[0]*p;p*=3n}return e===0n?p:e};
 const minSource=(m,H)=>{let best=null;let Rmax=(H+1n).toString(2).length-1;for(let r=1;r<=Rmax;r++){let s=leastExponent(m,r),maxZ=pow3(r)*((H+1n)/pow2(r));if(s>BigInt(maxZ.toString(2).length))continue;let z=2n**s*m+1n;if(z%pow3(r)!==0n)throw Error("integrality");let n=pow2(r)*(z/pow3(r))-1n;if(n<=H&&(best===null||n<best))best=n}return best};
 let out={sources:0,carry:0,peeledSquares:0,blockReplay:0,ternaryShortcuts:0,sectors:[0,0,0],endpointFibers:0,nonminimalSources:0,expandingMinimal:0,expandingMinimalExamples:[],mersenneControls:0,haarOneCells:0,haarTwoCells:0,mutationControls:0};
 let min=new Map(),H=16383n;
 for(let n=1n;n<=131071n;n+=2n){
  let k=R(n),y=3n*n+1n,a=v2(y),u=C(n),b=block(n);
  let x=bits(n),raw=Array.from({length:x.length+2},(_,j)=>(x[j]||0n)+(x[j-1]||0n)+(j===0?1n:0n)),carry=0n,prev=0n,normalized=[];
  for(let j=0;j<raw.length;j++){let val=raw[j]+prev;carry=val/2n;let digit=val%2n;assert(digit===raw[j]+prev-2n*carry,"carry identity");normalized.push(digit);prev=carry}
  assert(prev===0n&&eval2(normalized)===y&&normalized.slice(0,a).every(v=>v===0n)&&eval2(normalized.slice(a))===u,"carry/decode");
  out.carry++;
  if(k%2n){assert(R(u)===T(k),"odd sector");out.sectors[0]++}
  else if(k%4n===0n){assert(R(u)===3n*k/4n,"contraction");out.sectors[1]++}
  else{assert(u===C(k/2n),"common future");out.sectors[2]++}
  for(let d=1;d<b.r;d++){let z=(n+1n)/pow2(d)-1n;assert(T(z)===(T(n)+1n)/pow2(d)-1n,"peel");out.peeledSquares++}
  let z=n;for(let j=0;j<b.r+b.s;j++){assert(z%2n===(j<b.r?1n:0n),"marked block parity");z=T(z)}assert(z===b.m,"block endpoint");out.blockReplay++;
  if(b.q%3n===0n){let smaller=pow2(b.r+1)*(b.q/3n)-1n;assert(smaller<n&&block(smaller).m===b.m&&block(smaller).s===b.s,"ternary shortcut");out.ternaryShortcuts++}
  if(n<=H){let key=b.m.toString();if(!min.has(key))min.set(key,n)}
  out.sources++;
 }
 for(const [m,n] of min){assert(minSource(BigInt(m),H)===n,"inverse minimum oracle");out.endpointFibers++}
 for(let n=1n;n<=H;n+=2n){let b=block(n),mn=min.get(b.m.toString());if(mn<n)out.nonminimalSources++;if(mn===n&&b.m>n){out.expandingMinimal++;if(out.expandingMinimalExamples.length<12)out.expandingMinimalExamples.push([Number(n),Number(b.m),b.r,b.s])}}
 for(let r=3;r<=63;r+=2){let n=pow2(r)-1n,b=block(n);assert(b.r===r&&b.s===1&&b.m>n&&minSource(b.m,n)===n,"Mersenne obstruction");out.mersenneControls++}
 let one=new Map(),two=new Map(),depth=12;
 for(let n=1n;n<pow2(depth+1);n+=2n){let a=block(n),b=block(a.m),k=a.r+","+a.s,l=k+","+b.r+","+b.s;one.set(k,(one.get(k)||0)+1);two.set(l,(two.get(l)||0)+1)}
 for(let r=1;r<depth;r++)for(let s=1;r+s<=depth;s++){assert(one.get(r+","+s)===2**(depth-r-s),"one cylinder");out.haarOneCells++;for(let p=1;r+s+p<depth;p++)for(let q=1;r+s+p+q<=depth;q++){assert(two.get([r,s,p,q].join(","))===2**(depth-r-s-p-q),"two cylinder");out.haarTwoCells++}}
 assert((5n*7n+1n)/2n!==T(7n),"5x+1 kernel");assert(block(31n).m===121n&&block(5n).m===1n,"positive controls");out.mutationControls=3;
 return out;
}
console.log(JSON.stringify(run(), null, 2));
