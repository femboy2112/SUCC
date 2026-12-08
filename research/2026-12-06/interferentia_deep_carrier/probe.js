// Run: node probe.js. Exact rational/modular source and finite group calibration.
function deepProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"den");if(b<0n){a=-a;b=-b;}let g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=a=>sub(a,R(floor(a)));
 function inv(a,b){let r=b,s=mod(a,b),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"inverse");return mod(x,b)}
 function pow(a,e,m){let z=1n;a=mod(a,m);while(e){if(e&1n)z=z*a%m;a=a*a%m;e>>=1n}return z%m}
 function val(x,p,L){let a=0;while(a<L&&x%p===0n){a++;x/=p}return a}
 function dep(n,p){let k=0,q=1n;while(q*p<=8n*n){q*=p;k++}return{k,q}}
 const W=[4n,0n,0n,-2n,-1n,-1n,0n,0n],d=16;
 function force(n,q=1n){let a=R(0);for(let j=0;j<8;j++){let m=8n*(BigInt(n)-1n)+BigInt(j+1);if(W[j]&&m%q===0n)a=add(a,R(W[j],m))}return a}
 function unitTerm(m,p,Q){let u=m,v=Q;while(u%p===0n){u/=p;v/=p}ok(v>0n,"scaled denominator");return v*inv(u,Q)}
 function prefix(n,p,T,Q){let z=0n;for(let m=T;m<=8n*n;m+=T){let w=W[Number((m-1n)%8n)];if(w)z=mod(z+w*unitTerm(m,p,Q)*pow(16n,n-(m+7n)/8n,Q),Q)}return z}
 function layerPrefix(n,p,L){
   let {k,q}=dep(n,p),M=p**BigInt(L),z=0n;
   for(let h=0;h<L&&h<=k;h++){let s=q/p**BigInt(h);for(let u=1n;u<=8n*n/s;u++)if(u%p){let m=s*u,w=W[Number((m-1n)%8n)];if(w)z=mod(z+p**BigInt(h)*w*inv(u,M)*pow(16n,n-(m+7n)/8n,M),M)}}
   return z
 }
 function ratres(a,Q){return mod(a[0]*inv(a[1],Q),Q)}
 let decomposition=0,low=0,plateau=0,exact=0,returnChecks=0,highCarry=0;
 const rows=[],U=[R(0)];for(let n=1;n<=270;n++)U.push(add(mul(R(16),U[n-1]),force(n)));
 for(const B of [127,509,1021])for(const p of [5n,37n,73n]){
   const k0=dep(BigInt(B),p).k,L=Math.min(2,k0),T=p**BigInt(k0-L+1),M=p**BigInt(L),end=2*B+d-1,Q=dep(BigInt(end),p).q;
   let a=0n,x=0n,y=0n,deeper=0n,layer=0n,vr=R(0);const aa=[0n],xx=[0n],yy=[0n];
   for(let n=1;n<=end;n++){
     let r=0n,s=0n,t=0n,l=0n;
     for(let j=0;j<8;j++)if(W[j]){const m=8n*BigInt(n-1)+BigInt(j+1),z=W[j]*unitTerm(m,p,Q);r+=z;if(m%T===0n){s+=z;if(m%(T*p)===0n)t+=z;else l+=z}}
     a=mod(16n*a+r,Q);x=mod(16n*x+s,Q);y=mod(16n*y+r-s,Q);
     deeper=mod(16n*deeper+t,Q);layer=mod(16n*layer+l,Q);
     ok(mod(x+y,Q)===a&&mod(deeper+layer,Q)===x,"recursive convolution");decomposition+=2;
     if(B===127){vr=add(mul(R(16),vr),force(n,T));ok(ratres(mul(R(Q),U[n]),Q)===a&&ratres(mul(R(Q),vr),Q)===x,"independent Fraction replay");exact+=2}
     aa.push(a);xx.push(x);yy.push(y)
   }
   let good=0,cut=0,losses={};
   for(let n=B;n<2*B;n++){
     let {k,q}=dep(BigInt(n+d),p),scale=Q/q;
     let v=mod(aa[n+d]-aa[n],Q),w=mod(xx[n+d]-xx[n],Q),z=mod(yy[n+d]-yy[n],Q);
     ok(v%scale===0n&&w%scale===0n&&z%scale===0n,"scale divisibility");
     v/=scale;w/=scale;z/=scale;
     ok(v%M===w%M&&z%M===0n,"low label matches");low++;
     ok(mod(w+z,q)===v&&frac(add(R(w,q),R(z,q)))[0]*q===v*frac(add(R(w,q),R(z,q)))[1],"primary phase decomposition");returnChecks++;
     const c=(w+z)/q;ok(w+z===v+c*q,"residual carry");highCarry++;
     if(n===B||n===B+1||n===2*B-1)ok(xx[n]===prefix(BigInt(n),p,T,Q),"prefix versus recurrence");
     if(dep(BigInt(n),p).k===k&&8n*BigInt(n+d)/T===8n*BigInt(n)/T){
       ok(w===mod((16n**BigInt(d)-1n)*(xx[n]/scale),q),"actual free return");plateau++;good++;
       const e=val(w,p,k);losses[e]=(losses[e]||0)+1
     }else cut++;
   }
   rows.push({B,p:String(p),L,threshold:String(T),good,cut,losses});
 }
 const giant=[];
 for(const n0 of [10n**18n+123n,10n**24n+457n,10n**30n+789n])for(const p of [5n,37n,73n]){
   const L=2,{k,q}=dep(n0,p),T=p**BigInt(k-L+1),M=p**BigInt(L),end=n0+31n+BigInt(d);
   const free=dep(end,p).k===k&&8n*end/T===8n*n0/T;
   const z=prefix(n0,p,T,q),x=mod(prefix(n0+BigInt(d),p,T,q)-z,q),nu=val(x,p,k);
   const exactLow=mod(layerPrefix(n0+BigInt(d),p,L)-layerPrefix(n0,p,L),M);
   ok(x%M===exactLow,"giant actual low return");
   let checks=0;
   if(free)for(const off of [0n,1n,7n,31n]){
     const n=n0+off,w=prefix(n,p,T,q),y=mod(prefix(n+BigInt(d),p,T,q)-w,q);
     ok(w===mod(z*pow(16n,off,q),q)&&y===mod(x*pow(16n,off,q),q),"giant full deep mantissa replay");checks++;
   }
   giant.push({n0:String(n0),p:String(p),available:k,fullModulus:String(q),threshold:String(T),free,returnValuation:nu,low:String(x%M),nonzero:x!==0n,checks})
 }
 let cycleChecks=0,autocorrelations=0,primitiveReductions=0;const cyclic=[];
 for(const [p,maxr] of [[5n,4],[37n,2],[73n,2]])for(let r=1;r<=maxr;r++)for(const stride of [9,36,180])for(const h of [1n,2n,p]){
   const t=val(h,p,r),rr=r-t;if(rr===0){primitiveReductions++;continue}
   const Q=p**BigInt(rr),u=h/p**BigInt(t),g=pow(16n,BigInt(stride),Q),s=val(g-1n,p,rr),P=p**BigInt(rr-s),xs=[];let z=mod(u,Q);
   for(let i=0n;i<P;i++){xs.push(z);z=mod(z*g,Q)}
   ok(z===mod(u,Q)&&new Set(xs.map(String)).size===Number(P),"unit orbit");
   let supports=0;
   for(let k=0;k<xs.length;k++){
     const f=mod(pow(g,BigInt(k),Q)-1n,Q),step=mod(f*p**BigInt(s),Q),count=step===0n?1n:Q/gcd(step,Q),mult=P/count;
     ok(P%count===0n,"coset geometric period");
     const bins=new Map();for(const x of xs){const v=String(mod(x*f,Q));bins.set(v,(bins.get(v)||0)+1)}
     ok(BigInt(bins.size)===count&&[...bins.values()].every(x=>BigInt(x)===mult),"exact autocorrelation coset");
     if(step===0n)supports++;autocorrelations++;
   }
   ok(BigInt(supports)===p**BigInt(Math.min(s,rr-s))&&P*BigInt(supports)<=Q,"square-root time spectrum bound");cycleChecks++;
   cyclic.push({p:String(p),r,h:String(h),stride,effectiveDepth:rr,period:String(P),nonzeroCorrelations:supports})
 }
 let entropySupport=0,locked=0,predictable=0;
 for(const q of [4,16,64]){
   const denom=BigInt(4*q);
   for(let i=0;i<4*q;i++)for(let j=0;j<4*q;j++){
     const a=BigInt(i)/4n,b=BigInt(j)/4n,c=mod(BigInt(i+j),denom)/4n;
     ok(c===mod(a+b,BigInt(q))||c===mod(a+b+1n,BigInt(q)),"bin carry support");entropySupport++
   }
   const hist=Array(q).fill(0);for(let i=0;i<q;i++){const A=i,B=(q-i)%q,C=(A+B)%q;ok(C===0,"locked mod grid");locked++}
   for(let i=0;i<q;i++){const C=(i+1)%q;hist[C]++}
   ok(hist.every(v=>v===1),"predictable constant shift");predictable++
 }
 return {decomposition,low,plateau,exact,returnChecks,highCarry,rows,giant,cycleChecks,autocorrelations,primitiveReductions,entropySupport,locked,predictable,cyclic}
}
console.log(JSON.stringify(deepProbe(),null,2));
