// Native bilateral rail and prime-folding exact replay.
console.log(JSON.stringify((function railsProbe(){
 const A=(c,s)=>{if(!c)throw Error(s)},b=16n,abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m,gcd=(x,y)=>{x=abs(x);y=abs(y);while(y)[x,y]=[y,x%y];return x};
 const inv=(x,m)=>{if(m===1n)return 0n;let r=m,s=mod(x,m),t=0n,u=1n;while(s){let k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}A(r===1n,"inverse");return mod(t,m)};
 const q=(x,y=1n)=>{A(y!==0n,"zero denominator");if(y<0n){x=-x;y=-y}let d=gcd(x,y);return [x/d,y/d]},add=(x,y)=>q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),mul=(x,y)=>q(x[0]*y[0],x[1]*y[1]),neg=x=>[-x[0],x[1]],eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],v=x=>{if(!x)return Infinity;let t=0;while(x%2n===0n){x/=2n;t++}return t},vq=x=>v(x[0])-v(x[1]),res=(x,m)=>mod(x[0]*inv(x[1],m),m),bp=n=>n>=0?q(b**BigInt(n)):q(1n,b**BigInt(-n));
 function g(n,sg){n=BigInt(n);let t=sg===1?[[60n,1n,7n],[-30n,1n,4n],[-15n,1n,3n],[-15n,1n,2n]]:[[-60n,1n,6n],[-30n,1n,5n],[-30n,1n,4n],[15n,2n,1n]];return t.reduce((x,[a,d,r])=>add(x,q(a,d*(8n*n-r))),q(0n))}
 function poly(n,sg){n=BigInt(n);return sg===1?q(15n*(120n*n**2n-89n*n+16n),(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n)):q(-15n*(480n*n**3n-628n*n**2n+229n*n-16n),(2n*n-1n)*(4n*n-3n)*(8n*n-5n)*(8n*n-1n))}
 const counts={sourcePolynomials:0,reversedZeros:0,signedStates:0,railIsometries:0,reanchors:0,positiveMirror:0,negativeMirror:0,primeChargeValuations:0,reciprocity:0,primitivePairings:0,cutoffControls:0};
 const R={};for(let sg of [1,-1]){
   const m=new Map([[0,q(0n)]]);R[sg]=m;for(let i=1;i<=192;i++)m.set(i,add(mul(q(b),m.get(i-1)),g(i,sg)));
   for(let i=0;i>-192;i--)m.set(i-1,mul(q(1n,b),add(m.get(i),neg(g(i,sg)))));
   let sum=q(0n);for(let L=1;L<=128;L++){sum=add(sum,mul(bp(L-1),g(1-L,sg)));A(res(sum,b**BigInt(L))===0n,"negative zero congruence");counts.reversedZeros++}
   for(let n=-192;n<=192;n++){A(eq(g(n,sg),poly(n,sg)),"four pole collapse");counts.sourcePolynomials++;let x=m.get(n);A(vq(x)===v(BigInt(n)),"exact state valuation");A(n===0?x[0]===0n:n<0?x[0]<0n:BigInt(sg)*x[0]>0n,"oriented state sign");counts.signedStates++;
    for(let d of [1,2,3,16,31,64]){if(n+d>192)continue;A(vq(add(m.get(n+d),neg(x)))===v(BigInt(d)),"isometry");counts.railIsometries++}
   }
   for(let o=-40;o<=40;o++)for(let L=1;L<=12;L++){let x=add(m.get(o-L),neg(mul(bp(-L),m.get(o))));A((vq(x)>=0)===(v(BigInt(o))>=4*L),"relative root aperture");if(v(BigInt(o))<4*L)A(vq(x)===v(BigInt(o))-4*L,"defect valuation");counts.reanchors++}
 }
 const alpha=(n,sg)=>mul(bp(-n),R[sg].get(n));
 const Max=16384,prime=new Uint8Array(Max+1).fill(1);prime[0]=prime[1]=0;for(let p=2;p*p<=Max;p++)if(prime[p])for(let j=p*p;j<=Max;j+=p)prime[j]=0;
 const primes=Array.from({length:Max-1},(_,i)=>i+2).filter(p=>prime[p]);
 function pow(a,n,m){if(n<0){a=inv(a,m);n=-n}let r=1n;while(n){if(n%2)r=r*a%m;a=a*a%m;n=Math.floor(n/2)}return r}
 function pulseSum(N,p,side){
   let P=BigInt(p),total=0n,lo=side===1?1:-N+1,hi=side===1?N:0;
   for(let [d,c] of [[7,60n],[4,-30n],[3,-15n],[2,-15n]]){
     const r=Number(mod(BigInt(d)*inv(8n,P),P)),first=lo+Number(mod(BigInt(r-lo),P));
     for(let n=first;n<=hi;n+=p){let m=BigInt(8*n-d)/P;A(m!==0n&&m%P!==0n,"depth one pulse");total=mod(total+c*inv(m,P)*pow(b,-n,P),P)}
   }
   return side===1?total:mod(-total,P)
 }
 const rows=[];for(let N of [256,1024,4096,16384])for(let K=1;K<=12;K++){
   let ps=primes.filter(p=>K*p<=N&&(8*K+1)*p>8*N&&p>Math.max(8*K,7)&&p*p>8*N);if(!ps.length)continue;
   let survive=0,negSurvive=0,re=0,im=0,nplus=0,minus=0;
   for(let p of ps){let P=BigInt(p),sg=p%4===1?1:-1,ap=alpha(K,sg),am=alpha(-K,sg),cp=pulseSum(N,p,1),cm=pulseSum(N,p,-1);
    A(cp===res(ap,P),"positive terminal reflection");counts.positiveMirror++;A(cm===res(am,P),"negative terminal reflection");counts.negativeMirror++;
    if(cp!==0n)survive++;if(cm!==0n)negSurvive++;
    A(vq(ap)===v(BigInt(K))-4*K&&vq(am)===v(BigInt(K))+4*K,"two rail valuation");counts.primeChargeValuations++;
    let [u,d]=ap,j=mod(-u*inv(P,d),d);A(mod(j*P+u,d)===0n&&mod((j*P+u)/d,P)===cp,"reciprocity");counts.reciprocity++;
    if(sg===1){let t=2*Math.PI*Number(cp)/p;re+=Math.cos(t);im+=Math.sin(t);nplus++}else minus++;
   }
   rows.push({N,K,primes:ps.length,plus:nplus,minus,forwardSurvive:survive,backwardSurvive:negSurvive,plusH1MeanAbs:nplus?Math.hypot(re,im)/nplus:null});
 }
 for(let sg of [1,-1])for(let K=1;K<=24;K++)for(let h of [1n,2n,7n,16n,-3n])for(let k of [-7n,0n,1n,16n])for(let j of [0,Math.max(0,K-2),K-1,K]){
   let z=mul(bp(j),add(mul(q(h),alpha(K,sg)),mul(q(k),alpha(-K,sg))));
   let af=v(h)+v(BigInt(K))+4*j-4*K,ab=v(k)+v(BigInt(K))+4*j+4*K;
   if(af<ab)A(vq(z)===af,"mixed valuation dominance");
   if(af<=-3&&af<ab){let [u,d]=z;A(d%8n===0n&&u%2n!==0n,"primitive binary conductor");
    for(let a=1n;a<=31n;a+=2n){if(gcd(a,d)!==1n)continue;let a2=mod(a+d/2n,d);A(a2%4n===a%4n&&gcd(a2,d)===1n,"class preserving pairing");A(mod(-u*inv(a2,d)+u*inv(a,d),d)===d/2n,"opposite prime phase");counts.primitivePairings++}
   }
 }
 A(eq(mul(bp(1),alpha(1,1)),q(47n)),"spent forward depth");counts.cutoffControls++;
 return {counts,rows,notes:"All arithmetic comparisons exact. Prime-band h=1 magnitudes floating diagnostics only; no inference of asymptotic convergence from finite samples. Negative source is a declared rational continuation, minus family a companion, not original positive orbit."}
})(),null,2));
