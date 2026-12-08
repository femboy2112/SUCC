// Run: node probe.js. Exact finite inverse-lift, stationary lag and authentic source checks.
function probe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=a=>a<0n?-a:a,mod=(a,b)=>((a%b)+b)%b;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"den");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],fmt=a=>a.map(String).join("/");
 const ceil=(a,b)=>(a+b-1n)/b;
 const floor=(a,b)=>a>=0n?a/b:-ceil(-a,b);
 const frac=a=>R(mod(a[0],a[1]),a[1]);
 function push(m,x,v){const k=fmt(frac(x)),z=add(m.get(k)||R(0),v);if(z[0])m.set(k,z);else m.delete(k)}
 const parse=k=>R(...k.split("/").map(BigInt));
 const same=(m,n)=>m.size===n.size&&[...m].every(([k,v])=>n.has(k)&&eq(v,n.get(k)));
 function lift(m,b){let z=new Map;for(const [k,v]of m)for(let j=0n;j<b;j++)push(z,div(add(parse(k),R(j)),R(b)),div(v,R(b)));return z}
 function times(m,b){let z=new Map;for(const [k,v]of m)push(z,mul(parse(k),R(b)),v);return z}
 function comb(m,n,sgn=-1n){let z=new Map(m);for(const [k,v]of n)push(z,parse(k),mul(R(sgn),v));return z}
 function orbit(q,gs){let a=[1n],s=new Set(["1"]);for(let i=0;i<a.length;i++)for(const g of gs){const v=mod(g*a[i],q);if(!s.has(String(v))){s.add(String(v));a.push(v)}}return a}
 let stationary=0,lagIdentities=0,primitive=0,liftChecks=0,bandChecks=0,telescope=0,cocycle=0,branchChecks=0;
 for(const b of [2n,3n,4n,65536n])for(const q of [5n,7n,17n,19n,31n]){
   const O=orbit(q,[b]),m=new Map;for(const a of O)push(m,R(a,q),R(1,O.length));
   ok(same(times(m,b),m),"stationary orbit");stationary++;
   for(const h of [1n,2n,q,b/2n,b+1n].filter(h=>h>0n&&h%b!==0n)){
     const seen=new Set;
     for(let r=1;r<=8;r++){
       const k=h*(b**BigInt(r)-1n);ok(k%b!==0n,"primitive root");for(let a=0;a<=8;a++){const v=k*b**BigInt(a);ok(!seen.has(String(v)),"distinct ladder frequencies");seen.add(String(v));primitive++}
       for(let j=0;j<=3;j++){const v=h*(b**BigInt(j+r)-b**BigInt(j));ok(v===b**BigInt(j)*k&&same(times(m,v),times(m,k)),"actual finite stationary lag measure");lagIdentities++}
     }
   }
   if(b>4n)continue;
   const r1=lift(m,b),eta=comb(m,r1);ok(same(times(r1,b),m),"inverse lift section");liftChecks++;
   ok(times(eta,b).size===0,"zero defect on pushforward");bandChecks++;
   let cur=m,sum=new Map,def=eta;
   for(let j=0;j<4;j++){
     const next=lift(cur,b);sum=comb(sum,def,1n);
     ok(same(comb(m,next),sum),"exact defect telescoping");telescope++;
     ok(same(times(next,b),cur),"lift tower");liftChecks++;
     // For integer h, if divisible by b the character pushforward of eta is literally zero.
     for(let h=1n;h<=8n;h++)if(h%b===0n){ok(times(eta,h).size===0,"primitive frequency band");bandChecks++}
     cur=next;def=lift(def,b);
   }
   // For the orbit prior each inverse branch is deterministic on its invariant finite support.
   for(const [k,v]of r1){const p=m.get(k)||R(0),f=div(p,v);ok(f[0]===0n||eq(f,R(b)),"exact density ratio");branchChecks++}
 }
 for(const [a,b]of [[2n,3n],[3n,4n],[4n,5n]])for(const q of [7n,11n,17n]){
   const O=orbit(q,[a,b]),m=new Map;for(const k of O)push(m,R(k,q),R(1,O.length));
   ok(same(times(m,a),m)&&same(times(m,b),m),"joint stationary finite orbit");
   const ra=lift(m,a),rb=lift(m,b),rab=lift(ra,b);
   ok(same(rab,lift(rb,a))&&same(rab,lift(m,a*b)),"commuting inverse lifts");liftChecks+=2;
   ok(same(times(ra,b),lift(times(m,b),a)),"coprime forward reverse square");liftChecks++;
   function f(x,n,z){const k=fmt(frac(x)),v=m.get(k)||R(0),w=z.get(k)||R(0);return w[0]?div(v,w):R(0)}
   for(const [k,v]of rab){const x=parse(k),left=mul(f(x,a,ra),f(mul(x,R(a)),b,rb)),right=mul(f(x,b,rb),f(mul(x,R(b)),a,ra));ok(eq(left,right)&&eq(mul(left,v),m.get(k)||R(0)),"exact cross-radix likelihood cocycle");cocycle++}
 }
 function fac(n,w,z){n=BigInt(n);ok(n>0n,"positive count");for(let p=2n;p*p<=n;p++)while(n%p===0n){z.set(p,(z.get(p)||0n)+w);n/=p}if(n>1n)z.set(n,(z.get(n)||0n)+w)}
 const plus=(a,b)=>{let z=new Map(a);for(const [p,c]of b)z.set(p,(z.get(p)||0n)+c);return z},neg=a=>new Map([...a].map(([p,v])=>[p,-v])),minus=(a,b)=>plus(a,neg(b)),scale=(a,s)=>new Map([...a].map(([p,v])=>[p,v*BigInt(s)])),equals=(a,b)=>[...new Set([...a.keys(),...b.keys()])].every(k=>(a.get(k)||0n)===(b.get(k)||0n));
 function hist(rows,fn){let m=new Map;for(const r of rows){const k=fn(r),w=r.w;m.set(k,(m.get(k)||0n)+w)}return m}
 function entropy(rows,fn){const N=rows.reduce((s,r)=>s+r.w,0n),z=new Map;fac(N,N,z);for(const c of hist(rows,fn).values())fac(c,-c,z);return z}
 function logN(b,N){let z=new Map;fac(b,N,z);return z}
 function display(z,N){return [...z].reduce((s,[p,v])=>s+Number(v)*Math.log2(Number(p)),0)/Number(N)}
 let wordChecks=0,resetChecks=0,conditionalChecks=0,sourceChecks=0,sourceWords=0,stationarityChecks=0,transport=0,markerChecks=0;
 const controls=[];
 for(const kind of ["uniform","biased","lock","markov"]){
   const b=2,L=6,rows=[];
   for(let k=0;k<2**L;k++){const a=Array.from({length:L},(_,i)=>(k>>(L-1-i))&1);let w=1n;
     if(kind==="biased")for(const d of a)w*=d?1n:3n;
     if(kind==="lock")w=a.every(v=>v===a[0])?1n:0n;
     if(kind==="markov")for(let j=1;j<L;j++)w*=a[j]===a[j-1]?3n:1n;
     if(w)rows.push({a,w});
   }
   const N=rows.reduce((s,r)=>s+r.w,0n),H=(i,j)=>entropy(rows,r=>r.a.slice(i,j).join("")),log=logN(b,N);
   const h=kind==="uniform"||kind==="biased"?H(0,1):minus(H(0,2),H(1,2)),delta=minus(log,h);
   for(let t=1;t<L;t++)for(let j=1;j+t<=L;j++){
     const D=minus(scale(log,t),minus(H(0,t+j),H(t,t+j)));
     ok(equals(D,scale(delta,t)),"exact stationary reverse branch KL");conditionalChecks++;
     const whole=minus(scale(log,t+j),H(0,t+j)),a=minus(scale(log,t),H(0,t)),c=minus(scale(log,j),H(t,t+j)),I=minus(plus(H(0,t),H(t,t+j)),H(0,t+j));
     ok(equals(whole,plus(plus(a,c),I)),"compartment gluing ledger");resetChecks++;
     if(kind==="biased"||kind==="uniform")ok(equals(I,new Map),"iid no artificial boundary tax");
     wordChecks++;
   }
   controls.push({kind,deficitBitsPerDigit:display(delta,N),resetTwoBlocksBits:display(minus(plus(H(0,3),H(3,6)),H(0,6)),N)});
 }
 // Exact outward enclosure of authentic completed return, and null marker at small shells.
 const P=[4n,0n,0n,-2n,-1n,-1n,0n,0n],Z=[8n,-8n,-4n,-8n,-2n,-2n,1n,0n],M=1200,beta=65536n,d=16,C=16n**16n-1n;
 const pow=Array.from({length:M+100},(_,i)=>16n**BigInt(i));
 let L=1n;for(let k=1n;k<=8n*BigInt(M+1);k++)L=lcm(L,k);
 const u=[0n],v=[0n],rp=[0n];
 function force(w,n){return w.reduce((s,a,i)=>s+a*(L/BigInt(8*(n-1)+i+1)),0n)}
 for(let n=1;n<=M+1;n++){const a=force(P,n);rp.push(a);u.push(16n*u.at(-1)+a);v.push(16n*v.at(-1)+force(Z,n))}
 const den=15n*L*pow[M],D=n=>u[n+d]-u[n],DZ=n=>v[n+d]-v[n];
 const results=[];
 for(const B of [67,259,509]){
   let ell=0;while(pow[ell+4]<=BigInt(B)**2n)ell+=4;
   const Q=pow[ell],ns=Array.from({length:B},(_,j)=>B+j).filter(n=>n%4===0),rows=[];
   const N=BigInt(ns.length),Bn=BigInt(B);
   let unresolved=0;
   function word(n,len){const q=beta**BigInt(len),a=15n*C*pow[n+ell]*u[M],z=C*pow[n+ell]*rp[M+1];const lo=floor(q*a,den),hi=floor(q*(a+z),den);return lo===hi?mod(lo,q):null}
   for(const n of ns){
     const A=word(n,4);if(A===null){unresolved++;continue}
     const digits=Array.from({length:4},(_,i)=>String(A/beta**BigInt(3-i)%beta));
     for(let j=1;j<=4;j++){ok(word(n,j)===A/beta**BigInt(4-j),"certified prefix nesting");sourceWords++}
     rows.push({a:digits,w:1n});
     for(let s=0;s<=3;s++){
       const nn=n+4*s,fac=beta**BigInt(s),a=15n*C*pow[n+ell]*u[M],aa=15n*C*pow[nn+ell]*u[M],width=C*pow[nn+ell]*rp[M+1];
       ok(aa===fac*a,"exact completed phase shift");transport++;
       // Signed original raw vs completed interval (the exact positive return tail).
       const raw=Q*D(nn)*(den/L);
       ok(raw>=aa+width&&(raw-aa)*Bn**3n<=BigInt(d)*Q*den,"certified raw/completed transport");transport++;
       ok(abs(Bn**2n*(DZ(nn)-DZ(n)))*Bn<=BigInt(s*d)*L,"actual null marker shift");markerChecks++;
       // One-step shift identity for all declared lag frequencies as exact rational phase arguments.
       for(let r=1;r<=3;r++){const k=beta**BigInt(r)-1n;ok(mod(k*aa,den)===mod(k*fac*a,den),"signed lag argument");transport++}
     }
   }
   ok(unresolved===0,"all selected certified bins resolved");
   const H=(i,j)=>entropy(rows,r=>r.a.slice(i,j).join("/")),log=logN(beta,N);
   for(let t=1;t<=2;t++)for(let j=1;t+j<=4;j++){
     const D=minus(scale(log,t),minus(H(0,t+j),H(t,t+j))),Dwhole=minus(scale(log,t+j),H(0,t+j)),Dsuffix=minus(scale(log,j),H(t,t+j));
     ok(equals(D,minus(Dwhole,Dsuffix)),"actual exact finite inverse KL ledger");sourceChecks++;
     const first=hist(rows,r=>r.a.slice(0,j).join("/")),tail=hist(rows,r=>r.a.slice(t,t+j).join("/"));let diff=0n;for(const key of new Set([...first.keys(),...tail.keys()]))diff+=abs((first.get(key)||0n)-(tail.get(key)||0n));ok(diff<=2n*BigInt(t),"finite stationarity boundary TV");stationarityChecks++;
   }
   results.push({B,N:String(N),ell,unresolved,oneWordDeficitBits:display(minus(log,H(0,1)),N),twoWordReverseDefectBits:display(minus(scale(log,2),minus(H(0,3),H(2,3))),N)});
 }
 return {stationary,lagIdentities,primitive,liftChecks,bandChecks,telescope,cocycle,branchChecks,wordChecks,resetChecks,conditionalChecks,controls,sourceTerms:M,sourceWords,sourceChecks,stationarityChecks,transport,markerChecks,results}
}
console.log(JSON.stringify(probe(),null,2));
