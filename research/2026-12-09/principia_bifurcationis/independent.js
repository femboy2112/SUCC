"use strict";
function independent(){
const ok=(x,m)=>{if(!x)throw Error(m)};
const mod=(a,m)=>(a%m+m)%m;
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a<0n?-a:a};
function pow(a,n,m){let v=1n%m;a=mod(a,m);for(;n;n>>=1n,a=a*a%m)if(n&1n)v=v*a%m;return v}
function inv(a,m){if(m===1n)return 0n;let u=m,v=mod(a,m),x=0n,y=1n;while(v){let k=u/v;[u,v]=[v,u-k*v];[x,y]=[y,x-k*y]}ok(u===1n,"inverse");return mod(x,m)}
function src(n){let a=120n*n*n-89n*n+16n,d=(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n),g=gcd(a,d);return[a/g,d/g]}
function val(m,l){let k=0;while(m%l===0n){m/=l;k++}return k}
function order(l){let a=16n%l,t=1n;while(a!==1n){a=a*16n%l;t++}return t}
function phase(A,D){return Number((mod(A,D)<<52n)/D)/2**52}
function mean(xs){let c=0,s=0;for(let x of xs){c+=Math.cos(2*Math.PI*x);s+=Math.sin(2*Math.PI*x)}return Math.hypot(c,s)/xs.length}
const lanes=[7n,4n,3n,2n];
let counts={source_steps:0,births:0,terminal_units:0,matched_principal_ports:0,lock_distance:0,primary_pairs:0,actual_forward_updates:0,piece_periodic_keys:0},cases=[];
for(let [p,q,l,N] of [[2n,3n,7n,8n],[3n,5n,7n,8n],[2n,3n,11n,8n],[2n,3n,7n,32n],[3n,5n,7n,32n]]){
let D=1n,k=0;while(D<8n*q*N){D*=l;k++}
let T=lanes.map(a=>mod(a*inv(8n,D),D)||D).reduce((a,b)=>a<b?a:b);
ok(T>=q*N&&T<=(D+1n)/2n,"birth window");counts.births++;
let rs=[],L=1n;
for(let n=1n;n<=T;n++){let r=src(n);rs.push(r);L=L/gcd(L,r[1])*r[1]}
let A=[0n];for(let [a,d] of rs){A.push(16n*A.at(-1)+a*(L/d));counts.source_steps++}
let term=A.at(-1),E=L/D;ok(L%D===0n&&E%l!==0n&&term%l!==0n,"terminal");counts.terminal_units++;
let z=term/L,raw=[],lock=[],primary=[],maxLock=0;
for(let n=1n;n<=N;n++){
let pair=[];
for(let j of [p*n,q*n]){
let v=A[Number(j)],bt=16n**(T-j),den=L*bt,num=v*bt-z*L;
let c=mod(v*inv(E,D),D),cc=mod(num*inv(E*bt,D),D);
ok(c===cc,"all same primary digits");counts.matched_principal_ports++;
let d=mod(num,den);if(2n*d>den)d=den-d;
// distance <= 47/[225(j+1)^2]+2/16^(T-j); use tail(T)<1.
let tden=225n*(j+1n)**2n;
ok(d*tden*bt<=den*(47n*bt+2n*tden),"lock bound");counts.lock_distance++;
maxLock=Math.max(maxLock,Math.min(phase(num,den),1-phase(num,den)));
pair.push({a:v,l:num,ld:den,P:mod(term*inv(E,D)*inv(bt,D),D)})
}
let [x,y]=pair;let pp=mod(x.P-y.P,D),a=mod(term*inv(E,D)*inv(pow(16n,T,D),D),D);
ok(pp===mod(a*(pow(16n,p*n,D)-pow(16n,q*n,D)),D),"primary");counts.primary_pairs++;
raw.push(phase(x.a-y.a,L));lock.push(phase(x.l*y.ld-y.l*x.ld,x.ld*y.ld));primary.push(phase(pp,D))
}
let banks=[7n,11n].map(lam=>{let K=val(L,lam),m=lam**BigInt(Math.min(1,K)),Q=lam**BigInt(K),E=L/Q;return {lam,K,m,Q,E,period:order(m===1n?7n:m)}}).filter(b=>b.m>1n);
let R=banks.reduce((a,b)=>a*b.period/gcd(a,b.period),1n),breaks=new Set([1]);
let tables=banks.map(({lam,K,m,Q,E})=>{
let v=[],u=[],iE=inv(E,m);
for(let j=0n;j<=T;j++){
v.push(mod(A[Number(j)]*iE,m));u.push(mod(v.at(-1)*inv(pow(16n,j,m),m),m));
if(j>0n){let mark=lanes.some(a=>(8n*j-a)%lam**BigInt(K)===0n);
if(!mark)ok(u.at(-1)===u.at(-2),"unexpected source update");counts.actual_forward_updates++;
if(mark)for(let r of [p,q]){let n=(j+r-1n)/r;if(n>=1n&&n<=N)breaks.add(Number(n))}
}
}return v});
let labels=new Map(),piece=0;
for(let n=1n;n<=N;n++){if(breaks.has(Number(n)))piece++;let vals=tables.flatMap(v=>[v[Number(p*n)].toString(),v[Number(q*n)].toString()]).join(","),key=piece+":"+mod(n,R);if(labels.has(key)){ok(labels.get(key)===vals,"periodic piece");counts.piece_periodic_keys++}else labels.set(key,vals)}
cases.push({p:Number(p),q:Number(q),ell:Number(l),N:Number(N),T:Number(T),k,raw_abs:mean(raw),primary_abs:mean(primary),lock_abs:mean(lock),maxLock,period:Number(R),pieces:piece});
}
return {scope:"Independent fixed-common-denominator replay; exact integer assertions, floating complex phase means only.",counts,cases}
}
console.log(JSON.stringify(independent(),null,2));
