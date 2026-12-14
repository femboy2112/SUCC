// Exact quadratic-work checks; node verify_cucc_quadratic_work.js
function verifyQuadraticWork(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const abs=n=>n<0n?-n:n;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const F=(a,b=1n)=>{const g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const sub=(a,b)=>add(a,[-b[0],b[1]]);
 const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const C=y=>y%2n?(3n*y+1n)/2n:y/2n;
 let steps=0,odd=0,even=0,cycles=0;
 for(let x=1n;x<=256n;x++){
  let y=x,A=1n,B=1n;
  let cum=F((x-1n)*(x-2n)),seen=y<=2n;
  for(let m=0;m<64;m++){
   const b=y%2n,cur=F(A*A*(y-1n)*(y-2n),B*B),y2=C(y),A2=2n*A,B2=b?3n*B:B;
   const next=F(A2*A2*(y2-1n)*(y2-2n),B2*B2);
   const flux=b?F(5n*A*A*(y-1n),3n*B*B):F(-3n*A*A*(y-2n),B*B);
   assert(eq(cur,cum)&&eq(sub(next,cur),flux),"quadratic work recurrence");
   cum=add(cum,flux);
   const R=F((y-1n)*(y-2n),y*y);
   assert(R[0]>=0n&&R[0]<R[1],"normalized boundedness");
   if(y>=3n)assert(9n*R[0]>=2n*R[1],"normalized gap");
   if(seen)assert(R[0]===0n&&next[0]===0n,"absorbed cycle"); 
   if(y2<=2n)seen=true;
   if(y<=2n)cycles++;
   if(b)odd++;else even++;
   y=y2;A=A2;B=B2;steps++;
  }
 }
 return {steps,odd,even,cycleSteps:cycles};
}
console.log(JSON.stringify(verifyQuadraticWork(),null,2));
