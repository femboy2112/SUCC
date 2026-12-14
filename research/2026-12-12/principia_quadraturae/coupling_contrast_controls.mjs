// Exact matched finite-bank controls for the one-sided band criterion.
function contrastControls(){
 const ck=(v,m)=>{if(!v)throw Error(m)};
 // K(k) = (1-epsilon) 2^-|k| + epsilon (-1)^k cosh(k log2).
 // denominator chosen per k; exact rational numerators, no zero inputs.
 let checks=0;
 for(let n=2;n<=40;n++){
  const den=12n*BigInt(n)*2n**BigInt(n),E=1n;
  ck(den-1n>3n*BigInt(n)*2n**BigInt(n),"strict finite matrix margin");
  function at(k,osc=true,sign=1n){
   let p=2n**BigInt(k);
   return [2n*(den-1n)+sign*E*(osc&&k%2?-1n:1n)*(p*p+1n),2n*den*p];
  }
  let a=at(0);ck(a[0]===a[1],"matched diagonal");
  const even=at(2*n+16),odd=at(2*n+17);
  ck(even[0]>even[1]&&odd[0]<-odd[1],"both signs unbounded witness");
  // A real growing mode with negative sign is upper bounded, illustrating
  // why the absence of positive-real poles is needed for the theorem.
  const positiveReal=at(2*n+16,false,-1n);
  ck(positiveReal[0]<0n,"real-pole signed obstruction");
  checks++;
 }
 return {matchedOscillatoryBanks:checks};
}
console.log(JSON.stringify(contrastControls(),null,2));
