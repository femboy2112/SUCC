// Run: node probe.js. Exact finite arithmetic; logarithmic jets stored as prime exponents.
function probe(){
const ok=(a,s)=>{if(!a)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"den");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]}
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],fmt=a=>a.map(String).join("/");
const sum=a=>a.reduce(add,R(0)),pow=(a,j)=>R(a[0]**BigInt(j),a[1]**BigInt(j));
function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,m)}
function vp(a,p){let k=0;while(a%p===0n){a/=p;k++}return k}
function fac(a){let o=[];for(let p=2;p*p<=a;p++)if(a%p===0){let e=0;while(a%p===0){a/=p;e++}o.push([p,e])}if(a>1)o.push([a,1]);return o}
function primary(x,p){let q=BigInt(p)**BigInt(vp(x[1],BigInt(p)));return q===1n?R(0):R(mod(x[0]*inv(x[1]/q,q),q),q)}
function fact(n){let a=1n;for(let j=1;j<=n;j++)a*=BigInt(j);return a}
function bin(n,k){return k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k))}
function pmul(a,b){let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c}
function peval(a,x){return a.reduceRight((s,c)=>s*x+c,0n)}
const W=[4n,-2n,-1n,-1n],C=[7,4,3,2],B=16n;
function force(n,m){return sum(W.map((w,i)=>R(w*BigInt(8*n-C[i])**BigInt(m))))}
function r(n){return sum(W.map((w,i)=>R(w,8*n-C[i])))}
function rows(n){let z=[];for(let t=1;t<=n;t++)for(let i=0;i<4;i++){let a=8*t-C[i];z.push({a,w:W[i]*B**BigInt(n-t),f:fac(a)})}return z}
function jet(rows,p,m){let z=0n;for(let a of rows){let e=a.f.find(x=>x[0]===p)?.[1]||0;if(e)z+=a.w*BigInt(e)*BigInt(a.a)**BigInt(m)}return z}
let U=R(0),zero=0n,minus=0n,states=[R(0)],js=[new Map()],evalChecks=0,jetCarry=0,fresh=0,lag=0;
for(let n=1;n<=48;n++){
 U=add(mul(R(B),U),r(n));states.push(U);
 zero=B*zero+force(n,0)[0];minus=B*minus+force(n,1)[0];
 ok(zero===0n&&minus===1n-B**BigInt(n),"exact evaluated locks");evalChecks+=2;
 let t=new Map([...js.at(-1)].map(([p,v])=>[p,B*v]));for(let i=0;i<4;i++){let a=8*n-C[i];for(let [p,e]of fac(a))t.set(p,(t.get(p)||0n)+W[i]*BigInt(a*e))}
 const all=rows(n);for(let p of t.keys()){ok(t.get(p)===jet(all,p,1),"logarithmic prime jet recurrence");jetCarry++}
 for(let a of all)if(a.a>4*n&&a.f.length===1&&a.f[0][1]===1){const p=BigInt(a.a),j=t.get(a.a);ok(j%p===0n&&j/p===a.w&&eq(primary(U,a.a),R(mod(j/p,p),p)),"fresh -1 jet to CRT");fresh++}
 js.push(t);
}
for(let n of [7,16,31])for(let l=n+1;l<=Math.min(n+10,48);l++)for(let a of rows(l))if(a.a>Math.max(4*l,8*n)&&a.f.length===1&&a.f[0][1]===1){let p=BigInt(a.a),j=(js[l].get(a.a)||0n)-(js[n].get(a.a)||0n);ok(eq(primary(sub(states[l],states[n]),a.a),R(mod(j/p,p),p)),"new prime lag jet");lag++}
let recovered=0,primaryChecks=0,momentChecks=0,maxRank=0;
for(let n of [1,2,7,16,31,48]){
 const a=rows(n),ps=[...new Set(a.flatMap(r=>r.f.map(f=>f[0])))];
 for(let p of ps){
 const v=a.filter(a=>a.f.some(f=>f[0]===p)),d=v.length;maxRank=Math.max(maxRank,d);
 let poly=[1n];for(let x of v)poly=pmul(poly,[-BigInt(x.a),1n]);
 const moments=Array.from({length:d},(_,k)=>jet(a,p,k));let pp=R(0);
 for(let x of v){
   let xx=BigInt(x.a),q=Array(d).fill(0n);q[d-1]=poly[d];for(let k=d-2;k>=0;k--)q[k]=poly[k+1]+xx*q[k+1];ok(poly[0]+xx*q[0]===0n,"synthetic division");
   const den=peval(q,xx)*BigInt(x.f.find(f=>f[0]===p)[1]),num=q.reduce((s,c,k)=>s+c*moments[k],0n);ok(num===den*x.w,"Vandermonde reconstruction");recovered++;
   pp=add(pp,R(num,den*xx));
 }
 ok(eq(primary(pp,p),primary(states[n],p)),"original primary recovered");primaryChecks++;momentChecks+=d;
 }
}
// Bernoulli numbers via triangular binomial recursion and Hurwitz polynomial.
const bern=[R(1)];for(let n=1;n<=10;n++)bern.push(mul(R(-1,n+1),sum(Array.from({length:n},(_,k)=>mul(R(bin(n+1,k)),bern[k])))));
function BP(n,x){return sum(Array.from({length:n+1},(_,k)=>mul(mul(R(bin(n,k)),bern[k]),pow(x,n-k))))}
function hz(m,a){return mul(R(-1,m+1),BP(m+1,a))}
function M(j){return W.reduce((s,w,i)=>s+w*BigInt(C[i])**BigInt(j),0n)}
let continuations=0,weighted=0,polyChecks=0;const special=[];
for(let m=0;m<=8;m++){
 const kappa=R((-1n)**BigInt(m)*M(m+1),8*(m+1));
 let val=kappa;
 for(let j=1;j<=m;j++){let c=R((-1n)**BigInt(j)*bin(m,j)*M(j)*8n**BigInt(m-j));val=add(val,mul(c,hz(m-j,R(1))))}
 const other=sum(W.map((w,i)=>mul(R(w*8n**BigInt(m)),hz(m,R(8-C[i],8)))));
 ok(eq(val,other),"all-order negative special value via independent Hurwitz formula");continuations++;
 // sum n^d q^n using Eulerian recurrence from q/(1-q), q=1/16.
 // Polynomial in n of forcing at -m; S_d=sum n^d/16^n computed by shifted binomial recurrence.
 let S=[R(1,15)];for(let d=1;d<=m;d++)S.push(mul(R(1,15),add(R(1),sum(Array.from({length:d},(_,k)=>mul(R(bin(d,k)),S[k]))))));
 let coef=Array(m+1).fill(0n);for(let j=1;j<=m;j++)coef[m-j]=(-1n)**BigInt(j)*bin(m,j)*M(j)*8n**BigInt(m-j);
 for(let n=1;n<=8;n++){ok(eq(force(n,m),R(peval(coef,BigInt(n)))),"negative forcing polynomial");polyChecks++}
 const x=sum(coef.map((c,k)=>mul(R(c),S[k])));if(m===0)ok(eq(x,R(0)),"zero endpoint");if(m===1)ok(eq(x,R(-1)),"minus one endpoint");if(m===2)ok(eq(x,R(-7)),"minus two endpoint");weighted++;
 special.push({m,unweighted:fmt(val),missingGrade:fmt(kappa),weightedEndpoint:fmt(x)});
}
let mutations=0;for(let k=0;k<=6;k++){
 let a=[-1n,1n];for(let i=0;i<=k;i++)a=pmul(a,[-5n,1n]);ok(peval(a,1n)===0n,"zero exponent preserved");
 let z=a.slice();for(let i=0;i<=k;i++){ok(peval(z,5n)===0n,"minus-one jet vanishes");z=z.slice(1).map((c,j)=>c*BigInt(j+1));mutations++}
 ok(peval(z,5n)!==0n&&a.reduce((s,c,i)=>s+c*5n**BigInt(a.length-1-i),0n)!==0n,"first missing jet and changed original endpoint");mutations++;
 for(let i=0;i<a.length;i++)ok([1,5].includes(Number(5n**BigInt(i)%8n)),"active source address support");
}
return {evalChecks,jetCarry,fresh,lag,recovered,primaryChecks,momentChecks,maxRank,continuations,weighted,polyChecks,mutations,special};
}
console.log(JSON.stringify(probe(),null,2));
