// Run: node composition_probe.js
function compositionProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){let z=a%b;a=b;b=z}return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ok(b>0n,"den");const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const pw=n=>16n**BigInt(n),scale=(a,n)=>mul(a,R(pw(n))),W=[4n,0n,0n,-2n,-1n,-1n,0n,0n];
 function r(n){return W.reduce((a,w,j)=>add(a,R(w,8*(n-1)+j+1)),R(0))}
 const U=[R(0)],F=[R(0)];for(let n=1;n<=52;n++){F.push(r(n));U.push(add(scale(U[n-1],1),F[n]));}
 const D=(m,n)=>sub(add(scale(U[n],m),U[m]),U[m+n]),C=(m,n)=>div(D(m,n),R(pw(m)));
 let composition=0,mixed=0,cocycle=0,wrongReset=0,commutator=0;
 for(let m=0;m<=24;m++)for(let n=0;n<=24;n++){
   let sum=R(0);for(let j=1;j<=m;j++)sum=add(sum,div(sub(F[j],F[n+j]),R(pw(j))));
   ok(eq(sum,C(m,n)),"exact Green composition");composition++;
   if(m&&n){ok(C(m,n)[0]>0n,"positive reset-clock discrepancy");wrongReset++}
   const delta=sub(sub(C(m+1,n+1),C(m+1,n)),sub(C(m,n+1),C(m,n)));
   const g=sub(F[m+n+1],F[m+n+2]);
   ok(eq(scale(delta,m+1),g)&&g[0]>0n,"positive Hankel mixed difference");mixed++;
   if(m&&n&&m!==n){
     const t=sub(D(m,n),D(n,m));
     const expected=sub(mul(R(pw(m)-1n),U[n]),mul(R(pw(n)-1n),U[m]));
     ok(eq(t,expected)&&(t[0]>0n)===(m>n),"signed reset order");commutator++;
   }
 }
 for(let l=0;l<=8;l++)for(let m=0;m<=8;m++)for(let n=0;n<=8;n++){
   ok(eq(add(D(l,m+n),scale(D(m,n),l)),add(D(l+m,n),D(l,m))),"affine associativity");cocycle++;
 }
 // exact Schur complements: positive pivots certify finite Gram positivity.
 let H=Array.from({length:12},(_,i)=>Array.from({length:12},(_,j)=>sub(F[i+j+1],F[i+j+2]))),pivots=[];
 for(let k=0;k<12;k++){
   const p=H[k][k];ok(p[0]>0n,"positive Gram pivot");pivots.push({dimension:k+1,numeratorBits:p[0].toString(2).length,denominatorBits:p[1].toString(2).length});
   for(let i=k+1;i<12;i++)for(let j=k+1;j<12;j++)H[i][j]=sub(H[i][j],div(mul(H[i][k],H[k][j]),p));
 }
 return{composition,mixed,cocycle,wrongReset,commutator,pivots}
}
console.log(JSON.stringify(compositionProbe(),null,2));
