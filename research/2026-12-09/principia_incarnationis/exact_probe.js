"use strict";
function exactProbe(){
 const chk=(b,m)=>{if(!b)throw Error(m)},gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const d=gcd(a,b);return[a/d,b/d]};
 const add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),neg=x=>[-x[0],x[1]],sub=(x,y)=>add(x,neg(y)),mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]),div=(x,y)=>F(x[0]*y[1],x[1]*y[0]),sq=x=>mul(x,x),sum=(...xs)=>xs.reduce(add,F(0)),prod=(...xs)=>xs.reduce(mul,F(1)),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],ge=(x,y)=>sub(x,y)[0]>=0n;
 let native=0,constraints=0,positivity=0,parity=0;
 for(let grade of [2,3,4]){let c=F(grade*(grade-1)),h=F(2*grade-1,2),beta=div(F(1),sum(prod(F(16),c,sq(h)),F(3))),kap=F(1);
 for(let n=grade+1;n<=grade+8;n++){let R=F(n,3),Y=div(sq(R),beta),D=sub(sq(Y),c),D2=sq(D);
  let f=div(prod(beta,Y,sub(Y,h)),prod(F(2),D)),fy=div(prod(beta,sum(prod(h,sq(Y)),neg(prod(F(2),c,Y)),prod(h,c))),prod(F(2),D2)),Yr=div(prod(F(2),R),beta),fr=mul(fy,Yr);
  let K=div(sum(sq(Y),c),prod(F(2),kap,sq(Y),D)),Z=div(sub(prod(beta,Y),div(prod(sq(beta),c,h,sq(Y)),D2)),kap),V=div(sum(div(F(1),prod(F(2),beta,Y)),neg(div(prod(c,h),prod(F(2),D2))),neg(div(prod(Y,sub(sq(Y),prod(F(2),c))),D2))),kap),em=div(Z,prod(F(2),sq(sq(R))));
  let C0=prod(K,sq(Yr)),e0=sum(prod(F(1,2),f,C0),V,em),m0r=prod(F(1,2),sub(sub(F(1),f),prod(R,fr)));
  chk(eq(m0r,prod(kap,sq(R),F(1,2),e0)),"native mass");chk(K[0]>0n&&Z[0]>0n&&V[0]>0n,"native DEC coefficients");native++;
  for(let dm of [F(0),F(1,100000),F(-1,100000)])for(let ap of [F(0),F(3,5),F(-2,7)])for(let a of [F(0),F(1),F(2,3)]){
   let eps=F(1,20),omega2=F(29),Fnew=sub(f,div(prod(F(2),dm),R));
   let B=prod(kap,sq(R),F(1,2),sq(eps),sum(prod(f,sq(ap)),prod(F(2),sq(a),omega2))),A=prod(kap,R,F(1,2),sum(C0,prod(F(2),sq(eps),sq(ap))));
   let Enew=sum(prod(F(1,2),Fnew,C0),V,em,prod(sq(eps),sum(prod(Fnew,sq(ap)),prod(F(2),sq(a),omega2))));
   chk(eq(sum(m0r,B,neg(prod(A,dm))),prod(kap,sq(R),F(1,2),Enew)),"constraint");constraints++;
  }
 }}
 // Real components of one complex qubit; arbitrary rational trigonometric pair.
 for(let [co,si] of [[F(1),F(0)],[F(0),F(1)],[F(3,5),F(4,5)],[F(-5,13),F(12,13)]]){
  chk(eq(sum(sq(co),sq(si)),F(1)),"rotation");
  const c2=sub(sq(co),sq(si)),s2=prod(F(2),co,si);
  for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(let t=-5;t<=5;t++){
   const x=F(a),y=F(b),n=sum(sq(x),sq(y)),p=sum(prod(s2,sub(sq(x),sq(y))),prod(F(2),c2,x,y)),tt=F(t,3),m2=F(4);
   chk(ge(n,p)&&ge(n,neg(p)),"Pauli norm");
   const V=sum(prod(m2,n),prod(tt,p),div(prod(sq(tt),n),prod(F(2),m2)));
   chk(ge(V,prod(F(1,2),m2,n)),"positive potential");positivity++;
   let transformed=sum(prod(neg(s2),sub(sq(x),sq(neg(y)))),prod(F(2),c2,x,neg(y)));
   chk(eq(transformed,neg(p)),"parity");parity++;
  }
 }
 return {scope:"exact rational native mass derivative and constraint identities, positive potential and qubit sign symmetry",native,constraints,positivity,parity};
}
console.log(JSON.stringify(exactProbe(),null,2));
