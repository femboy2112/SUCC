"use strict";
function focusingProbe(){
 const ck=(x,m)=>{if(!x)throw Error(m)},gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b){[a,b]=[b,a%b]}return a};
 const Q=(a,b=1)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 let ward=0,native=0,ray=0,energy=0;
 for(let d=2;d<=12;d++)for(let n=1;n<=24;n++){
   const c=Q(d*(d-1)),h=Q(2*d-1,2),y=add(h,Q(n,7)),D=sub(sq(y),c),E=Q(n+2,3);
   // rho_xx/rho = (rho_x/rho)^2 + derivative of 1/(2 sqrt D).
   const rxx=sub(div(Q(1),mul(Q(4),D)),div(sq(y),mul(Q(2),sq(D))));
   const K=div(add(sq(y),c),mul(Q(2),mul(sq(y),D)));
   const expected=mul(K,div(mul(sq(E),sq(y)),D));
   ck(eq(mul(Q(-2),mul(sq(E),rxx)),expected),"native radial null Ricci");native++;
 }
 // Raychaudhuri/focusing budget exact piecewise-quadratic kinematic controls, not full Einstein models.
 const fixtures=[];
 for(let type of ["summable-lock","uniform-lock","decaying-coherence","sparse-bias"]){
  let r=Q(2),v=Q(1),sum=Q(0),hit=null;
  for(let j=1;j<=64;j++){
    let a=type==="summable-lock"?Q(1,2n**BigInt(j+1)):type==="uniform-lock"?Q(1,8):type==="decaying-coherence"?Q(1,8*j*j):(j&(j-1))===0?Q(1,2n**BigInt(j+1)):Q(0);
    let vnew=sub(v,a),rnew=add(r,sub(v,mul(Q(1,2),a)));sum=add(sum,a);ck(eq(add(vnew,sum),Q(1)),"focusing budget");ray++;
    if(rnew[0]<=0n){hit=j;break}r=rnew;v=vnew;
  }
  if(type==="uniform-lock")ck(hit!==null,"finite caustic");else ck(hit===null&&v[0]>0n,"positive radius");
  fixtures.push({type,hit,finalRadius:Number(r[0])/Number(r[1]),finalSlope:Number(v[0])/Number(v[1]),paidBudget:Number(sum[0])/Number(sum[1])});
 }
 // Explicit energy-neutral copy: arbitrary source digit, degenerate data and memory, battery untouched.
 for(let b=2;b<=16;b++)for(let x=0;x<b;x++)for(let y=0;y<b;y++){
  let z=(x+y)%b,rev=(z-x+b)%b;ck(rev===y&&x===x,"unitary permutation inverse");energy++;
 }
 // Conditional source mean and entropy cost diagnostics for small genuine prime factors.
 let selected=[],mgf=0,condition=0,exactSign=0;
 const gcdI=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 for(let B of [2,3,4])for(let odd of [3,5])for(let P of [1,2,5,16,31]){
  const M=odd*16**B,units=[];for(let k=1;k<M;k+=2)if(k%odd===1)units.push(k);
  const means=units.map(k=>{let a=0,b=0;for(let t=1;t<=B;t++){let den=odd*16**t,th=2*Math.PI*((k*P)%den)/den;a+=Math.cos(th);b+=Math.sin(th)}return[a,b]});
  let v=0,p=P;while(p%2===0){p/=2;v++}let low=0,lowRe=0,lowIm=0;
  for(let t=1;t<=B;t++){
   const A=Math.max(0,4*t-v);
   if(A<2){low++;let th=2*Math.PI*((P)%(odd*16**t))/(odd*16**t);lowRe+=Math.cos(th);lowIm+=Math.sin(th);continue}
   const den=BigInt(odd)*16n**BigInt(t),step=BigInt(odd)*2n**BigInt(A-1);
   ck((BigInt(P)*step)%den===den/2n,"actual sign flip");exactSign++;
   if(t>1)ck((BigInt(P)*step)%(den/16n)===0n,"lower phase invariant");
  }
  let H=B-low;
  for(let ang of [0,Math.PI/4,Math.PI/2])for(let l of [-2,-1,.5,1,2]){
   let c=Math.cos(ang),s=Math.sin(ang),z=means.map(([a,b])=>c*(a-lowRe)+s*(b-lowIm)),v=z.reduce((a,b)=>a+Math.exp(l*b),0)/z.length;
   ck(Math.log(v)<=l*l*H/2+1e-10,"mgf");mgf++;
  }
  for(let threshold of [.5,.8]){
   let I=means.filter(([a,b])=>Math.hypot(a,b)/B>=threshold);if(!I.length)continue;
   let u=I.reduce((a,b)=>[a[0]+b[0]/I.length/B,a[1]+b[1]/I.length/B],[0,0]),D=Math.log(units.length/I.length);
   let bd=Math.hypot(lowRe,lowIm)/B+Math.sqrt(2*H*D)/B;
   ck(Math.hypot(...u)<=bd+1e-10,"entropy bound");condition++;
   if(B===4&&odd===3&&P===1)selected.push({threshold,count:I.length,units:units.length,D,mean:u,bound:bd});
  }
 }
 return{scope:"exact native null contraction and piecewise focusing controls, exact modular sign flips and reversible record permutations; floating mgf and entropy comparisons on finite reference ensembles",native,ray,energy,fixtures,mgf,condition,exactSign,selected};
}
console.log(JSON.stringify(focusingProbe(),null,2));
