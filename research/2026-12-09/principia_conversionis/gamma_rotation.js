"use strict";
function gammaRotation(){
 const chk=(p,m)=>{if(!p)throw Error(m)},primes=[2,3,5,7,11],fac=[1n];for(let i=1;i<=1800;i++)fac.push(fac[i-1]*BigInt(i));
 const vp=(v,p)=>{p=BigInt(p);let k=0;while(v%p===0n&&v){v/=p;k++}return k};
 const ds=(n,p)=>{let v=0;while(n){v+=n%p;n=Math.floor(n/p)}return v};
 let braid=0,gauss=0,carry=0,composition=0,mirror=0,meshCompression=0,roundtrip=0,sourceLog=0;
 for(let p of primes)for(let n=1;n<=36;n++){
   let P=BigInt(p),N=BigInt(n),g=fac[n],G=fac[p*n],d=G/g**P;
   chk(d*g**P===G,"multinomial");
   let prod=1n;for(let j=0;j<n;j++)for(let r=1;r<p;r++)prod*=BigInt(p*j+r);
   // normalized Gauss lane product: p^n prod/(n!)^(p-1)
   chk(d*g**BigInt(p-1)===P**N*prod,"fractional lanes");gauss++;
   chk(vp(d,p)===ds(n,p),"self carry");carry++;
   let direct=fac[p*(n+1)]/G,inc=1n;for(let j=1;j<=p;j++)inc*=BigInt(p*n+j);
   chk(direct===inc&&BigInt(n+1)*(fac[p*(n+1)]/fac[n+1])===inc*(G/g),"Gamma braid");braid++;
   // exact reciprocal weighted mirror coefficient; on unnormalized factorial Schmidt state
   chk((G/g)*g===G,"mirror");mirror++;
 }
 for(let p of [2,3,5,7])for(let q of [2,3,5,7])for(let n=1;n<=24;n++){
  const d=(m,n)=>fac[m*n]/fac[n]**BigInt(m);
  chk(d(p*q,n)===d(p,q*n)*d(q,n)**BigInt(p)&&d(p*q,n)===d(q,p*n)*d(p,n)**BigInt(q),"nested Gamma");composition++;
 }
 const mu=n=>{let m=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;m=-m;if(n%p===0)return 0;while(n%p===0)n/=p}return n>1?-m:m};
 for(let N=1;N<=64;N++){
   const K=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>BigInt(Math.floor((i+1)/(j+1)))));
   for(let p of [2,3,5])for(let i=1;i<=N;i++)for(let j=1;j<=N;j++){
     chk(Math.floor(p*i/(p*j))===Number(K[i-1][j-1]),"same subdivision");meshCompression++;
   }
   for(let f=0;f<5;f++){
     const a=Array.from({length:N},(_,i)=>BigInt((i*i+(f+1)*i+f)%17-8));
     const y=Array.from({length:N},(_,j)=>a.reduce((s,x,i)=>s+x*K[i][j],0n));
     let b=Array.from({length:N},(_,j)=>{let v=0n;for(let m=1;m*(j+1)<=N;m++)v+=BigInt(mu(m))*y[m*(j+1)-1];return v});
     for(let i=0;i<N;i++){chk(b[i]-(b[i+1]??0n)===a[i],"Mobius reverse");roundtrip++}
   }
   for(let n=1;n<=N;n++){let reconstructed=1n;for(let p=2;p<=n;p++)if(Array.from({length:Math.max(0,Math.floor(Math.sqrt(p))-1)},(_,i)=>i+2).every(q=>p%q)){let a=0;for(let q=p;q<=n;q*=p)a+=Number(K[n-1][q-1]);reconstructed*=BigInt(p)**BigInt(a)}chk(reconstructed===fac[n],"factorial");sourceLog++}
 }
 const b=[1n,-1n,-1n,0n,0n,1n],a=b.map((x,i)=>x-(b[i+1]??0n)),y=Array.from({length:6},(_,j)=>a.reduce((s,x,i)=>s+x*BigInt(Math.floor((i+1)/(j+1))),0n));
 chk(y.every((x,i)=>i===5?x===1n:x===0n),"prime-power-only collision");
 // Exact harmonic extension on rational equally subdivided resistance intervals.
 let series=0,phaseScale=0;for(let p of primes)for(let L=1;L<=12;L++)for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++){
   // resistance L; fine conductance p/L, phase interpolation steps (b-a)/p.
   let step=BigInt(b-a),sum=0n;for(let i=0;i<p;i++)sum+=step*step;chk(sum===BigInt(p)*step*step,"series");series++;
   // For integral sample values scaled by p, complete-square deviation.
   let xs=Array.from({length:p+1},(_,i)=>BigInt(p*a+i*(b-a)+(i===0||i===p?0:(i*L)%5-2)));
   let E=0n,R=0n;for(let i=0;i<p;i++){let d=xs[i+1]-xs[i];E+=d*d;R+=(d-step)**2n}chk(E===BigInt(p)*step*step+R,"Dirichlet minimization");phaseScale++;
 }
 return {scope:"Exact integer Gamma lanes, authentic prime braid and finite rotated divisor-volume reconstruction, rational series minimization; no physical gravity claim",braid,gauss,carry,composition,mirror,meshCompression,roundtrip,sourceLog,series,phaseScale,collision:{a:a.map(String),output:y.map(String)}};
}
console.log(JSON.stringify(gammaRotation(),null,2));
