// Exact Fourier inverse-basin checks; node verify_inverse_fourier.js
function verifyInverseFourierFilter(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 let bank=[new Set([0n])],A=1n,cases=0,projected=0,roundtrip=0;
 const endpointCounts=[];
 for(let m=0;m<=12;m++){
   const counts=[];
   for(const y of [1n,2n,3n,5n,7n,9n,16n]){
     const hit=new Set();
     for(let s=0;s<bank.length;s++){
       const B=3n**BigInt(s);
       for(const c of bank[s]){
         cases++;
         // Exact root-of-unity projector on monomial exponents.
         if((A*y-c)%B!==0n)continue;
         const x=(A*y-c)/B;
         assert(x>0n,"projector accepted nonpositive seed");
         assert(!hit.has(x),"multiple marked words for one seed");
         hit.add(x);projected++;
         let u=x,odd=0,signal=0n,K=1n;
         for(let j=0;j<m;j++){const b=u%2n;odd+=Number(b);signal=(b?3n*signal:signal)+b*K;K*=2n;u=T(u)}
         assert(u===y&&odd===s&&signal===c,"projected word is not actual");
       }
     }
     // Independent backward graph: no use of signal polynomial.
     let direct=new Set([y]);
     for(let j=0;j<m;j++){
       const next=new Set();
       for(const u of direct){
         next.add(2n*u);
         if((2n*u-1n)%3n===0n){const v=(2n*u-1n)/3n;assert(v>0n&&v%2n===1n,"inverse positivity/parity");next.add(v)}
       }
       direct=next;
     }
     assert(hit.size===direct.size&&[...hit].every(x=>direct.has(x)),"Fourier vs backward graph");
     counts.push(hit.size);roundtrip++;
   }
   endpointCounts.push(counts);
   if(m===12)break;
   const next=Array.from({length:bank.length+1},()=>new Set());
   for(let s=0;s<bank.length;s++)for(const c of bank[s]){next[s].add(c);next[s+1].add(3n*c+A)}
   bank=next;A*=2n;
 }
 return {targets:[1,2,3,5,7,9,16],depths:"0..12",tested_signal_target_pairs:cases,accepted_positive_monomials:projected,independent_inverse_graph_matches:roundtrip,counts_at_depth12:endpointCounts[12]};
}
console.log(JSON.stringify(verifyInverseFourierFilter(),null,2));
