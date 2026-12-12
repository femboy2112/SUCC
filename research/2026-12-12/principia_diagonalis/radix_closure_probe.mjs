// Cross-multiplied exact symbolic-radix closure controls.
function radixClosureProbe(){
 const check=(x,m)=>{if(!x)throw Error(m)};
 let triples=0,closures=0,unitDisplacements=0,fullMatches=[];
 for(let q=2n;q<=32n;q++)for(let a=q+1n;a<=96n;a++)for(let c=1n;c<=32n;c++){
   // Cross-multiplied A'=B^2, B'=(AB)^2 in the fixed affine chart.
   const first=(a-q)**2n===c*c;
   const second=(a-q)**2n===c**4n;
   const closed=first&&second;
   check(closed===(a===q+1n&&c===1n),"symbolic radix closure");
   // R_A(x)-x = (q^2-1)/a * (a*x+c).
   const signal=q*q-1n===a;
   if(closed)closures++;
   if(signal)unitDisplacements++;
   if(closed&&signal)fullMatches.push([Number(q),Number(a),Number(c)]);
   triples++;
 }
 check(JSON.stringify(fullMatches)==="[[2,3,1]]","unique joint match");
 return {triples,closures,unitDisplacements,fullMatches};
}
console.log(JSON.stringify(radixClosureProbe(),null,2));
