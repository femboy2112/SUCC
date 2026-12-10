"use strict";
function probe(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a||1n};
 const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),eq=(a,b,m)=>{if(a[0]!==b[0]||a[1]!==b[1])throw Error(m)},assert=(c,m)=>{if(!c)throw Error(m)},cmp=(a,b)=>{let x=sub(a,b)[0];return x<0n?-1:x>0n?1:0},sum=a=>a.reduce(add,Q(0)),mod=(a,p)=>(a%p+p)%p,pow=(a,n,p)=>{let v=1n;for(a=mod(a,p);n;n>>=1n,a=a*a%p)if(n&1n)v=v*a%p;return v},str=a=>a.join("/"),num=a=>Number(a[0]*1000000000000n/a[1])/1e12;
 const Pmax=100000,composite=new Uint8Array(Pmax+1),ps=[];for(let p=2;p<=Pmax;p++)if(!composite[p]){ps.push(p);if(p*p<=Pmax)for(let j=p*p;j<=Pmax;j+=p)composite[j]=1}
 let birth=0,deficit=0,shift=0,thermal=0,critical=0;const source=[];
 for(const p of ps.filter(p=>p>15)){const P=BigInt(p),np=p%8===1?(p+7)/8:p%8===5?(p+3)/8:(p+1)/4;const lanes=[[7,60],[4,-30],[3,-15],[2,-15]];
 const active=lanes.filter(([a])=>(8*np-a)%p===0);assert(active.length===1,"first pulse");const [a,c]=active[0];const den=(8*np-a)/p;const local=mod(BigInt(c)*pow(BigInt(den),P-2n,P),P);const charge=mod(local*pow(pow(16n,BigInt(np),P),P-2n,P),P);
 const predicted=BigInt(p%4===1?(p+15)/4:p%8===3?(5*p-15)/8:(p-15)/8);assert(charge===predicted,"closed first charge");birth++;
 const base=p%4===1?Q(1,4):p%8===3?Q(5,8):Q(1,8);const corr=p%4===1?Q(15,4*p):Q(-15,8*p);eq(Q(charge,P),add(base,corr),"phase limit and correction");birth++;
 for(const d of [8,16,24]){const x=mul(Q(d),base);assert(x[1]===1n,"survival sector");eq(sub(mul(Q(d),Q(charge,P)),x),mul(Q(d),corr),"eightfold residual");critical++}
 source.push({p,n:np,a:Number(charge),theta:Number(charge)/p});
 }
 // Commuting translation deficits on a finite product grid; negative*negative.
 const A=5,B=7,vec=Array.from({length:A*B},(_,i)=>(i*i+5*i+1)%13-6);
 const T=(v,d1,d2)=>v.map((_,i)=>v[((Math.floor(i/B)+d1+A)%A)*B+(i%B+d2+B)%B]);
 const minus=(v,w)=>v.map((x,i)=>x-w[i]),plus=(v,w)=>v.map((x,i)=>x+w[i]),scale=(v,k)=>v.map(x=>k*x),dot=(v,w)=>v.reduce((s,x,i)=>s+x*w[i],0);
 const D=(v,a,b)=>minus(plus(T(v,a,b),T(v,-a,-b)),scale(v,2));
 for(let a=1;a<A;a++)for(let b=1;b<B;b++){const da=D(vec,a,0),db=D(vec,0,b);assert(dot(vec,da)===-dot(minus(vec,T(vec,a,0)),minus(vec,T(vec,a,0))),"negative form");const w=minus(minus(vec,T(vec,a,0)),minus(T(vec,0,b),T(vec,a,b)));assert(dot(vec,D(db,a,0))===dot(w,w),"positive double deficit");assert(D(db,a,0).every((x,i)=>x===D(da,0,b)[i]),"commutation");deficit+=3}
 // Finite cyclic Gibbs register, exact reset-energy formula in units log p.
 for(const {p,a} of source.filter(s=>s.p<=61)){const den=BigInt(p)**BigInt(p)-1n;const weights=Array.from({length:p},(_,n)=>Q(BigInt(p-1)*BigInt(p)**BigInt(p-1-n),den));eq(sum(weights),Q(1),"thermal normalization");thermal++;for(const s of [0,1,a,p-1]){const direct=sum(weights.map((w,n)=>mul(w,Q((n+s)%p-n))));const top=sum(weights.slice(p-s));const closed=sub(Q(s),mul(Q(p),top));eq(direct,closed,"cyclic energy");const tail=Q(BigInt(p)**BigInt(s)-1n,den);eq(top,tail,"wrap tail");assert(cmp(direct,Q(0))===(s?1:0),"passivity");shift+=3}}
 // Geometric controlled-phase collision: exact truncated axis-character sums
 // at q=1/4 and phases 0,pi/2,pi,3pi/2. Check finite geometric identity.
 const cm=(a,b)=>[sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0]))],ca=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],ce=(a,b,m)=>{eq(a[0],b[0],m);eq(a[1],b[1],m)},one=[Q(1),Q(0)],zero=[Q(0),Q(0)],csub=(a,b)=>ca(a,b.map(x=>mul(x,Q(-1))));
 for(const s of [[1,0],[0,1],[-1,0],[0,-1]]){const z=s.map(x=>Q(x,4));let t=one,S=zero;for(let M=1;M<=12;M++){S=ca(S,t);t=cm(t,z);ce(cm(csub(one,z),S),csub(one,t),"geometric coherence");thermal++}}
 // Floating attenuation diagnostics; exact birth/limit identities above establish asymptotic class.
 const rows=[];for(const beta of [0.75,1,1.5]){let logs=Array(9).fill(0);for(const {p,theta} of source){const q=p**(-beta);for(let d=1;d<=8;d++){logs[d]-=.5*Math.log1p(2*q*(1-Math.cos(2*Math.PI*d*theta))/(1-q)**2)}if([97,997,9973,99991].includes(p))rows.push({beta,P:p,moduli:logs.slice(1).map(Math.exp)});}}
 return {exact:{birth,deficit,shift,thermal,critical},prime_count:source.length,sample_births:source.slice(0,10),diagnostics:rows,scope:"Exact arithmetic and finite matrix/energy identities; attenuation moduli are floating diagnostics, not asymptotic certificates."}
}
console.log(JSON.stringify(probe(),null,2));
