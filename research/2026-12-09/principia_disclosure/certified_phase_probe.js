// Run: node certified_phase_probe.js
console.log(JSON.stringify((function certifiedPhaseProbe(){
 const b=16n,A=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m;
 function gcd(a,c){a=abs(a);c=abs(c);while(c)[a,c]=[c,a%c];return a}
 const lcm=(a,c)=>a/gcd(a,c)*c;
 function F(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]}
 const add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]),le=(x,y)=>x[0]*y[1]<=y[0]*x[1];
 function atanInterval(t,n){let s=F(0);for(let j=0;j<n;j++)s=add(s,F(j%2?-1:1,BigInt(2*j+1)*BigInt(t)**BigInt(2*j+1)));const next=F(n%2?-1:1,BigInt(2*n+1)*BigInt(t)**BigInt(2*n+1)),s1=add(s,next);return le(s,s1)?[s,s1]:[s1,s]}
 const at5=atanInterval(5,10),at239=atanInterval(239,3);
 // Machin pi/4=4atan(1/5)-atan(1/239), so 2pi=32atan(1/5)-8atan(1/239).
 const lo2pi=add(mul(F(32),at5[0]),mul(F(-8),at239[1])),hi2pi=add(mul(F(32),at5[1]),mul(F(-8),at239[0]));
 const P=6283185n,Q=1000000n,grid=65536n,Dtheta=Q*grid;
 A(le(F(P-1n,Q),lo2pi)&&le(hi2pi,F(P+1n,Q)),"2pi enclosure");
 function fact(n){let v=1n;for(let i=1;i<=n;i++)v*=BigInt(i);return v}
 const err=F(1,4096);const remainder=F(4n**21n,fact(21));A(le(add(add(F(7,grid),F(1,Q)),remainder),err),"trig error budget");
 const denom=Dtheta**20n*fact(20);
 const coeff=Array.from({length:21},(_,j)=>Dtheta**BigInt(20-j)*fact(20)/fact(j));
 const floor=(a,d)=>a>=0n?a/d:-((-a+d-1n)/d),ceil=(a,d)=>-floor(-a,d);
 function trigNumerators(num,den,h){let r=mod(BigInt(h)*num,den);if(2n*r>den)r-=den;
  let q=floor(r*grid,den),x=P*q,re=0n,im=0n,p=1n;
  A(abs(x)<=4n*Dtheta,"theta bound");
  for(let j=0;j<=20;j++){let v=coeff[j]*p;if(j%4>=2)v=-v;if(j%2===0)re+=v;else im+=v;p*=x}
  return [re,im];
 }
 const rows=[{a:0n,D:1n}];let num=0n,D=1n;
 for(let n=1;n<=2049;n++){
  const z=BigInt(n);const ds=[8n*z-7n,8n*z-4n,8n*z-3n,8n*z-2n];let d=ds.reduce(lcm),c=60n*(d/ds[0])-30n*(d/ds[1])-15n*(d/ds[2])-15n*(d/ds[3]);let g=gcd(c,d);c/=g;d/=g;let dn=lcm(D,d);num=b*num*(dn/D)+c*(dn/d);D=dn;rows.push({a:num,D});
 }
 const results=[];let count=0,flags=0;
 function isqrt(x){if(x<2n)return x;let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));while(true){let c=(a+x/a)/2n;if(c>=a)return a;a=c}}
 for(const B of [64,256,1024]){
  const N=2*B+1,t=rows[N],g=gcd(t.a,t.D),a=t.a/g,q=t.D/g;let E=q;for(const p of [3n,5n])while(E%p===0n)E/=p;
  const Qp=q/E,E0=gcd(E,rows[B].D),S=b**BigInt(B),K=b**BigInt(N);
  const J=ceil(4n*a-q,4n*q*S),lo=4n*q*J*S+q-4n*a,hi=lo+2n*q,dd=4n*q*K;
  let u=ceil(lo*E0,dd),end=ceil(hi*E0,dd);while(u<end&&gcd(a+(q/E0)*K*u,q)!==1n)u++;
  A(u<end,"alias");const a2=a+(q/E0)*K*u,frac=mod(a2,q);
  A(lo>=0n&&hi*S<=dd&&gcd(a2,q)===1n&&mod(a2-a,Qp)===0n&&mod(a2-a,K)===0n&&mod(a2/q,S)===0n&&4n*frac>=q&&4n*frac<3n*q,"alias invariants");
  // Both have identical coarse coset labels at the native aperture B, and singleton sectors.
  const ambient=K*t.D,L=ambient/(S*rows[B].D),offset=ambient/E0*u;
  A(offset%L===0n,"same absolute flags");let set=new Set();
  for(let n=B+1;n<=2*B;n++){let rr=rows[n],x=mod(rr.a*(t.D/rr.D)*b**BigInt(N-n),ambient),key=x%L;A(!set.has(String(key))&&mod(x+offset,L)===key,"singleton flags");set.add(String(key));flags++}
  for(const [label,s] of [["selected",0n],["alias",u]])for(const h of [1,7]){
   let re=0n,im=0n;
   for(let n=B+1;n<=2*B;n++){let v=rows[n],x=v.a+b**BigInt(n)*s*(v.D/E0);const z=trigNumerators(x,v.D,h);re+=z[0];im+=z[1];count++}
   const Dm=denom*BigInt(B),base=4096n*Dm,e=Dm;
   const rx=4096n*abs(re),ix=4096n*abs(im);
   const lowR=rx>e?rx-e:0n,lowI=ix>e?ix-e:0n,hiR=rx+e,hiI=ix+e;
   const low2=lowR**2n+lowI**2n,hi2=hiR**2n+hiI**2n;
   if(label==="selected")A(4n*hi2<base**2n,"selected <= 1/2");else A(4n*low2>base**2n,"alias > 1/2");
   const scale=1000000n,lower=isqrt(low2*scale**2n)/base,upper=ceil(isqrt(hi2*scale**2n)+1n,base);
   results.push({B,h,label,lowerNumerator:String(lower),upperNumerator:String(upper>scale?scale:upper),denominator:String(scale)});
  }
 }
 return {sourceSteps:2049,exactTrigPhaseChecks:count,exactSingletonFlagChecks:flags,coordinateError:"1/4096",results,notes:"Rigorous rational enclosures using alternating Machin intervals, exact phase grid rounding, degree-20 Taylor numerators with common denominator and uniform analytic remainder, then integer square-root outward rounding. No floating-point decision of a target verdict."}
})(),null,2));
