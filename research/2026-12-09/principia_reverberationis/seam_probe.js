// Run: node seam_probe.js
console.log(JSON.stringify((function seamProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function F(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]}
 const add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),sub=(x,y)=>F(x[0]*y[1]-y[0]*x[1],x[1]*y[1]),mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]),div=(x,y)=>F(x[0]*y[1],x[1]*y[0]),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],zero=F(0);
 const cache=new Map();
 function g(n){if(!cache.has(n))cache.set(n,sub(sub(sub(F(60,8*n-7),F(30,8*n-4)),F(15,8*n-3)),F(15,8*n-2)));return cache.get(n)}
 function mat(B,d){return Array.from({length:B},(_,i)=>Array.from({length:B},(_,j)=>div(g(B+1+i+j+d),mul(F(B),g(B+1)))))}
 function prod(A,B){return A.map((row,i)=>row.map((_,j)=>row.reduce((s,x,l)=>add(s,mul(x,B[l][j])),zero)))}
 function trace(A){return A.reduce((s,r,i)=>add(s,r[i]),zero)}
 function psd(A){A=A.map(r=>r.slice());for(let i=0;i<A.length;i++){let p=A[i][i];ok(p[0]>0n,"LDL pivot");for(let j=i+1;j<A.length;j++)for(let k=i+1;k<A.length;k++)A[j][k]=sub(A[j][k],div(mul(A[j][i],A[i][k]),p))}}
 const counts={ratioTests:0,commutatorEntries:0,orderedTermSigns:0,pathDefectPositive:0,pathDefectLower:0,echoTransport:0};
 for(const B of [2,3,4,6,8]){
  for(const [e,d] of [[0,1],[0,2],[1,3],[2,7]]){
   const A=mat(B,e),C=mat(B,d),P=prod(A,C),Q=prod(C,A);
   for(let i=0;i<B;i++)for(let j=0;j<B;j++){
    const v=sub(P[i][j],Q[i][j]);ok(v[0]===0n?i===j:v[0]>0n?i<j:i>j,"commutator sign");counts.commutatorEntries++;
    let s=zero;
    for(let l=0;l<B;l++){
     const r=sub(mul(A[i][l],C[l][j]),mul(C[i][l],A[l][j]));
     ok(r[0]===0n?i===j:r[0]>0n?i<j:i>j,"termwise order");s=add(s,r);counts.orderedTermSigns++;
    }
    ok(eq(s,v),"ordered product");counts.echoTransport++;
   }
  }
  const A0=mat(B,0),r=sub(F(1),trace(A0));ok(r[0]>0n,"strict contraction");
  for(const d of [0,1,3,7]){
    const A=mat(B,d),C=mat(B,2*d),P=prod(A,A),D=C.map((row,i)=>row.map((x,j)=>sub(x,P[i][j])));psd(D);counts.pathDefectPositive++;
    const R=D.map((row,i)=>row.map((x,j)=>sub(x,mul(r,C[i][j]))));psd(R);counts.pathDefectLower++;
  }
 }
 for(let n=1;n<=100;n++)for(const d of [1,2,5,11]){ok(sub(mul(g(n+d+1),g(n)),mul(g(n+d),g(n+1)))[0]>0n,"strict moment ratio");counts.ratioTests++}
 // Floating diagnostic of the fixed-dwell scaled Hilbert-Schmidt commutator:
 function force(n){return 15*(120*n*n-89*n+16)/((2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))}
 function diagnostic(B){let sum=0,mac=0,first=0;let f=Array.from({length:4*B+2},(_,i)=>force(B+1+i)/force(B+1)/B);
   for(let i=0;i<B;i++)for(let j=i+1;j<B;j++){
     let v=0,u=0;for(let l=0;l<B;l++){v+=f[i+l]*f[j+l+1]-f[i+l+1]*f[j+l];u+=f[i+l]*f[j+l+B]-f[i+l+B]*f[j+l]}
     ok(v>0&&u>0,"floating sign");sum+=2*(B*v)**2;mac+=2*u*u;if(i===0&&j===B-1)first=B*B*v;
   }return {B,scaledFixedDwellHS:Math.sqrt(sum),macroscopicDwellHS:Math.sqrt(mac),cornerScaledKernel:first};
 }
 return {counts,rows:[16,32,64,128,256].map(diagnostic),notes:"Exact rational matrix arithmetic and positive LDL pivots; Hilbert-Schmidt norm diagnostics floating. Fixed dwell 1 and macroscopic dwell B are distinct scalings."}
})(),null,2));
