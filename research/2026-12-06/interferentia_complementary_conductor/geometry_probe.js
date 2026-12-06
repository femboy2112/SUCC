function geometryProbe(){
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const R=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]};
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],pow=(a,n)=>R(a[0]**BigInt(n),a[1]**BigInt(n)),ok=(v,s)=>{if(!v)throw Error(s)};
 const ends=[];let checks=0;for(let j=0;j<=64;j++){
  const t=R(j,64),v=sub(t,R(1)),vv=pow(v,2),f3=add(R(1),vv),f1=sub(R(2),pow(t,2)),D=sub(R(16),pow(t,8));
  const L=[1,4,5,6].map(k=>div(pow(t,k-1),D));
  ok([3,4,5].every((k,i)=>eq(div(L[i+1],L[0]),pow(t,k))),"projective curve");
  if(j)ok(eq(div(L[2],L[1]),t),"normalization");
  const x=div(sub(R(1),vv),f3),y=div(mul(R(2),v),f3),dx=div(mul(R(-4),v),pow(f3,2)),dy=div(mul(R(2),sub(R(1),vv)),pow(f3,2));
  const speed=div(R(2),f3),P=sub(sub(mul(R(4),L[0]),mul(R(2),L[1])),add(L[2],L[3])),logder=sub(div(mul(R(-2),t),f1),div(mul(R(2),v),f3));
  ok(eq(add(pow(x,2),pow(y,2)),R(1))&&eq(add(pow(dx,2),pow(dy,2)),pow(speed,2)),"metric");
  ok(eq(sub(mul(R(8),P),logder),speed)&&eq(sub(mul(x,dy),mul(y,dx)),speed),"angular differential");
  if(j===0||j===64)ends.push([x,y,div(f1,f3)].map(a=>a.map(String)));checks++;
 }
 ok(JSON.stringify(ends)===JSON.stringify([[["0","1"],["-1","1"],["1","1"]],[["1","1"],["0","1"],["1","1"]]]),"boundary");
 const s=Array(129).fill(false);s[0]=true;for(let j=1;j<s.length;j++)s[j]=[3,4,5].some(k=>j>=k&&s[j-k]);ok(s.every((v,j)=>v===(j===0||j>=3)),"semigroup");
 return {checks,semigroupChecks:s.length,ends};
}
console.log(JSON.stringify(geometryProbe(),null,2));
