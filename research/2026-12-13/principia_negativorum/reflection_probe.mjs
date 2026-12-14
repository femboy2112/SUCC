// Exact signed parity reflection, denominator debt and primitive-period count controls.
function reflectProbe(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function force(w){let B=0n,s=0n;for(let j=0;j<w.length;j++){let e=BigInt(w[j]);B=3n**e*B+e*2n**BigInt(j);s+=e}return {B,s,D:2n**BigInt(w.length)-3n**s}}
 function reduce(B,D){if(D<0n){B=-B;D=-D};let g=gcd(B,D);return [B/g,D/g]}
 function parity(x){return (x%2n+2n)%2n}
 function step(x){let b=parity(x);return (3n**b*x+b)/2n}
 const total=[],examples=[];let negativeNonconstant=0,complementStates=0,forcingScaleChecks=0,positiveIntegerCycles=0,constantControls=0;
 for(let L=1;L<=13;L++){
   let neg=0,prim=0;
   for(let i=0;i<2**L;i++){
     let w=Array.from({length:L},(_,j)=>(i>>j)&1),p=force(w);
     if(p.D<0n){
       neg++;
       if(!Array.from({length:L-1},(_,j)=>j+1).some(d=>L%d===0&&w.every((v,j)=>v===w[j%d])))prim++;
       let c=force(w.map(x=>1-x)),[a,q]=reduce(c.B,c.D);
       if(c.s===0n){ok(a===0n&&q===1n,"all-one complement zero");constantControls++;continue}
       ok(c.D>0n&&a>0n&&q>=5n&&gcd(q,6n)===1n,"negative complementary rational noninteger");
       ok((q+3n)**c.s>=2n**BigInt(L),"positive rational denominator bound");
       negativeNonconstant++;
       // q is exactly the least positive odd forcing scale realizing this orbit integrally.
       // q*c=a. Every phase has the same reduced denominator.
       let num=a;
       for(let j=0;j<L;j++){
         let e=BigInt(1-w[j]);ok(parity(num)===e,"complement parity");
         ok(num>0n&&gcd(num,q)===1n,"constant rational conductor");
         const v=3n**e*num+e*q;
         ok(v%2n===0n,"scaled native branch");num=v/2n;
         complementStates++;forcingScaleChecks++;
       }
       ok(num===a,"integer scaled return");
       ok((a*1n)%q!==0n,"unscaled nonintegrality");
     }else if(p.B>0n&&p.B%p.D===0n){
       ok(2n*p.s>=BigInt(L)&&3n**p.s<2n**BigInt(L),"positive integer activation band");
       if(2n*p.s===BigInt(L))ok([1n,2n].includes(p.B/p.D),"equality trivial cycle");positiveIntegerCycles++;
     }
   }
   ok(prim%L===0,"primitive orbit divisibility");
   let recovered=prim;for(let d=1;d<L;d++)if(L%d===0)recovered+=total[d-1].primitivePoints;
   ok(recovered===neg,"signed periodic count Mobius recurrence");
   total.push({L,negativeFixedPoints:neg,primitivePoints:prim,primitiveOrbits:prim/L});
 }
 for(let seed of [-1n,-5n,-17n]){
   let w=[],x=seed;do{w.push(Number(parity(x)));x=step(x)}while(x!==seed);
   let c=force(w.map(x=>1-x)),[a,q]=reduce(c.B,c.D);
   examples.push({seed:String(seed),word:w.join(""),complement:w.map(x=>1-x).join(""),numerator:String(a),denominator:String(q),forcing:String(q)});
 }
 return {negativeNonconstant,complementStates,forcingScaleChecks,positiveIntegerCycles,constantControls,total,examples}
}
console.log(JSON.stringify(reflectProbe(),null,2));
