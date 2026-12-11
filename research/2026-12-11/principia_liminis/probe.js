"use strict";
function probe(){
 let exact=0,numerical=0;const ck=(x,m)=>{if(!x)throw Error(m);exact++},near=(x,m)=>{if(!x)throw Error(m);numerical++};
 const abs=x=>x<0n?-x:x,mod=(a,b)=>(a%b+b)%b;function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const F=(a,b=1n)=>{if(!b)throw Error("zero denom");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]},add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],str=a=>a.join("/"),num=a=>Number(a[0])/Number(a[1]),lcm=(a,b)=>a/gcd(a,b)*b;
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}if(r!==1n)throw Error("nonunit");return mod(x,m)}
 function raw(N,seed=F(0n)){let out=[seed],x=seed;for(let i=1;i<=N;i++){let n=BigInt(i);x=mul(x,F(16n));for(let [a,d] of [[4n,8n*n-7n],[-2n,8n*n-4n],[-1n,8n*n-3n],[-1n,8n*n-2n]])x=add(x,F(a,d));out.push(x)}return out}
 function cofactor(U){let H=1n,out=[F(0n)];for(let n=1;n<U.length;n++){H=lcm(lcm(H,3n),2n*BigInt(n)-1n);let x=U[n];out.push(F(H*mod(x[0],x[1])/x[1],H))}return out}
 function graph(N){let e=[];for(let n=1;n<N;n++)e.push([n,n+1,"S"]);for(let n=1;n<=N;n++)for(let d=2;n*d<=N;d++)e.push([n,n*d,"V"+d]);let L=Array.from({length:N},()=>Array(N).fill(0n));for(let [n,m] of e){n--;m--;L[n][n]++;L[m][m]++;L[n][m]--;L[m][n]--}return {e,L}}
 function inverse(A){let n=A.length,M=A.map((row,i)=>[...row.map(x=>F(x)),...Array.from({length:n},(_,j)=>F(i===j?1n:0n))]);for(let i=0;i<n;i++){let p=M.findIndex((row,j)=>j>=i&&row[i][0]);if(p<0)throw Error("singular");[M[i],M[p]]=[M[p],M[i]];let x=M[i][i];M[i]=M[i].map(y=>div(y,x));for(let j=0;j<n;j++)if(j!==i){let y=M[j][i];if(y[0])M[j]=M[j].map((z,k)=>sub(z,mul(y,M[i][k])))}}let G=M.map(r=>r.slice(n));for(let i=0;i<n;i++)for(let j=0;j<n;j++)ck(eq(A[i].reduce((s,a,k)=>add(s,mul(F(a),G[k][j])),F(0n)),F(i===j?1n:0n)),"inverse");return G}
 function kernel(x,y){let z=sub(x,y),d=mod(z[0],z[1]);if(d*2n>z[1])d=z[1]-d;return sub(F(z[1]>16n*d?z[1]-16n*d:0n,z[1]),F(1n,16n))}
 function K(G,v,a,b){let s=F(0n);for(let i of a)for(let j of b)s=add(s,mul(G[i-1][j-1],kernel(v[i],v[j])));return div(s,F(BigInt(a.length*b.length)))}
 function originKernel(v,i,j){let x=v[i],y=v[j],H=lcm(x[1],y[1]),k=x[0]*(H/x[1]),l=y[0]*(H/y[1]),M=16n*H,breaks=[0n,M];for(let z of [k,l])for(let a=0n;a<16n;a++)breaks.push(mod(a*H-16n*z,M));breaks=[...new Set(breaks)].sort((a,b)=>a<b?-1:a>b?1:0);let equal=0n;for(let t=0;t+1<breaks.length;t++){let a=breaks[t],b=breaks[t+1];if((16n*k+a)/H%16n===(16n*l+a)/H%16n)equal+=b-a}return sub(F(equal,M),F(1n,16n))}
 const U=raw(128),v=cofactor(U),examples=[];
 for(let N of [6,12,18,24]){let {e,L}=graph(N),A=L.map((r,i)=>r.map((x,j)=>x+(i===j?1n:0n))),G=inverse(A);for(let i=0;i<N;i++){ck(eq(G[i].reduce(add,F(0n)),F(1n)),"mass conservation");for(let j=0;j<N;j++)ck(G[i][j][0]>=0n,"positive Green")}
  let n=N/3,mid=n+1,m=2*(n+1),a=[mid],b=[2*n,2*n+1];let k11=K(G,v,a,a),k22=K(G,v,b,b),k12=K(G,v,a,b);let feedback=div(sub(add(k11,k22),mul(F(2n),k12)),F(4n)),bias=div(sub(k11,k22),F(4n));ck(feedback[0]>=0n,"feedback PSD");ck(sub(mul(k11,k22),mul(k12,k12))[0]>=0n,"PSD determinant");
  for(let i of [...a,...b])for(let j of [...a,...b])ck(eq(kernel(v[i],v[j]),originKernel(v,i,j)),"independent origin integration");
  let lockV=cofactor(raw(N,neg(div(U[N],F(16n**BigInt(N))))));let l11=K(G,lockV,a,a),l22=K(G,lockV,b,b),l12=K(G,lockV,a,b),constant=Array(N+1).fill(F(0n)),c11=K(G,constant,a,a),c22=K(G,constant,b,b),c12=K(G,constant,a,b);
  examples.push({N,n,paths:[[n,mid,m],[n,2*n,2*n+1,m]],selected:{K11:str(k11),K22:str(k22),K12:str(k12),A:num(feedback),h:num(bias)},movingSeed:{A:num(div(sub(add(l11,l22),mul(F(2n),l12)),F(4n)))},constant:{A:num(div(sub(add(c11,c22),mul(F(2n),c12)),F(4n)))},edges:e.length});
 }
 function D(n){let d=1n;for(let k=2;k<=n;k++)d*=BigInt(k*k);return d}
 function clock(t,R){let A=1n,B=R;while(B%2n===0n){A*=2n;B/=2n}let u=mul(F(15n),U[t]),a=A===1n?0n:mod(u[0]*inv(u[1],A),A),b=BigInt(t)%B;return B===1n?a:A===1n?b:a+A*mod((b-a)*inv(A,B),B)}
 function marks(path){let marks=[];for(let i=1;i<path.length;i++){let n=path[i-1],m=path[i],R=D(m)/D(n),l=clock(m,R);for(let j=n+1;j<=m;j++)marks[j]=F(l,D(m)/D(j-1))}return marks}
 function overlap(a,b){let x=marks(a),y=marks(b),m=a.at(-1),n=a[0],mag=1,zero=false,identical=true,slots=[];for(let j=n+1;j<=m;j++){let d=sub(x[j],y[j]);d=F(mod(d[0],d[1]),d[1]);let k=BigInt(j*j);let exactZero=d[0]!==0n&&(d[0]*k)%d[1]===0n;zero||=exactZero;identical&&=d[0]===0n;let z=d[0]===0n?1:exactZero?0:Math.abs(Math.sin(Math.PI*Number(k)*num(d))/Number(k)/Math.sin(Math.PI*num(d)));mag*=z;slots.push({j,phaseDifference:str(d),exactZero})}return {a,b,zero,identical,absOverlap:mag,slots}}
 for(let m=2;m<=128;m++)ck(gcd(clock(m,BigInt(m*m)),BigInt(m*m))===BigInt(m),"clock gcd");
 let braids=[];for(let n=1;n<=8;n++)for(let p of [2,3,5]){let a=[n,n+1,p*(n+1)],b=[n,p*n,...Array.from({length:p},(_,i)=>p*n+i+1)];let o=overlap(a,b);ck(!o.identical,"strict braid mark distinction");ck(o.slots.at(-1).phaseDifference==="0/1","last slot agreement");ck(o.slots.at(-2).phaseDifference!=="0/1","penultimate mismatch");near(o.absOverlap<1,"numerical overlap");braids.push(o)}
 const N0=4, {e:E0,L:L0}=graph(N0);let layers=[];
 for(let j=1;j<=N0;j++){let Dj=Number(D(j)),dprev=j===1?1:Number(D(j-1));let z=Array.from({length:Dj},(_,a)=>j===1?1n:BigInt(2*Math.floor(a/dprev)-(j*j-1)));
  if(j>1)for(let a=0;a<dprev;a++){let s=0n;for(let k=0;k<j*j;k++)s+=z[a+dprev*k];ck(s===0n,"innovation mean zero")}
  let coeff=Array.from({length:N0},(_,i)=>i+1<j?0n:BigInt((i+1)*j-3)),norm=F(z.reduce((s,x)=>s+x*x,0n),BigInt(Dj)),energy=F(0n);
  for(let [n,m] of E0){let sum=0n,Dm=Number(D(m));for(let a=0;a<Dm;a++){let x=(coeff[m-1]-coeff[n-1])*z[a%Dj];sum+=x*x}energy=add(energy,F(sum,BigInt(Dm)))}
  let q=0n;for(let i=0;i<N0;i++)for(let k=0;k<N0;k++)q+=coeff[i]*L0[i][k]*coeff[k];ck(eq(energy,mul(norm,F(q))),"suffix block energy");layers.push({j,z,coeff,energy})
 }
 let combined=F(0n);for(let [n,m] of E0){let sum=0n,Dm=Number(D(m));for(let a=0;a<Dm;a++){let y=layers.reduce((s,l)=>s+(l.coeff[m-1]-l.coeff[n-1])*l.z[a%l.z.length],0n);sum+=y*y}combined=add(combined,F(sum,BigInt(Dm)))}
 ck(eq(combined,layers.reduce((s,l)=>add(s,l.energy),F(0n))),"cross layer energy zero");
 const spectral=[];
 for(let B of [2,4,8,16]){let N=2*B-1,{L}=graph(N),G=inverse(L.map((row,i)=>row.map((a,j)=>BigInt(B)*a+(i===j?1n:0n))));let p=F(0n),q=F(0n);for(let i=B;i<=N;i++)for(let j=B;j<=N;j++){let x=kernel(v[i],v[j]);p=add(p,x);q=add(q,mul(G[i-1][j-1],x))}
  p=div(p,F(BigInt(B*B)));q=mul(q,F(BigInt(N),BigInt(B*B)));let error=F(15n*BigInt(N),16n*BigInt(B*(B+1)));ck(le(p,q)&&le(q,add(p,error)),"exact resolvent bracket");spectral.push({B,N,exactP:str(p),resolvent:str(q),p:num(p),q:num(q),error:num(error)});
 }
 // Actual factorial suffix prefix/hidden split. Direct finite complex overlap and discrimination bound.
 let hiding=[];
 for(let [n,k,m,q] of [[1,2,3,3],[1,2,4,8],[2,3,5,12],[2,3,6,24]]){let L=Number(D(k)/D(n)),H=Number(D(m)/D(k)),dist=[];
  for(let ell=0;ell<q;ell++){let re=0,im=0;for(let a=0;a<L;a++){let t=2*Math.PI*ell*a/(L*H);re+=Math.cos(t)/L;im+=Math.sin(t)/L}let dd=Math.sqrt(Math.max(0,1-re*re-im*im));near(dd<=2*Math.PI*ell/H+1e-9,"prefix distance bound");dist.push(dd);
   if(ell>0){let r=0,i=0;for(let a=0;a<H;a++){let t=2*Math.PI*ell*a/H;r+=Math.cos(t)/H;i+=Math.sin(t)/H}near(Math.hypot(r,i)<1e-9,"hidden orthogonality")}}
  hiding.push({n,k,m,L,H,q,maxPrefixDistance:Math.max(...dist),successUpper:Math.min(1,1/q+Math.PI*(q-1)/H)});
 }
 // Exact Bell record shifts: distinct shifts are disjoint; different phase characters sum to zero.
 for(let d of [2,3,4,5,16])for(let a=0;a<d;a++)for(let b=0;b<d;b++){let counts=Array(d).fill(0);for(let j=0;j<d;j++)counts[(j+a)%d]++;ck(counts.every(x=>x===1),"uniform marginal");for(let j=0;j<d;j++)ck(((j+a)%d-j+d)%d===a,"decode shift")}
 return {exactAssertions:exact,numericalComparisons:numerical,examples,braids,layerEnergy:layers.map(l=>({j:l.j,energy:str(l.energy)})),combinedEnergy:str(combined),spectral,hiding,scope:"Exact fraction and native source/clock/finite Gamma-layer controls; finite floating overlaps only. No asymptotic source estimate."}
}
console.log(JSON.stringify(probe(),null,2));
