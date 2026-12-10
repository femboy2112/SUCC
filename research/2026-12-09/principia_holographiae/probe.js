function probe(){
 const A=(x,s)=>{if(!x)throw Error(s)};
 const mod=(a,m)=>((a%m)+m)%m;
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const inv=(a,m)=>{if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}A(r===1n,"inverse");return mod(x,m)};
 const floor=(a,b)=>(a-mod(a,b))/b;
 const factor=(q,N)=>{let out=[];for(let p=3n;p<=BigInt(N)&&q>1n;p+=2n){if(q%p)continue;let Q=1n;while(q%p===0n){Q*=p;q/=p}out.push({p,Q})}A(q===1n,"factor envelope");return out};
 const phi=f=>f.reduce((a,z)=>a*(z.Q-z.Q/z.p),1n);
 const nlog=x=>{if(x<=0n)return null;const s=x.toString(2),l=s.length,k=Math.min(l,53);return (l-1)*Math.LN2+Math.log(Number("0b"+s.slice(0,k))/2**(k-1))};
 const rnd=x=>x===null?null:Math.round(x*1e8)/1e8;
 const counts={referenceFiber:0,inclusionExclusion:0,sourceSteps:0,sourceOdd:0,births:0,screenAlias:0,screenVertices:0,screenDigits:0,conditionalHistograms:0,intervalDFT:0,weightedProjection:0,entropyChain:0,gravityNull:0};
 for(const E of [1,3,5,9,15,21,25,27,35,45,63,81,105,125,225,315]){
  const f=factor(BigInt(E),E),ph=Number(phi(f));
  for(const S of [2,4,8,16,32,64,128]){
   const hist=Array(S).fill(0),full=Array(S).fill(0);
   for(let u=0;u<E;u++){full[u%S]++;if(gcd(BigInt(u),BigInt(E))===1n)hist[u%S]++}
   A(hist.reduce((a,b)=>a+b,0)===ph,"totient");
   const ds=[{d:1,mu:1}];for(const z of f)for(const x of ds.slice())ds.push({d:x.d*Number(z.p),mu:-x.mu});
   for(let r=0;r<S;r++){
    A(full[r]===Math.floor(E/S)||full[r]===Math.ceil(E/S),"full balanced");counts.referenceFiber++;
    let total=0;
    for(const {d,mu} of ds){const j=Number(mod(-BigInt(r)*inv(BigInt(S),BigInt(d)),BigInt(d)));const first=r+S*j;total+=mu*(first>=E?0:Math.floor((E-1-first)/(S*d))+1)}
    A(total===hist[r]&&Math.abs(total-ph/S)<=2**f.length+1e-10,"unit count");counts.inclusionExclusion++;
   }
  }
 }
 let a=0n,D=1n;const snap={},Bs=[32,64,127,256,511,1024],want=new Set(Bs.map(B=>2*B+1)),terms=[[1,60],[4,-30],[5,-15],[6,-15]];
 for(let n=1;n<=2*Bs.at(-1)+1;n++){
  let den=1n;for(const [j] of terms)den=lcm(den,BigInt(8*n-8+j));
  let num=0n;for(const [j,c] of terms)num+=BigInt(c)*(den/BigInt(8*n-8+j));
  const g=gcd(num,den);num/=g;den/=g;A(den%2n===1n,"odd forcing");counts.sourceOdd++;
  const d=lcm(D,den);a=16n*a*(d/D)+num*(d/den);if(d>D)counts.births++;D=d;counts.sourceSteps++;
  if(want.has(n)){const g=gcd(a,D);snap[n]={a:a/g,q:D/g,D}}
 }
 const phase=(n,d)=>2*Math.PI*Number((mod(n,d)<<52n)/d)/2**52;
 const entropy=(m,n)=>{let z=0;for(const c of m.values()){const p=c/n;z-=p*Math.log(p)}return z};
 const add=(m,k)=>m.set(k,(m.get(k)||0)+1);
 function histogram(rows,M,K,J){
  const cells=new Map(),j=new Map(),aj=new Map(),yj=new Map(),ayj=new Map();
  for(const x of rows){const l=x.t%J,key=l*K+x.Y;if(!cells.has(key))cells.set(key,{n:0,A:new Map()});const c=cells.get(key);c.n++;add(c.A,x.A);add(j,l);add(aj,l*M+x.A);add(yj,key);add(ayj,key*M+x.A)}
  let num=0,HAY=0;
  for(const c of cells.values()){for(const v of c.A.values())num+=Math.abs(M*v-c.n);num+=(M-c.A.size)*c.n;HAY+=c.n*entropy(c.A,c.n)/rows.length}
  const HA=entropy(aj,rows.length)-entropy(j,rows.length),HY=entropy(yj,rows.length)-entropy(j,rows.length),MI=HA-HAY;
  A(Math.abs(HAY-(entropy(ayj,rows.length)-entropy(yj,rows.length)))<1e-9&&MI>=-1e-9&&MI<=HY+1e-9,"entropy chain");counts.entropyChain++;counts.conditionalHistograms++;
  return {J,M,K,TVnumerator:num,TVdenominator:2*rows.length*M,TV:rnd(num/(2*rows.length*M)),conditionalEntropy:rnd(HAY),conditionalMI:rnd(MI)}
 }
 const data=[];
 for(const B of Bs){
  const N=2*B+1,S=16n**BigInt(B),K=16n**BigInt(N),{a,q,D}=snap[N],f=factor(q,8*N);
  const Q=f.filter(z=>z.p===3n||z.p===5n).reduce((p,z)=>p*z.Q,1n),E=q/Q,rest=f.filter(z=>z.p!==3n&&z.p!==5n),ph=phi(rest),err=1n<<BigInt(rest.length);
  const c=mod(a*inv(E,Q),Q),u=mod(a*inv(Q,E),E),vb=mod(a*inv(q,K),K),w=mod(vb-u*inv(E,S),S),z=(a-c*E-u*Q)/q;
  A(w===mod(z+c*inv(Q,S),S),"selected screen");
  let u2=null;for(let j=1n;j<=4096n;j++){for(const v of [u+j*S,u-j*S])if(v>=0n&&v<E&&gcd(v,E)===1n){u2=v;break}if(u2!==null)break}
  let alias=false;
  if(u2!==null){
   A(u2!==u&&mod(u2-u,S)===0n,"distinct hidden reality");
   const ar=mod(c*E+u2*Q,q),a2=ar+q*mod(vb-ar*inv(q,K),K);
   A(gcd(a2,q)===1n&&mod(a2-a,K)===0n&&D%q===0n,"exact denominator/elapsed binary");
   A(mod(a2*inv(E,Q),Q)===c&&mod(a2*inv(Q,E),E)===u2,"same primary/different omitted");
   const z2=(a2-c*E-u2*Q)/q,w2=mod(vb-u2*inv(E,S),S);
   A(w2===w&&mod(z2-z,S)===0n,"same screen");counts.screenAlias++;alias=true;
   let d=1n,p=c;const ib=inv(16n,Q);
   for(let t=1;t<=B;t++){
    d*=16n;p=mod(p*ib,Q);const F=mod(w,d),num=mod(p*d+Q*F,d*Q);
    A(num===mod(z*Q+c,d*Q)&&num===mod(z2*Q+c,d*Q),"same grouped phase");
    // The omitted fraction u/E becomes u*Q on the common denominator q*d.
    A(mod(a-(num*E+u*Q),q*d)===0n&&mod(a2-(num*E+u2*Q),q*d)===0n,"exact real difference");
    counts.screenVertices++;
    if(t>=2){const M=256n;A(M*num/(Q*d)===mod(floor(z,d/M),M)&&mod(floor(z,d/M),M)===mod(floor(z2,d/M),M),"visible block");counts.screenDigits++}
   }
  }
  const nuisance=f.filter(z=>z.p===7n||z.p===11n).reduce((v,z)=>v*z.Q,1n),cy=mod(a*inv(q/nuisance,nuisance),nuisance),Q7=f.find(z=>z.p===7n)?.Q||1n,c7=mod(a*inv(q/Q7,Q7),Q7);
  let p=c,r=cy,p7=c7;const ib=inv(16n,Q),iy=inv(16n,nuisance),i7=inv(16n,Q7),rows=[];
  for(let t=1;t<=B;t++){p=mod(p*ib,Q);r=mod(r*iy,nuisance);p7=mod(p7*i7,Q7);rows.push({t,p,p7,A:Number(16n*p/Q),Y:Number(4n*r/nuisance),Z7:Number(4n*p7/Q7)})}
  const labels=[1,4,16].filter(J=>J<=B/2).map(J=>histogram(rows,16,4,J));
  if(Q7<=511n){
   const d=Number(Q7),coefs=[];
   for(let j=0;j<4;j++){
    const f=Array.from({length:d},(_,x)=>Math.floor(4*x/d)===j?1:0),cf=[];
    for(let k=0;k<d;k++){let r=0,i=0;for(let x=0;x<d;x++)if(f[x]){r+=Math.cos(2*Math.PI*k*x/d);i-=Math.sin(2*Math.PI*k*x/d)}cf.push([r/d,i/d])}
    const l1=cf.reduce((s,z)=>s+Math.hypot(...z),0);A(l1<=3+Math.log(d)+1e-8,"interval DFT l1");
    for(let x=0;x<d;x++){let r=0,i=0;for(let k=0;k<d;k++){const [u,v]=cf[k],c=Math.cos(2*Math.PI*k*x/d),s=Math.sin(2*Math.PI*k*x/d);r+=u*c-v*s;i+=u*s+v*c}A(Math.abs(r-f[x])<1e-8&&Math.abs(i)<1e-8,"DFT inversion");counts.intervalDFT++}
    coefs.push(l1)
   }
   for(const h of [1,2,3])for(const J of [1,4]){
    const ns=Array(J).fill(0);for(const x of rows)ns[x.t%J]++;
    function power(k,j){const cs=Array.from({length:J},()=>[0,0]);for(const x of rows){if(j!==null&&x.Z7!==j)continue;const p=phase(BigInt(h)*x.p,Q)+phase(BigInt(k)*x.p7,Q7),z=cs[x.t%J];z[0]+=Math.cos(p);z[1]+=Math.sin(p)}return cs.reduce((s,z,i)=>s+(z[0]**2+z[1]**2)/(B*ns[i]),0)}
    let maxD=0;for(let k=0;k<d;k++)maxD=Math.max(maxD,power(k,null));
    for(let j=0;j<4;j++){A(power(0,j)<=coefs[j]**2*maxD+1e-8,"weighted projection");counts.weightedProjection++}
   }
  }
  const low=ph/S-err,high=ph/S+err+1n;
  data.push({B,logDenPerB:rnd(nlog(q)/B),logRealityPerB:rnd(nlog(E)/B),hiddenUnitLowerLogPerB:low>0n?rnd(nlog(low)/B):null,hiddenUnitUpperLogPerB:rnd(nlog(high)/B),omittedPrimeCount:rest.length,alias,extraReadoutModulus:nuisance.toString(),labels})
 }
 // Connection at the fixed-rank horizon, using integer-scaled rational algebra.
 for(let r=2n;r<=64n;r++){
  // y=Y/2. dx/da=-r*y/(r-1) at a=1.
  const Y=2n*r-1n;
  // Multiply null equation by (r-1)*Y^2: equivalent simplified identity.
  A(r*(r-1n)-r*Y+r*r===0n,"null direction");
  const gammaNum=4n*r*(r-1n)*(r-1n)-2n*r*r*Y;
  A(gammaNum===-2n*r*(3n*r-2n)&&gammaNum<0n,"null connection");counts.gravityNull++;
 }
 return {schema:1,counts,rows:data,notes:"Exact integer source, unit-fiber, CRT, visible word and null algebra. Entropies, logarithms and DFT checks are floating diagnostics. Aliases change the rational seed with the same forcing and exact terminal reduced denominator; they share the grouped proxy, not the full real phase. The first attempted probe incorrectly omitted Q multiplying u at the common denominator and aborted; corrected above."}
}
console.log(JSON.stringify(probe(),null,2));
