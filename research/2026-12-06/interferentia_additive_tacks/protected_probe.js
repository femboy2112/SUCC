// Run: node protected_probe.js. Exact protected-place Newton ladder.
function protectedProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"denom");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const ar=a=>R(abs(a[0]),a[1]),floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b);
 const power=n=>16n**BigInt(n),S=[3n,5n,37n,73n],SP=S.reduce((a,b)=>a*b,1n);
 function vi(n,p){n=abs(n);if(!n)return Infinity;let e=0;while(n%p===0n){n/=p;e++}return e}
 const v=(r,p)=>vi(r[0],p)-vi(r[1],p);
 function inv(a,m){let x=0n,y=1n,r=m,s=mod(a,m);while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,m)}
 const res=(a,m)=>mod(a[0]*inv(a[1],m),m);
 function primary(u,p){const e=Math.max(0,-v(u,p));if(!e)return R(0);const q=p**BigInt(e);return R(res(mul(R(q),u),q),q)}
 function bin(n,j){let a=1n;for(let i=1;i<=j;i++)a=a*BigInt(n-i+1)/BigInt(i);return a}
 const P=[R(4),R(0),R(0),R(-2),R(-1),R(-1),R(0),R(0)],Q=[R(0),R(4),R(2),R(2),R(0),R(0),R(-1,2),R(0)];
 const force=(w,n)=>w.reduce((a,b,i)=>add(a,mul(b,R(1,8*(n-1)+i+1))),R(0));
 const end=64,N=40,depth=54,T=112,prec=3;
 const U=[R(0)],V=[R(0)],rp=[R(0)],rq=[R(0)],G=[1n],G0=[1n],steps=[R(0)];
 const configs=[{q:3,b:5,d:239n},{q:5,b:9,d:441284n}];
 function oddl(n){let z=1n;for(let j=1n;j<=BigInt(n);j+=2n)z=lcm(z,j);return z}
 for(let n=1;n<=T+1;n++){
   rp.push(force(P,n));rq.push(force(Q,n));U.push(add(mul(R(16),U[n-1]),rp[n]));V.push(add(mul(R(16),V[n-1]),rq[n]));
   if(n>end)continue;
   let g=oddl(4*n-1);
   for(const x of configs){let J=1;while(BigInt(x.b)**BigInt(2*J+1)<power(n))J++;g=gcd(g,4n*oddl(Math.floor(8*n/x.q))*x.d**BigInt(2*J-1))}
   let stripped=g;for(const p of S)while(stripped%p===0n)stripped/=p;
   ok(g%G[n-1]===0n&&stripped%G0[n-1]===0n,"nested envelopes");
   G.push(g);G0.push(stripped);steps.push(R(SP*2n**BigInt(prec+1+Math.floor(Math.log2(n))),stripped));
 }
 const low=mul(U[T],R(1,power(T))),high=add(low,mul(rp[T+1],R(1,15n*power(T))));
 const prefix=floor(mul(R(power(depth)),low));ok(prefix===floor(mul(R(power(depth)),high)),"actual common prefix");
 function suffix(kind,n){if(kind==="normal"){let s="";for(let i=1;s.length<n;i++)s+=i.toString(16);return s.slice(0,n)}return Array.from({length:n},(_,i)=>Number.isInteger(Math.sqrt(i+1))?"1":"0").join("")}
 const rows=[];let local=0,lattices=0,iso=0,positivity=0,intervals=0;
 for(const kind of ["normal","sparse"]){
   const s=suffix(kind,120),x=prefix*power(s.length)+BigInt("0x"+s),den=power(depth+s.length);
   const delta=[sub(R(x,den),high),sub(R(x+1n,den),low)],mid=mul(add(delta[0],delta[1]),R(1,2));
   const beta=[R(0)],Z=[R(0)],Up=[R(0)];let nonzero=0;
   for(let n=1;n<=end;n++){
     let past=R(0);for(let j=1;j<n;j++)past=add(past,mul(R(bin(n,j)),beta[j]));
     let b=R(0);if(n>N){const g=sub(mul(R(power(n)),mid),past),s=steps[n];b=mul(s,R(floor(add(mul(g,R(s[1],s[0])),R(1,2)))))}
     beta.push(b);const z=add(past,b);Z.push(z);if(z[0])nonzero++;
     ok(G[n]%z[1]===0n,"all chart envelope membership");lattices++;
     if(n<=N)ok(z[0]===0n,"matched prefix");
     else {for(const d of delta)ok(cmp(ar(sub(z,mul(R(power(n)),d))),steps[n])<0,"whole target interval");intervals++}
     const dr=sub(z,mul(R(16),Z[n-1]));ok(cmp(add(rp[n],dr),R(0))>0&&cmp(add(rq[n],dr),R(0))>0,"positive altered forcing");positivity++;
     const u=add(U[n],z),q=add(V[n],z);Up.push(u);ok(eq(sub(u,q),sub(U[n],V[n])),"all pair null states preserved");
     for(const p of S){ok(v(z,p)>=1,"protected local integrality");ok(eq(primary(u,p),primary(U[n],p))&&eq(primary(q,p),primary(V[n],p)),"protected exact primary part");local+=2}
   }
   ok(nonzero>0,"not a trivial zero mutation");
   for(let n=1;n<=end;n++)for(let m=0;m<n;m++){ok(v(sub(Up[n],Up[m]),2n)===vi(BigInt(n-m),2n),"2-adic isometry retained");iso++}
   rows.push({kind,nonzero,commonBits:G[end].toString(2).length,strippedBits:G0[end].toString(2).length});
 }
 return {protectedPrimes:S.map(String),matchedClocks:N,endpointTerms:T,lastClock:end,prefixHex:prefix.toString(16),lattices,local,iso,positivity,intervals,rows};
}
console.log(JSON.stringify(protectedProbe(),null,2));
