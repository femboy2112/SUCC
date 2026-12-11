"use strict";
function probe(){
 let n=0;const ok=(x,s)=>{if(!x)throw Error(s);n++};
 const H=w=>-w.reduce((s,p)=>s+(p>0?p*Math.log(p):0),0);
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 const rows=[];
 for(const q of [3,5,15,17,31,45,51,85,255,257,511,1023]){
  const energies=Array.from({length:q},(_,h)=>2*q*q*Math.sin(Math.PI*h/q)**2);
  for(let h=0;h<q;h++){const a=Math.min(h,q-h);ok(energies[h]+1e-8>=8*a*a,"quadratic spectral bound");}
  for(const beta of [.000001,.0001,.001,.01,.1,1,10]){
   const z=energies.reduce((s,e)=>s+Math.exp(-beta*e),0);
   ok(z<=1+Math.sqrt(Math.PI/(8*beta))+1e-10,"partition bound");
   const w=energies.map(e=>Math.exp(-beta*e)/z),E=w.reduce((s,p,i)=>s+p*energies[i],0),S=H(w);
   ok(Math.abs(S-(beta*E+Math.log(z)))<1e-9,"Gibbs equality");
   if(E>1e-13)ok(S<=.5+Math.log(1+Math.sqrt(Math.PI*E)/2)+1e-9,"energy entropy ceiling");
  }
  for(const d of [1,gcd(q,15)]){
   const N=q/d;
   // Cycle memory control: uniform mixture on one cycle's vertex basis.
   // H diagonal entries equal q², and its rank is N.
   const energy=q*q,ent=Math.log(N),bound=4/Math.PI*Math.max(0,N/Math.sqrt(Math.E)-1)**2;
   ok(energy+1e-10>=bound,"cycle entanglement energy");
   rows.push({q,d,N,perfectMemoryLowerEnergy:bound,cycleMemoryEnergy:energy,entropyNats:ent});
  }
 }
 // Arbitrary diagonal Fourier Schmidt weights: exact conditional entropy
 // relation checked via independent block aggregation.
 let memories=0;
 for(const q of [15,17,51,85,255])for(const d of [1,gcd(q,15)])for(let seed=1;seed<=7;seed++){
  const N=q/d,w=Array.from({length:q},(_,j)=>1+(j*j+seed*j+7*seed)%23),sum=w.reduce((s,v)=>s+v,0),p=w.map(x=>x/sum);
  const py=Array(N).fill(0);for(let j=0;j<q;j++)py[j%N]+=p[j];
  let cond=0;for(let y=0;y<N;y++){const block=Array.from({length:d},(_,l)=>p[y+N*l]/py[y]);cond+=py[y]*H(block);}
  ok(Math.abs(H(p)-H(py)-cond)<1e-10,"coarse conditional entropy chain");
  const E=p.reduce((s,v,h)=>s+v*2*q*q*Math.sin(Math.PI*h/q)**2,0),eps=Math.log(q)-H(p);
  ok(eps+1e-9>=Math.log(N)-.5-Math.log(1+Math.sqrt(Math.PI*E)/2),"memory uncertainty energy");
  memories++;
 }
 return{floatingChecks:n,memoryCases:memories,rows,notes:"Finite floating-point comparisons, not interval certificates. Exact proof uses sin lower bound, partition integral and entropy inequalities. Energy is the declared dimensionless finite Green Hamiltonian, not measured physical energy."};
}
console.log(JSON.stringify(probe(),null,2));
