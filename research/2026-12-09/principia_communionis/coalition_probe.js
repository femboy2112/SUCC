// Run node coalition_probe.js
console.log(JSON.stringify((function coalitionProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},b=16n,abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m,gcd=(x,y)=>{x=abs(x);y=abs(y);while(y)[x,y]=[y,x%y];return x},lcm=(x,y)=>x/gcd(x,y)*y;
 const floor=(a,d)=>{let q=a/d;return a%d<0n?q-1n:q},ceil=(a,d)=>-floor(-a,d);
 const ln=x=>{if(x<=0n)return -Infinity;let s=x.toString(2),k=Math.min(s.length,53);return(s.length-k)*Math.LN2+Math.log(Number("0b"+s.slice(0,k)))};
 const inv=(a,m)=>{if(m===1n)return 0n;let r=m,s=mod(a,m),t=0n,u=1n;while(s){const k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}ok(r===1n,"unit");return mod(t,m)};
 function factor(q,N){let f=[];for(let p=3n;p<=BigInt(N)&&q>1n;p+=2n){if(q%p)continue;let P=1n;while(q%p===0n){q/=p;P*=p}f.push({p,P})}ok(q===1n,"factorization");return f}
 function sieve(ps,limit=64){let P=1n,rho=1n,v=Array(limit+1).fill(0n);v[0]=1n;
  for(const p of ps){P*=p;rho*=p-1n;for(let j=limit;j>=0;j--)v[j]=p*v[j]+(j?v[j-1]:0n)}
  let c=1n,M=1n,out=[];for(let k=1;k<=limit;k++){c=k<=ps.length?c*BigInt(ps.length-k+1)/BigInt(k):0n;M+=c;if(k%2===0)out.push({k,e:v[k],M})}return{P,rho,out}}
 let counts={smallSeedFilters:0,smallIntervalBounds:0,partialDepthFixtures:0,sourceSteps:0,actualBirths:0,certificateCases:0,certifiedAllWords:0,aliases:0,screenChecks:0,priorPrefixChecks:0,primeAdmissionChecks:0,primeMutationChecks:0,dyadicRecordChecks:0,wordChecks:0,exhaustedScans:0};
 // Exhaustive toy families, including partial primary-depth admission and terminal calibration.
 for(const E of [9n,15n,45n,81n,105n,225n,315n]){
  let fs=factor(E,Number(E));for(let E0=1n;E0<=E;E0++)if(E%E0===0n){
   if(fs.some(z=>E0%z.p===0n&&E0%z.P!==0n))counts.partialDepthFixtures++;
   for(let G=1n;G<=E0;G++)if(E0%G===0n)for(let r=0;r<=3;r++){
    let step=G*(1n<<BigInt(r)),E1=E0/G,step2=1n<<BigInt(r),C=b**3n*(E/E0),ps=fs.filter(z=>E0%z.P===0n&&G%z.p!==0n).map(z=>z.p),sv=sieve(ps,6);
    for(let u of [1n,E-1n]){
     for(let k=0n;k<E0;k++){let before=gcd(u+C*k,E)===1n&&k%G===0n&&k%step2===0n,after=k%step===0n&&ps.every(p=>mod(u+C*k,p)!==0n);ok(before===after,"hybrid filter");counts.smallSeedFilters++}
     for(let den of [1n,7n,16n])for(let pos of [0n,den/2n,den-1n]){
      let lo=ceil(pos*E1,den*step2),hi=ceil((pos+1n)*E1,den*step2),n=0n;for(let j=lo;j<hi;j++)if(gcd(u+C*step*j,E)===1n)n++;
      for(let v of sv.out){let dif=abs(n*den*step2*sv.P-sv.rho*E1),err=v.e*E1+v.M*den*step2*sv.P;ok(dif<=err,"exact hybrid sieve");counts.smallIntervalBounds++}
     }
    }
   }
  }
 }
 const Bs=[64,127,256,511,1024],rows=[{a:0n,D:1n}],terms=[[1,60],[4,-30],[5,-15],[6,-15]];let a=0n,D=1n;
 for(let n=1;n<=2*Bs.at(-1)+1;n++){let d=1n;for(const [j] of terms)d=lcm(d,BigInt(8*n-8+j));let c=0n;for(const [j,w] of terms)c+=BigInt(w)*(d/BigInt(8*n-8+j));let g=gcd(c,d);c/=g;d/=g;const dn=lcm(D,d);a=b*a*(dn/D)+c*(dn/d);D=dn;rows.push({a,D});counts.sourceSteps++}
 const out=[];
 for(const B of Bs){
  const N=2*B+1,T=rows[N],g=gcd(T.a,T.D),A=T.a/g,q=T.D/g,fs=factor(q,8*N),Q=fs.filter(z=>z.p===3n||z.p===5n).reduce((s,z)=>s*z.P,1n),E=q/Q,E0=gcd(E,rows[B].D),S=b**BigInt(B),K=b**BigInt(N),den=4n*q*K;
  let bank=fs.filter(z=>z.p>BigInt(B)&&z.p>5n&&z.P===z.p&&z.p*z.p>BigInt(8*N)&&E0%z.p===0n).map(z=>z.p).reverse();
  function birth(p){return Number(p%8n===1n?(p+7n)/8n:p%8n===5n?(p+3n)/8n:(p+1n)/4n)}
  for(const p of bank){let j=birth(p);ok(j>=1&&j<=B&&rows[j-1].D%p!==0n&&rows[j].D%p===0n,"birth verified");counts.actualBirths++}
  for(const [frac,rf] of [[0,0],[0,0.125],[0.25,0],[0.5,0],[0.75,0],[0.5,0.125],[1,0]]){
   let targetBits=Math.floor(B*frac),r=Math.floor(B*rf),target=1n<<BigInt(targetBits),step=1n<<BigInt(r),G=1n,selected=[];
   for(const p of bank){if(G>=target)break;G*=p;selected.push(p)}
   ok(G>=target,"available bank");let E1=E0/G;
   let ps=fs.filter(z=>z.p!==3n&&z.p!==5n&&E0%z.P===0n&&G%z.p!==0n).map(z=>z.p),sv=sieve(ps);
   let best={order:"full",n:2n*K*step*(1n<<BigInt(ps.length))*sv.P,d:sv.rho*E1};
   for(const v of sv.out){let n=v.e*E1+2n*K*step*v.M*sv.P;if(n<best.n)best={order:v.k,n,d:best.d}}
   let positive=best.n<best.d;counts.certificateCases++;if(positive)counts.certifiedAllWords++;
   const targets=[0n,S-1n,S/3n];let word=0n;for(let i=0;i<B;i++)word=b*word+BigInt((i*i+3*i+7)%16);targets.push(word);
   const trials=[];
   for(let prefix of [0n,S/2n,S-1n])for(let z of targets){
    let j=ceil(4n*A+4n*q*(K/S)*prefix-4n*q*z-q,4n*q*S);
    let lo=4n*q*(z+j*S)+q-4n*A,hi=lo+2n*q;
    ok(lo*S>=prefix*den&&hi*S<=(prefix+1n)*den,"interior word in prefix");counts.priorPrefixChecks++;
    let start=ceil(lo*E1,den*step),end=ceil(hi*E1,den*step),k=start,tries=0;
    while(k<end&&gcd(A+(q/E1)*K*step*k,q)!==1n&&tries<4096){k++;tries++}
    let found=k<end&&gcd(A+(q/E1)*K*step*k,q)===1n;
    if(!found){if(k<end)counts.exhaustedScans++;else ok(!positive,"positive exact bound but absent");trials.push({prefix:prefix===0n?"zero":prefix===S-1n?"last":"middle",target:targets.indexOf(z),found:false});continue}
    let seedNum=step*k,A2=A+(q/E1)*K*seedNum;
    ok(seedNum>=0n&&seedNum<E1&&gcd(A2,q)===1n&&mod(A2-A,Q)===0n&&mod(A2-A,K)===0n,"authentic terminal envelope");counts.aliases++;counts.screenChecks++;
    ok(mod(floor(A2,q),S)===z&&4n*mod(A2,q)>=q&&4n*mod(A2,q)<3n*q,"certified target block");counts.wordChecks++;
    for(let p of selected){let n=birth(p)-1,R=rows[n];let dd=R.D*E1,nn=R.a*E1+R.D*b**BigInt(n)*seedNum;
     ok(dd%p!==0n,"prior integral source and seed");counts.primeAdmissionChecks++;
     // Add 1/p to the reconstructed seed: numerator at birth predecessor is a unit at p.
     ok(mod(p*nn+dd*b**BigInt(n),p)!==0n,"prime mutation detected");counts.primeMutationChecks++;
    }
    for(let [n,drop] of [[0,0],[Math.floor(B/3),0],[B,3],[N,7]]){let bits=Math.max(0,r+4*n-drop),M=1n<<BigInt(bits);
     ok(mod(b**BigInt(n)*seedNum,M)===0n,"collective dyadic record");counts.dyadicRecordChecks++;
    }
    trials.push({prefix:prefix===0n?"zero":prefix===S-1n?"last":"middle",target:targets.indexOf(z),found:true,tries});
   }
   out.push({B,removedTargetBits:targetBits,removedPrimeCount:selected.length,removedMassBits:ln(G)/Math.LN2,dyadicRootBits:r,remainingGridLog2:(ln(E1)-ln(step))/Math.LN2,chosenOrder:best.order,log10RelativeError:(ln(best.n)-ln(best.d))/Math.LN10,allWordsCertified:positive,found:trials.filter(x=>x.found).length,trials});
  }
 }
 return {counts,rows:out,notes:"Exact BigInt feasibility, sieve comparisons, actual prime-birth/terminal record tests, interior word certificates. Logarithms are display diagnostics only. All aliases change the original seed; finite prime admission checks use the actual source predecessor."};
})(),null,2));
