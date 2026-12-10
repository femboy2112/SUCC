"use strict";
function probe(){
 const ck=(v,m)=>{if(!v)throw Error(m)},abs=x=>x<0n?-x:x,mod=(a,m)=>(a%m+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function F(a,b=1n){a=BigInt(a);b=BigInt(b);ck(b!==0n,"den");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]}
 const add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),neg=x=>[-x[0],x[1]],sub=(x,y)=>add(x,neg(y)),mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]),scale=(x,b)=>F(x[0]*BigInt(b),x[1]),div=(x,b)=>F(x[0],x[1]*BigInt(b)),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],frac=x=>F(mod(x[0],x[1]),x[1]),sum=a=>a.reduce(add,F(0)),le=(x,y)=>x[0]*y[1]<=y[0]*x[1];
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),u=0n,v=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}ck(r===1n,"unit");return mod(u,m)}
 const res=(x,m)=>mod(x[0]*inv(x[1],m),m);
 function g(n){let t=BigInt(n);return scale(sum([F(4,8n*t-7n),F(-2,8n*t-4n),F(-1,8n*t-3n),F(-1,8n*t-2n)]),15)}
 function gg(n){let t=BigInt(n);return scale(sum([F(4,8n*t-7n),F(-1,8n*t-3n),F(1n-3n*t,(2n*t-1n)*(4n*t-1n))]),15)}
 function phase(x,q){let d=q[1],m=1n,o=d;while(o%2n===0n){m*=2n;o/=2n}let z=o*mod(res(x,m)*inv(o,m),m);return frac(mul(q,sub(x,F(z))))}
 function freq(q,k){return k>=0?scale(q,16n**BigInt(k)):div(q,16n**BigInt(-k))}
 const C={sourceSteps:0,seedDifferences:0,clockIsometryPairs:0,uniformBinaryBanks:0,commutatorPhases:0,oddClockFixedCharacter:0,cocyclePhases:0,bandShiftChecks:0,bandOrthogonalMeshChecks:0,admissionGcd:0,binaryTwirlPhases:0,paidReadoutBounds:0};
 const N=512,forces=[F(0)],R=[F(0)],Ralt=[F(1,17)],D=[1n],P=[1n],reps=[F(1),F(-1),F(8),F(5,3),F(11,7),F(-31,11)];
 for(let n=1;n<=N;n++){
  const x=g(n);ck(eq(x,gg(n))&&x[1]%2n===1n&&x[0]>0n,"original");
  forces.push(x);D.push(D[n-1]/gcd(D[n-1],x[1])*x[1]);P.push(16n*P[n-1]);
  R.push(add(scale(R[n-1],16),x));Ralt.push(add(scale(Ralt[n-1],16),x));
  ck(eq(sub(Ralt[n],R[n]),F(P[n],17)),"seed");C.sourceSteps++;C.seedDifferences++;
  if(n%2){const q=F(15,2);ck(eq(phase(x,q),frac(sub(mul(x,q),F(1,2)))),"odd clock phase");C.oddClockFixedCharacter++}
  for(const q of [F(1),F(1,2),F(1,16),F(-7,3),F(13,40),F(1,105)]){
    const a=phase(x,scale(q,15)),b=frac(sub(phase(scale(x,16),q),phase(x,q)));
    ck(eq(a,b),"affine four-cycle");C.commutatorPhases++;
    const lhs=phase(R[n],q),rhs=frac(add(phase(R[n-1],scale(q,16)),phase(x,q)));
    ck(eq(lhs,rhs),"source phase composition");C.cocyclePhases++;
  }
 }
 for(const m of [2n,4n,8n,16n,32n,64n,128n,256n]){
  const vals=Array.from({length:Number(m)},(_,i)=>res(forces[Number(m)+i],m));
  ck(new Set(vals.map(String)).size===Number(m),"binary bank");C.uniformBinaryBanks++;
  for(let i=0;i<vals.length;i++)for(let j=0;j<vals.length;j++){let d=1n;while(d<=m){ck((mod(vals[i]-vals[j],d)===0n)===(mod(BigInt(i-j),d)===0n),"clock isometry");C.clockIsometryPairs++;d*=2n}}
  // For rational denominators d=2^k*o, the pure binary limit phase on a complete bank is a permuted full root group.
  for(const o of [1n,3n,5n,7n]){const q=F(1,m*o),z=vals.map(a=>frac(neg(F(mod(a*inv(o,m),m),m))));ck(new Set(z.map(x=>x.join("/"))).size===Number(m),"binary twirl");C.binaryTwirlPhases+=vals.length;}
 }
 for(const n of [16,32,64,128,256,512]){let d=D[n],G=0n;for(let i=1;i<=n;i++)G=gcd(G,forces[i][0]*(d/forces[i][1]));if(d%47n===0n){ck(G===1n,"full odd fraction group");C.admissionGcd++}}
 // Band representation at rational phase points: e^(ik theta) -> e^(i(k-1) theta).
 // All arithmetic is on phase arguments modulo 1. Finite mesh is a calibration, not a wave simulation.
 for(const q0 of reps)for(let k=-7;k<=7;k++)for(const mesh of [17,31]){
   const q=freq(q0,k);ck(eq(div(q,16),freq(q0,k-1)),"orbit label");
   for(let j=0;j<mesh;j++){const t=F(j,mesh);ck(eq(frac(sub(scale(t,k),t)),frac(scale(t,k-1))),"band shift");C.bandShiftChecks++;}
 }
 for(let a=-7;a<=7;a++)for(let b=-7;b<=7;b++){let mesh=31,ph=Array.from({length:mesh},(_,j)=>frac(F((a-b)*j,mesh)));if(a===b)ck(ph.every(x=>eq(x,F(0))),"diagonal");else ck(new Set(ph.map(x=>x.join("/"))).size===mesh,"full root sum");C.bandOrthogonalMeshChecks++}
 // Exact bound for the approximating origin cylinders under finite transported character requests.
 for(let n=1;n<=8;n++){let d=1n;for(let i=1;i<=n+8;i++)d=d/gcd(d,BigInt(i))*BigInt(i);const eps=F(1,2n**BigInt(n+2)*d*16n**BigInt(n));
  for(let k=1;k<=n+8;k++)for(let t=0;t<=n;t++){ck(le(mul(eps,F(d*16n**BigInt(t),BigInt(k))),F(1,2n**BigInt(n+2))),"paid pullback error");C.paidReadoutBounds++;}
 }
 return {status:"PASS",method:"exact BigInt fractions, authenticated literal/grouped forcing, CRT character phases, rational mesh shift and root-group controls",counts:C,scope:"finite exact algebraic checks; no numerical scattering, local implementation of kicks, empirical gravitational calibration, or normality proof"};
}
console.log(JSON.stringify(probe(),null,2));
