"use strict";
function calibration(){
 const ck=(x,m)=>{if(!x)throw Error(m)};
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
 function F(a,b=1n){a=BigInt(a);b=BigInt(b);ck(b!==0n,"den");if(b<0){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]}
 const plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>plus(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 let count=0,degenerate=0,inconsistent=0;
 for(const k of [F(1,3),F(2),F(7,5)])for(const l of [F(-2),F(0),F(13,9)])for(const t0 of [F(-4),F(0),F(3,7)])for(const t1 of [F(-2),F(0),F(9,5)]){
  const t=[t0,t1],V=[F(2,3),F(7,2)],B=t.map((x,i)=>mul(V[i],sub(mul(k,x),mul(F(4),l)))),b=B.map((x,i)=>div(x,V[i]));
  if(eq(t0,t1)){ck(eq(b[0],b[1]),"degenerate rank");degenerate++;let wrong=plus(b[1],F(1));ck(!eq(b[0],wrong),"inconsistent");inconsistent++;continue;}
  const K=div(sub(b[0],b[1]),sub(t0,t1)),L=div(sub(mul(K,t0),b[0]),F(4));
  ck(eq(K,k)&&eq(L,l),"recover coefficients");count++;
  const rho=F(11,6),tp=t.map(x=>sub(x,mul(F(4),rho))),Lp=sub(l,mul(k,rho));for(let i=0;i<2;i++)ck(eq(sub(mul(k,tp[i]),mul(F(4),Lp)),b[i]),"vacuum shift");
 }
 return {status:"PASS",recoveries:count,rankDefectControls:degenerate,inconsistentControls:inconsistent,scope:"exact rational two-region trace-flux calibration, no empirical calibration"};
}
console.log(JSON.stringify(calibration(),null,2));
