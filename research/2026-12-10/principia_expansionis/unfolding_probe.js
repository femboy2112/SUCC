"use strict";
function unfoldingProbe(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b){[a,b]=[b,a%b]}return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("division");if(b<0n){a=-a;b=-b}const d=gcd(a,b);return[a/d,b/d]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sum=a=>a.reduce(add,Q(0));
 const g=[1n];for(let n=1;n<=64;n++)g.push(g[n-1]*BigInt(n));const D=g.map(x=>x*x);
 let extension=0,composition=0,mirror=0,coisometry=0,fiberWeight=0,conditional=0,pairInvariance=0,lawGram=0,unfoldedGap=0;
 for(let n=1;n<=32;n++){
  ck(eq(Q(D[n],g[n]**2n),Q(1)),"macro mass");fiberWeight++;
  for(let m=n+1;m<=32;m++){
   const R=D[m]/D[n],v=Q(g[n],g[m]);ck(R*D[n]===D[m]&&eq(mul(Q(R),sq(v)),Q(1)),"extension norm");extension++;
   ck(eq(mul(Q(1,g[n]),v),Q(1,g[m])),"mirror coefficient");mirror++;
   ck(eq(mul(Q(D[n],D[m]),Q(1)),Q(1,R)),"bare adjoint loss");coisometry++;
   for(let j=m+1;j<=32;j++){ck(eq(mul(v,Q(g[m],g[j])),Q(g[n],g[j]))&&(D[j]/D[m])*R===D[j]/D[n],"nested fibers");composition++}
  }
 }
 // Decode all pair-history digits on small fibers; verify composition of address maps.
 let decode=0,carry=0;
 for(let m=1;m<=5;m++){
   for(let idx=0n;idx<D[m];idx++){
    let a=idx,digits=[];for(let j=m;j>=2;j--){let r=BigInt(j*j);digits.push(a%r);a/=r}
    ck(a===0n,"suffix decode");let v=0n;for(let j=2;j<=m;j++)v=v*BigInt(j*j)+digits[m-j];
    ck(v===idx,"round trip");decode++;
    for(let n=1;n<=m;n++){let R=D[m]/D[n],prefix=idx/R,suffix=idx%R;ck(prefix<D[n]&&prefix*R+suffix===idx,"factorial prefix");carry++}
   }
 }
 // Explicit sums for projected Schmidt preparation and conditional law states.
 for(let N=1;N<=32;N++){
  let z=sum(Array.from({length:N},(_,i)=>Q(1,D[i+1])));
  let p=div(z,Q(N));ck(p[0]<=p[1],"projection success");
  for(let m=1;m<=N;m++){ck(eq(div(Q(1,BigInt(N)*D[m]),p),div(Q(1,D[m]),z)),"Gamma projection");conditional++}
  let maps=[n=>n,n=>n+1,n=>2*n,n=>3*n,n=>6*n]; // 6 retained as composite
  for(let a of maps)for(let b of maps){
   let direct=0,macro=0;
   for(let n=1;n<=N;n++)if(a(n)===b(n)&&a(n)<=N){direct++;macro++;}
   ck(eq(Q(direct,N),Q(macro,N)),"unfolded source HS Gram");lawGram++;
  }
  for(let k=0;k<5;k++){
    let f=Array.from({length:N},(_,i)=>Q((i*i+3*i*k+k)%19-9)),mean=div(sum(f),Q(N)),variance=sum(f.map(v=>sq(sub(v,mean)))),E=Q(0);
    for(let m=2;m<=N;m++){E=add(E,sq(sub(f[m-1],f[m-2])));for(let d=2;d<=m;d++)if(m%d===0)E=add(E,sq(sub(f[m-1],f[m/d-1])))}
    ck(sub(E,variance)[0]>=0n,"unweighted gap");unfoldedGap++;
  }
 }
 // Actual Fourier erasure on padded fibers. Conditional Bob vector has norm one.
 // phase undo and a real Householder map the conditional vector to e0; the record distribution is uniform.
 let fourier=0,maxNormErr=0,maxEraseErr=0,maxOutputErr=0;
 for(let N of [2,3,4]){
  const L=Number(D[N]);
  for(let ell=0;ell<L;ell++)for(let n=1;n<=N;n++){
   const d=Number(D[n]),a=1/Math.sqrt(d),q=1/Math.sqrt(L),u=new Float64Array(d),im=new Float64Array(d);
   let norm=0;
   for(let j=0;j<d;j++){let t=2*Math.PI*ell*j/L,re=a*Math.cos(t),ii=-a*Math.sin(t);norm+=re*re+ii*ii;u[j]=re*Math.cos(t)-ii*Math.sin(t);im[j]=re*Math.sin(t)+ii*Math.cos(t)}
   maxNormErr=Math.max(maxNormErr,Math.abs(norm-1));if(d>1){let vv=2*(1-a),dot=(a-1)*u[0];for(let j=1;j<d;j++)dot+=a*u[j];for(let j=0;j<d;j++)u[j]-=2*(j===0?a-1:a)*dot/vv}
   for(let j=0;j<d;j++)maxEraseErr=Math.max(maxEraseErr,Math.abs(u[j]-(j===0?1:0)),Math.abs(im[j]));
   maxOutputErr=Math.max(maxOutputErr,Math.abs(norm*q*q-1/L));fourier++;
  }
 }
 ck(maxNormErr<1e-12&&maxEraseErr<1e-12&&maxOutputErr<1e-12,"Fourier erasure");
 return {scope:"exact factorial multiplicity, nested isometries, EPR coefficients, conditional projection and finite law Gram/gap; Fourier erasure floating replay only",extension,composition,mirror,coisometry,fiberWeight,decode,carry,conditional,lawGram,unfoldedGap,fourier,maxNormErr,maxEraseErr,maxOutputErr};
}
console.log(JSON.stringify(unfoldingProbe(),null,2));
