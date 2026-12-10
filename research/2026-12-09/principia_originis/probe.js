function originisProbe(){
 const assert=(v,s)=>{if(!v)throw Error(s)};
 const mod=(a,m)=>(a%m+m)%m;
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const inv=(a,m)=>{let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}assert(r===1n,"inverse");return mod(x,m)};
 const pow=(a,n,m)=>{let r=1n%m;a=mod(a,m);while(n){if(n&1n)r=r*a%m;a=a*a%m;n>>=1n}return r};
 const phase=(a,d)=>2*Math.PI*Number((mod(a,d)<<52n)/d)/2**52;
 const rnd=x=>Math.round(x*1e10)/1e10;
 const Bs=[16,32,64,127,256,511,1024],maxN=2*Bs.at(-1)+1;
 const sieve=new Uint8Array(8*maxN+1);
 for(let p=2;p*p<sieve.length;p++)if(!sieve[p])for(let j=p*p;j<sieve.length;j+=p)sieve[j]=1;
 const ps=Array.from({length:sieve.length-2},(_,i)=>i+2).filter(p=>!sieve[p]);
 const terms=[[1,60],[4,-30],[5,-15],[6,-15]],weights={1:60,4:-30,5:-15,6:-15};
 const rows=[{a:0n,D:1n}];
 let a=0n,D=1n;
 const counts={sourceSteps:0,primeBirths:0,retardedPulses:0,terminalCharges:0,orderChecks:0,forbiddenChecks:0,prebirthChecks:0,binaryChecks:0,rootHistograms:0,lagCounts:0,firstMomentDiagnostics:0,secondMomentDiagnostics:0,mixtureDiagnostics:0,partitionCoefficients:0,capacityChecks:0};
 for(let n=1;n<=maxN;n++){
  let den=1n;for(const [j] of terms)den=lcm(den,BigInt(8*n-8+j));
  let num=0n;for(const [j,c] of terms)num+=BigInt(c)*den/BigInt(8*n-8+j);
  const g=gcd(num,den);num/=g;den/=g;assert(den%2n===1n,"odd forcing");
  const d=lcm(D,den);a=16n*a*(d/D)+num*(d/den);D=d;
  rows.push({a,D});counts.sourceSteps++;assert(D%rows[n-1].D===0n,"nested");counts.capacityChecks++;
 }
 const records=[];
 for(const B of Bs){
  const N=2*B+1,R=rows[N],g=gcd(R.a,R.D),q=R.D/g,A=R.a/g,K=16n**BigInt(N),bank=[];
  for(const p of ps){
   if(p<=Math.max(B,5)||p>8*B||p*p<=8*N)continue;
   const p0=BigInt(p),n0=p%8===1?(p+7)/8:p%8===5?(p+3)/8:(p+1)/4;
   if(n0>B||q%p0!==0n||q%(p0*p0)===0n)continue;
   assert(rows[n0-1].D%p0!==0n&&rows[n0].D%p0===0n,"birth");counts.primeBirths++;
   const c=mod(A*inv(q/p0,p0),p0);let ret=0n;
   for(let j=1;j*p<=8*N;j++){
    const addr=j*p,lane=addr%8;
    if(!(lane in weights))continue;
    const n=(addr+8-lane)/8;
    if(n>N)continue;
    ret=mod(ret+BigInt(weights[lane])*inv(BigInt(j),p0)*inv(pow(16n,BigInt(n),p0),p0),p0);counts.retardedPulses++;
   }
   assert(c!==0n&&ret===mod(c*inv(pow(16n,BigInt(N),p0),p0),p0),"retarded charge");counts.terminalCharges++;
   const f=Number(mod(-ret,p0));
   let o=1,v=16%p;while(v!==1){v=v*16%p;o++;assert(o<p,"order")}
   assert((p-1)%o===0&&pow(16n,BigInt(o),p0)===1n,"order certificate");counts.orderChecks++;
   if(o<Math.ceil(B**(1/3)))continue;
   bank.push({p,f,n0,o});
  }
  if(!bank.length){records.push({B,bank:0});continue}
  let W=[0,0];const sr=[],si=[];
  for(let n=B+1;n<=2*B;n++){const z=phase(rows[n].a,rows[n].D),r=Math.cos(z),i=Math.sin(z);sr.push(r);si.push(i);W[0]+=r/B;W[1]+=i/B}
  const pmin=bank[0].p,Tmin=Math.min(...bank.map(z=>z.o)),S=bank.reduce((s,z)=>s+z.p-2,0),single=[];
  for(const z of [...new Map([bank[0],bank.at(-1)].map(z=>[z.p,z])).values()]){
   const {p,f,n0,o}=z,p0=BigInt(p);
   for(const k of [...new Set([0,1,p-1,f,(f+1)%p])]){
    const kk=BigInt(k),aa=A+K*kk*(q/p0);
    assert((gcd(aa,q)===1n)===(k!==f),"denominator");counts.forbiddenChecks++;
    const row=rows[n0-1],num=row.a*p0+16n**BigInt(n0-1)*kk*row.D;
    assert((num%p0!==0n)===(k!==0),"prebirth");counts.prebirthChecks++;
    for(const n of [B,N]){const r=rows[n];assert(r.D%p0===0n&&mod(16n**BigInt(n)*kk*(r.D/p0),16n**BigInt(n))===0n,"binary");counts.binaryChecks++}
   }
   for(const h of [1,2,p]){const hist=new Uint8Array(p);for(let k=1;k<p;k++)if(k!==f)hist[h*k%p]++;
    if(h%p)assert(hist.every((v,j)=>v===(j===0||j===h*f%p?0:1)),"two-root exclusion");else assert(hist[0]===(p-2)%256,"root resonance");counts.rootHistograms++}
   let resonant=0;for(let d=o;d<B;d+=o)resonant+=B-d;
   const bound=1/B+2*resonant/(B*B)+2/(p-2);assert(bound<=1/B+1/o+2/(p-2)+1e-12,"lag bound");counts.lagCounts++;
   if(B<=256){
    let r=Number(pow(16n,BigInt(B+1),p0)),pows=[];
    for(let n=0;n<B;n++){pows.push(r);r=r*16%p}
    let re=0,im=0,ms=0;
    for(let k=1;k<p;k++)if(k!==f){let x=0,y=0;for(let n=0;n<B;n++){const w=2*Math.PI*(k*pows[n]%p)/p,c=Math.cos(w),s=Math.sin(w);x+=sr[n]*c-si[n]*s;y+=sr[n]*s+si[n]*c}x/=B;y/=B;re+=x/(p-2);im+=y/(p-2);ms+=(x*x+y*y)/(p-2)}
    let xr=0,xi=0,ms2=0;
    for(let t=0;t<B;t++){
     const w=2*Math.PI*(f*pows[t]%p)/p,c=(-1-Math.cos(w))/(p-2),s=-Math.sin(w)/(p-2);
     xr+=(sr[t]*c-si[t]*s)/B;xi+=(sr[t]*s+si[t]*c)/B;
     for(let j=0;j<B;j++){const d=(pows[t]-pows[j]+p)%p,v=2*Math.PI*(f*d%p)/p,cr=d===0?1:(-1-Math.cos(v))/(p-2),ci=d===0?0:-Math.sin(v)/(p-2);ms2+=((sr[t]*sr[j]+si[t]*si[j])*cr-(si[t]*sr[j]-sr[t]*si[j])*ci)/(B*B)}
    }
    assert(Math.hypot(re-xr,im-xi)<1e-10&&Math.hypot(re,im)<=2/(p-2)+1e-10,"first moment");counts.firstMomentDiagnostics++;
    assert(Math.abs(ms-ms2)<1e-9&&ms<=bound+1e-9,"second moment");counts.secondMomentDiagnostics++;
    single.push({p,o,mean:rnd(Math.hypot(re,im)),power:rnd(ms),bound:rnd(bound)})
   }
  }
  let poly=[1n];for(const z of bank.slice(0,8)){const d=BigInt(z.p-2),next=Array(poly.length+1).fill(0n);for(let j=0;j<poly.length;j++){next[j]+=poly[j];next[j+1]+=d*poly[j]}poly=next}
  assert(poly[0]===1n&&poly[1]===bank.slice(0,8).reduce((s,z)=>s+BigInt(z.p-2),0n),"partition");counts.partitionCoefficients+=2;
  const critical=[];
  for(const shift of [-2,0,2]){
   const t=Math.exp(-shift)/S,p0=Math.exp(-bank.reduce((s,z)=>s+Math.log1p((z.p-2)*t),0));
   let er=0,ei=0;const powers=bank.map(z=>Number(pow(16n,BigInt(B+1),BigInt(z.p))));
   for(let n=0;n<B;n++){let r=sr[n],i=si[n];for(let j=0;j<bank.length;j++){const z=bank[j],w=2*Math.PI*(powers[j]*z.f%z.p)/z.p,den=1+(z.p-2)*t,c=(1-t-t*Math.cos(w))/den,s=-t*Math.sin(w)/den;[r,i]=[r*c-i*s,r*s+i*c];powers[j]=powers[j]*16%z.p}er+=r/B;ei+=i/B}
   assert(Math.hypot(er-p0*W[0],ei-p0*W[1])<=(1-p0)*2/(pmin-2)+1e-10,"mixture");counts.mixtureDiagnostics++;
   critical.push({shift,p0:rnd(p0),limit:rnd(Math.exp(-Math.exp(-shift))),mean:rnd(Math.hypot(er,ei)),selectedPart:rnd(p0*Math.hypot(...W))})
  }
  records.push({B,bank:bank.length,logProductPerB:rnd(bank.reduce((s,z)=>s+Math.log(z.p),0)/B),S_scaled:rnd(S*Math.log(B)/(B*B)),minOrder:Tmin,selectedMean:rnd(Math.hypot(...W)),uniformPowerBound:rnd(1/B+1/Tmin+2/(pmin-2)),single,critical,birthProfile:[.125,.25,.5,.75,1].map(u=>({u,weightedFraction:rnd(bank.filter(z=>z.n0<=u*B).reduce((s,z)=>s+z.p-2,0)/S)}))})
 }
 return {schema:1,counts,records,notes:"Exact BigInt source, first-activation, unit, retarded-charge and modular-order assertions. Root count array uses uint8 (only resonant count is checked modulo 256). Trigonometric and log/critical outputs are floating diagnostics, not interval certificates. No selected normality inference."}
}
console.log(JSON.stringify(originisProbe(),null,2));
