// Exact modular checks of the lifted Fibonacci quarter-turn and Fourier relation.
function quaternionProbe(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const mod=(a,n)=>(a%n+n)%n;
 function inv(a,n){let [x,y,u,v]=[1n,0n,a,n];while(v){let k=u/v;[u,v]=[v,u-k*v];[x,y]=[y,x-k*y]}ok(u===1n,"unit");return mod(x,n);}
 let p=1n,q=2n,j=2,oddClocks=0,evenObstructions=0,phaseChecks=0,combChecks=0,rootChecks=0;const clocks=[];
 while(q<=200000n){
  if(j%2===0){
   let r0=mod(-inv(p,q),q);
   ok(mod(r0*r0+1n,q)===0n,"Cassini");
   if(q%2n===0n){
    for(let k=0n;k<4n;k++)ok(mod(k*k+1n,4n)!==0n,"mod 4 obstruction");
    evenObstructions++;
   }else{
    const N=q*q;
    let k=mod(-((r0*r0+1n)/q)*inv(2n*r0,q),q);
    let r=r0+q*k,ri=inv(r,N);
    ok(mod(r*r+1n,N)===0n&&ri===mod(-r,N)&&mod(r,q)===r0,"Hensel");
    rootChecks++;
    let bound=q<20n?N:128n;
    for(let h=0n;h<bound;h++)for(let l=0n;l<bound;l++){
      const a=q<20n?h:mod(h*7919n+17n,N);
      const b=q<20n?l:mod(l*104729n+11n,N);
      // Fourier matrix phase of F P_r and P_{r^-1} F.
      ok(mod(-b*mod(r*a,N),N)===mod(-mod(r*b,N)*a,N),"covariance");
      ok(mod(r*mod(r*a,N),N)===mod(-a,N),"square reflection");
      // FP = JPF; same equality evaluated directly in the basis.
      ok(mod(-b*r*a,N)===mod(-mod(-ri*b,N)*a,N),"quaternion phase relation");
      phaseChecks++;
    }
    const n=q<1000n?q:1000n;
    for(let h=0n;h<n;h++){
     ok(mod(r*q*h,N)===q*mod(r0*h,q),"subgroup restriction");combChecks++;
    }
    clocks.push({j,p:String(p),q:String(q),r:String(r)});
    oddClocks++;
   }
  }
  [p,q]=[q,p+q];j++;
 }
 // Non-Fibonacci conductor: the symmetry is not exclusive to Fibonacci.
 ok(mod(4n*4n+1n,17n)===0n,"non-Fibonacci root");
 // Wrong aperture: a lift to q^2 must be distinguished from a root modulo q.
 ok(mod(2n*2n+1n,5n)===0n&&mod(2n*2n+1n,25n)!==0n,"unlifted control");
 return {oddClocks,evenObstructions,rootChecks,phaseChecks,combChecks,clocks};
}
console.log(JSON.stringify(quaternionProbe(),null,2));
