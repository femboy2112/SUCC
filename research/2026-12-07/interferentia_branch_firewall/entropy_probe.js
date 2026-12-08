// Run: node entropy_probe.js
function entropyProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)};
 const inc=(m,k,v)=>m.set(k,(m.get(k)||0n)+v);
 const cache=new Map();
 function factors(n){let key=String(n);if(cache.has(key))return cache.get(key);let x=n,out=[];for(let p=2n;p*p<=x;p++)if(x%p===0n){let c=0n;while(x%p===0n){x/=p;c++}out.push([p,c])}if(x>1n)out.push([x,1n]);cache.set(key,out);return out}
 function log(m,n,w){ok(n>0n,"positive log argument");for(const [p,c]of factors(n))inc(m,p,c*w)}
 function eq(a,b){return [...new Set([...a.keys(),...b.keys()])].every(k=>(a.get(k)||0n)===(b.get(k)||0n))}
 const scale=(a,k)=>new Map([...a].map(([p,v])=>[p,k*v]));
 const add=(a,b)=>{const m=new Map(a);for(const [p,v]of b)inc(m,p,v);return m};
 const sub=(a,b)=>add(a,scale(b,-1n));
 const values=(a,D)=>[...a].reduce((s,[p,v])=>s+Number(v)/Number(D)*Math.log2(Number(p)),0);
 let normalization=0,energy=0,kl=0,pastFuture=0,parseval=0,rareChecks=0,records=0;const rows=[],rare=[],recordRows=[];
 for(const b of [2,4,16])for(const mode of ["uniform","iid-biased","markov"]){
  const B=BigInt(b),base=2n*B,ref=new Map();
  // One inverse branch, with endpoint zero.
  const weight=(a,z)=>mode==="uniform"?2n:((mode==="iid-biased"?a===0:a===z)?B+1n:1n);
  for(let a=0;a<b;a++){const w=weight(a,0);log(ref,w,w);log(ref,2n,-w)}
  // log ref = D_1*(log b-H(branch)), in bits.
  for(let r=1;r<=3;r++){
   const q=b**r,Q=BigInt(q),D=base**BigInt(r),marg=Array(q).fill(0n),joint=new Map();
   let first=null;
   for(let z=0;z<b;z++){
    let sum=0n,sq=0n;const entropy=new Map(),counts=[];
    for(let a=0;a<q;a++){
     let n=a,cur=z,w=1n;for(let j=0;j<r;j++){const digit=n%b;n=Math.floor(n/b);w*=weight(digit,cur);cur=digit}
     sum+=w;sq+=w*w;marg[a]+=w;counts.push(w);
     log(entropy,Q*w,w);log(entropy,D,-w);
     log(joint,Q*w,w);log(joint,D,-w);
    }
    ok(sum===D,"normalized conditional word");normalization++;
    ok(eq(entropy,scale(ref,BigInt(r)*D/base)),"exact conditional KL additive");kl++;
    if(mode==="uniform")ok(Q*sq===D*D,"zero nonzero-mode energy");else ok(Q*sq*4n**BigInt(r)===D*D*(B+3n)**BigInt(r),"exact exponential collision energy");energy++;
    if(z===0){
     // Formal finite Fourier orthogonality: sum_h e(h*(a-b)/q) is q if a=b, 0 else.
     if(q<=256){let coeff=0n;for(let a=0;a<q;a++)for(let c=0;c<q;c++)if((a-c)%q===0)coeff+=Q*counts[a]*counts[c];ok(coeff===Q*sq,"formal Parseval");parseval++}
     first={chiSquarePlusOne:Number(Q*sq)/Number(D*D),conditionalDeficitBits:values(entropy,D)};
    }
   }
   // Marginal prior word; stationary endpoint is uniform for Markov and independent endpoint for iid controls.
   const mD=B*D,uncond=new Map();for(const w of marg){log(uncond,Q*w,w);log(uncond,mD,-w)}
   const mi=sub(joint,uncond); // E D(p(word|endpoint)||U)-D(p(word)||U)
   if(mode==="markov")ok(eq(mi,scale(ref,mD/base)),"one-step past/future MI");else ok(eq(mi,new Map()),"no cross-cut dependence");
   pastFuture++;
   rows.push({b,mode,r,...first,pastFutureInformationBits:values(mi,mD)});
  }
 }
 function choose(n,k){let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a}
 for(const b of [2,4,16])for(const r of [16,32,64,128]){
  const B=BigInt(b),N=BigInt(r),threshold=2n**BigInt(r/16),uniformDen=B**N,actualDen=(2n*B)**N;
  let p=0n,q=0n,total=0n;
  for(let k=0;k<=r;k++){
   const multiplicity=choose(r,k)*(B-1n)**BigInt(r-k),w=(B+1n)**BigInt(k);
   total+=multiplicity*w;
   if(w>=2n**N*threshold){p+=multiplicity*w;q+=multiplicity}
  }
  ok(total===actualDen,"grouped word normalization");ok(q*threshold<=uniformDen,"rare reference event");ok(p*BigInt(16*Math.log2(b)-1)>=actualDen,"positive true event mass");rareChecks+=3;
  rare.push({b,r,threshold:String(threshold),actualMassDisplay:Number(p*1000000n/actualDen)/1e6,referenceMassDisplay:Number(q*1000000n/uniformDen)/1e6})
 }
 function E(rows,fn){let hist=new Map(),out=new Map();for(const x of rows)inc(hist,JSON.stringify(fn(x)),1n);let D=BigInt(rows.length);log(out,D,D);for(const v of hist.values())log(out,v,-v);return out}
 const HC=(r,a,c)=>sub(E(r,x=>[a(x),c(x)]),E(r,c));
 const I=(r,a,b,c)=>sub(add(E(r,x=>[a(x),c(x)]),E(r,x=>[b(x),c(x)])),add(E(r,x=>[a(x),b(x),c(x)]),E(r,c)));
 for(const q of [2,4,16])for(const mode of ["copies","masked","independent","noisy","locked"]){
  const data=[];
  for(let w=0;w<q;w++)for(let k=0;k<q;k++)for(let z=0;z<q;z++)for(let c=0;c<2;c++){
   let W=mode==="locked"?0:w,R1,R2;
   if(mode==="copies"){R1=W;R2=W}
   else if(mode==="masked"){R1=k;R2=(W+k)%q}
   else if(mode==="independent"){R1=k;R2=z}
   else if(mode==="noisy"){R1=(W+(k===0?1:0))%q;R2=(W+(z===0?1:0))%q}
   else {R1=k;R2=W}
   data.push({W,R1,R2,c});
  }
  const W=x=>x.W,A=x=>x.R1,B=x=>x.R2,C=x=>x.c;
  const mutual=I(data,A,B,C),hw=HC(data,W,C),h1=HC(data,W,x=>[A(x),C(x)]),h2=HC(data,W,x=>[B(x),C(x)]);
  const lhs=add(sub(mutual,hw),add(h1,h2)),rhs=add(I(data,A,B,x=>[W(x),C(x)]),HC(data,W,x=>[A(x),B(x),C(x)]));
  ok(eq(lhs,rhs),"exact classical shared-record identity");records++;
  if(mode==="copies")ok(eq(mutual,hw)&&eq(h1,new Map())&&eq(h2,new Map()),"perfect sharing not monogamy");
  recordRows.push({q,mode,recordMI:values(mutual,BigInt(data.length)),targetEntropy:values(hw,BigInt(data.length)),predictionDebt1:values(h1,BigInt(data.length)),predictionDebt2:values(h2,BigInt(data.length))})
 }
 return{normalization,energy,kl,pastFuture,parseval,rareChecks,records,rows,rare,recordRows}
}
console.log(JSON.stringify(entropyProbe(),null,2));
