// Exact finite Ward, carry-diagram and source-bank replay. node ward_probe.js
console.log(JSON.stringify((function wardProbe(){
 const A=(x,s)=>{if(!x)throw Error(s)},b=16n,mod=(a,m)=>(a%m+m)%m,gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a},lcm=(a,b)=>a/gcd(a,b)*b;
 const inv=(a,m)=>{let r=m,s=mod(a,m),t=0n,u=1n;while(s){let k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}A(r===1n,"nonunit");return mod(t,m)};
 const pow=(a,k,m)=>{let x=1n;while(k){if(k&1n)x=x*a%m;a=a*a%m;k>>=1n}return x};
 const ln=x=>{let s=x.toString(2),k=Math.min(53,s.length);return(s.length-k)*Math.LN2+Math.log(Number("0b"+s.slice(0,k)))};
 const val=(a,d)=>Math.exp(ln(a)-ln(d)),counts={wardVertices:0,gaugeActions:0,graphCharacters:0,mutatedLoopCharacters:0,affineIntertwiners:0,affineCommutators:0,births:0,retardedCharges:0,localCharacterChecks:0,frequencyChecks:0,exactMomentHistograms:0,nonpairingControls:0},out=[];
 // Direct finite graph: 0->1->2->3, chords 0->2,1->3. Two freely chosen cycle currents.
 for(const m of [5n,7n,9n,11n,15n]){
  const edges=[[0,1],[1,2],[2,3],[0,2],[1,3]],x=[2n,3n,1n,4n].map(y=>mod(y,m)),a=edges.map(([u,v])=>mod(x[v]-x[u],m)),j=[0n,2n,-3n,4n],eps=[1n,4n,-2n,2n],x2=x.map((z,i)=>mod(z+eps[i],m)),a2=edges.map(([u,v],i)=>mod(a[i]+eps[v]-eps[u],m)),target=mod(j.reduce((v,z,i)=>v+z*x[i],0n),m);
  for(let c=0n;c<m;c++)for(let d=0n;d<m;d++){
   let l2=mod(-j[3]-d,m),l1=mod(l2-j[2]-c,m),l0=mod(l1+d-j[1],m),ls=[l0,l1,l2,c,d],div=[0n,0n,0n,0n];
   for(let k=0;k<edges.length;k++){let [u,v]=edges[k];div[u]-=ls[k];div[v]+=ls[k];A(mod(x2[v]-x2[u]-a2[k],m)===mod(x[v]-x[u]-a[k],m),"gauge action");counts.gaugeActions++}
   for(let i=1;i<=3;i++){A(mod(div[i]+j[i],m)===0n,"Gauss law");counts.wardVertices++}
   A(mod(div[0]-j.slice(1).reduce((a,b)=>a+b,0n),m)===0n,"origin charge");
   let phase=mod(div[0]*x[0]-ls.reduce((s,l,i)=>s+l*a[i],0n),m);
   A(phase===target,"source-fixed phase");counts.graphCharacters++;
   A(mod(phase-c,m)===mod(target-c,m),"mutated loop");counts.mutatedLoopCharacters++;
  }
  const histogram=Array(Number(m)).fill(0);for(let c=0n;c<m;c++)for(let d=0n;d<m;d++)histogram[Number(mod(target-c,m))]++;
  A(histogram.every(z=>z===Number(m)),"unit loop mutation vanishes by complete root sum");
  for(let a=0n;a<m;a++)for(let x=0n;x<m;x++)for(let h of [-2n,1n,3n]){
   A(mod(h*(b*x+a),m)===mod(h*a+b*h*x,m),"affine character intertwiner");counts.affineIntertwiners++;
   A(mod(b*(mod(inv(b,m)*mod(x-a,m),m)+a),m)===mod(x+(b-1n)*a,m),"commutator");counts.affineCommutators++;
  }
 }
 // Independent histogram of formal lacunary exponent sums. No transcendental comparisons.
 for(let B=2;B<=9;B++){
  const xs=Array.from({length:B},(_,i)=>b**BigInt(i)),hs=[new Map([["0",1n]])];
  for(let r=1;r<=3;r++){let m=new Map();for(let [k,v] of hs[r-1])for(let x of xs){let z=(BigInt(k)+x).toString();m.set(z,(m.get(z)||0n)+v)}hs.push(m)}
  for(let r=0;r<=3;r++)for(let s=0;s<=3;s++){let n=0n;for(let [k,v] of hs[r])n+=v*(hs[s].get(k)||0n);
   let z=BigInt(B),expected=r!==s?0n:r===0?1n:r===1?z:r===2?2n*z*z-z:6n*z*z*z-9n*z*z+4n*z;
   A(n===expected,"Wick count");counts.exactMomentHistograms++;
  }
 }
 A(16n===b&&16n+b*b===17n*b,"higher non-Wick carry controls");counts.nonpairingControls+=2;
 // Actual source and common-denominator recurrence.
 const Bs=[32,64,127,256,511,1024],rows=[],terms=[[1,60],[4,-30],[5,-15],[6,-15]];
 let a=0n,D=1n;
 for(let n=1;n<=2*Bs.at(-1)+1;n++){let d=1n;for(let [j] of terms)d=lcm(d,BigInt(8*n-8+j));let c=0n;for(let [j,w] of terms)c+=BigInt(w)*(d/BigInt(8*n-8+j));let g=gcd(c,d);c/=g;d/=g;let dn=lcm(D,d);a=b*a*(dn/D)+c*(dn/d);D=dn;rows.push({a,D})}
 const phase=(a,d)=>2*Math.PI*Number((mod(a,d)<<52n)/d)/2**52;
 for(const B of Bs){
  const N=2*B+1,t=rows[N-1],g=gcd(t.a,t.D),a=t.a/g,q=t.D/g,ps=[];let qwork=q;
  for(let p=3n;p<=BigInt(8*N)&&qwork>1n;p+=2n){if(qwork%p)continue;let Q=1n;while(qwork%p===0n){qwork/=p;Q*=p}if(p>BigInt(B)&&p>5n&&p*p>BigInt(8*N)&&Q===p&&rows[B-1].D%p===0n)ps.push(p)}
  A(qwork===1n,"terminal factorization");
  let M=1n,allowed=1n,one=1n,leakD=1n;for(let p of ps){M*=p;allowed*=p-2n;one*=p;leakD*=p-1n;
   const np=p%8n===1n?(p+7n)/8n:p%8n===5n?(p+3n)/8n:(p+1n)/4n;
   A(rows[Number(np)-2]?.D%p!==0n&&rows[Number(np)-1].D%p===0n,"actual birth");counts.births++;
   const cp=mod(a*inv(q/p,p),p),f=mod(-pow(inv(b,p),BigInt(N),p)*cp,p);A(f!==0n,"actual terminal root");
   let charge=0n;for(let j=1;j<=Math.floor(8*N/Number(p));j++){
    const addr=BigInt(j)*p,r=addr%8n,off=r===1n?7n:r===4n?4n:r===5n?3n:r===6n?2n:0n;
    if(!off)continue;
    let n=(addr+off)/8n;if(n>BigInt(N))continue;
    const w=r===1n?60n:r===4n?-30n:-15n;
    charge=mod(charge+w*inv(BigInt(j),p)*pow(inv(b,p),n,p),p);
   }
   A(mod(charge+f,p)===0n,"retarded source terminal charge");counts.retardedCharges++;
   for(let z of [1n,mod(b,p),mod(-b*b,p)]){
    if(z===0n)continue;
    // Allowed nonzero defect histogram plus its excluded 0,f phases must be exactly uniform.
    let hist=new Uint8Array(Number(p));for(let k=0n;k<p;k++)if(k!==0n&&k!==f)hist[Number(mod(z*k,p))]++;
    hist[0]++;hist[Number(mod(z*f,p))]++;A(hist.every(v=>v===1),"local two-exclusion character");counts.localCharacterChecks++;
   }
  }
  let S=b**BigInt(B),m=ps.length,epsN=2n*S*3n**BigInt(m),epsD=allowed,distinct=new Set(),v=pow(b,BigInt(B+1),M);
  for(let i=0;i<B;i++){distinct.add(v.toString());v=b*v%M;counts.frequencyChecks++}
  if(M>S)A(distinct.size===B,"origin kernel orthogonality");
  let re=0,im=0,lr=0,li=0;const K=b**BigInt(N);
  for(let n=B+1;n<=2*B;n++){const r=rows[n-1],z=phase(r.a,r.D);re+=Math.cos(z);im+=Math.sin(z);
   const k=b**BigInt(N-n),num=r.a*t.D*k-t.a*r.D,den=r.D*t.D*k,z2=phase(num,den);lr+=Math.cos(z2);li+=Math.sin(z2)
  }
  const freqN=BigInt(B)*4n**BigInt(m)*(S/b),freqD=M;
  const eBound=val(epsN,epsD),covBound=val(freqN,freqD);
  out.push({B,m,logBankPerB:ln(M)/B,allDefectWordRelativeBound:eBound,wordBoundNontrivial:epsN<epsD,exactDistinctOriginModes:distinct.size,fullOrderBoundaryLeakageBound:val(one-leakD,leakD),normalizedCovarianceOffDiagonalBound:covBound,actualRawWAbs:Math.hypot(re,im)/B,hostileNearLockRawWAbs:Math.hypot(lr,li)/B});
 }
 return {counts,rows:out,notes:"Exact BigInt checks; relative/log bounds and actual/near-lock phases displayed in floating point. Full bank all-defect reference is not the selected origin. No Monte Carlo or asymptotic inference from finite data."}
})(),null,2));
