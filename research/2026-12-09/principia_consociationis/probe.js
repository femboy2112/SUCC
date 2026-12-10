"use strict";
function probe(){
 const ck=(v,m)=>{if(!v)throw Error(m)},abs=a=>a<0n?-a:a,mod=(a,b)=>(a%b+b)%b;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function F(a,b=1n){a=BigInt(a);b=BigInt(b);ck(b!==0n,"den");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]}
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),sc=(a,k)=>F(a[0]*k,a[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sum=a=>a.reduce(add,F(0)),floor=a=>(a[0]-mod(a[0],a[1]))/a[1],frac=a=>sub(a,F(floor(a))),ceil=(a,b)=>(a+b-1n)/b;
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),u=0n,v=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}ck(r===1n,"unit");return mod(u,m)}
 function pow(a,k,m){let v=1n;for(;k>0n;k>>=1n){if(k&1n)v=mod(v*a,m);a=mod(a*a,m)}return mod(v,m)}
 function res(a,m){return mod(a[0]*inv(a[1],m),m)}
 function vp(a,p){a=abs(a);ck(a>0n,"positive valuation input");let k=0;while(a%p===0n){a/=p;k++}return k}
 function g(n){return sc(sum([F(4n,8n*n-7n),F(-2n,8n*n-4n),F(-1n,8n*n-3n),F(-1n,8n*n-2n)]),15n)}
 function gg(n){return sc(sum([F(4n,8n*n-7n),F(-1n,8n*n-3n),F(1n-3n*n,(2n*n-1n)*(4n*n-1n))]),15n)}
 const B=16n,bank=[7n,11n,13n,17n,19n,23n,29n,37n,41n,73n];
 const counts={sourceSteps:0,firstSecondCongruences:0,birthResidues:0,protectedClockSteps:0,terminalDepthChecks:0,transportUpdates:0,noInjectionChecks:0,periodicReadoutChecks:0,terminalCRTChecks:0,binaryGluingChecks:0,commonWindowArithmetic:0,regularDigitChecks:0,windingCRTRecoveries:0,codeDistanceControls:0,shortBudgetPrincipalChecks:0,shortBudgetRegularChecks:0,shortBudgetTerminalBounds:0,shortBudgetCollisions:0,orderLiftingChecks:0};
 const max=600,Rs=[F(0)],ds=[1n],powers=[1n],forces=[F(0)];
 for(let n=1;n<=max;n++){const x=g(BigInt(n));ck(eq(x,gg(BigInt(n)))&&x[1]%2n===1n,"literal source");forces[n]=x;Rs[n]=add(sc(Rs[n-1],B),x);ds[n]=lcm(ds[n-1],x[1]);powers[n]=B*powers[n-1];ck(Rs[n][0]>0n&&Rs[n][0]<3n*powers[n]*Rs[n][1],"source envelope");counts.sourceSteps++}
 const tpair=q=>q%4n===1n?[ceil(q,8n),ceil(4n*q,8n)]:[ceil(2n*q,8n),ceil(3n*q,8n)];
 for(const p of bank){
  let ord=1n,v=16n%p;while(v!==1n){v=v*16n%p;ord++}
  const c=vp(16n**ord-1n,p);
  for(let k=1;k<=5;k++){
   const q=p**BigInt(k),[t,s]=tpair(q),iv=inv(8n,q);
   const cand=[7n,4n,3n,2n].map(a=>mod(iv*a-1n,q)+1n).sort((x,y)=>x<y?-1:x>y?1:0);
   ck(t===cand[0]&&s===cand[1]&&t<s,"first and second injection");counts.firstSecondCongruences++;
   const a=g(t),r=res(sc(a,q),p),expected=q%8n===1n?mod(60n,p):q%8n===5n?mod(-15n,p):mod(-15n*inv(2n,p),p);
   ck(vp(a[1],p)===k&&r===expected&&r!==0n&&vp(g(s)[1],p)===k,"signed birth residue");counts.birthResidues++;
   if(t<=BigInt(max)){
    const end=Number(s-1n<BigInt(max)?s-1n:BigInt(max));
    for(let n=Number(t);n<=end;n++){ck(vp(Rs[n][1],p)===k&&res(sc(Rs[n],q),p)===mod(r*pow(16n,BigInt(n)-t,p),p),"protected birth transport");counts.protectedClockSteps++}
   }
   const T=ord*p**BigInt(Math.max(0,k-c));ck(pow(16n,T,q)===1n,"lift order");
   for(let divisor of [2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n,41n,73n])if(T%divisor===0n)ck(pow(16n,T/divisor,q)!==1n,"minimal order factor");
   counts.orderLiftingChecks++;
  }
 }
 function common(p,k,q,j){const a=p**BigInt(k),b=q**BigInt(j),lo=ceil(a>b?a:b,3n),hi=5n*(a<b?a:b)/12n;return {lo,hi}}
 const big=common(37n,6,73n,5),small=common(37n,2,41n,2);
 ck(big.lo===855242137n&&big.hi===863779830n,"37/73 window");
 ck(small.lo<=561n&&small.hi>=569n,"37/41 finite window");
 for(const [p,k,q,j,I] of [[37n,6,73n,5,big],[37n,2,41n,2,small]])for(const N of [I.lo,I.hi]){
   for(const [prime,depth] of [[p,k],[q,j]]){const [a,z]=tpair(prime**BigInt(depth));ck((N+1n)/2n>=a&&N<z,"whole half shell protected");counts.commonWindowArithmetic++}
 }
 const primes=[];for(let p=2;p<=4*max;p++){let yes=true;for(let j=2;j*j<=p;j++)if(p%j===0){yes=false;break}if(yes)primes.push(BigInt(p))}
 function crt(rs,ps){let x=0n,M=1n;for(let i=0;i<ps.length;i++){const p=ps[i];x+=M*mod((rs[i]-x)*inv(M,p),p);M*=p}return[x,M]}
 const reports=[];
 for(const N of [31,65,129,257,513,561,563,569,599]){
  const shell=(N-1)/2,begin=shell+1,zN=floor(Rs[N]),fN=frac(Rs[N]);
  let portSpecs=[];
  for(const p of bank){
   let k=0;while(tpair(p**BigInt(k+1))[0]<=BigInt(N))k++;
   ck(vp(ds[N],p)===k,"exact accumulated depth");counts.terminalDepthChecks++;
   if(k===0)continue;
   const Q=p**BigInt(k),l=Math.min(2,k),m=p**BigInt(l);
   // All low-readout functions are periodic on pieces with unchanged transported charges.
   portSpecs.push({p,k,Q,l,m});
   let prev=null,prevU=null;
   for(let n=begin;n<=N;n++){
    const r=res(sc(Rs[n],Q),m),u=mod(r*pow(inv(B,m),BigInt(n),m),m);
    if(prev!==null){
     const inc=mod(res(sc(forces[n],Q),m)*pow(inv(B,m),BigInt(n),m),m);
     ck(mod(u-prevU,m)===inc,"transport charge update");counts.transportUpdates++;
     const depth=Q/p**BigInt(l-1);
     const possible=[7n,4n,3n,2n].some(a=>(8n*BigInt(n)-a)%depth===0n);
     if(!possible){ck(u===prevU&&r===mod(B*prev,m),"no high-pole injection");counts.noInjectionChecks++}
    }
    prev=r;prevU=u;
   }
  }
  // Pair bank with one-digit ports, partition at the literal injection clocks.
  const joint=portSpecs.filter(s=>[7n,11n].includes(s.p)).map(s=>({...s,l:1,m:s.p}));
  let T=joint.reduce((t,s)=>lcm(t,s.p-1n),1n),seen=new Map(),cells=0,rows=0;
  for(let n=begin;n<N;n++){
   const cut=n===begin||joint.some(s=>[7n,4n,3n,2n].some(a=>(8n*BigInt(n)-a)%s.Q===0n));
   if(cut){seen=new Map();cells++}
   const key=String(BigInt(n)%T),val=joint.map(s=>String(res(sc(Rs[n],s.Q),s.m))).join(",");
   if(seen.has(key)){ck(seen.get(key)===val,"periodic joint readout");counts.periodicReadoutChecks++;rows++}
   seen.set(key,val);
  }
  // Terminal prime chart: use a divisor of the ACTUAL reduced denominator.
  let D=1n;for(const p of [3n,5n,37n,41n])D*=p**BigInt(vp(Rs[N][1],p));
  let E=Rs[N][1]/D,cd=mod(Rs[N][0]*inv(E,D),D),zz=floor(sub(Rs[N],F(cd,D)));
  ck(gcd(D,E)===1n&&eq(add(F(zz),add(F(cd,D),frac(sub(Rs[N],F(cd,D))))),Rs[N]),"terminal exact decomposition");counts.terminalCRTChecks++;
  for(let t=1;t<=shell;t++){
   const Q=powers[t],P=F(mod(cd*pow(inv(B,D),BigInt(t),D),D),D),W=F(mod(zz+cd*inv(D,Q),Q),Q);
   ck(eq(frac(add(P,W)),frac(F(zz*D+cd,D*Q))),"literal binary complement gluing");counts.binaryGluingChecks++;
  }
  // One extra regular digit at each newly admitted depth-one prime.
  const ps=primes.filter(p=>p>BigInt(N)&&p<=4n*BigInt(N)&&p>=7n&&p*p>8n*BigInt(N));
  const rr=[];let disagree=0,agreeProduct=1n;
  for(const p of ps){
   ck(tpair(p)[0]<=BigInt(N)&&vp(ds[N],p)===1,"admitted depth-one port");
   const v=res(sc(Rs[N],p),p*p),base=res(sc(fN,p),p*p),diff=mod(v-base,p*p);
   ck(diff%p===0n&&diff/p===mod(zN,p),"regular digit");rr.push(diff/p);counts.regularDigitChecks++;
   if(diff!==0n)disagree++;else agreeProduct*=p;
  }
  const [zcrt,prod]=crt(rr,ps),cap=3n*powers[N];
  ck(zcrt===mod(zN,prod),"winding CRT");
  if(prod>cap){ck(zcrt===zN,"unique winding recovery");counts.windingCRTRecoveries++}
  let pSmall=1n,upperAgree=0;for(const p of ps){if(pSmall*p>cap)break;pSmall*=p;upperAgree++}
  ck(zN%agreeProduct===0n&&disagree>=ps.length-upperAgree,"exact Hamming lower bound");counts.codeDistanceControls++;
  // An adjustable shellwise lock preserves all tested odd principal parts
  // and every specified extra digit with product M. This is not a fixed seed.
  const extras=[[7n,2],[37n,1],[73n,1]],M=extras.reduce((m,[p,k])=>m*p**BigInt(k),1n),J=zN/M*M;
  ck(zN-J>=0n&&zN-J<M,"closest lower winding multiple");
  for(const n of [begin,begin+Math.floor(shell/2),N-1,N]){
   const lock=sub(Rs[n],F(J,powers[N-n]));
   for(const s of portSpecs){
    ck(eq(F(res(sc(lock,s.Q),s.Q)),F(res(sc(Rs[n],s.Q),s.Q))),"all tested principal digits preserved");counts.shortBudgetPrincipalChecks++;
   }
   for(const [p,r] of extras){
    const k=vp(ds[N],p),Q=p**BigInt(k),m=Q*p**BigInt(r);
    ck(res(sc(lock,Q),m)===res(sc(Rs[n],Q),m),"extra digits preserved");counts.shortBudgetRegularChecks++;
   }
  }
  const lockedTerminal=sub(Rs[N],F(J));ck(lockedTerminal[0]>=0n&&lockedTerminal[0]<M*lockedTerminal[1],"small terminal lock");counts.shortBudgetTerminalBounds++;
  ck(M<=cap&&mod(J,M)===0n&&mod(M,M)===0n,"short aperture collision");counts.shortBudgetCollisions++;
  reports.push({N,shell,bankPrimes:ps.length,bankProductBits:prod.toString(2).length,windingBits:zN.toString(2).length,certifiedCapBits:cap.toString(2).length,uniqueRecovery:prod>cap,detectedLockPorts:disagree,certifiedMinimumDistance:ps.length-upperAgree,shortModulus:String(M),partitionCells:cells,repeatedPeriodChecks:rows});
 }
 return {status:"PASS",counts,commonWindows:{p37p73:{depths:[6,5],lo:String(big.lo),hi:String(big.hi),scope:"integer clock-window arithmetic only, not a source replay at these enormous clocks"},p37p41:{depths:[2,2],lo:String(small.lo),hi:String(small.hi)}},reports,scope:"exact integer/rational source and controls only; no numerical Baker constants, asymptotic cancellation, or full repository gate claims"};
}
console.log(JSON.stringify(probe(),null,2));
