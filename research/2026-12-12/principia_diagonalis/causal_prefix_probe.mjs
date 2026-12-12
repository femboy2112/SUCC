// Exact finite causal-prefix, stopping-code and ramification checks.
function causalProbe(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 const v2=x=>{if(x===0n)throw Error("zero");let k=0;while(x%2n===0n){x/=2n;k++}return k};
 const lcp=(x,y)=>{let n=0;while(x%2n===y%2n){x=T(x);y=T(y);n++;if(n>100)throw Error("bound")}return n};
 let pairs=0;for(let x=0n;x<128n;x++)for(let y=x+1n;y<128n;y++){assert(lcp(x,y)===v2(y-x),"causal metric");pairs++}
 let stopCodes=new Set(), realCodes=new Set(), maxLength=0;
 for(let x=1n;x<=1024n;x++){
   let z=x,w="",A=1n,B=0n,M=1n,K=0n;
   while(z!==1n){let e=z%2n;w+=String(e);A*=3n**e;B=3n**e*B+e*M;M*=2n;K=2n*K+e;z=T(z);assert(w.length<2000,"finite probe timeout")}
   assert(!stopCodes.has(w),"stop collision");stopCodes.add(w);
   assert((M-B)%A===0n&&(M-B)/A===x,"terminal inverse");
   let a=3n*K+2n,b=3n*M;while(a%2n===0n&&b%2n===0n){a/=2n;b/=2n}
   const key=a+"/"+b;assert(!realCodes.has(key),"real collision");realCodes.add(key);
   maxLength=Math.max(maxLength,w.length);
 }
 assert(stopCodes.has("0")&&stopCodes.has("00"),"prefix counterexample");
 const mod2=a=>((a%2n)+2n)%2n;
 function digitWord(a,b,k,kind){
   let w="";
   for(let j=0;j<k;j++){
     const r=mod2(kind==="G"?a+b:a);w+=String(r);a-=r;
     if(kind==="G"){assert((a+b)%2n===0n&&(b-a)%2n===0n,"Gaussian division");[a,b]=[(a+b)/2n,(b-a)/2n]}
     else{assert(a%2n===0n,"real quadratic division");[a,b]=[b,a/2n]}
   }return w
 }
 let quotientChecks=0;
 for(const kind of ["G","R"]){
  for(let k=1;k<=10;k++){
    const n=1n<<BigInt(Math.ceil(k/2)),all=new Set(),scalar=new Set();
    for(let a=0n;a<n;a++){
      scalar.add(digitWord(a,0n,k,kind));
      for(let b=0n;b<n;b++)all.add(digitWord(a,b,k,kind));
    }
    assert(all.size===2**k&&scalar.size===Number(n),"quotient counts");quotientChecks++;
  }
  for(let a=1n;a<=128n;a++){
    const w=digitWord(a,0n,18,kind);
    assert(w.indexOf("1")===2*v2(a),"ramification");
    assert(digitWord(a,0n,18,kind)===digitWord(a+(1n<<9n),0n,18,kind),"real congruence");
  }
 }
 return {pairs,stoppingCodes:stopCodes.size,realCodes:realCodes.size,maxLength,quotientChecks,scalarRamificationAndCongruenceChecks:512};
}
console.log(JSON.stringify(causalProbe(),null,2));
