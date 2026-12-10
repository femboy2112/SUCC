"use strict";
function terminalBath(){
 const maxN=8192,limit=8*maxN-2,sieve=new Uint8Array(limit+1),primes=[];
 for(let p=2;p<=limit;p++)if(!sieve[p]){primes.push(p);if(p*p<=limit)for(let m=p*p;m<=limit;m+=p)sieve[m]=1;}
 const mod=(x,p)=>(x%p+p)%p,pow=(a,n,p)=>{let r=1;a=mod(a,p);while(n){if(n%2)r=r*a%p;a=a*a%p;n=Math.floor(n/2)}return r},J={1:[7,60],4:[4,-30],5:[3,-15],6:[2,-15]},ds=[1,8,16,32,112],rows=[];
 let exact=0;
 for(const n of [128,512,2048,8192]){
  const X=8*n-2,bank=primes.filter(p=>p>Math.sqrt(X)&&p<=X&&p>5),charges=[];
  for(const p of bank){let a=0,b=0;const M=Math.floor(X/p),leg=(p%8===3||p%8===5)?-1:1;for(let m=1;m<=M;m++){const j=J[m*p%8];if(!j)continue;const [s,c]=j,t=(m*p+s)/8; if(!Number.isInteger(t)||t>n)throw Error("clock");let z=mod(c*pow(m,p-2,p),p)*pow(pow(16,t,p),p-2,p)%p;let v=mod(c*(leg===-1&&m%2?-1:1),p)*pow(mod(m*pow(2,(m+s)/2,p),p),p-2,p)%p;if(z!==v)throw Error("terminal pulse");a=mod(a+z,p);b=mod(b+v,p);exact++;}if(a!==b)throw Error("charge");exact++;charges.push([p,a]);}
  for(const beta of [.5,.75,1,1.5]){let logs=ds.map(()=>0),low=0;for(const [p,a]of charges){const q=p**(-beta);low+=Math.log1p(-q)-Math.log1p(q);for(let i=0;i<ds.length;i++){const th=2*Math.PI*mod(a*ds[i],p)/p;logs[i]-=.5*Math.log1p(2*q*(1-Math.cos(th))/(1-q)**2)}}if(logs.some(x=>x<low-1e-10))throw Error("lower bound diagnostic");rows.push({n,X,beta,bank:charges.length,lower:Math.exp(low),moduli:logs.map(Math.exp)});}
 }
 return {exact_terminal_pulse_and_charge_checks:exact,harmonics:ds,rows,scope:"Modular integer arithmetic uses Number only within exact integer range (p<=65534); attenuation floating diagnostics."}
}
console.log(JSON.stringify(terminalBath(),null,2));
