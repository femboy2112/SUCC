// Exact finite entropy, conditional projection, decreasing-block residue and CRT controls.
function probe(){
 const ok=(v,s)=>{if(!v)throw Error(s)};
 // integer-scaled finite probability laws: all identities compare exact rational counts.
 function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),sub=(a,b)=>add(a,Q(-b[0],b[1])),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],sum=a=>a.reduce(add,Q(0)),abs=a=>Q(a[0]<0n?-a[0]:a[0],a[1]);
 let orbitCases=0,projectionCases=0,varianceCases=0,entropyCases=0;
 const entropyLog=cs=>{const N=cs.reduce((a,b)=>a+b,0);const out=new Map();function factor(n,c){for(let p=2;p<=n;p++)while(n%p===0){out.set(p,(out.get(p)||0)+c);n/=p}}factor(N,N);for(const c of cs)if(c)factor(c,-c);return out;};
 const merge=(a,b,sign=1)=>{let c=new Map(a);for(let [p,v] of b)c.set(p,(c.get(p)||0)+sign*v);return c;};
 for(let m=2;m<=8;m++)for(let k=1;k<=5;k++)for(let mode=0;mode<12;mode++){
   // m equal-size translation orbits over k classes; p with positive integer weights.
   let D=m*k,weights=Array.from({length:D},(_,i)=>1+((i*17+i*i*3+mode*7+i*mode)%11)),N=weights.reduce((a,b)=>a+b,0);
   let f=Array.from({length:D},(_,i)=>Q((i*13+mode*5)%17-8,1));
   let pg=Array.from({length:k},(_,j)=>weights.slice(j*m,(j+1)*m).reduce((a,b)=>a+b,0));
   for(let i=0;i<D;i++){
      let j=Math.floor(i/m),r=Q(pg[j],m*N);
      const twirl=div(sum(Array.from({length:m},(_,shift)=>Q(weights[j*m+(i%m+shift)%m],N))),Q(m));
      ok(eq(r,twirl),"explicit cyclic twirl");
      ok(eq(mul(r,Q(m)),Q(pg[j],N)),"preserve orbit mass");
      orbitCases++;
   }
   // Conditional expectation with actual law, not uniform twirl.
   const mu=div(sum(f.map((v,i)=>mul(v,Q(weights[i])))),Q(N));
   const g=pg.map((w,j)=>div(sum(f.slice(j*m,(j+1)*m).map((v,i)=>mul(v,Q(weights[j*m+i])))),Q(w)));
   const varAll=sum(f.map((v,i)=>mul(Q(weights[i],N),sq(sub(v,mu)))));
   const resolved=sum(g.map((v,j)=>mul(Q(pg[j],N),sq(sub(v,mu)))));
   const hidden=sum(f.map((v,i)=>mul(Q(weights[i],N),sq(sub(v,g[Math.floor(i/m)])))));
   ok(eq(varAll,add(resolved,hidden)),"capacity split");varianceCases++;
   for(let j=0;j<k;j++)ok(eq(sum(f.slice(j*m,(j+1)*m).map((v,i)=>mul(Q(weights[j*m+i]),sub(v,g[j])))),Q(0)),"orthogonal residual"),projectionCases++;
   // Shannon chain equality in exact prime log coefficients, unnormalized N H.
   let lhs=merge(entropyLog(weights),entropyLog(pg),-1),rhs=new Map();
   for(let j=0;j<k;j++)rhs=merge(rhs,entropyLog(weights.slice(j*m,(j+1)*m)));
   ok([...merge(lhs,rhs,-1).values()].every(v=>v===0),"entropy chain");entropyCases++;
 }
 // Finite exact arithmetic cut: a decreasing finite weight tape and CRT observations.
 // Use integer weights, not a numerical zeta approximation. Verify the general row bound.
 let residueCases=0,crtCases=0,tailChecks=0;
 for(let M=2;M<=40;M++)for(let blocks=2;blocks<=8;blocks++)for(let mode=0;mode<4;mode++){
   let w=Array.from({length:M*blocks},(_,i)=>BigInt((M*blocks-i)**(mode+1)));
   let N=w.reduce((a,b)=>a+b,0n),head=w.slice(0,M).reduce((a,b)=>a+b,0n);
   let p=Array(M).fill(0n),t=Array(M).fill(0n);
   for(let i=0;i<w.length;i++){p[i%M]+=w[i];if(i>=M)t[i%M]+=w[i]}
   let beta=N-head;
   let TV=sum(p.map(v=>abs(sub(Q(v,N),Q(1,M)))));
   TV=div(TV,Q(2));
   let tvTail=div(sum(t.map(v=>abs(sub(Q(v,N),Q(beta,BigInt(M)*N))))),Q(2));
   ok(le(tvTail,Q(BigInt(M)*w[M],N)),"tail spread bound");
   ok(le(TV,add(Q(head,N),tvTail)),"head plus tail");
   for(let L=1;L<=M;L++){let h=w.slice(0,L).reduce((a,b)=>a+b,0n);ok(le(sub(Q(h,N),Q(L,M)),TV),"lower event");tailChecks++;}
   residueCases++;
 }
 for(let a of [2,4,8,16,32])for(let b of [3,9,27,81])for(let N of [a*b,2*a*b,3*a*b+7]){
   let cells=new Map();
   for(let n=1;n<=N;n++){let k=n%a+":"+n%b;if(cells.has(k))ok(n% (a*b)===cells.get(k),"CRT");else cells.set(k,n%(a*b));crtCases++}
   ok(cells.size===Math.min(N,a*b),"joint aperture");
 }
 return {orbitCases,projectionCases,varianceCases,entropyCases,residueCases,tailChecks,crtCases};
}
console.log(JSON.stringify(probe(),null,2));
