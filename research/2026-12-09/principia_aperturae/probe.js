// Exact BigInt sieve/old-carrier replay. node probe.js
console.log(JSON.stringify((function run(){
const A=(x,s)=>{if(!x)throw Error(s)}, b=16n, mod=(a,m)=>(a%m+m)%m, gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a}, lcm=(a,b)=>a/gcd(a,b)*b;
const floor=(a,b)=>{let q=a/b;return a%b<0n?q-1n:q},ceil=(a,b)=>-floor(-a,b);
function factor(q,N){let f=[];for(let p=3n;p<=BigInt(N)&&q>1n;p+=2n){if(q%p)continue;let Q=1n;while(q%p===0n){q/=p;Q*=p}f.push({p,Q})}A(q===1n,"factor");return f}
function sieve(ps,limit=48){
 let P=1n, rho=1n, v=Array(limit+1).fill(0n);v[0]=1n;
 for(const p of ps){P*=p;rho*=p-1n;for(let j=limit;j>=0;j--)v[j]=p*v[j]+(j?v[j-1]:0n)}
 let c=1n,M=1n,out=[];for(let k=1;k<=limit;k++){c=k<=ps.length?c*BigInt(ps.length-k+1)/BigInt(k):0n;M+=c;if(k%2===0)out.push({k,e:v[k],M})}
 return {P,rho,out}
}
const ln=x=>{if(x<=0n)return -Infinity;let s=x.toString(2),k=Math.min(s.length,53);return (s.length-k)*Math.LN2+Math.log(Number("0b"+s.slice(0,k)))};
const fmt=x=>Number.isFinite(x)?Number(x.toPrecision(9)):null;
const ratio=(n,d)=>Math.exp(ln(n)-ln(d));
const counts={smallSieveBounds:0,smallPartialDepth:0,screenAliases:0,activationChecks:0,exactTargetBlocks:0};
for(const E of [9n,15n,45n,81n,105n,225n,315n,675n,1155n]){
 const fs=factor(E,Number(E));
 for(let D=1n;D<=E;D++)if(E%D===0n){
 const ps=fs.filter(z=>D%z.Q===0n).map(z=>z.p),s=sieve(ps,8),C=16n**3n*(E/D);
 if(fs.some(z=>D%z.p===0n&&D%z.Q!==0n))counts.smallPartialDepth++;
 for(const u of [1n,E-1n])for(const den of [1n,7n,16n,39n])for(const i of [0n,den/2n,den-1n]){
 let n=0n;for(let k=ceil(i*D,den);k<ceil((i+1n)*D,den);k++)if(gcd(u+C*k,E)===1n)n++;
 for(const o of s.out){const err=o.e*D+o.M*den*s.P;const d=n*den*s.P-s.rho*D;A((d<0n?-d:d)<=err,"Bonferroni error");counts.smallSieveBounds++}
 }
 }
}
const Bs=[32,64,127,256,511,1024],rows=[],terms=[[1,60],[4,-30],[5,-15],[6,-15]];let a=0n,D=1n;
for(let n=1;n<=2*Bs.at(-1)+1;n++){let d=1n;for(const [j] of terms)d=lcm(d,BigInt(8*n-8+j));let c=0n;for(const [j,w] of terms)c+=BigInt(w)*(d/BigInt(8*n-8+j));let g=gcd(c,d);c/=g;d/=g;const dn=lcm(D,d);a=b*a*(dn/D)+c*(dn/d);D=dn;rows.push({a,D})}
const out=[];
for(const B of Bs){
 const N=2*B+1,t=rows[N-1],g=gcd(t.a,t.D),a=t.a/g,q=t.D/g,fs=factor(q,8*N),Q=fs.filter(z=>z.p===3n||z.p===5n).reduce((x,z)=>x*z.Q,1n),E=q/Q,L=gcd(E,rows[B-1].D),ps=fs.filter(z=>z.p!==3n&&z.p!==5n&&L%z.Q===0n).map(z=>z.p),S=b**BigInt(B),K=b**BigInt(N),s=sieve(ps);
 const full=1n<<BigInt(ps.length);let best={k:"full",n:2n*K*full*s.P,d:s.rho*L};
 for(const o of s.out){const n=o.e*L+2n*K*o.M*s.P;if(n<best.n)best={k:o.k,n,d:best.d}}
 const oldEps=ratio(2n*K*full*s.P,best.d);
 const positive=best.n<best.d, eps=ratio(best.n,best.d);
 const targets=[0n,S-1n,S/3n,mod(a/q,S)];let word=0n;for(let i=0;i<B;i++)word=b*word+BigInt((i*i+3*i+7)%16);targets.push(word);
 const trials=[];for(const prefix of [0n,S/2n,S-1n])for(let z of targets){
  const j=ceil(4n*a+4n*q*(K/S)*prefix-4n*q*z-q,4n*q*S);
  const lo=4n*q*(z+j*S)+q-4n*a,hi=lo+2n*q,den=4n*q*K;
  A(lo*S>=prefix*den&&hi*S<=(prefix+1n)*den,"inside prefix");
  const start=ceil(lo*L,den),end=ceil(hi*L,den);let k=start,tries=0;
  while(k<end&&gcd(a+(q/L)*K*k,q)!==1n&&tries<4096){k++;tries++}
  if(k>=end||gcd(a+(q/L)*K*k,q)!==1n){A(!positive,"certified interval no found seed");trials.push({prefix:prefix===0n?"zero":prefix===S-1n?"last":"middle",target:targets.indexOf(z),found:false});continue}
  const a2=a+(q/L)*K*k;A(gcd(a2,q)===1n&&mod(a2-a,K)===0n&&mod(a2-a,Q)===0n,"screen invariants");counts.screenAliases++;
  const frac=mod(a2,q);A(mod(floor(a2,q),S)===z&&4n*frac>=q&&4n*frac<3n*q,"interior target");counts.exactTargetBlocks++;
  // Tail <= 15/(8N+1)^2 < 1/4.
  A(60n<BigInt(8*N+1)**2n,"tail");
  for(let n=B;n<=N;n++){let x=rows[n-1];A(x.D%L===0n,"old grid");let inc=(b**BigInt(n))*(x.D/L)*k;A(inc%(b**BigInt(n))===0n,"binary");counts.activationChecks++}
  trials.push({prefix:prefix===0n?"zero":prefix===S-1n?"last":"middle",target:targets.indexOf(z),found:true,tries});
 }
 // Rigorous tail certificate for |W|>=1/4: Haar bound and uniform word law.
 // Compare discrete word sample to Haar and actual phase: each difference <= 2 pi/(15B), total <1/B.
 // use tau=1/4-1/B, exp(-B tau^2/4)<=2^-floor(exponent).
 const tauN=BigInt(B)-4n,tauD=4n*BigInt(B),pow=BigInt(B)*tauN*tauN/(4n*tauD*tauD);
 const probN=positive?4n*(best.d+best.n):1n,probD=positive?(1n<<pow)*(best.d-best.n):1n;
 const prob=probN<probD?ratio(probN,probD):1;
 out.push({B,oldPrimes:ps.length,chosenOrder:best.k,oldFineRelativeError:fmt(oldEps),improvedFineRelativeError:fmt(eps),allBlocksCertified:positive,tailBoundEtaQuarter:fmt(prob),exactTailNontrivial:probN<probD,oldCapacityPerB:fmt(ln(L)/B),trials});
}
return {counts,rows:out,notes:"All count bounds, alias checks and nontriviality decisions use exact BigInt. Displayed logarithms and ratios are floating diagnostics. Targets: zero, all-F, repeating-5, actual raw terminal block, deterministic polynomial word. No stochastic sampling or selected normality claim."}
})(),null,2));
