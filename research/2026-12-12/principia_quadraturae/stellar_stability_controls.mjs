// Exact rank-lattice filling, cut release, cycle cost and harmonic collar checks.
function stabilityControls(){
 const ck=(v,m)=>{if(!v)throw Error(m)};
 let packing=0,energy=0,pressure=0,collar=0,cycle=0;
 // Enumerate actual nonnegative multidimensional slots in a finite cube and sort by max-norm cost.
 for(let r=1;r<=4;r++)for(let sig of [1,2]){
  const L=7,N=L**r;let costs=[];
  for(let code=0;code<N;code++){let x=code,k=0;for(let i=0;i<r;i++){k=Math.max(k,x%L);x=Math.floor(x/L)}costs.push(BigInt(k)**BigInt(sig))}
  costs.sort((a,b)=>a<b?-1:a>b?1:0);
  let s=0n,k=0;
  for(let n=1;n<=N;n++){
   s+=costs[n-1];while((k+1)**r<=n)k++;
   let f=0n;for(let j=0;j<k;j++)f+=BigInt(j)**BigInt(sig)*BigInt((j+1)**r-j**r);
   f+=BigInt(n-k**r)*BigInt(k)**BigInt(sig);
   ck(s===f,"exact filled-shell equation of state");packing++;
  }
 }
 const positive=n=>n>0?n:0;
 for(let p=0;p<=10;p++)for(let q=0;q<=10;q++)for(let a=0;a<=10;a++)for(let b=0;b<=10;b++)for(let c of [0,1,2,3]){
  const u=p-c*q,v=a-c*b,rel=positive(u)+positive(v)-positive(u+v);
  ck(rel===Math.min(positive(u),positive(-v))+Math.min(positive(v),positive(-u)),"pressure release");pressure++;
  if(q&&b){
   // (p^2/q+a^2/b-(p+a)^2/(q+b)) * q*b*(q+b)
   const x=p*p*b*(q+b)+a*a*q*(q+b)-(p+a)**2*q*b;
   ck(x===(p*b-a*q)**2,"quadratic release");energy++;
  }
 }
 // Cycle edge costs: direct exhaustive circulation minimizer versus median.
 for(let n=1;n<=5;n++)for(let code=0;code<5**n;code++){
  let q=code,f=[];for(let i=0;i<n;i++){f.push(q%5-2);q=Math.floor(q/5)}
  let med=f.slice().sort((a,b)=>a-b)[Math.floor(n/2)];
  let cost=t=>f.reduce((s,x)=>s+Math.abs(x+t),0);
  ck(cost(-med)===Math.min(...Array.from({length:13},(_,i)=>cost(i-6))),"median circulation");
  // Any quadratic minimizer is the negative mean.
  const sum=f.reduce((a,b)=>a+b,0),sq=f.reduce((a,b)=>a+b*b,0);
  for(let t=-4;t<=4;t++)ck(n*(sq+2*t*sum+n*t*t)-(n*sq-sum*sum)===(sum+n*t)**2,"cycle quadratic completion");
  cycle++;
 }
 const lcm=2520; // exact common denominator for 1..8.
 // Every labelled partition of <=6 source integers (redundant labels allowed).
 for(let H=2;H<=6;H++)for(let code=0;code<3**H;code++){
  const m=Array.from({length:3},()=>0),g=[];let u=code;
  for(let n=1;n<=H;n++){let k=u%3;u=Math.floor(u/3);m[k]+=lcm/n;g.push(k)}
  let total=m.reduce((a,b)=>a+b,0);
  for(let K=1;K<H;K++){
   let core=[0,0,0];for(let n=1;n<=K;n++)core[g[n-1]]+=lcm/n;
   let C=core.reduce((a,b)=>a+b,0),R=total-C;
   for(let c of [0,1,2,3]){
    let direct=m.reduce((v,p,i)=>v+positive(p*C-c*total*core[i]),0);
    let res=m.reduce((v,p,i)=>v+positive((p-core[i])*C-(c*total-C)*core[i]),0);
    ck(direct===res,"exact core-collar identity");collar++;
    if(c===0)ck(direct===total*C,"whole source");
    if(c===1)ck(direct===m.reduce((v,p,i)=>v+positive((p-core[i])*C-R*core[i]),0),"unit pressure collar");
   }
  }
 }
 return {packing,energy,pressure,collar,cycle};
}
console.log(JSON.stringify(stabilityControls(),null,2));
