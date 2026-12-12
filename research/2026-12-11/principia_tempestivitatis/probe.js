/* Exact finite controls. Run: node probe.js */
const run = function run(){
let checks=0;const assert=(v,m)=>{if(!v)throw Error(m);checks++};
let games=0,forced=0;
const maps=Array.from({length:81},(_,i)=>Array.from({length:4},()=>{let a=1+i%3;i=Math.floor(i/3);return a}));
function pre(a,s){let out=0;for(let v=0;v<2;v++)if((a[2*v]&s)===a[2*v]||(a[2*v+1]&s)===a[2*v+1])out|=1<<v;return out}
function propagate(mask,a,policy,offset){let out=0;for(let v=0;v<2;v++)if(mask>>v&1)out|=a[2*v+(policy>>(offset+v)&1)];return out}
for(let a of maps)for(let b of maps)for(let term=0;term<4;term++){
let k1=pre(b,term),k0=pre(a,k1);games++;
for(let v=0;v<2;v++){
let success=false,waitSuccess=false;
for(let policy=0;policy<16;policy++){
let end=propagate(propagate(1<<v,a,policy,0),b,policy,2);
if((end&term)===end){success=true;if(!(policy>>v&1))waitSuccess=true}
}
assert(success===!!(k0>>v&1),"backward viability");
assert(waitSuccess===((a[2*v]&k1)===a[2*v]),"waiting certificate");
if(success&&!waitSuccess){forced++;assert((a[2*v+1]&k1)===a[2*v+1],"forced intervention")}
}
}
let cuts=0;
for(let N=2;N<=48;N++)for(let p=1;p<=52;p++)for(let r=1;r<N;r++){
let lo=new Set(Array.from({length:r},(_,i)=>i%p)),hi=new Set(Array.from({length:N-r},(_,i)=>(r+i)%p));
let overlap=[...lo].some(a=>hi.has(a));
assert(overlap===(p<N),"threshold alias");cuts++;
}
function step(x){let y=3n*x+1n,a=0;while(y%2n===0n){a++;y/=2n}return [a,y]}
const pow=(a,k)=>a**BigInt(k);
const hit=(n,K,lambda)=>pow(5n,n)*pow(3n,K)>=BigInt(lambda)*pow(3n,n)*pow(4n,K);
function triggered(x,depth,cap,lambda){let K=0;for(let n=1;n<=depth;n++){let [a,y]=step(x);K+=a;x=y;if(K>cap)return false;if(hit(n,K,lambda))return true}return false}
function wordMass(depth,cap,lambda){
let total=0n,leaves=0;
function go(n,K){if(n===depth)return;for(let a=1;K+a<=cap;a++){let J=K+a;if(hit(n+1,J,lambda)){total+=pow(2n,cap-J);leaves++}else go(n+1,J)}}
go(0,0);return [total,leaves]}
let stopping=[];
for(let cap of [6,8,10,12,14])for(let depth of [4,8,12])for(let lambda of [2,3]){
let [mass,leaves]=wordMass(depth,cap,lambda),M=2**cap,count=0;
for(let j=0;j<M;j++)if(triggered(BigInt(2*j+1),depth,cap,lambda))count++;
assert(mass===BigInt(count),"cylinder first-hit mass");
assert(BigInt(lambda)*mass<=BigInt(M),"Ville bound");
for(let [start,N] of [[0,17],[13,59],[37,257],[M-5,117],[3*M+23,233]]) {
let c=0;for(let j=start;j<start+N;j++)if(triggered(BigInt(2*j+1),depth,cap,lambda))c++;
assert(BigInt(c*lambda)<=BigInt(N+M),"uniform interval transfer");
}
stopping.push({cap,depth,lambda,firstHitLeaves:leaves,markedResidues:count})
}
let surv=[];
assert(pow(10n,4)<128n*pow(3n,4),"small-seed slope");
assert(pow(100n,5)<256n*pow(33n,5),"large-seed slope");
for(let h=1;h<=4;h++){
let m=5*h,n=0,non=0;
for(let x=33n;x<20033n;x+=2n){n++;let y=x,K=0,descent=false;for(let i=0;i<m;i++){let [a,z]=step(y);K+=a;y=z;if(y<x){descent=true;break}}
if(!descent){non++;assert(K<=8*h,"survival surplus cap");assert(pow(5n,m)*pow(3n,K)*pow(65536n,h)>=pow(3n,m)*pow(4n,K)*pow(84375n,h),"survival alarm growth")}}
assert(BigInt(non)*pow(84375n,h)<=BigInt(n+2**(8*h))*pow(65536n,h),"finite interval bound");
surv.push({h,steps:m,seeds:n,nonDescenders:non})
}
let falseAlarm=null;
for(let x=3n;x<1000n&&!falseAlarm;x+=2n){
let y=x,K=0;
for(let n=1;n<100;n++){let [a,z]=step(y);K+=a;y=z;if(y<x)break;if(hit(n,K,2)){let tail=y,steps=0;while(tail!==1n&&steps<1000){tail=step(tail)[1];steps++}
if(tail===1n){falseAlarm={seed:Number(x),firstAlarm:n,state:Number(y),remainingStepsTo1:steps};break}}}
}
assert(falseAlarm!==null,"terminating seed alarms");
function db(b,k){let a=Array(b*k+1).fill(0),out=[];function f(t,p){if(t>k){if(k%p===0)for(let j=1;j<=p;j++)out.push(a[j]);return}a[t]=a[t-p];f(t+1,p);for(let j=a[t-p]+1;j<b;j++){a[t]=j;f(t+1,t)}}f(1,1);return out}
let cycles=[];
for(let [b,maxK] of [[2,8],[3,5],[4,4],[16,3]])for(let k=1;k<=maxK;k++){
let d=db(b,k),N=d.length;assert(N===b**k,"de Bruijn length");
let seen=new Set(),predict=new Map();
for(let i=0;i<N;i++){let code=0;for(let j=1;j<=k;j++)code=code*b+d[(i+j)%N];seen.add(code);assert(!predict.has(code),"unique suffix");predict.set(code,d[i])}
assert(seen.size===N,"all k-words");for(let L=0;L<k;L++){let freq=Array(b**(L+1)).fill(0);for(let i=0;i<N;i++){let code=0;for(let j=0;j<=L;j++)code=code*b+d[(i+j)%N];freq[code]++}
assert(freq.every(v=>v===b**(k-L-1)),"zero conditional energy below k")}
cycles.push({base:b,order:k,period:N,firstAlarmDepth:k})
}
return {checks,games,forced,cuts,stopping,surv,falseAlarm,cycles};
};
console.log(JSON.stringify(run(),null,2));
