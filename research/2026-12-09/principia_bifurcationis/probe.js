"use strict";
function runProbe(){
const ok=(v,m)=>{if(!v)throw Error(m)};
const mod=(x,m)=>(x%m+m)%m;
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
const rat=(a,b=1n)=>{if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
const add=(x,y)=>rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const sub=(x,y)=>add(x,[-y[0],y[1]]),mul=(x,y)=>rat(x[0]*y[0],x[1]*y[1]);
const le=(x,y)=>x[0]*y[1]<=y[0]*x[1],eq=(x,y)=>le(x,y)&&le(y,x);
const frac=x=>rat(mod(x[0],x[1]),x[1]),floor=x=>(x[0]-mod(x[0],x[1]))/x[1];
const circ=x=>{let z=frac(x);return le(z,[1n,2n])?z:sub([1n,1n],z)};
const pow=(a,n,m)=>{let x=1n%m;a=mod(a,m);while(n){if(n&1n)x=x*a%m;a=a*a%m;n>>=1n}return x};
const inv=(a,m)=>{if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"inverse");return mod(x,m)};
const b=16n,lanes=[7n,4n,3n,2n],coef=[4n,-2n,-1n,-1n];
const forcing=n=>lanes.reduce((s,a,i)=>add(s,rat(coef[i],8n*n-a)),[0n,1n]);
const formula=n=>rat(120n*n*n-89n*n+16n,(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n));
const tail=n=>rat(47n,225n*(n+1n)**2n);
function birth(D){for(let n=1n;n<=D;n++)if(lanes.some(a=>(8n*n-a)%D===0n))return n;throw Error("birth")}
const U=[[0n,1n]],circle=[[0n,1n]];
const counts={source_steps:0,births:0,terminal_units:0,crt:0,phase_error:0,polynomial:0,gauge_squares:0,root_censuses:0,root_values:0,linearizations:0,katai_exact:0,oscillator_numeric:0};
function upto(T){while(U.length<=Number(T)){let n=BigInt(U.length),r=forcing(n);ok(eq(r,formula(n)),"source formula");U.push(add(mul([b,1n],U.at(-1)),r));circle.push(frac(add(mul([b,1n],circle.at(-1)),formula(n))));ok(eq(frac(U.at(-1)),circle.at(-1)),"circle");counts.source_steps++}}
const approx=x=>{let z=frac(x);return Number((z[0]<<53n)/z[1])/2**53};
const samples=[];
for(const [p0,q0,l0] of [[2,3,7],[3,5,7],[2,3,11]])for(const N0 of [1,2,4,8]){
let p=BigInt(p0),q=BigInt(q0),l=BigInt(l0),N=BigInt(N0),D=1n,k=0;while(D<8n*q*N){D*=l;k++}
let T=birth(D);counts.births++;ok(T>=q*N&&T<=(D+1n)/2n&&D<8n*l*q*N,"window");
upto(T);let [A,L]=U[Number(T)],E=L/D;ok(L%D===0n&&E%l!==0n&&A%l!==0n,"terminal unit");counts.terminal_units++;
let c=mod(A*inv(E,D),D),z=floor(sub([A,L],rat(c,D))),f=sub(sub([A,L],[z,1n]),rat(c,D));
ok(le([0n,1n],f)&&!le([1n,1n],f),"omitted fraction");
function split(m){let t=T-m,bt=b**t;let P=rat(mod(c*inv(bt,D),D),D),F=rat(mod(z+c*inv(D,bt),bt),bt);
ok(eq(frac(add(P,F)),frac(mul(add([z,1n],rat(c,D)),rat(1n,bt)))),"CRT");counts.crt++;
ok(le(circ(sub(circle[Number(m)],add(P,F))),add(tail(m),mul(add(f,tail(T)),rat(1n,bt)))),"phase error");counts.phase_error++;return P}
let ar=0,ai=0,pr=0,pi=0;
for(let n=1n;n<=N;n++){let x=frac(sub(split(p*n),split(q*n))),expected=rat(mod(c*inv(pow(b,T,D),D)*(pow(b,p*n,D)-pow(b,q*n,D)),D),D);
ok(eq(x,expected),"poly");counts.polynomial++;
let v=2*Math.PI*approx(sub(circle[Number(p*n)],circle[Number(q*n)])),w=2*Math.PI*approx(x);ar+=Math.cos(v);ai+=Math.sin(v);pr+=Math.cos(w);pi+=Math.sin(w);
if(p*(n+1n)<=T){let g=(a,b)=>sub(circle[Number(a)],circle[Number(b)]);ok(eq(frac(add(g(n+1n,n),g(p*(n+1n),n+1n))),frac(add(g(p*n,n),g(p*(n+1n),p*n)))),"flat");counts.gauge_squares++}
}
if(N0===8)samples.push({p:p0,q:q0,ell:l0,N:N0,T:Number(T),k,raw_abs:Math.hypot(ar,ai)/N0,primary_abs:Math.hypot(pr,pi)/N0});
}
let maxRootRatio=0;
for(const [p,q,l] of [[2n,3n,7n],[3n,5n,7n],[2n,3n,11n]])for(let d=1;d<=3;d++){
let M=l**BigInt(d),bound=2n*q*l**BigInt(Math.floor(d/2));
for(const a of [1n,l-1n]){let census=new Map();for(let x=1n;x<M;x++)if(x%l){let c=mod(-a*(p*pow(x,p,M)-q*pow(x,q,M)),M);census.set(c,(census.get(c)||0)+1);counts.root_values++}
let max=Math.max(...census.values());ok(BigInt(max)<=bound,"root");counts.root_censuses++;maxRootRatio=Math.max(maxRootRatio,max/Number(bound))}
}
for(const [p,q,l] of [[2n,3n,7n],[3n,5n,7n]])for(let k=2;k<=3;k++){let M=l**BigInt(k),s=Math.ceil(k/2),d=Math.floor(k/2),H=l**BigInt(s),J=l**BigInt(d);for(let y=1n;y<H;y++)if(y%l)for(let z=0n;z<J;z++){let x=y+H*z,F=t=>mod(pow(t,p,M)-pow(t,q,M),M),der=p*pow(y,p-1n,M)-q*pow(y,q-1n,M);ok(F(x)===mod(F(y)+H*z*der,M),"Taylor");counts.linearizations++}}
for(let N=1;N<=48;N++)for(const primes of [[2,3],[3,5,7],[2,3,5,7,11]]){
let A=Array.from({length:N},(_,i)=>((i*i+3*i+Math.floor(i/3))%5<2?1:-1)),O=A.map((_,i)=>primes.filter(p=>(i+1)%p===0).length),T=A.reduce((s,a,i)=>s+a*O[i],0),K=Math.floor(N/primes[0]),v=Array.from({length:K},(_,i)=>primes.reduce((s,p)=>s+(p*(i+1)<=N?A[p*(i+1)-1]:0),0));
ok(T===v.reduce((s,t)=>s+t,0),"Katai clock");let gram=primes.reduce((s,p)=>s+Math.floor(N/p),0);for(let i=0;i<primes.length;i++)for(let j=i+1;j<primes.length;j++)for(let n=1;n<=Math.floor(N/primes[j]);n++)gram+=2*A[primes[i]*n-1]*A[primes[j]*n-1];ok(gram===v.reduce((s,x)=>s+x*x,0)&&T*T<=K*gram,"Katai Gram");counts.katai_exact++;
}
let oscillatorMax=0;for(let i=0;i<100;i++){let t=i/100,w1=Math.sqrt(1+t),w2=Math.sqrt(1-t),E=.5*Math.log(w1/w2),gamma=2*Math.sqrt(w1*w2)/(w1+w2),shift=(w1+w2)/2-1;let error=Math.max(Math.abs(gamma-1/Math.cosh(E)),Math.abs(shift-(1/Math.sqrt(2-gamma*gamma)-1)));ok(error<1e-12,"oscillator");oscillatorMax=Math.max(oscillatorMax,error);counts.oscillator_numeric++}
return {scope:"Exact rational arithmetic; sample complex means and oscillator checks floating only.",counts,maxRootRatio,oscillatorMax,samples}
}
console.log(JSON.stringify(runProbe(),null,2));
