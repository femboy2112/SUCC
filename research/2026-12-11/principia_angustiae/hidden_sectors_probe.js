"use strict";
function probe(){
 let checks=0;const ok=(x,msg)=>{if(!x)throw Error(msg);checks++};
 const mod=(x,m)=>((x%m)+m)%m;
 let braidCases=0;
 for(const m of [3,5,7,15,17,31,51,85,255]){
   for(let u=0;u<m;u++)for(let v=0;v<m;v++){
     const C=mod(16*u+v,m),D=mod(u-v,m),U=v,V=mod(16*u-15*v,m);
     ok(mod(16*U+V,m)===C&&mod(U-V,m)===mod(-16*D,m),"braid modes");
     ok(mod(C+D,m)===mod(17*u,m),"17 reconstruction");
     ok(mod(17*u-15*u,m)===mod(2*u,m),"complementary port");
     braidCases++;
   }
 }
 let crtCases=0;for(let h=0;h<255;h++){
   const p=mod(136*h,255),q=mod(120*h,255); // 136=1 mod15,0 mod17;120=0 mod15,1 mod17
   ok(mod(p+q,255)===h&&mod(15*p,255)===0&&mod(17*q,255)===0,"period-two CRT");
   ok(mod(16*p,255)===p&&mod(16*q,255)===mod(-q,255),"fixed/anti-fixed");crtCases++;
 }
 const abs=x=>x<0n?-x:x;const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const F=(n,d=1n)=>{if(d<0n){n=-n;d=-d}if(!d)throw Error("zero denominator");const g=gcd(n,d);return[n/g,d/g]};
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),sq=a=>mul(a,a),cmp=(a,b)=>a[0]*b[1]-a[1]*b[0],eq=(a,b)=>cmp(a,b)===0n,ge=(a,b)=>cmp(a,b)>=0n,mb=(x,m)=>((x%m)+m)%m;
 const dec=a=>Number(a[0]*10n**12n/a[1])/1e12;
 const green=(z,D)=>{const t=mb(z,D);return 6n*t*t-6n*t*D+D*D};
 let towerCases=0;
 const tower=[];
 for(let r=1;r<=6;r++){
   const H=15n**BigInt(r),M=17n*H;
   for(let j=0n;j<60n;j++){
     const x=mb(j*j*313n+17n*j,M),y=mb(x+17n*mb(j,H),M);
     ok(mb(H*x,M)===mb(H*y,M),"iterated blindness");
     if(r>1&&j%15n!==0n)ok(mb(15n*x,M)!==mb(15n*y,M),"earlier record splits deeper alias");
     const a=mb(15n*x,M);ok(mb(H*x,M)===mb((H/15n)*a,M),"earliest factors all");towerCases++;
   }
   tower.push({r,fiber:String(H),greenUpper:dec(F(1n,6n*H*H))});
 }
 // Exact twirling on a circle grid, independently compute Green energy of
 // all lifted points and compare with quotient energy (small apertures).
 let twirlCases=0;
 for(const m of [3n,5n,15n,17n,31n]){
   const D=37n*m,xs=[0n,3n,18n,22n,36n].map(a=>a*m);
   const lift=[];for(const x of xs)for(let j=0n;j<m;j++)lift.push(mb(x+37n*j,D));
   let s=0n,t=0n;for(const x of lift)for(const y of lift)s+=green(x-y,D);
   for(const x of xs)for(const y of xs)t+=green(m*(x-y),D);
   const J=F(s,6n*D*D*BigInt(lift.length)**2n),Q=F(t,6n*D*D*BigInt(xs.length)**2n);
   ok(eq(J,mul(F(1n,m*m),Q))&&ge(F(1n,6n*m*m),J),"exact twirl Green");twirlCases++;
 }
 // Native four-pole source; build common denominator for efficient exact
 // pair and lag calculations. Keep unwrapped recurrence authentication
 // separate from projected statistics.
 const raw=[F(0n)],forces=[F(0n)];let U=F(0n),P=F(0n);
 for(let n=1;n<=151;n++){
   const t=BigInt(8*n-7),r=[F(4n,t),F(-2n,t+3n),F(-1n,t+4n),F(-1n,t+5n)].reduce(add,F(0n)),B=16n**BigInt(n);
   U=add(mul(F(16n),U),r);P=add(P,mul(r,F(1n,B)));
   ok(eq(sub(mul(U,F(1n,B)),P),F(0n)),"native zero");
   raw.push(F(mb(U[0],U[1]),U[1]));forces.push(r);
 }
 const den=raw.reduce((x,y)=>x/gcd(x,y[1])*y[1],1n);
 const a=raw.map(x=>mb(x[0]*(den/x[1]),den));
 for(let n=0;n<140;n++)for(let k=1;k<=3;k++){
   let f=F(0n);for(let j=1;j<=k;j++)f=add(mul(F(16n),f),forces[n+j]);
   ok(den%f[1]===0n,"forcing denominator");
   const m=16n**BigInt(k)-1n;
   ok(mb(a[n+k]-a[n],den)===mb(m*a[n]+f[0]*(den/f[1]),den),"relative rail reconstructs lag");
 }
 // Compare exact lag sum to independent double-index Green evaluation.
 // Test sqrt(J)<=sqrt(D)+sqrt(e2) by rational squaring on positive branch.
 function sqrtIneq(J,D,e2){
   if(!ge(D,F(0n))||!ge(J,F(0n)))return false;
   const r=sub(sub(J,D),e2);
   return ge(F(0n),r)||ge(mul(F(4n),mul(D,e2)),sq(r));
 }
 let lagCases=0;const native=[];
 function lagTest(xs,D,B,k,L){
   const b=BigInt(B),ell=BigInt(L),base=6n*D*D;
   let js=0n;for(let n=B;n<2*B;n++)for(let l=B;l<2*B;l++)js+=green(xs[n]-xs[l],D);
   const J=F(js,base*b*b);
   let sum=0n;for(let n=B;n<2*B;n++)for(let j=0;j<L;j++)for(let l=0;l<L;l++)sum+=green(xs[n+k*j]-xs[n+k*l],D);
   const exact=F(sum,base*b*ell*ell);
   let split=F(1n,6n*ell),nominal=split;
   for(let d=1;d<L;d++){
     let c=0n;for(let n=B;n<2*B;n++)c+=green(xs[n+k*d]-xs[n],D);
     nominal=add(nominal,mul(F(2n*BigInt(L-d),ell*ell),F(c,base*b)));
     for(let j=0;j<L-d;j++){
       let v=0n;for(let n=B;n<2*B;n++)v+=green(xs[n+k*(j+d)]-xs[n+k*j],D);
       split=add(split,mul(F(2n,ell*ell),F(v,base*b)));
     }
   }
   ok(eq(exact,split)&&ge(exact,F(0n)),"exact lag expansion");
   const error=F(BigInt(k*(L-1)*(L-2)),12n*ell*b),e2=F(BigInt(k*(L-1))**2n,6n*b*b),upper=add(nominal,error);
   ok(ge(upper,exact)&&sqrtIneq(J,exact,e2)&&sqrtIneq(J,upper,e2),"finite signed Green bound");
   lagCases++;return{B,k,L,J:dec(J),lagEnergy:dec(exact),signedUpper:dec(upper)};
 }
 for(const B of [4,8,16,32,64])for(const k of [1,2,3])for(const L of [2,3,5,7]){
   const x=lagTest(a,den,B,k,L);
   if(k===1&&L===5)native.push(x);
   const D=17n,lock=Array(160).fill(0n),alt=Array.from({length:160},(_,n)=>n%2?13n:4n);
   lagTest(lock,D,B,k,L);lagTest(alt,D,B,k,L);
   lagTest(Array.from({length:160},(_,n)=>BigInt((n*n*7+n*3)%97)),97n,B,k,L);
 }
 // Stationary hostile mixture: C1=0 but C2=1/6.
 const c1=F(green(8n,17n),6n*17n*17n),mix=F(143n,432n);
 ok(eq(c1,F(-143n,1734n)),"alternating signed lag");
 ok(eq(add(mul(mix,F(1n,6n)),mul(sub(F(1n),mix),c1)),F(0n)),"one-lag false friend");
 return {exactAssertions:checks,braidCases,crtCases,towerCases,twirlCases,lagCases,tower,native,notes:"All checks exact integer/rational arithmetic; displayed decimals truncated. Native raw source through clock 151. No selected asymptotic estimate, physical simulation or CI verification."};
}
console.log(JSON.stringify(probe(),null,2));
