// Exact signal jet, feedback and 2-adic parameter sensitivity regression.
function signalJetProbe(){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const mod=(x,M)=>(x%M+M)%M;
 const vp=(x)=>{assert(x!==0n,"zero");let k=0;while(x%2n===0n){x/=2n;k++}return k};
 const inv=(a,M)=>{let u=a,v=M,x=1n,y=0n;while(v){let k=u/v;[u,v]=[v,u-k*v];[x,y]=[y,x-k*y]}assert(u===1n,"unit");return mod(x,M)};
 let words=0,jetChecks=0,feedbackChecks=0,parameterPairs=0,parameterBijections=0;
 for(let m=0;m<=12;m++)for(let w=0;w<2**m;w++){
   let P=[0n],V=[1n],B=0n,C=1n,Q=0n,M=1n,s=0,feedback=0n;
   for(let j=0;j<m;j++){
     let e=(w>>j)&1;
     if(e){P=[M,...P];V=[M,...V];s++;Q+=M;}
     else V[0]+=M;
     // V recurrence: multiply by a^e then add 2^j. P recurrence: a^e P + e2^j.
     B=(e?3n:1n)*B+BigInt(e)*M;
     C=(e?3n:1n)*C+M;
     feedback+=BigInt(e)*(2n* (e?(B-M)/3n:B)+M);
     M*=2n;
     assert(B===feedback,"feedback numerator");
     assert(C===M+2n*B,"trace recurrence");feedbackChecks++;
   }
   let evalP=a=>P.reduceRight((v,c)=>a*v+c,0n);
   let evalV=a=>V.reduceRight((v,c)=>a*v+c,0n);
   // V array starts at 1 and uses add/shift; P starts at 0.
   for(let a of [0n,1n,2n,3n,5n,-1n])assert(evalV(a)===M+(a-1n)*evalP(a),"jet polynomial identity");
   assert(evalP(1n)===Q&&evalP(3n)===B,"signal evaluations");
   assert(V.reduce((sum,c,i)=>sum+BigInt(i)*c,0n)===Q,"first jet");
   // Direct Newton/binomial expansion of P(1+t) independent of recurrence.
   let jets=Array(s+1).fill(0n),after=0;
   for(let j=m-1;j>=0;j--)if((w>>j)&1){
     let c=1n;for(let k=0;k<=after;k++){jets[k]+=c*(1n<<BigInt(j));c=c*BigInt(after-k)/BigInt(k+1)}after++;
   }
   assert(jets.reduce((z,c,k)=>z+c*(2n**BigInt(k)),0n)===B,"secondary convolution");
   let signed=M-1n-2n*Q;
   if(m){
      let tail= (M/2n)-1n-2n*(Q>>1n),e=w&1;
      assert(tail===(signed+BigInt(2*e-1))/2n,"signed unwrap");
   }
   words++;jetChecks+=7;
 }
 for(let m=1;m<=7;m++)for(let w=1;w<2**m;w++){
   const ell=vp(BigInt(w)),p=5,M=1n<<BigInt(p+ell),S=new Set();
   const vals=[];
   for(let a=1n;a<32n;a+=2n){
     let q=0n,k=0n,ia=inv(a,M),u=1n;
     for(let j=0;j<m;j++)if((w>>j)&1){u=mod(u*ia,M);q=mod(q-(1n<<BigInt(j))*u,M);k++}
     assert(vp(q)===ell,"valuation shell");vals.push([a,q]);S.add(String(q));
   }
   assert(S.size===16,"parameter bijection");parameterBijections++;
   for(let i=0;i<vals.length;i++)for(let j=i+1;j<vals.length;j++){
     let [a,x]=vals[i],[b,y]=vals[j];assert(vp(x-y)===ell+vp(a-b),"parameter sensitivity");parameterPairs++;
   }
 }
 // Find exact P_w(3) collisions, which do not occur when the odd count is retained.
 let collision=null,counts=0;
 for(let m=1;m<=14&&!collision;m++){
   let seen=new Map();
   for(let w=0;w<2**m;w++){
     let B=0n,s=0,M=1n;for(let j=0;j<m;j++){let e=(w>>j)&1;B=(e?3n:1n)*B+BigInt(e)*M;s+=e;M*=2n}
     const k=String(B);if(seen.has(k)){const prev=seen.get(k);assert(prev.s!==s,"marked injectivity");collision={m,word1:prev.w.toString(2).padStart(m,"0").split("").reverse().join(""),word2:w.toString(2).padStart(m,"0").split("").reverse().join(""),signal:k,oddCounts:[prev.s,s]};break}
     seen.set(k,{w,s});counts++;
   }
 }
 return {words,jetChecks,feedbackChecks,parameterPairs,parameterBijections,collision,collisionSearchWords:counts};
}
console.log(JSON.stringify(signalJetProbe(),null,2));
