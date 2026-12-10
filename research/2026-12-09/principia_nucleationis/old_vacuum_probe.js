function oldVacuumProbe(){
 const A=(x,s)=>{if(!x)throw Error(s)},b=16n;
 const mod=(a,m)=>(a%m+m)%m;
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const inv=(a,m)=>{if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}A(r===1n,"inverse");return mod(x,m)};
 const factor=(q,N)=>{let f=[];for(let p=3n;p<=BigInt(N)&&q>1n;p+=2n){if(q%p)continue;let Q=1n;while(q%p===0n){q/=p;Q*=p}f.push({p,Q})}A(q===1n,"factor");return f};
 const nlog=x=>{if(x<=0n)return null;let s=x.toString(2),l=s.length,k=Math.min(l,53);return (l-1)*Math.LN2+Math.log(Number("0b"+s.slice(0,k))/2**(k-1))};
 const rnd=x=>x===null?null:Math.round(x*1e9)/1e9;
 const phase=(a,d)=>2*Math.PI*Number((mod(a,d)<<52n)/d)/2**52;
 const ceil=(a,b)=>(a+b-1n)/b;
 const counts={oldUnitFamilies:0,oldUnitIntervals:0,oldSourceAliases:0,oldCarrierVertices:0,priorReadout:0,partialDepthCases:0,nonvacuous:0};
 for(const E of [9n,15n,45n,81n,105n,225n,315n,675n]){
  const f=factor(E,Number(E));
  for(let L=1n;L<=E;L++)if(E%L===0n){
   const full=f.filter(z=>L%z.Q===0n),D=E/L,C=b**3n*D,err=1n<<BigInt(full.length),tot=full.reduce((a,z)=>a/z.p*(z.p-1n),L);
   if(f.some(z=>L%z.p===0n&&L%z.Q!==0n))counts.partialDepthCases++;
   const ds=[{d:1n,mu:1n}];for(const z of full)for(const d of ds.slice())ds.push({d:d.d*z.p,mu:-d.mu});
   for(const u of [1n,E-1n]){
    const good=Array.from({length:Number(L)},(_,k)=>gcd(u+C*BigInt(k),E)===1n);
    A(good.filter(Boolean).length===Number(tot),"old unit density");counts.oldUnitFamilies++;
    for(const den of [1n,16n,25n,64n])for(const lo of [0n,den/2n,den-1n]){
     const start=ceil(lo*L,den),end=ceil((lo+1n)*L,den);let obs=0n;for(let k=start;k<end;k++)if(good[Number(k)])obs++;
     let sum=0n;for(const {d,mu} of ds){const r=mod(-u*inv(C,d),d),first=start+mod(r-start,d);sum+=mu*(first<end?1n+(end-1n-first)/d:0n)}
     A(sum===obs&&obs*den-tot<=err*den&&tot-obs*den<=err*den,"old interval IE");counts.oldUnitIntervals++;
    }
   }
  }
 }
 const Bs=[32,64,127,256,511,1024],rows=[],terms=[[1,60],[4,-30],[5,-15],[6,-15]];
 let a=0n,D=1n;
 for(let n=1;n<=2*Bs.at(-1)+1;n++){
  let d=1n;for(const [j] of terms)d=lcm(d,BigInt(8*n-8+j));
  let c=0n;for(const [j,w] of terms)c+=BigInt(w)*(d/BigInt(8*n-8+j));
  const g=gcd(c,d);c/=g;d/=g;
  const dn=lcm(D,d);a=b*a*(dn/D)+c*(dn/d);D=dn;rows.push({a,D})
 }
 const out=[];
 for(const B of Bs){
  const N=2*B+1,t=rows[N-1],g=gcd(t.a,t.D),a=t.a/g,q=t.D/g,f=factor(q,8*N);
  const Q=f.filter(z=>z.p===3n||z.p===5n).reduce((s,z)=>s*z.Q,1n),E=q/Q,fs=f.filter(z=>z.p!==3n&&z.p!==5n);
  const L=gcd(E,rows[B-1].D),full=fs.filter(z=>L%z.Q===0n),C=E/L,K=b**BigInt(N),u=mod(a*inv(Q,E),E),S=b**BigInt(B),tot=full.reduce((a,z)=>a/z.p*(z.p-1n),L),err=1n<<BigInt(full.length);
  const lo=tot/S-err;if(lo>0n)counts.nonvacuous++;
  let trials=[];
  for(let j=0;j<8;j++){
   let k=L*BigInt(j)/(13n*S),tries=0;
   while(k*S<L&&gcd(u+K*C*k,E)!==1n&&tries<8192){k++;tries++}
   if(k*S>=L||gcd(u+K*C*k,E)!==1n)continue;
   const a2=a+(q/L)*K*k;
   A(gcd(a2,q)===1n&&mod(a2-a,K)===0n&&mod(a2-a,Q)===0n,"old alias terminal");
   counts.oldSourceAliases++;counts.priorReadout++;
   let re=0,im=0;
   for(let n=B;n<=N;n++){
    const r=rows[n-1],p=b**BigInt(n);
    A(r.D%L===0n,"old charge active");
    const a2=r.a+p*k*(r.D/L);
    A(mod(a2-r.a,p)===0n,"native binary");
    counts.oldCarrierVertices++;
    if(n>B&&n<N){const z=phase(a2,r.D);re+=Math.cos(z);im+=Math.sin(z)}
   }
   trials.push({j,tries,mean:rnd(Math.hypot(re,im)/B)})
  }
  out.push({B,logOldPerB:rnd(nlog(L)/B),logTerminalPerB:rnd(nlog(E)/B),partialPrimeDepths:fs.filter(z=>L%z.p===0n&&L%z.Q!==0n).length,logPrefixFiberLowerPerB:lo>0n?rnd(nlog(lo)/B):null,logLipschitzSamplingErrorPerB:rnd((2*B*Math.log(16)+nlog(err)-nlog(tot))/B),trials})
 }
 return {counts,rows:out,notes:"Exact integer partial-depth unit counts and source-preserving aliases on all native active grids from clock B onward. The comparison states do not retain the literal zero seed or its pre-B activation history. Seed diagnostics are deterministic, not independent random samples. Log capacity and mean diagnostics use floating arithmetic."}
}
console.log(JSON.stringify(oldVacuumProbe(),null,2));
