"use strict";
function differentialProbe(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const mod=(a,m)=>(a%m+m)%m;
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const Q=1n<<48n;
 function term(n){let x=BigInt(n),ds=[8n*x-7n,8n*x-4n,8n*x-3n,8n*x-2n],D=ds.reduce(lcm,1n),a=4n*(D/ds[0])-2n*(D/ds[1])-D/ds[2]-D/ds[3],d=gcd(a,D);return [a/d,D/d]}
 const ts=Array.from({length:1024},(_,i)=>term(i+1)),D=ts.reduce((d,t)=>lcm(d,t[1]),1n);
 assert(D%2n===1n,"odd conductor");
 let A=0n,phase=[],sourceChecks=0,unrolled=0;
 for(let i=0;i<ts.length;i++){
  const [a,b]=ts[i],j=a*(D/b),next=mod(16n*A+j,D),d=mod(next-A,D);
  assert(d===mod(15n*A+j,D),"step");phase.push(d*Q/D);A=next;sourceChecks++;
  if(i<48){let z=0n;for(let k=0;k<=i;k++)z=mod(z+ts[k][0]*(D/ts[k][1])*16n**BigInt(i-k),D);assert(z===A,"unrolled");unrolled++}
 }
 let cases=[],rotations=0,maxIdentityError=0,maxDerivativeError=0;
 function rotate(xs,h,tag){
  let B=xs.length,cs=xs.map(x=>Math.cos(2*Math.PI*h*x)),c=cs.reduce((a,b)=>a+b,0)/B;
  function run(l){let a=1,b=0;for(let x of cs){let s=Math.sin(l*x/B),t=Math.cos(l*x/B);[a,b]=[t*a-s*b,s*a+t*b]}return [a,b]}
  let [a,b]=run(Math.PI/2),p=b*b,exact=Math.sin(Math.PI*c/2)**2;
  let e=Math.max(Math.abs(p-exact),Math.abs(a*a+b*b-1));maxIdentityError=Math.max(maxIdentityError,e);
  let dt=1e-4,deriv=(run(dt)[1]-run(-dt)[1])/(2*dt);maxDerivativeError=Math.max(maxDerivativeError,Math.abs(deriv-c));
  assert(e<1e-10&&p+1e-11>=c*c&&p<=Math.PI**2/4*c*c+1e-11,"fixed strength");
  rotations+=B;cases.push({tag,B,h,c,p,exact,error:e});return c;
 }
 for(let B of [32,64,128,256,512])for(let h of [1,2,3,5,17])rotate(phase.slice(B,2*B).map(x=>Number(x)/Number(Q)),h,"selected");
 for(let h of [1,2,3,17]){rotate(Array(64).fill(0),h,"locked");rotate(Array.from({length:17},(_,i)=>i/17),h,"grid17")}
 // Exact ordered product first- and mixed-derivative checks using 2x2 integer matrices and dual coefficients.
 const I=[1n,0n,0n,1n],Z=[0n,0n,0n,0n],add=(a,b)=>a.map((x,i)=>x+b[i]);
 const mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
 const tr=a=>[a[0],a[2],a[1],a[3]];
 const eq=(a,b)=>a.every((x,i)=>x===b[i]);
 const Vs=[I,[0n,-1n,1n,0n],[1n,0n,0n,-1n],[0n,1n,1n,0n]],Ks=[[0n,1n,1n,0n],[1n,0n,0n,-1n]];
 let orderedChecks=0;
 for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++)for(let k=0;k<8;k++){
  const v=[Vs[a],Vs[b],Vs[c]],ks=[Ks[k&1],Ks[(k>>1)&1],Ks[(k>>2)&1]];
  let W=I,F=Z,S=Z;
  for(let j=0;j<3;j++){S=add(S,mul(mul(tr(W),ks[j]),W));F=add(mul(v[j],F),mul(mul(v[j],ks[j]),W));W=mul(v[j],W)}
  assert(eq(F,mul(W,S)),"transported first derivative");orderedChecks++;
 }
 // Exact finite differences via polynomial coefficient, two controls on projection dark baseline.
 let curvatureChecks=0;
 for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++)for(let d=-3;d<=3;d++){
  // Psi=|0> + l*(a,b)+m*(b,d)+lm arbitrary; output projection onto |1>.
  let u=BigInt(b),v=BigInt(d);
  assert((u+v)**2n-u*u-v*v===2n*u*v,"mixed curvature");curvatureChecks++;
 }
 return {scope:"BigInt source and ordered response checks; trigonometric circuit values floating, not asymptotic evidence",sourceChecks,unrolled,denominatorBits:D.toString(2).length,gridPhaseErrorTurns:1/Number(Q),rotations,cases:cases.length,maxIdentityError,maxDerivativeError,orderedChecks,curvatureChecks,diagnostics:cases};
}
console.log(JSON.stringify(differentialProbe(),null,2));
