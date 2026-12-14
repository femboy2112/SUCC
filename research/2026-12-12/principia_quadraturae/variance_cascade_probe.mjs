// Exact binary cumulants, actual marked parity coupling and positive boundary-load tests.
function varianceCascadeProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const fact=n=>{let v=1n;for(let j=2n;j<=BigInt(n);j++)v*=j;return v};
 const choose=(n,k)=>fact(n)/(fact(k)*fact(n-k));
 const sum=a=>a.reduce((x,y)=>x+y,0n);
 const abs=a=>a<0n?-a:a;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const Q=(a,b=1n)=>{ck(b!==0n,"den");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const plus=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>plus(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
 let variance=0,cumulants=0,rail=0,words=0,mixed=0,parity=0,green=0,energy=0,finiteMin=0;
 const rows=[];
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 for(let n=0;n<=12;n++){
   let N=2n**BigInt(n),xs=Array.from({length:Number(N)},(_,i)=>2n*BigInt(i)-(N-1n));
   let V=(N*N-1n)/3n;
   ck(sum(xs.map(x=>x*x))===N*V,"variance");variance++;
   const mm=Array.from({length:9},(_,k)=>Q(sum(xs.map(x=>x**BigInt(k))),N)),kap=[Q(0n)];
   for(let k=1;k<=8;k++){
     let c=mm[k];for(let j=1;j<k;j++)c=sub(c,mul(Q(choose(k-1,j-1)),mul(kap[j],mm[k-j])));kap.push(c)
   }
   const expected=[Q(N*N-1n,3n),Q(-2n*(N**4n-1n),15n),Q(16n*(N**6n-1n),63n),Q(-16n*(N**8n-1n),15n)];
   for(let k=1;k<=8;k++){ck(eq(kap[k],k%2?Q(0n):expected[k/2-1]),"exact cumulants");cumulants++}
   ck((4n*V+1n)===(4n*N*N-1n)/3n,"variance recurrence");
   if(n){let y=V;for(let j=0;j<2*n;j++)y=T(y);ck(y===1n&&3n*V+1n===4n**BigInt(n),"actual Collatz inverse rail");rail++}
   // Direct finite Green column from RF-08 on the original N-cycle with half-angle, not doubled shift.
   let col=xs.map((_,j)=>N*N-1n-6n*BigInt(j)*(N-BigInt(j)));
   ck(sum(col)===0n,"Green mean");
   for(let j=0;j<Number(N);j++){let k=Number(N);ck(2n*col[j]-col[(j+1)%k]-col[(j+k-1)%k]===12n*(j===0?N-1n:-1n),"half-angle inverse equation");green++}
 }
 for(let n=1;n<=6;n++){
   const d=2*n,N=2**d,B=2**n;
   const M=Array.from({length:2},()=>Array.from({length:d+1},()=>Array(d+1).fill(0n))),seen=new Set(),marg=[Array(B).fill(0),Array(B).fill(0)];
   for(let k=0;k<N;k++){
     let x=BigInt(N+k),a=0,b=0,c=0;
     for(let j=0;j<d;j++){let e=Number(x%2n);if(j<n)a+=e*2**j;else b+=e*2**(j-n);c^=e;x=T(x)}
     ck(!seen.has(a*B+b),"unique actual parity word");seen.add(a*B+b);words++;
     let X=BigInt(2*a-(B-1)),Y=BigInt(2*b-(B-1));
     // product of all Rademacher signs = (-1)^odd-count = parity.
     let xp=[1n],yp=[1n];for(let j=1;j<=d;j++){xp.push(xp[j-1]*X);yp.push(yp[j-1]*Y)}
     for(let i=0;i<=d;i++)for(let j=0;j+i<=d;j++)M[c][i][j]+=xp[i]*yp[j];
     if(c===0){marg[0][a]++;marg[1][b]++}
   }
   ck(seen.size===N&&marg.every(a=>a.every(v=>v===B/2)),"uniform marginals");
   for(let i=0;i<=d;i++)for(let j=0;i+j<d;j++){ck(M[0][i][j]===M[1][i][j],"hidden low moments");mixed++}
   // Each parity bank has N/2 sources. Sign convention X=2a-(B-1), hence product signs even d unchanged.
   let diff=Q(M[0][n][n]-M[1][n][n],BigInt(N/2));
   ck(eq(diff,Q(2n*fact(n)**2n*2n**BigInt(n*(n-1)))),"first mixed moment difference");
   rows.push({n,sources:N,firstDistinguishingOrder:d,mixedMomentDifference:diff[0].toString()});parity++;
 }
 for(let q of [2n,3n,4n,5n,7n,11n])for(let L=1;L<=24;L++){
   // x_k=q^{-k/2} z_k; keep the full positive energy as rational.
   const E=z=>{let a=mul(z[1],z[1]);for(let k=1;k<=L;k++){let u=sub(z[k+1],z[k]);a=plus(a,mul(Q(1n,q**BigInt(k)),mul(u,u)))}return a};
   let D=sum(Array.from({length:L},(_,i)=>q**BigInt(i+1)));
   let z=[Q(0n),Q(1n)];for(let k=1;k<=L;k++)z.push(sub(z[k],Q(q**BigInt(k),D)));
   ck(eq(z[L+1],Q(0n))&&eq(E(z),plus(Q(1n),Q(1n,D))),"optimal finite positive load");finiteMin++;
   // Clamped perturbations: exact energy gap is sum of weighted derivative squares.
   for(let seed=0;seed<6;seed++){
     let a=z.map((u,k)=>k===0||k===1||k===L+1?u:plus(u,Q(BigInt((k*k+seed*7)%13-6),7n)));
     let gap=sub(E(a),E(z));let u=a.map((v,k)=>sub(v,z[k]));
     ck(eq(gap,E(u))&&le(E(z),E(a)),"boundary reaction variational gap");energy++;
   }
 }
 return {variance,cumulants,rail,words,mixed,parity,green,energy,finiteMin,rows};
}
console.log(JSON.stringify(varianceCascadeProbe(),null,2));
