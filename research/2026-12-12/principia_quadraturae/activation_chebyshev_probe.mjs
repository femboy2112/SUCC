// Exact native binary prime activation, Gamma carries and Bessel birth jets.
function activationProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ck(b!==0n,"division");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const plus=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>plus(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sum=a=>a.reduce(plus,Q(0));
 const pow=(a,n)=>Q(a[0]**BigInt(n),a[1]**BigInt(n));
 const fact=n=>{let v=1n;for(let j=2;j<=n;j++)v*=BigInt(j);return v};
 const choose=(n,k)=>fact(n)/(fact(k)*fact(n-k));
 const N=65536,spf=Array(N+1).fill(0),primes=[];
 for(let n=2;n<=N;n++){if(!spf[n]){spf[n]=n;primes.push(n)}for(let p of primes){if(p>spf[n]||p*n>N)break;spf[p*n]=p}}
 function factor(n){let f=[];while(n>1){let p=spf[n],k=0;while(n%p===0){n/=p;k++}f.push([p,k])}return f}
 let births=new Map(),tape=new Map(),slots=0,decoded=0,carries=0,fullAddress=0,finiteDepth=0;
 for(let p of primes){
   for(let k=1,z=p;z<=N;k++,z*=p){
     tape.set(z,[p,k]);let x=k,j=0,s=0;
     while(x%2===0){s-=2**j;x/=2;j++}s+=2**j;
     ck(s===1,"dyadic signed birth weight");
     for(let m=0;m<=10;m++){
       let total=0;for(let i=0;i<m;i++)if(k%2**i===0)total+=2**i*((k/2**i)%2?1:-1);
       ck(total===1-(k%2**m===0?2**m:0),"finite signed layer remainder");finiteDepth++;
     }
     carries++;
   }
   for(let z=p,j=0;z<=N;z*=z,j++){ck(!births.has(z),"unique activation");births.set(z,[p,j]);slots++}
 }
 // Decode every literal integer, with each activated binary exponent slot used at most once.
 for(let n=1;n<=N;n++){let prod=1,marks=new Set();for(let [p,k] of factor(n)){let j=0;while(k){if(k&1){let z=p**(2**j);ck(births.has(z)&&!marks.has(z)&&z<=n,"activated source slot");marks.add(z);prod*=z}k>>=1;j++}}ck(prod===n,"native source reconstruction");decoded++}
 // Independent divisor-wavefront recurrence on prime-exponent vectors.
 // log n - sum of previously activated Lambda(d) determines exactly Lambda(n).
 for(let n=1;n<=4096;n++){
   let m=new Map(factor(n));for(let d=2;d*d<=n;d++)if(n%d===0){
     for(let a of d*d===n?[d]:[d,n/d])if(tape.has(a)){let p=tape.get(a)[0];m.set(p,(m.get(p)||0)-1)}
   }
   const expect=tape.has(n)?tape.get(n)[0]:0;
   ck([...m].every(([p,k])=>k===(p===expect?1:0))&&(!expect||m.get(expect)===1),"actual divisor activation residual");fullAddress++;
 }
 // Count integer binomial valuations independently by accumulating factors.
 let factorial=new Map(),snap=new Map(),binomial=0;
 for(let n=1;n<=2048;n++){
   for(let [p,k]of factor(n))factorial.set(p,(factorial.get(p)||0)+k);
   if(n<=1024)snap.set(n,new Map(factorial));
   if(n%2===0){let m=n/2;for(let p of primes){if(p>n)break;let r=0;for(let x=p;x<=n;x*=p)r+=Math.floor(n/x)-2*Math.floor(m/x);
       ck(r===(factorial.get(p)||0)-2*(snap.get(m).get(p)||0),"binary Gamma fan carry");binomial++;
   }}
 }
 // Finite Euler slot product, exact rational subset enumeration on actual integers.
 let laws=0,subsets=0,fronts=[];
 for(let H of [1,2,3,4,5,8,9,16,17,23]){
   let A=[...births.keys()].filter(x=>x<=H).sort((a,b)=>a-b).map(BigInt);
   let P=new Map([[1n,Q(1)]]),Z=Q(1);
   for(let a of A){let b=Q(1,a*a);let next=new Map(P);for(let [n,w]of P){ck(!next.has(n*a),"unique subset product");next.set(n*a,mul(w,b))}P=next;Z=mul(Z,plus(Q(1),b))}
   ck(eq(sum([...P.values()]),Z),"finite Euler normalization");
   for(let [n,w]of P){ck(eq(w,Q(1,n*n)),"inverse-square integer measure");subsets++}
   for(let n=1;n<=H;n++)ck(P.has(BigInt(n)),"all integers below front");
   fronts.push({H,activatedSlots:A.length,support:P.size,normalizer:Z.join("/")});laws++;
 }
 // Reverse Bessel coefficient formula independently against the direct formal
 // square-root / exponential composition.
 const K=18,zero=()=>Array.from({length:K+1},()=>Q(0));
 const pmul=(a,b)=>Array.from({length:K+1},(_,k)=>sum(Array.from({length:k+1},(_,j)=>mul(a[j],b[k-j]))));
 let sq=zero(),inv=zero();sq[0]=inv[0]=Q(1);
 for(let k=1;k<=K;k++){sq[k]=mul(sq[k-1],Q(2*k-3,2*k));inv[k]=Q(choose(2*k,k),4n**BigInt(k))}
 let jetChecks=0,localSign=0,tiltChecks=0;
 for(let t=0;t<=48;t++){
   let x=Q(t,3),g=sq.map(v=>neg(mul(x,v)));g[0]=Q(0);
   let e=zero();e[0]=Q(1);for(let k=1;k<=K;k++)e[k]=div(sum(Array.from({length:k},(_,j)=>mul(Q(j+1),mul(g[j+1],e[k-j-1])))),Q(k));
   let c=pmul(inv,e);
   for(let k=0;k<=K;k++){
     let B=sum(Array.from({length:k+1},(_,j)=>mul(Q(fact(2*k-j),fact(j)*fact(k-j)*2n**BigInt(k-j)),pow(x,j))));
     ck(eq(c[k],div(B,Q(2n**BigInt(k)*fact(k)))),"Bessel birth jet");
     ck(c[k][0]>0n,"positive source load");jetChecks++;
   }
   if(t>3){ck(sub(c[0],c[1])[0]<0n,"single positive birth fails decreasing moment test");localSign++}
 }
 // Exact pole decomposition for the continuum tilted model
 // C_lambda(v)=1/[2z(z-b)], b=1/2+lambda. Check formal identity:
 // C_lambda(v) = 1/(A(1-v)-b²) - 1/[2z(z+b)].
 const A=Q(9,4),a=Q(3,2);
 for(let l=-4;l<=4;l++){
   let b=Q(10+l,20),z=sq.map(t=>mul(a,t)),zm=z.slice(),zp=z.slice(),tw=z.map(t=>mul(Q(2),t));zm[0]=sub(zm[0],b);zp[0]=plus(zp[0],b);
   let p=pmul(tw,zm),q0=pmul(tw,zp),v0=sub(Q(1),div(mul(b,b),A));
   let pole=zero();pole[0]=div(Q(1),mul(A,v0));for(let k=1;k<=K;k++)pole[k]=div(pole[k-1],v0);
   let one=zero();one[0]=Q(1);
   function pdiv(a,b){let d=zero();for(let k=0;k<=K;k++)d[k]=div(sub(a[k],sum(Array.from({length:k},(_,j)=>mul(d[j],b[k-j])))),b[0]);return d}
   let lhs=pdiv(one,p),rhs=pdiv(one,q0);
   for(let k=0;k<=K;k++){ck(eq(lhs[k],sub(pole[k],rhs[k])),"tilted continuum pole split");tiltChecks++}
 }
 return {slots,primePowerAddresses:carries,decoded,finiteDepth,fullAddress,binomial,laws,subsets,fronts,jetChecks,localSign,tiltChecks};
}
console.log(JSON.stringify(activationProbe(),null,2));
