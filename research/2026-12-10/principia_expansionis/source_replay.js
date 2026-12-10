"use strict";
function sourceReplay(){
 const ck=(p,m)=>{if(!p)throw Error(m)},gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b){[a,b]=[b,a%b]}return a},lcm=(a,b)=>a/gcd(a,b)*b,mod=(a,m)=>(a%m+m)%m;
 const M=2048,Q=1n<<48n;
 const terms=Array.from({length:M},(_,i)=>{let n=BigInt(i+1),d=[8n*n-7n,8n*n-4n,8n*n-3n,8n*n-2n],D=d.reduce(lcm,1n),a=4n*(D/d[0])-2n*(D/d[1])-D/d[2]-D/d[3],g=gcd(a,D);return[a/g,D/g]});
 const D=terms.reduce((a,b)=>lcm(a,b[1]),1n);ck(D%2n===1n,"odd");
 const j=terms.map(([a,b])=>a*(D/b)),R=16n**BigInt(M),L=D*R;
 let u=0n;for(let a of j)u=16n*u+a;
 let A=0n,V=mod(-u,L),selected=[],locked=[],steps=0,unrolled=0;
 for(let n=0;n<M;n++){
  let B=mod(16n*A+j[n],D),W=mod(16n*V+j[n]*R,L),a=mod(B-A,D),b=mod(W-V,L);
  ck(a===mod(15n*A+j[n],D)&&b===mod(15n*V+j[n]*R,L),"step");steps++;
  if(n<48){let z=0n;for(let k=0;k<=n;k++)z=mod(z+j[k]*16n**BigInt(n-k),D);ck(z===B,"unrolled");unrolled++}
  selected.push(Number(a*Q/D)/Number(Q));locked.push(Number(b*Q/L)/Number(Q));A=B;V=W;
 }
 ck(V===0n,"lock boundary");
 const Z=Array.from({length:24},(_,i)=>i+1).reduce((s,n)=>{let f=1;for(let k=1;k<=n;k++)f*=k;return s+1/f**2},0),logs=[0];for(let n=1;n<=M;n++)logs.push(logs[n-1]+Math.log10(n));
 let rows=[];
 for(let B of [64,256,512,768,1024])for(let h of [1,2,3,5,17]){
  let c=0,l=0,w=1,sum=0,weighted=0;
  for(let n=B;n<2*B;n++){let a=Math.cos(2*Math.PI*h*selected[n]),b=Math.cos(2*Math.PI*h*locked[n]);c+=a/B;l+=b/B;sum+=w;weighted+=w*a;w/=(n+2)**2}
  rows.push({B,h,C:c,lockedC:l,conditionalGammaC:weighted/sum,unfoldedShellProbability:B/M,log10PassiveFilterSuccess:Math.log10(B)-2*logs[2*B]-Math.log10(Z),conductance:c*c})
 }
 return {scope:"literal modular four-pole zero seed plus separate finite changed-seed lock, exact source steps and finite trigonometric diagnostics; not asymptotic proof",M,steps,unrolled,denominatorBits:D.toString(2).length,lockModulusBits:L.toString(2).length,rows};
}
console.log(JSON.stringify(sourceReplay(),null,2));
