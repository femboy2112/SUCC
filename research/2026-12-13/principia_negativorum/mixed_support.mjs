// Exact positive and negative mixed-aperture basin lifts and exact-length positive shadow exits.
function mixed(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const mod=(x,m)=>(x%m+m)%m;
 const bit=x=>mod(x,2n);
 const T=x=>(3n**bit(x)*x+bit(x))/2n;
 function powmod(a,n,m){let r=1n;a=mod(a,m);while(n){if(n&1n)r=r*a%m;a=a*a%m;n>>=1n}return mod(r,m)}
 function inv(a,m){let [r,s,u,v]=[mod(a,m),m,1n,0n];while(s){let k=r/s;[r,s]=[s,r-k*s];[u,v]=[v,u-k*v]}ok(r===1n,"unit inverse");return mod(u,m)}
 function log3(a,y,k){
   if(k===0)return [0n,1n];
   let j=a===2n&&mod(y,3n)===2n?1n:0n,d=a===2n?2n:1n,Q=3n;
   ok(powmod(a,j,Q)===mod(y,Q),"initial log");
   for(let i=1;i<k;i++){Q*=3n;let l=[];for(let h=0n;h<3n;h++)if(powmod(a,j+h*d,Q)===mod(y,Q))l.push(j+h*d);ok(l.length===1,"unique exponent lift");j=l[0];d*=3n}
   return [j||d,d];
 }
 function replay(x,w){for(let b of w){ok(bit(x)===BigInt(b),"marked prefix");x=T(x)}return x}
 let cases=0,steps=0,shadowCongruences=0,shadowMaterialized=0,shadowSteps=0,maxExponent=0n,shadowMax=0n;
 for(let L=1;L<=5;L++)for(let mask=0;mask<2**L;mask++){
   let w=Array.from({length:L},(_,i)=>(mask>>i)&1);if(!w.some(Boolean))w.push(1);
   let B=0n,s=0;for(let j=0;j<w.length;j++){let e=w[j];B=3n**BigInt(e)*B+BigInt(e)*2n**BigInt(j);s+=e}
   let A=2n**BigInt(w.length),S=3n**BigInt(s);
   for(let k of [1,2]){let m=3n**BigInt(k),Q=m*S;
     for(let a=0n;a<m;a++)for(let y of [1n,-1n,-5n,-17n]){
       let rhs=mod((B+S*a)*inv(A*y,Q),Q);
       let [e,d]=log3(2n,rhs,s+k);
       let end=(2n**e)*y, x=(A*end-B)/S;
       if(y>0n)while(x<=0n){e+=d;end=2n**e*y;x=(A*end-B)/S}
       ok(A*end-B===S*x&&mod(x,m)===a&&x*y>0n,"actual signed mixed lift");
       ok(replay(x,w)===end,"same exact terminal");cases++;steps+=w.length;
       if(e>maxExponent)maxExponent=e;
     }
   }
 }
 for(let seed of [-1n,-5n,-17n]){
   let cycle=[],c=seed;do{cycle.push(c);c=T(c)}while(c!==seed);
   for(let c0 of cycle){
     let t=c0,w=[],s=0;
     for(let K=1;K<=14;K++){
       let b=Number(bit(t));w.push(b);s+=b;t=T(t);
       const A=2n**BigInt(K),S=3n**BigInt(s);
       if(s===0||A<=-c0)continue;
       for(let k of [1,2]){let M=3n**BigInt(k),Q=S*M;
         for(let a=0n;a<M;a++){
           let h0=mod((a-c0)*inv(A,M),M),y0=mod(t+S*h0,Q);
           let base=bit(t)?2n:4n, exponent=s+k+(base===4n?1:0),rhs=base===2n?y0:3n*y0+1n;
           let [e,d]=log3(base,rhs,exponent);
           ok(powmod(base,e,3n**BigInt(exponent))===mod(rhs,3n**BigInt(exponent)),"exact mixed shadow exit congruence");
           shadowCongruences++;if(e>shadowMax)shadowMax=e;
           if(e>2048n)continue;
           let y=base===2n?2n**e:(4n**e-1n)/3n;
           let h=(y-t)/S,x=c0+A*h;
           ok(y-t===S*h&&h%2n!==0n&&x>0n&&mod(x,M)===a,"exact positive mixed shadow");
           ok(replay(x,w)===y&&bit(y)!==bit(t),"first escape after K");
           shadowMaterialized++;shadowSteps+=K;
         }
       }
     }
   }
 }
 return {cases,steps,maxExponent:String(maxExponent),shadowCongruences,shadowMaterialized,shadowSteps,shadowMax:String(shadowMax)}
}
console.log(JSON.stringify(mixed(),null,2));
