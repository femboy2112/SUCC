// Negative-depth old-charge alias capacity replay.
console.log(JSON.stringify((function negativeAliasProbe(){
 const A=(c,s)=>{if(!c)throw Error(s)},b=16n,abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a},lcm=(a,b)=>a/gcd(a,b)*b,mod=(x,m)=>(x%m+m)%m, floor=(x,d)=>{let q=x/d;return x%d<0n?q-1n:q},ceil=(x,d)=>-floor(-x,d);
 const v=x=>{if(x===0n)return Infinity;let k=0;while(x%2n===0n){x/=2n;k++}return k},q=(a,d=1n)=>{if(d<0n){a=-a;d=-d}let g=gcd(a,d);return[a/g,d/g]},add=(x,y)=>q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),mul=(x,y)=>q(x[0]*y[0],x[1]*y[1]);
 const ln=x=>{if(x<=0n)return -Infinity;let s=x.toString(2),k=Math.min(s.length,53);return(s.length-k)*Math.LN2+Math.log(Number("0b"+s.slice(0,k)))};
 function forcing(n){let t=BigInt(n);return q(15n*(120n*t*t-89n*t+16n),(2n*t-1n)*(4n*t-1n)*(8n*t-7n)*(8n*t-3n))}
 function factor(x,N){let r=[];for(let p=3n;p<=BigInt(N)&&x>1n;p+=2n){if(x%p)continue;let P=1n;while(x%p===0n){x/=p;P*=p}r.push({p,P})}A(x===1n,"factor");return r}
 function sieve(ps,limit=64){let P=1n,rho=1n,v=Array(limit+1).fill(0n);v[0]=1n;
  for(const p of ps){P*=p;rho*=p-1n;for(let j=limit;j>=0;j--)v[j]=p*v[j]+(j?v[j-1]:0n)}
  let c=1n,M=1n,out=[];for(let k=1;k<=limit;k++){c=k<=ps.length?c*BigInt(ps.length-k+1)/BigInt(k):0n;M+=c;if(k%2===0)out.push({k,e:v[k],M})}return{P,rho,out}
 }
 const Bs=[32,64,127,256,511,1024],rows=[],neg=[q(0n)];let a=0n,D=1n;
 for(let n=1;n<=2*Bs.at(-1)+1;n++){const [c,d]=forcing(n),dn=lcm(D,d);a=b*a*(dn/D)+c*(dn/d);D=dn;rows.push({a,D})}
 for(let L=1;L<=Math.ceil(Bs.at(-1)*.2);L++){let g=forcing(1-L);neg.push(mul(q(1n,b),add(neg.at(-1),[-g[0],g[1]])));A(neg.at(-1)[1]%2n===1n,"negative source integrality")}
 const counts={sourceSteps:rows.length,negativeSourceSteps:neg.length-1,admissibleAliases:0,negativeRailChecks:0,negativeRailMutations:0,screenChecks:0,wordChecks:0,certificateCases:0,positiveCertificates:0,exhaustedScans:0},out=[];
 for(const B of Bs){
  const N=2*B+1,T=rows[N-1],g=gcd(T.a,T.D),a=T.a/g,Qall=T.D/g,fs=factor(Qall,8*N),Q=fs.filter(z=>z.p===3n||z.p===5n).reduce((s,z)=>s*z.P,1n),E=Qall/Q,E0=gcd(E,rows[B-1].D),ps=fs.filter(z=>z.p!==3n&&z.p!==5n&&E0%z.P===0n).map(z=>z.p),sv=sieve(ps),S=b**BigInt(B),K=b**BigInt(N);
  const den=4n*Qall*K;
  for(const L of [...new Set([0,Math.floor(B/16),Math.floor(B/8),Math.floor(B/5)])]){
   const step=b**BigInt(L);let best={order:"full",n:2n*K*step*(1n<<BigInt(ps.length))*sv.P,d:sv.rho*E0};
   for(const z of sv.out){let n=z.e*E0+2n*K*step*z.M*sv.P;if(n<best.n)best={order:z.k,n,d:best.d}}
   const positive=best.n<best.d;counts.certificateCases++;if(positive)counts.positiveCertificates++;
   const targets=[0n,S-1n,S/3n];let word=0n;for(let i=0;i<B;i++)word=b*word+BigInt((i*i+3*i+7)%16);targets.push(word);let trials=[];
   for(let prefix of [0n,S/2n,S-1n])for(let z of targets){
    const j=ceil(4n*a+4n*Qall*(K/S)*prefix-4n*Qall*z-Qall,4n*Qall*S);
    const lo=4n*Qall*(z+j*S)+Qall-4n*a,hi=lo+2n*Qall;
    A(lo*S>=prefix*den&&hi*S<=(prefix+1n)*den,"interior prefix");
    const start=ceil(lo*E0,den*step),end=ceil(hi*E0,den*step);let t=start,tries=0;
    while(t<end&&gcd(a+(Qall/E0)*K*step*t,Qall)!==1n&&tries<4096){t++;tries++}
    const found=t<end&&gcd(a+(Qall/E0)*K*step*t,Qall)===1n;if(!found){if(t<end)counts.exhaustedScans++;else A(!positive,"positive sieve bound contradicted");trials.push({prefix:prefix===0n?"zero":prefix===S-1n?"last":"middle",target:targets.indexOf(z),found:false,exhausted:t<end});continue}
    let k=step*t,A2=a+(Qall/E0)*K*k;
    A(k>=0n&&k<E0&&k%step===0n,"seed numerator");counts.admissibleAliases++;
    A(gcd(A2,Qall)===1n&&mod(A2-a,K)===0n&&mod(A2-a,Q)===0n,"same screen");counts.screenChecks++;
    A(mod(floor(A2,Qall),S)===z&&4n*mod(A2,Qall)>=Qall&&4n*mod(A2,Qall)<3n*Qall,"word");counts.wordChecks++;
    let x=add(neg[L],q(k,E0*step));A(x[1]%2n===1n,"actual backward state integral");counts.negativeRailChecks++;
    if(L>0){let y=add(neg[L],q(k+1n,E0*step));A(v(y[0])-v(y[1])===-4*L,"one numerator mutation");counts.negativeRailMutations++}
    trials.push({prefix:prefix===0n?"zero":prefix===S-1n?"last":"middle",target:targets.indexOf(z),found:true,tries});
   }
   out.push({B,L,depthFraction:L/B,logE0PerB:ln(E0)/B,sieveOrder:best.order,log10RelativeError:(ln(best.n)-ln(best.d))/Math.LN10,allWordsCertified:positive,found:trials.filter(x=>x.found).length,trials});
  }
 }
 return {counts,rows:out,notes:"Exact BigInt sieve comparisons, constructed interior completed blocks (positive source tail <1/4), actual backward rational-state integrality and one-numerator mutations. Chosen normalized real seed lift; unbounded integer lifts not covered. Log ratios display only."}
})(),null,2));
