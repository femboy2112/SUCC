// Run: node moments_probe.js. Exact integer moments and opposed Green measure truncations.
function probe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=a=>a<0n?-a:a;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),neg=a=>[-a[0],a[1]],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const sum=a=>a.reduce(add,R(0)),W=[4n,-2n,-1n,-1n],d=[1,4,5,6],c=[7,4,3,2];
 function r(n){return sum(W.map((w,i)=>R(w,8*n-c[i])))}
 function fact(k){let x=1n;for(let i=1;i<=k;i++)x*=BigInt(i);return x}
 function bin(n,k){if(k<0)return 0n;let x=1n;for(let j=1;j<=k;j++)x=x*BigInt(n-j+1)/BigInt(j);return x}
 function Srow(m,k){let a=Array(k+1).fill(0n);a[0]=1n;for(let i=1;i<=m;i++){let b=Array(k+1).fill(0n);for(let j=1;j<=Math.min(i,k);j++)b[j]=BigInt(j)*a[j]+a[j-1];a=b}return a}
 const M=12;let g=[];for(let j=0;j<=M;j++)g.push(2n*(g[j-1]||0n)+2n*(g[j-3]||0n)+(g[j-4]||0n)-(j===1||j===2?1n:0n));
 const U=[R(0)];for(let n=1;n<=48;n++)U.push(add(mul(R(16),U.at(-1)),r(n)));
 const S=[R(1,15)];for(let j=1;j<=M;j++)S.push(mul(R(1,15),add(R(1),sum(Array.from({length:j},(_,k)=>mul(R(bin(j,k)),S[k]))))));
 let moments=0,binomialChecks=0,reciprocal=0,odd=0,period=0,poly=0;
 const rows=[];
 for(const n of [0,1,7,19,48]){
  const b=Array.from({length:M+1},(_,k)=>g.slice(0,k+1).reduce((s,v,i)=>s+v*bin(8*n,k-i),0n));
  let mvals=[];
  for(let m=0;m<=M;m++){
   let st=Srow(m,m),v=b.slice(0,m+1).reduce((s,c,j)=>s+c*fact(j)*st[j],0n);
   const real=sum(W.map((w,i)=>sum(Array.from({length:m+1},(_,k)=>mul(R(w*bin(m,k)*8n**BigInt(k)*BigInt(8*n-c[i])**BigInt(m-k)),S[k])))));
   ok(eq(real,R(v)),"real weighted moment equals integer jet");moments++;
   if(m){ok(v%2n!==0n,"odd negative endpoint moments");odd++}
   for(const L of [4,8,16]){
     let z=0n;for(let j=0;j<L;j++)for(let i=0;i<4;i++)z-=16n**BigInt(j)*W[i]*BigInt(8*(n-j)-c[i])**BigInt(m);
     ok((z-v)%(16n**BigInt(L))===0n,"backward binary moment");moments++;
   }
   mvals.push(String(v));
  }
  for(let k=0;k<=M;k++)for(const L of [4,8,16]){
    let z=0n;for(let j=0;j<L;j++)for(let i=0;i<4;i++)z-=16n**BigInt(j)*W[i]*bin(8*(n-j)-c[i],k);
    ok((z-b[k])%(16n**BigInt(L))===0n,"backward Mahler/binomial moment");binomialChecks++;
  }
  for(const L of [4,8,16,32]){
   let z=R(0);for(let j=0;j<L;j++)z=add(z,mul(R(-(16n**BigInt(j))),r(n-j)));
   const e=add(z,U[n]);ok(e[1]%2n===1n&&e[0]%(16n**BigInt(L))===0n,"binary inverse moment matches original state");reciprocal++;
  }
  rows.push({n,firstMoments:mvals.slice(0,5)});
 }
 // Exact periodicity modulo p^k from the truncated Stirling expansion.
 for(const p of [2,3,5,7])for(let k=1;k<=3;k++){
   const P=BigInt(p)**BigInt(k),phi=(p-1)*p**(k-1);
   let J=1,fac=1n;while(fac%P!==0n){J++;fac*=BigInt(J)}
   let cg=[];for(let j=0;j<J;j++)cg.push((2n*(cg[j-1]||0n)+2n*(cg[j-3]||0n)+(cg[j-4]||0n)-(j===1||j===2?1n:0n))%P);
   function f(m){let z=0n;for(let j=0;j<J;j++){let w=0n;for(let i=0;i<=j;i++)w+=(-1n)**BigInt(j-i)*bin(j,i)*BigInt(i)**BigInt(m);z+=cg[j]*w}return(z%P+P)%P}
   for(let m=k;m<=k+7;m++){ok(f(m)===f(m+phi),"negative moment modular periodicity");period++}
 }
 // The rational denominator after setting y=1+T: exact product identity.
 for(const y of [0n,1n,2n,3n,5n,16n]){
  const P=4n-2n*y**3n-y**4n-y**5n;
  ok(P*(2n-y*y)*(y*y-2n*y+2n)===(1n-y)*(16n-y**8n),"cancelled source rational kernel");poly++;
 }
 return {moments,binomialChecks,reciprocal,odd,period,poly,rows,coefficients:g.map(String)};
}
console.log(JSON.stringify(probe(),null,2));
