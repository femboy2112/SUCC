// Run: node disclosure_probe.js
console.log(JSON.stringify((function disclosureProbe(){
 const b=16n, A=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m;
 function gcd(a,c){a=abs(a);c=abs(c);while(c)[a,c]=[c,a%c];return a}
 const lcm=(a,c)=>a/gcd(a,c)*c;
 function F(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]}
 const add=(x,y)=>F(x[0]*y[1]+x[1]*y[0],x[1]*y[1]),sub=(x,y)=>F(x[0]*y[1]-x[1]*y[0],x[1]*y[1]),mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]),div=(x,y)=>F(x[0]*y[1],x[1]*y[0]),le=(x,y)=>x[0]*y[1]<=y[0]*x[1],eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],sq=x=>mul(x,x),Z=F(0);
 const cadd=(x,y)=>[add(x[0],y[0]),add(x[1],y[1])],csub=(x,y)=>[sub(x[0],y[0]),sub(x[1],y[1])],cscale=(x,a)=>[mul(x[0],a),mul(x[1],a)],cnorm=x=>add(sq(x[0]),sq(x[1]));
 const C0=[Z,Z],roots=[[F(1),Z],[Z,F(1)],[F(-1),Z],[Z,F(-1)]];
 function choose(n,k){if(k<0||k>n)return 0n;let v=1n;for(let j=1;j<=k;j++)v=v*BigInt(n-j+1)/BigInt(j);return v}
 function fact(n){let v=1n;for(let j=1;j<=n;j++)v*=BigInt(j);return v}
 function weight(B,i,a,l){return F(BigInt(B)**BigInt(a)*BigInt(i)**BigInt(l),BigInt(B+i)**BigInt(a+l))}
 function tau(a,r){let v=0n;for(let j=0;j<a;j++)v+=choose(a+r-1,j);return F(v,2n**BigInt(a+r-1))}
 const counts={exactNodeTails:0,exactBoundaryReconstructions:0,exactCauchyBounds:0,exactSectorCertificates:0,finiteAmplitudeNulls:0,exactGraphPairs:0,exactGraphBounds:0,exactMerges:0,sourceTransitions:0,aliasScreenChecks:0,aliasActivationChecks:0,actualCosetChecks:0,actualModalChecks:0,actualFiniteWeylBounds:0};
 for(const B of [2,3,4,5,8,17])for(const a of [3,4,5])for(let r=1;r<=6;r++){
   const coeff=Array.from({length:r},(_,l)=>choose(l+a-1,a-1));const tail=tau(a,r);let ts=[];
   for(let i=0;i<B;i++){
     const v=coeff.reduce((s,c,l)=>add(s,mul(F(c),weight(B,i,a,l))),Z);const d=sub(F(1),v);A(le(Z,d)&&le(d,tail),"node tail");ts.push(d);counts.exactNodeTails++;
   }
   // Exhaustive fourth-root phases on small shells, deterministic fixtures on larger shells.
   const lim=B<=5?4**B:32;
   for(let m=0;m<lim;m++){
     let zz=Array.from({length:B},(_,i)=>roots[B<=5?Math.floor(m/4**i)%4:((m*(i+3)+i*i+Math.floor(m/4))%4)]);
     let W=zz.reduce((s,z)=>cadd(s,cscale(z,F(1,B))),C0),cs=[];
     for(let l=0;l<r;l++)cs.push(zz.reduce((s,z,i)=>cadd(s,cscale(z,div(weight(B,i,a,l),F(B)))),C0));
     const v=cs.reduce((s,c,l)=>cadd(s,cscale(c,F(coeff[l]))),C0);
     A(le(cnorm(csub(W,v)),sq(tail)),"boundary remainder");counts.exactBoundaryReconstructions++;
     let E=cs.reduce((s,c,l)=>add(s,mul(F(fact(l+a-1),fact(l)),cnorm(c))),Z);
     const D=F(choose(r+a-1,a),fact(a-1));
     A(le(cnorm(v),mul(D,E)),"modal CS");counts.exactCauchyBounds++;
     // Sector estimates in local gauges: even/odd; check weighted remainder and aggregate.
     for(let parity=0;parity<2;parity++){
       let w=C0,vv=C0,n=0;for(let i=parity;i<B;i+=2){n++;w=cadd(w,cscale(zz[i],F(1,B)));vv=cadd(vv,cscale(zz[i],div(sub(F(1),ts[i]),F(B))))}
       A(le(cnorm(csub(w,vv)),sq(mul(F(n,B),tail))),"sector remainder");counts.exactSectorCertificates++;
     }
   }
   if(r<B){
     const x=Array.from({length:r+1},(_,i)=>F(i,B+i));
     let z=x.map((xi,i)=>{let d=F(1);for(let j=0;j<x.length;j++)if(j!==i)d=mul(d,sub(xi,x[j]));return div(F(1),mul(d,weight(B,i,a,0)))});
     let M=z.map(x=>F(abs(x[0]),x[1])).reduce((p,q)=>le(p,q)?q:p,F(1));z=z.map(t=>div(t,M));
     for(let l=0;l<r;l++)A(eq(z.reduce((s,t,i)=>add(s,mul(t,weight(B,i,a,l))),Z),Z),"null mode");
     A(z.reduce(add,Z)[0]!==0n,"nonzero target");counts.finiteAmplitudeNulls++;
   }
 }
 // Exact graph calibration on 4-cycle and path, fourth-root gauges.
 function cmul(x,y){return [sub(mul(x[0],y[0]),mul(x[1],y[1])),add(mul(x[0],y[1]),mul(x[1],y[0]))]}
 const conj=x=>[x[0],F(-x[1][0],x[1][1])];
 for(const N of [3,4,5]){
   for(let m=0;m<4**N;m++){
     let x=Array.from({length:N},(_,i)=>roots[Math.floor(m/4**i)%4]);
     let e=Z;for(let i=0;i<N-1;i++)e=add(e,cnorm(csub(x[i+1],x[i])));
     let pair=Z;for(let i=0;i<N;i++)for(let j=0;j<N;j++){pair=add(pair,cnorm(csub(x[i],x[j])));counts.exactGraphPairs++}
     // mean-zero variance <= N^2 times path energy
     A(le(div(pair,F(2*N)),mul(F(N*N),e)),"path gap");counts.exactGraphBounds++;
     let sum=x.reduce(cadd,C0),best=F(4*N);
     for(const g of roots){let cost=x.reduce((s,v)=>add(s,cnorm(csub(v,g))),Z);if(le(cost,best))best=cost}
     // nearest 4-root gauge cost <= 4 times path variance (integer conservative test)
     A(le(best,mul(F(4*N*N),e)),"gauge calibration");counts.exactGraphBounds++;
     // cycle products exactly telescope, mutate last edge by i.
     let prod=roots[0];for(let i=0;i<N;i++)prod=cmul(prod,cmul(x[(i+1)%N],conj(x[i])));
     A(eq(prod[0],F(1))&&eq(prod[1],Z),"cycle holonomy");A(!eq(cmul(prod,roots[1])[0],F(1)),"mutated cycle");counts.exactMerges++;
   }
 }
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}A(r===1n,"inverse");return mod(x,m)}
 const ceil=(a,d)=>a>=0n?(a+d-1n)/d:a/d;
 const rows=[{a:0n,D:1n}],terms=[[1n,60n],[4n,-30n],[5n,-15n],[6n,-15n]];let num=0n,D=1n;
 for(let n=1;n<=2049;n++){
   const x=BigInt(n);let d=1n;for(const [j] of terms)d=lcm(d,8n*x-8n+j);let c=0n;for(const [j,w] of terms)c+=w*(d/(8n*x-8n+j));const g=gcd(c,d);c/=g;d/=g;
   const dn=lcm(D,d);num=b*num*(dn/D)+c*(dn/d);D=dn;rows.push({a:num,D});counts.sourceTransitions++;
 }
 const phase=(a,d,h)=>2*Math.PI*Number((mod(BigInt(h)*a,d)<<52n)/d)/2**52;
 const flchoose=(n,k)=>Number(choose(n,k)),ft=(a,r)=>Number(tau(a,r)[0])/Number(tau(a,r)[1]);
 const Csum=xs=>{let re=0,im=0;for(const x of xs){re+=x[0];im+=x[1]}return [re,im]},mag=x=>Math.hypot(x[0],x[1]),scale=(x,c)=>[x[0]*c,x[1]*c];
 const fmt=x=>Number(x.toPrecision(10));
 let out=[];
 for(const B of [64,256,1024]){
   const N=2*B+1,t=rows[N],g=gcd(t.a,t.D),a=t.a/g,q=t.D/g;let E=q;
   for(const p of [3n,5n])while(E%p===0n)E/=p;
   const Q=q/E,E0=gcd(E,rows[B].D),S=b**BigInt(B),K=b**BigInt(N);
   const J=ceil(4n*a-q,4n*q*S),lo=4n*q*J*S+q-4n*a,hi=lo+2n*q,den=4n*q*K;
   A(lo>=0n&&hi*S<=den,"prefix");let u=ceil(lo*E0,den),end=ceil(hi*E0,den),tries=0;
   while(u<end&&gcd(a+(q/E0)*K*u,q)!==1n&&tries<4096){u++;tries++}
   A(u<end&&gcd(a+(q/E0)*K*u,q)===1n,"alias");
   const a2=a+(q/E0)*K*u,f=mod(a2,q);A(mod(a2-a,Q)===0n&&mod(a2-a,K)===0n&&mod(a2/q,S)===0n&&4n*f>=q&&4n*f<3n*q,"alias terminal");counts.aliasScreenChecks++;
   const ord=E0/gcd(u,E0);let onset=0;while(rows[onset].D%ord!==0n)onset++;
   const KT=K*t.D,points=[];
   for(let n=B+1;n<=2*B;n++){
     const x=rows[n];A(x.D%E0===0n,"alias active");const p=mod(x.a*(t.D/x.D)*b**BigInt(N-n),KT);
     const addS=KT/E0*u;const shifted=mod(p+addS,KT);
     for(const j of [B,Math.floor(1.5*B),2*B]){
       const L=KT/(b**BigInt(j)*rows[j].D);A(mod(shifted-addS,L)===mod(p,L),"same sector labels");counts.actualCosetChecks++;
     }
     A((b**BigInt(n)*u*(x.D/E0))%(b**BigInt(n))===0n,"binary");counts.aliasActivationChecks++;
     points.push(p);
   }
   const partitions=[B,Math.floor(1.5*B),2*B].map(j=>{const L=KT/(b**BigInt(j)*rows[j].D),m=new Map();for(let i=0;i<B;i++){const key=String(points[i]%L);if(!m.has(key))m.set(key,[]);m.get(key).push(i)}return {j,groups:[...m.values()]};});
   const diagnostics=[];
   for(const [label,seed] of [["selected",0n],["same-screen zero-word alias",u]])for(const h of [1,7]){
     const raw=Array.from({length:B+6},(_,i)=>{const n=B+1+i,x=rows[n]??null;if(!x)return null;const v=x.a+b**BigInt(n)*seed*(x.D/E0);return {v,d:x.D}});
     const zz=raw.slice(0,B).map(x=>{const th=phase(x.v,x.d,h);return [Math.cos(th),Math.sin(th)]});
     const W=scale(Csum(zz),1/B);
     for(const a0 of [3,4]){
       const c=(l,ids)=>scale(Csum(ids.map(i=>scale(zz[i],(1+i/B)**(-a0)*(i/(B+i))**l))),1/B),ids=Array.from({length:B},(_,i)=>i);
       let reconstruction=[],energy=0,sum=[0,0],modes=[];
       for(let l=0;l<12;l++){const v=c(l,ids),coef=flchoose(l+a0-1,a0-1);sum=Csum([sum,scale(v,coef)]);energy+=Number(fact(l+a0-1)/fact(l))*mag(v)**2;modes.push(mag(v));
         const err=mag(Csum([W,scale(sum,-1)]));A(err<=ft(a0,l+1)+1e-12,"floating modal remainder");counts.actualModalChecks++;
         if([0,3,7,11].includes(l))reconstruction.push({r:l+1,absEstimate:fmt(mag(sum)),tail:fmt(ft(a0,l+1)),actualError:fmt(err)});
       }
       const apertures=partitions.map(({j,groups})=>{const lenses=groups.map(g=>mag(scale(Csum(g.map(i=>zz[i])),1/B)));let hi=lenses.reduce((s,x)=>s+x,0),lo=Math.max(0,2*Math.max(...lenses)-hi),C=groups.reduce((s,g)=>s+(g.length/B)**2,0);
         A(lo<=mag(W)+1e-10&&mag(W)<=hi+1e-10,"polygon");counts.actualFiniteWeylBounds++;
         return {j,sectors:groups.length,C:fmt(C),lower:fmt(lo),upper:fmt(hi)};
       });
       // Finite one-plane bound, using the actual raw source as observation, and explicit paid completion.
       // On the completed phase, weighted shift drift is at most 2r/B. Raw tail <= 225/(15*(8n+1)*(8n+2)); use loose 15/(8n+1)^2 bound.
       const m=4;let off=0;
       for(let d=1;d<m;d++){const qh=h*(16**d-1);const ww=raw.slice(0,B).map((x,i)=>{let theta=phase(x.v,x.d,qh);return scale([Math.cos(theta),Math.sin(theta)],(1+i/B)**(-a0)/B)});let obs=mag(Csum(ww));let tailCost=2*Math.PI*Math.abs(qh)*15/(8*(B+1)+1)**2;off+= (m-d)*(obs+tailCost)}
       const shift=(2/3)*(m-1)*(m-2)/(m*B),rawCost=2*Math.PI*Math.abs(h)*15/(8*(B+1)+1)**2;
       const bound=Math.min(1,(m-1)/B+rawCost+Math.sqrt(2**a0*(1/m+2*off/m**2+shift)));
       A(mag(W)<=bound+1e-10,"one plane bound");counts.actualFiniteWeylBounds++;
       diagnostics.push({label,h,a:a0,absW:fmt(mag(W)),mode0:fmt(modes[0]),retainedReferenceEnergy:fmt(energy),reconstruction,apertures,onePlaneBound:fmt(bound)});
     }
   }
   out.push({B,aliasOnset:onset,tries,diagnostics});
 }
 return {counts,rows:out,notes:"Exact BigInt Fraction tests of mode tail, null witnesses, graph inequalities and holonomy, actual source/alias/partition arithmetic. Phase sums and displayed moduli/bounds are floating diagnostics, not interval certificates. No actual quantum experiment, no selected normality proof."};
})(),null,2));
