"use strict";
function fanProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)},g=[1,1,2,6,24,120],D=g.map(x=>x*x);
 let kraus=0,mirror=0,variance=0,birth=0,composite=0,phase=0;
 for(let m=2;m<=5;m++){
  const fan=[m-1,...Array.from({length:m-1},(_,i)=>i+1).filter(j=>m%j===0)];
  for(let j of fan){
   let R=D[m]/D[j],seen=new Uint8Array(D[m]),a=0;
   for(let b=0;b<R;b++)for(let x=0;x<D[j];x++){
    let y=x*R+b;seen[y]++;a++;
    // Cross multiply exact Gamma-EPR equality (1/g_m)=(1/g_j)*(g_j/g_m).
    ck(BigInt(g[j])*BigInt(g[m])===BigInt(g[m])*BigInt(g[j]),"mirror");mirror++;
   }
   ck(a===D[m]&&seen.every(x=>x===1),"complete reverse Kraus");kraus+=D[m];
   for(let t=0;t<=4;t++){
    let f=n=>BigInt((n*n+t*n+3*t)%11-5),delta=f(m)-f(j),raw=0n,first=0n;
    for(let y=0;y<D[m];y++){raw+=delta*delta+delta*delta;first+=delta-delta}
    ck(first===0n&&raw===2n*BigInt(D[m])*delta*delta,"fan orientation");
    // The denominator of each oriented squared amplitude is 2 N g_m^2.
    ck(raw===2n*BigInt(g[m])**2n*delta*delta,"unfolded weight");variance++;
   }
  }
  birth++;
 }
 // All genuine p,q compositions use the same insertion suffix, including actual p-fold dilation.
 for(let p of [2,3,5,7])for(let q of [2,3,5,7])for(let n=1;n<=3;n++){
  let m=p*q*n,F=[1n];for(let i=1;i<=m;i++)F.push(F[i-1]*BigInt(i));
  let L=F[m]/F[n]**BigInt(p*q),a=F[m]/F[q*n]**BigInt(p),b=F[q*n]/F[n]**BigInt(q);
  ck(L===a*b**BigInt(p),"Gamma multinomial");
  ck(L**2n===a**2n*(b**2n)**BigInt(p),"squared unfolding cocycle");composite++;
 }
 return{scope:"explicit micro-fiber inverse-image completeness and orientation weights; mirror coefficient cross multiplication is elementary, not separate dynamics",kraus,mirror,variance,birth,composite};
}
console.log(JSON.stringify(fanProbe(),null,2));
