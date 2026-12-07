// Run: node quartic_probe.js. Exact finite BBP and mixed quartic calibration.
function quarticProbe(){
 const ok=(v,m)=>{if(!v)throw Error(m)},mod=(a,b)=>((a%b)+b)%b,abs=a=>a<0n?-a:a;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,m)}
 function pow(a,e,m){let z=1n;a=mod(a,m);while(e){if(e&1n)z=z*a%m;a=a*a%m;e>>=1n}return z%m}
 const vp=(v,p,r)=>{let k=0;while(k<r&&v%p===0n){v/=p;k++}return k};
 const bin=(t,k)=>{let a=1n;for(let j=1;j<=k;j++)a=a*(t-BigInt(j-1))/BigInt(j);return a}
 const primes=[5n,37n,73n],W=[4n,0n,0n,-2n,-1n,-1n,0n,0n],d=16n;
 function depth(n,p){let k=0,q=1n;while(q*p<=8n*n){q*=p;k++}return {k,q}}
 function prefix(n,p,T,Q){let z=0n;for(let m=T;m<=8n*n;m+=T){const w=W[Number((m-1n)%8n)];if(!w)continue;let u=m,v=Q;while(u%p===0n){u/=p;v/=p}ok(v>0n,"scale");z=mod(z+w*v*inv(u,Q)*pow(16n,n-(m+7n)/8n,Q),Q)}return z}
 function row(n0,p){let {k,q}=depth(n0,p),T=q/p,a=mod(prefix(n0+d,p,T,q)-prefix(n0,p,T,q),q),nu=vp(a,p,k),r=k-nu,s=Math.floor((r-1)/4);return {p,k,q,T,a,nu,r,s,Q:p**BigInt(r),unit:a/p**BigInt(nu),valid:s>=1&&4*s<r&&r<=5*s}}
 let sourceSamples=0,polynomialChecks=0,leadingChecks=0,mutationRejections=0,differenceChecks=0;
 function evaluate(v,t,h,degree=4){let u=0n;for(let k=0;k<=degree;k++)u=mod(u+v.unit*h*bin(t,k)*pow(v.g-1n,BigInt(k),v.Q),v.Q);return u}
 function checkJoint(vs,hs,ts){
   const Q=vs.reduce((a,v)=>a*v.Q,1n);
   let lc=0n,expected=1n;
   for(let i=0;i<vs.length;i++){
     const v=vs[i],h=hs[i],a=mod(h*v.unit*pow(v.g-1n,4n,v.Q)*inv(24n,v.Q),v.Q);
     const ex=Math.max(0,v.r-4*v.s-vp(h,v.p,v.r));
     ok(v.Q/gcd(a,v.Q)===v.p**BigInt(ex),"local fourth coefficient denominator");
     lc+=a*(Q/v.Q);expected*=v.p**BigInt(ex);
   }
   ok(Q/gcd(lc,Q)===expected,"no cross-prime leading cancellation");leadingChecks++;
   const seq=[];
   for(const t of ts){
     let actual=0n,pol=0n,low=0n;
     for(let i=0;i<vs.length;i++){
       const v=vs[i],h=hs[i],x=mod(v.unit*h*pow(v.g,t,v.Q),v.Q);
       const y=evaluate(v,t,h);ok(x===y,"exact binomial truncation");polynomialChecks++;
       actual+=x*(Q/v.Q);pol+=y*(Q/v.Q);low+=evaluate(v,t,h,3)*(Q/v.Q);
     }
     ok(mod(actual-pol,Q)===0n,"mixed polynomial");
     if(t===4n&&expected>1n){ok(mod(actual-low,Q)!==0n,"deleted quartic rejected");mutationRejections++}
     seq.push(mod(actual,Q));
   }
   // Four consecutive differences at t=0, independent of the later samples.
   const df=mod(seq[4]-4n*seq[3]+6n*seq[2]-4n*seq[1]+seq[0],Q);
   ok(df===mod(24n*lc,Q)&&Q/gcd(df,Q)===expected,"exact signed fourth difference");differenceChecks++;
   return String(expected)
 }
 const giant=[];
 for(const n0 of [10n**18n+123n,10n**24n+457n,10n**30n+789n]){
   const vs=primes.map(p=>row(n0,p)),rec={clock:String(n0),places:vs.map(v=>({p:String(v.p),available:v.k,loss:v.nu,reducedDepth:v.r,stepDepth:v.s,quartic:v.valid}))};
   if(!vs.every(v=>v.valid)){rec.applicable=false;giant.push(rec);continue}
   const step=9n*vs.reduce((a,v)=>a*v.p**BigInt(v.s-1),1n),end=n0+11n*step+d;
   const free=vs.every(v=>depth(end,v.p).k===v.k&&8n*end/v.T===8n*n0/v.T);
   rec.step=String(step);rec.free=free;rec.applicable=free;
   if(!free){giant.push(rec);continue}
   for(const v of vs){v.g=pow(16n,step,v.Q);ok(vp(v.g-1n,v.p,v.r)===v.s,"actual stride valuation")}
   const ts=[0n,1n,2n,3n,4n,5n,7n,11n];
   for(const t of ts)for(const v of vs){
     const n=n0+t*step,a=mod(prefix(n+d,v.p,v.T,v.q)-prefix(n,v.p,v.T,v.q),v.q);
     ok(a%v.p**BigInt(v.nu)===0n&&a/v.p**BigInt(v.nu)===mod(v.unit*pow(v.g,t,v.Q),v.Q),"direct selected source polynomial input");sourceSamples++;
   }
   rec.leadingDenominators=[[1n,1n,1n],[5n,37n,73n],[0n,-2n,3n]].map(h=>checkJoint(vs,h,ts));
   giant.push(rec);
 }
 let synthetic=0;const examples=[];
 const admissible=[];
 for(const r of [5,9,10,13,15,20,21,25])for(let s=1;4*s<r;s++)if(r<=5*s)admissible.push({r,s});
 for(let j=0;j<admissible.length;j++){
   const vs=primes.map((p,i)=>{let {r,s}=admissible[(j+i)%admissible.length];return {p,r,s,Q:p**BigInt(r),unit:BigInt(2+i)}});
   const step=9n*vs.reduce((a,v)=>a*v.p**BigInt(v.s-1),1n);
   for(const v of vs){v.g=pow(16n,step,v.Q);ok(vp(v.g-1n,v.p,v.r)===v.s,"synthetic exact step")}
   for(const hs of [[1n,1n,1n],[-1n,2n,-3n],primes,[0n,1n,0n],vs.map(v=>v.p**BigInt(v.r-4*v.s))]){
     let q=checkJoint(vs,hs,[0n,1n,2n,3n,4n,5n,7n,11n,31n]);synthetic++;
     if(j===0)examples.push({h:hs.map(String),q})
   }
 }
 return {giant,sourceSamples,admissibleDepthPairs:admissible,synthetic,polynomialChecks,leadingChecks,mutationRejections,differenceChecks,examples};
}
console.log(JSON.stringify(quarticProbe(),null,2));
