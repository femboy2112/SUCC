// Node.js standalone activation aperture replay.
console.log(JSON.stringify((function apertureProbe(){
 const b=16n,A=(x,s)=>{if(!x)throw Error(s)},gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a},lcm=(a,b)=>a/gcd(a,b)*b;
 const mod=(a,m)=>(a%m+m)%m,ceil=(a,b)=>(a+b-1n)/b;
 function factor(q){let out=[];for(let p=2n;p*p<=q;p=p===2n?3n:p+2n){if(q%p)continue;let Q=1n;while(q%p===0n){Q*=p;q/=p}out.push({p,Q})}if(q>1n)out.push({p:q,Q:q});return out}
 const log2=n=>{if(n<=0n)return -Infinity;let s=n.toString(2),k=Math.min(s.length,53);return s.length-k+Math.log2(Number("0b"+s.slice(0,k)))};
 let counts={finiteFiberCases:0,exactZeroPlateaux:0,nontrivialToySectors:0,exactWitnessTraces:0,actualActivationPoints:0,exactThresholdChecks:0};
 // Reference universe: an odd grid of allowed seed labels, with a fixed coarse-prefix window.
 for(const E of [45n,105n,225n,315n,675n,1155n])for(let E0=1n;E0<=E;E0++)if(E%E0===0n){
   const C=16n**3n*(E/E0);
   for(let S of [2n,4n,16n,32n])for(let u of [1n,E-1n])for(let l of [0n,S/2n,S-1n]){
     const ks=[];for(let k=ceil(l*E0,S);k<ceil((l+1n)*E0,S);k++)if(gcd(u+C*k,E)===1n)ks.push(k);
     if(!ks.length)continue;
     for(let G=1n;G<=E0;G++)if(E0%G===0n){
       const L=E0/G, f=new Map();for(const k of ks){let c=mod(k,L);f.set(c,(f.get(c)||0)+1)}
       const max=Math.max(...f.values());A(BigInt(max)<=ceil(G,S),"finite coset cardinal bound");
       if(G<=S){A(max===1,"exact zero plateau");counts.exactZeroPlateaux++}
       if(max>1)counts.nontrivialToySectors++;
       A(BigInt(ks.length)<=BigInt(f.size)*ceil(G,S)&&BigInt(f.size)<=L,"entropy support sandwich");
       counts.finiteFiberCases++;
     }
   }
 }
 // Exact finite-dimensional phase witness. Represent states with amplitudes +/-1, omit factor sqrt(2).
 for(let K of [6,12,15,20,35])for(let L=1;L<=K;L++)if(K%L===0)for(let d=1;d<K;d++){
   const stride=K/L,reachable=d%stride===0, n=2*K;
   // Cross entry of pinched rho+ minus rho-; use numerator with factor 1/2 omitted.
   let sum=0;const p0=0,p1=K+d;
   // Evaluate expectation of the controlled displacement witness through direct matrix entries.
   for(let i=0;i<n;i++)for(let j=0;j<n;j++){
     let x=i%K,y=j%K;
     let diff=((i===p0&&j===p1)||(i===p1&&j===p0))?2:0;
     if((x-y)%stride!==0)diff=0;
     const witness=(i<K&&j>=K&&y===(x+d)%K)||(i>=K&&j<K&&x===(y+d)%K);
     if(witness)sum+=diff;
   }
   A(sum===(reachable?4:0),"pinched witness trace");counts.exactWitnessTraces++;
 }
 const Bs=[64,256,1024,4096],rows=[{D:1n,a:0n}],terms=[[1,60],[4,-30],[5,-15],[6,-15]];
 let a=0n,D=1n;
 for(let n=1;n<=2*Bs.at(-1)+1;n++){
   let d=1n;for(let [j] of terms)d=lcm(d,BigInt(8*n-8+j));
   let c=0n;for(let [j,w] of terms)c+=BigInt(w)*(d/BigInt(8*n-8+j));const g=gcd(c,d);c/=g;d/=g;
   let dn=lcm(D,d);a=b*a*(dn/D)+c*(dn/d);D=dn;rows.push({D,a});
 }
 const out=[];
 for(let B of Bs){
   const N=2*B+1,r=rows[N],q=r.D/gcd(r.a,r.D);let E=q;for(const p of [3n,5n])while(E%p===0n)E/=p;
   const E0=gcd(E,rows[B].D),S=b**BigInt(B),full=factor(E).filter(x=>E0%x.Q===0n);
   let admissible=E0;for(const {p} of full)admissible=admissible/p*(p-1n);
   const err=1n<<BigInt(full.length),popLo=admissible/S-err,popHi=ceil(admissible,S)+err;
   A(popLo>0n&&popHi>=popLo,"positive reference population");
   let onset=0;while(onset<=B&&gcd(E0,rows[onset].D)<=S)onset++;
   A(onset<=B&&gcd(E0,rows[onset-1].D)<=S,"exact pigeonhole aperture threshold");
   // A new coset is only eligible to contain two, not necessarily populated twice immediately.
   for(let j=0;j<=B;j++){A((gcd(E0,rows[j].D)>S)===(j>=onset),"monotone support eligibility");counts.exactThresholdChecks++}
   let samples=[];
   for(let f of [0,.25,.4,.45,.46,.47,.5,.6,.75,1]){
     let j=Math.floor(f*B),G=gcd(E0,rows[j].D),L=E0/G,cap=ceil(G,S);
     A(cap>=1n,"coset capacity");counts.actualActivationPoints++;
     let lo=Math.max(0,log2(popLo)-log2(L)),hi=log2(cap);
     A(lo<=hi+1e-8,"entropy sandwich");
     samples.push({j,ratio:j/B,logGPerB:log2(G)/B,zeroCertified:cap===1n,entropyLowerBitsPerB:lo/B,entropyUpperBitsPerB:hi/B});
   }
   out.push({B,onset,onsetFraction:onset/B,oldSeedPopulationLowerBitsPerB:log2(popLo)/B,oldSeedPopulationUpperBitsPerB:log2(popHi)/B,samples});
 }
 return {counts,rows:out,notes:"Exact integer support and matrix-numerator witness tests; actual lower/upper population and cap are exact integer certificates, displayed entropy values are floating log conversions. First G>S is support eligibility only, not proof of a populated two-history coset at that very finite clock. Coherent ensemble is hypothetical, not the selected zero seed."};
})(),null,2));
