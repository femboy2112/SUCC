// Run: node rank_probe.js. Exact nested prime bank and rational factorial checks.
function rankProbe(){
const ok=(x,m)=>{if(!x)throw Error(m)},mod=(a,b)=>((a%b)+b)%b,abs=a=>a<0n?-a:a;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
const lcm=(a,b)=>a/gcd(a,b)*b;
function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b>0n,"den");const g=gcd(a,b);return[a/g,b/g]}
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=a=>sub(a,R(floor(a)));
function pow(a,e,m){let z=1n;a=mod(a,m);while(e){if(e&1n)z=z*a%m;a=a*a%m;e>>=1n}return z%m}
function order(p){let x=16n%p,k=1n;while(x!==1n){x=x*16n%p;k++;ok(k<p,"order")}return k}
function vp(a,p,K){let n=0;while(n<K&&a%p===0n){a/=p;n++}return n}
function bin(t,j){let x=1n;for(let i=1;i<=j;i++)x=x*(BigInt(t)-BigInt(i-1))/BigInt(i);return x}
const W=[4n,0n,0n,-2n,-1n,-1n,0n,0n],C=16n**16n-1n,bank=[5n,13n,17n,37n,73n,101n,109n,113n];
const cases=[];let exact=0,leading=0,deleted=0,factorialCases=0;
for(const B of [10n**120n+321n,10n**240n+987n])for(const m of [3,4,6,8]){
const ps=bank.slice(0,m),k=m+1,num=2*k+1,den=2*k*(k+1),M=ps.reduce((z,p)=>lcm(z,order(p)),4n),power=B**BigInt(num),as=[];
let step=M,fact=1n;for(let i=1;i<=k;i++)fact*=BigInt(i);
for(const p of ps){
let K=0,Q=1n;while(Q*p<=8n*B){Q*=p;K++}
let s=0,V=1n,P=p**BigInt(den);while(V*P<=power){V*=P;s++}
const t=(Q+7n)/8n,w=W[Number((Q-1n)%8n)],nu=vp(C,p,K),r=K-nu,v=vp(pow(16n,M,Q)-1n,p,K);
ok(t<=B&&w!==0n,"actual address");
if(s>=v)step*=p**BigInt(s-v);
as.push({p,K,Q,t,w,nu,r,s,v,D:p**BigInt(r),valid:s>=v&&k*s<r&&r<=(k+1)*s});
}
const n0=B+mod(-B,4n),row={Bdigits:B.toString().length,m,k,depths:as.map(a=>({p:String(a.p),r:a.r,s:a.s,valid:a.valid})),applicable:as.every(a=>a.valid)&&n0+BigInt(k+2)*step<2n*B};
if(!row.applicable){cases.push(row);continue}
const rv=(a,n)=>mod(a.w*C*pow(16n,n-a.t,a.Q),a.Q)/a.p**BigInt(a.nu);
for(const a of as){a.g=pow(16n,step,a.D);a.u=rv(a,n0);ok(vp(a.g-1n,a.p,a.r)===a.s&&gcd(a.u,a.D)===1n,"stride")}
for(const hs of [as.map(()=>1n),as.map((a,i)=>i%2===0?a.p:-2n)]){
let lc=R(0);for(let i=0;i<m;i++){const a=as[i];lc=add(lc,R(hs[i]*a.u*(a.g-1n)**BigInt(k),fact*a.D))}
for(let i=0;i<m;i++){
const a=as[i],loss=vp(hs[i],a.p,a.r),vf=vp(fact,a.p,k);
ok(vp(lc[1],a.p,a.r+k)===a.r-k*a.s-loss+vf,"exact leading p-adic denominator including factorial");leading++;
if(vf>0)factorialCases++;
}
for(let j=0;j<=k+2;j++){
let actual=R(0),poly=R(0),trunc=R(0);
for(let i=0;i<m;i++){
const a=as[i];let z=0n,zz=0n;
for(let l=0;l<=k;l++){const v=a.u*bin(j,l)*pow(a.g-1n,BigInt(l),a.D);z+=v;if(l<k)zz+=v}
ok(mod(z,a.D)===rv(a,n0+step*BigInt(j)),"atom binomial exact");exact++;
actual=add(actual,R(hs[i]*rv(a,n0+step*BigInt(j)),a.D));
poly=add(poly,R(hs[i]*mod(z,a.D),a.D));trunc=add(trunc,R(hs[i]*mod(zz,a.D),a.D));
}
ok(eq(frac(actual),frac(poly)),"joint exact");
if(j===k){ok(!eq(frac(actual),frac(trunc)),"top degree deletion rejected");deleted++}
}
}
row.strideDigits=step.toString().length;cases.push(row);
}
return{cases,exact,leading,deleted,factorialCases}
}
console.log(JSON.stringify(rankProbe(),null,2));
