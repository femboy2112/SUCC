// Exact multi-place sine-frame and compensated prime-tape validation.
function trigCUCCProbe(){
 const ck=(x,m)=>{if(!x)throw Error(m)};
 const range=n=>Array.from({length:n},(_,i)=>i);
 const sum=a=>a.reduce((x,y)=>x+y,0n),norm=a=>sum(a.map(x=>x*x));
 const mod=(a,n)=>(a%n+n)%n;
 const shift=(f,h)=>f.map((_,i)=>f[mod(i+h,f.length)]);
 const sub=(a,b)=>a.map((x,i)=>x-b[i]),eq=(a,b)=>a.every((x,i)=>x===b[i]);
 const scale=(a,k)=>a.map(x=>x*k);
 function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true}
 let cyclicCases=0,layerCases=0,sourceReductions=0,energyCases=0,generalLayerCases=0,triadCases=0;
 // All calculations are in integer numerator coordinates with common denominator N.
 for(let p of [3,5,7,11])for(let m=1;p**m<=729;m++){
  const N=p**m,NN=BigInt(N),pp=BigInt(p);
  // At p=3 use the actual radix-four orbit, not a generic synthetic cycle.
  let orbit=range(N);
  if(p===3){let t=0;orbit=[];for(let i=0;i<N;i++){orbit.push(t);t=(4*t+1)%N}ck(t===0&&new Set(orbit).size===N,"actual radix-four orbit")}
  for(let seed=0;seed<4;seed++){
   const f=orbit.map(t=>BigInt((t*t+(7+seed)*t+3*seed)%31-15));
   let prev=scale(f,NN),total=0n,rec=Array(N).fill(0n);
   for(let j=1;j<=m;j++){
    const h=N/(p**j),den=p**j;
    // Direct subgroup average, scaled by N.
    const next=range(N).map(i=>sum(range(den).map(k=>f[(i+k*h)%N]))*BigInt(N/den));
    // Independent direct residue-fiber averaging.
    if(p===3)for(let i=0;i<N;i++){
      let z=orbit[i]%h;
      let n=sum(orbit.map((x,k)=>x%h===z?f[k]:0n))*BigInt(h);
      ck(next[i]===n,"native residue conditional expectation");sourceReductions++;
    }
    // Factor the long average into p translates of the previous layer.
    const factor=range(N).map(i=>{let n=sum(range(p).map(k=>prev[(i+k*h)%N]));ck(n%pp===0n,"exact subgroup mean");return n/pp});
    ck(eq(next,factor),"factored projection");
    const detail=sub(prev,next),inv=Array(N).fill(0n);
    let E=0n;
    for(let a=1;a<=(p-1)/2;a++){
     let D=sub(shift(prev,a*h),shift(prev,-a*h));
     E+=norm(D);
     let DD=sub(shift(D,a*h),shift(D,-a*h));
     for(let i=0;i<N;i++)inv[i]-=DD[i];
    }
    ck(eq(inv,scale(detail,pp)),"sine-frame projection");
    ck(E===pp*norm(detail),"exact channel energy");
    ck(sum(detail.map((x,i)=>x*next[i]))===0n,"orthogonality");
    total+=E;for(let i=0;i<N;i++)rec[i]+=detail[i];
    if(p===3)triadCases++;else generalLayerCases++;
    prev=next;layerCases++;
   }
   ck(prev.every(x=>x===sum(f)),"constant residual");
   ck(eq(rec.map((x,i)=>x+prev[i]),scale(f,NN)),"perfect reconstruction");
   ck(total+pp*norm(prev)===pp*NN*NN*norm(f),"global Parseval");
   energyCases++;cyclicCases++;
  }
 }
 // Prime-only signed coefficient tape. At rational center r the stored
 // coefficient c means c*log(p)/sqrt(r); p retained as a source label.
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 function rat(a,b=1){let d=gcd(a,b);return [a/d,b/d]}
 const key=(a,b,p)=>{let [n,d]=rat(a,b);return `${n}/${d}/${p}`};
 const decode=k=>k.split("/").map(Number);
 function put(M,a,b,p,c){let k=key(a,b,p),v=(M.get(k)||0n)+c;if(v)M.set(k,v);else M.delete(k)}
 const limit=4096,base=new Map();
 for(let p=2;p<=limit;p++)if(prime(p))for(let n=p;n<=limit;n*=p)put(base,n,1,p,1n);
 function filter(M,q){
  const B=new Map();
  for(let [k,v] of M){const [n,d,p]=decode(k);
   put(B,n,d,p,BigInt(q+1)*v);
   put(B,n,d*q,p,-v); // center r=n/q; sqrt(q)/sqrt(n)=1/sqrt(r)
   put(B,n*q,d,p,-BigInt(q)*v);
  }return B;
 }
 function explicit(M,Q){
  const B=new Map();
  function rec(n,d,p,c,j){if(j===Q.length){put(B,n,d,p,c);return}
   const q=Q[j];rec(n,d,p,c*BigInt(q+1),j+1);
   rec(n,d*q,p,-c,j+1);rec(n*q,d,p,-c*BigInt(q),j+1)}
  for(let [k,c] of M){const [n,d,p]=decode(k);rec(n,d,p,c,0)}
  return B;
 }
 const same=(A,B)=>A.size===B.size&&[...A].every(([k,v])=>B.get(k)===v);
 let filterCases=0,tapeTerms=0,ladderChecks=0,centerChecks=0,mutationChecks=0,gammaChecks=0,weightChecks=0;
 const receipt=[];
 for(const Q of [[2],[3],[5],[2,3],[2,5],[3,5],[2,3,5]]){
   const A=Q.reduce(filter,base),B=explicit(base,Q);
   ck(same(A,B),"ordered filter equals complete signed expansion");filterCases++;tapeTerms+=A.size;
   const prod=Q.reduce((a,b)=>a*b,1),safe=Math.floor(limit/prod),D=Q.reduce((a,b)=>a*BigInt(b+1),1n);
   // Within r<=safe all possible original source atoms are within the tape.
   for(let p of Q){
    // exact semi-infinite boundary: F_p S_p = -log p*T(t)+sqrt(p)*log p*T(t-log p)
    let e=new Map();put(e,1,1,p,-1n);put(e,p,1,p,BigInt(p));
    for(let q of Q)if(q!==p)e=filter(e,q);
    const actual=new Map([...A].filter(([k])=>{let [n,d,b]=decode(k);return b===p&&n<=safe*d}));
    const expect=new Map([...e].filter(([k])=>{let [n,d]=decode(k);return n<=safe*d}));
    ck(same(actual,expect),"selected prime ladder reduces exactly to boundary");
    ladderChecks++;
   }
   // At integral centers coprime to selected primes, only the unshifted
   // genuine source can contribute, and only if it was a genuine prime power.
   for(let n=2;n<=safe;n++)if(gcd(n,prod)===1){
    let expected=[...base].filter(([k])=>decode(k)[0]===n);
    let actual=[...A].filter(([k])=>{let [a,b]=decode(k);return a===n&&b===1});
    ck(actual.length===expected.length&&expected.every(([k,c])=>A.get(k)===c*D),"retained prime tape at unshifted center");centerChecks++;
   }
   // Composite 6 counterfeit keeps its central signed source coefficient,
   // independently of the other true atoms. Unique zero shift by factorization.
   let fake=new Map(base);put(fake,6,1,6,1n);const F=Q.reduce(filter,fake);
   ck((F.get(key(6,1,6))||0n)===D&&!A.has(key(6,1,6)),"fake-six central derivative coefficient");
   mutationChecks++;
   // Wrong 1/n half-density interior multiplier q+1 - sqrt(q)*(q+1/q).
   // It is strictly negative since square comparison is exact.
   for(let q of Q){let v=BigInt(q);ck((v*v+1n)**2n>v*(v+1n)**2n,"wrong half-density fails ladder cancellation");weightChecks++}
   for(let q of Q)for(let j=0;j<=12;j++){
    let v=BigInt(q),k=BigInt(2*j),den=v**k;
    // F_q on exp(-(4j+1)t/2), in units den.
    let num=(v+1n)*den-v**(2n*k+1n)-1n;
    ck(j===0?num===0n:num<0n,"first gamma and pole cancel exactly");gammaChecks++;
   }
   receipt.push({Q,tapeTerms:A.size,safeCenter:safe,centralMultiplier:D.toString()});
 }
 // Independent scalar rational circle samples: cos from stereographic chart.
 // F_q= q+1-2 sqrt(q) cos is positive, and strictly inside the strip
 // real dilation x (positive) has sqrt(q)(x+1/x)<q+1 iff 1/sqrt(q)<x<sqrt(q).
 let spectralChecks=0;
 for(let q of [2,3,5,7,11,13,17,19]){
  let v=BigInt(q);ck((v+1n)**2n>4n*v,"strict compact multiplier margin");
  for(let a=1n;a<=20n;a++)for(let b=1n;b<=20n;b++){
   if(a*a>=v*b*b||v*a*a<=b*b)continue;
   ck(v*(a*a+b*b)**2n<(v+1n)**2n*a*a*b*b,"no interior real mask");spectralChecks++;
  }
 }
 return {cyclicCases,layerCases,sourceReductions,energyCases,generalLayerCases,triadCases,filterCases,tapeTerms,ladderChecks,centerChecks,mutationChecks,gammaChecks,weightChecks,spectralChecks,receipt};
}
console.log(JSON.stringify(trigCUCCProbe(),null,2));
