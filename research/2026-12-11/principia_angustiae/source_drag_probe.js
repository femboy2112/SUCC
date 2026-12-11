"use strict";
function probe(){
 let checks=0,floatChecks=0;
 const ok=(x,s)=>{if(!x)throw Error(s);checks++}, fo=(x,s)=>{if(!x)throw Error(s);floatChecks++};
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const F=(n,d=1n)=>{if(!d)throw Error("denominator");if(d<0n){n=-n;d=-d}let g=gcd(n,d);return[n/g,d/g]};
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1],eq=(a,b)=>cmp(a,b)===0n,ge=(a,b)=>cmp(a,b)>=0n;
 const mod=(a,b)=>((a%b)+b)%b,fr=a=>F(mod(a[0],a[1]),a[1]),d=a=>{const x=fr(a);return cmp(x,F(1n,2n))<=0n?x:sub(F(1n),x)};
 const dec=a=>Number(a[0]*10n**12n/a[1])/1e12;
 const p=(x,z,k,b)=>fr(div(sub(x,F(mod(z,b**BigInt(k)))),F(b**BigInt(k))));
 const bank=(x,z,b,kmax)=>{let t=F(0n);for(let k=0;k<=kmax;k++)t=add(t,mul(F(4n,2n**BigInt(k+1)),sq(d(p(x,z,k,b)))));return t};
 let transports=0;
 for(const b of [2n,4n,16n])for(const x of [F(0n),F(1n),F(1n,b),F(-1n,37n),F(2n,3n)])for(const z of [-11n,0n,5n])for(let n=0;n<=9;n++){
   const B=b**BigInt(n),xx=mul(F(B),x),zz=B*z;
   for(let k=0;k<=6;k++){ok(eq(p(xx,zz,n+k,b),p(x,z,k,b)),"co-moving depth");transports++}
   ok(eq(bank(xx,zz,b,0),mul(F(2n),sq(d(p(xx,zz,0,b))))),"bank first term");
   ok(eq(p(add(x,F(5n)),z+5n,3,b),p(x,z,3,b)),"diagonal gauge");
 }
 const alias=[];
 for(let n=0;n<=20;n++){
   const b=16n,B=b**BigInt(n),x=mul(F(B),F(1n,b));
   const v=bank(x,0n,b,26),a=bank(F(1n,b),0n,b,12);
   if(n>=1){ok(eq(p(x,0n,0,b),F(0n)),"alias present phase");ok(ge(F(1n,2n**BigInt(n)),v),"fixed bank decay");}
   let co=F(0n);
   for(let k=0;k<=12;k++)co=add(co,mul(F(4n,2n**BigInt(k+1)),sq(d(p(x,0n,n+k,b)))));
   ok(eq(co,a),"retained alias");if([0,1,2,4,8,12,20].includes(n))alias.push({n,fixedBank:dec(v),comovingBank:dec(co)});
 }
 let phaseCases=0;
 for(const b of [2n,3n,4n,16n])for(let n=0;n<20;n++){
   ok(eq(d(F(b**BigInt(n),b+1n)),F(1n,b+1n)),"sharp alternating gap");
   ok(eq(fr(F(b**BigInt(n),b-1n)),fr(F(1n,b-1n))),"static nonzero or integer alias");
   phaseCases++;
 }
 const sparse=[];for(const ks of [[2,4,8],[2,9,27],[4,16,48],[10,25,50]]){
   const b=16n;let s=F(0n);for(const k of ks)s=add(s,F(1n,b**BigInt(k)));
   let cost=F(0n);for(let n=0;n<ks[ks.length-1];n++){const x=d(mul(F(b**BigInt(n)),s));cost=add(cost,sq(x))}
   ok(ge(cost,F(BigInt(ks.length),b*b)),"sparse lower");
   ok(ge(F(BigInt(ks.length),(b-1n)**2n),cost),"sparse upper");
   sparse.push({positions:ks,cost:dec(cost)});
 }
 // Exact original-zero identity and phase alias, no digit oracle.
 let U=F(0n),V=F(1n,16n),P=F(0n);
 for(let n=1;n<=32;n++){
   const t=BigInt(8*n-7),r=[F(4n,t),F(-2n,t+3n),F(-1n,t+4n),F(-1n,t+5n)].reduce(add,F(0n)),B=16n**BigInt(n);
   U=add(mul(F(16n),U),r);V=add(mul(F(16n),V),r);P=add(P,div(r,F(B)));
   ok(eq(sub(V,U),F(B,16n))&&eq(fr(U),fr(V)),"source alias");
   ok(eq(sub(div(U,F(B)),P),F(0n))&&eq(sub(div(V,F(B)),P),F(1n,16n)),"unwrapped seed certificate");
 }
 let controlCases=0;const control=[];
 for(const b of [2n,4n,16n])for(const s of [F(-3n,7n),F(1n,37n),F(1n),F(0n)])for(let N=1;N<=9;N++){
   const A=F((b**BigInt(2*N))-1n,(b*b-1n)*b**BigInt(2*N));
   let e=s,J=F(0n),Jbad=F(0n),ebad=s;
   const cs=[];
   for(let n=0;n<N;n++){const c=div(mul(F(-1n,b**BigInt(n+1)),s),A);cs.push(c);e=add(mul(F(b),e),c);J=add(J,sq(c))}
   ok(eq(e,F(0n))&&eq(J,div(sq(s),A)),"optimal finite horizon");
   // Add a perturbation in the terminal-control kernel, preserves endpoint.
   if(N>=2){cs[0]=add(cs[0],F(1n,11n));cs[1]=sub(cs[1],F(b,11n));}
   for(const c of cs){ebad=add(mul(F(b),ebad),c);Jbad=add(Jbad,sq(c))}
   ok(eq(ebad,F(0n))&&ge(Jbad,J),"feasible perturbation");
   let ei=s,Ji=F(0n);
   for(let n=0;n<N;n++){const c=mul(F(-(b*b-1n),b),ei);ei=add(mul(F(b),ei),c);Ji=add(Ji,sq(c))}
   ok(eq(ei,div(s,F(b**BigInt(N))))&&eq(Ji,mul(sq(s),F((b*b-1n)*(b**BigInt(2*N)-1n),b**BigInt(2*N)))),"stable feedback energy");
   if(b===16n&&eq(s,F(1n,37n))&&[1,2,4,8].includes(N))control.push({N,finiteCost:dec(J),infiniteCost:dec(mul(sq(s),F(255n))),residual:dec(ei)});
   controlCases++;
 }
 let forceCases=0;
 for(const l of [F(1n,3n),F(1n),F(2n)])for(const v of [F(-9n,10n),F(-1n,4n),F(0n),F(1n,8n),F(3n,4n)])for(const D of [F(0n),F(1n,37n),F(1n)]){
   const a=sub(l,sq(v)),b=mul(l,v),den=add(sq(a),sq(b)),zr=div(mul(l,a),den),zi=div(mul(F(-1n),mul(l,b)),den);
   ok(eq(sub(mul(a,zr),mul(b,zi)),l)&&eq(add(mul(a,zi),mul(b,zr)),F(0n)),"co-moving response");
   const drag=mul(mul(l,D),zi),rad=mul(mul(mul(l,D),sq(v)),add(sq(zr),sq(zi)));
   ok(eq(add(mul(v,drag),rad),F(0n))&&ge(rad,F(0n)),"power balance");
   if(v[0]&&D[0])ok(drag[0]*v[0]<0n,"opposing force");
   forceCases++;
 }
 // Numerical ODE sanity check only, normalized q=h z, lambda=M=1.
 const dynamics=[];for(const D of [0,.25,.0625,.00390625]){
   let a=[1,0,0,0,.5,0,0],dt=.02,maxError=0;const H0=Math.sqrt(1.25);
   const f=y=>{let [zr,zi,wr,wi,P,X,E]=y,v=P/Math.sqrt(1+P*P);if(!D)return[0,0,0,0,0,v,0];return[wr+v*zi,wi-v*zr,1-zr-wr+v*wi,-zi-wi-v*wr,D*zi,v,D*(wr*wr+wi*wi)]};
   const shift=(x,k,h)=>x.map((v,i)=>v+h*k[i]);
   for(let i=0;i<10000;i++){
     const k1=f(a),k2=f(shift(a,k1,dt/2)),k3=f(shift(a,k2,dt/2)),k4=f(shift(a,k3,dt));
     a=a.map((x,j)=>x+dt*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6);
     const [zr,zi,wr,wi,P,X,E]=a,H=Math.sqrt(1+P*P)+D*(wr*wr+wi*wi+(zr-1)**2+zi*zi)/2+E;
     maxError=Math.max(maxError,Math.abs(H-H0));if(i%100===0)fo(E>=-1e-10&&maxError<1e-7,"finite numerical energy check");
   }
   if(D===0)fo(a[4]===.5&&Math.abs(a[5]-200*.5/Math.sqrt(1.25))<1e-8,"dark ballistic");
   if(D===.25)fo(Math.abs(a[4])<1e-7,"bright finite stopping approximation");
   dynamics.push({D,time:200,P:a[4],X:a[5],radiated:a[6],maxEnergyResidual:maxError});
 }
 return{exactAssertions:checks,floatingChecks:floatChecks,transports,phaseCases,controlCases,forceCases,alias,sparse,control,dynamics,notes:"Quadratic chord-distance surrogate 4d^2 used for exact bank checks, comparable to sin^2(pi d); RK4 finite checks are not a proof or Einstein simulation."};
}
console.log(JSON.stringify(probe(),null,2));
