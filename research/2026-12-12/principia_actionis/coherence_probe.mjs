// Exact integer block-spectrum verification of the partial transpose; formal coherent model, not physical preparation.
function coherence(){
 const ok=(v,s)=>{if(!v)throw Error(s)};
 let cases=0,entries=0,negative=0,flatCases=0;
 for(let D of [1,2,3,5,7,9,11,15,27,32,41])for(let M=1;M<=D+3;M++){
  let q=h=>h%M,tag=h=>Math.floor(h/M);
  // Entries of D times partial transpose of the reference/visible state,
  // with an integer indexing of basis pairs. Every active row has one entry 1.
  let map=new Map(),diag=0;
  for(let h=0;h<D;h++)for(let g=0;g<D;g++)if(tag(h)===tag(g)){
   let i=h*M+q(g),j=g*M+q(h);
   ok(!map.has(i),"partial transpose row uniqueness");map.set(i,j);entries++;
   if(i===j)diag++;
  }
  let neg=0;
  for(let [i,j] of map){ok(map.get(j)===i,"partial transpose involution");if(i<j)neg++}
  let a=Math.floor(D/M),b=D%M;
  ok(diag===D&&2*neg===a*M*(M-1)+b*(b-1),"exact negative spectrum");
  if(M>=D){ok(2*neg===D*(D-1),"fully coherent");flatCases++}
  negative+=neg;cases++;
 }
 return {cases,entries,negative,flatCases};
}
console.log(JSON.stringify(coherence(),null,2));
