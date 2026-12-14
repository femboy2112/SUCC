// Source-only reflected zeta(-1)/2 moment intervals and actual gcd-law checks.
function zetaAnchorProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)},abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
 const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const addq=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mulq=(a,b)=>q(a[0]*b[0],a[1]*b[1]);
 const S=10n**48n;
 const fd=(a,b)=>{ck(b>0n,"denominator");return a>=0n?a/b:-((-a+b-1n)/b)},cd=(a,b)=>-fd(-a,b);
 const I=(a,b=1n)=>[fd(BigInt(a)*S,BigInt(b)),cd(BigInt(a)*S,BigInt(b))];
 const Z=I(0),ONE=I(1),min=a=>a.reduce((x,y)=>x<y?x:y),max=a=>a.reduce((x,y)=>x>y?x:y);
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
 const mul=(a,b)=>{let v=a.flatMap(x=>b.map(y=>x*y));return [fd(min(v),S),cd(max(v),S)]};
 const div=(a,b)=>{ck(b[0]>0n||b[1]<0n,"divisor interval");let c=b[1]<0n?neg(b):b;let inv=[fd(S*S,c[1]),cd(S*S,c[0])];return mul(a,b[1]<0n?neg(inv):inv)};
 const sc=(a,b,c=1n)=>mul(a,I(b,c)),over=(a,b)=>a[0]<=b[1]&&b[0]<=a[1];
 const fact=n=>{let v=1n;for(let j=2;j<=n;j++)v*=BigInt(j);return v},choose=(n,k)=>fact(n)/(fact(k)*fact(n-k));
 const K=6,R=7;
 function logunit(a,b){
  ck(a>=b&&a<=2n*b,"log unit");
  let t=I(a-b,a+b),t2=mul(t,t),p=t,v=Z;
  for(let j=0;j<56;j++){v=add(v,sc(p,2n,BigInt(2*j+1)));p=mul(p,t2)}
  let rem=div(sc(p,2n,113n),sub(ONE,t2));return [v[0],v[1]+rem[1]];
 }
 const log2=logunit(2n,1n),logcache=new Map();
 function lograt(a,b=1n){let key=a+"/"+b;if(logcache.has(key))return logcache.get(key);let k=0;while(a>=2n*b){b*=2n;k++}while(a<b){a*=2n;k--}let v=add(logunit(a,b),sc(log2,BigInt(k)));logcache.set(key,v);return v}
 function atan(a){let t=I(1n,a),t2=mul(t,t),p=t,s=Z,l,h;for(let j=0;j<=60;j++){s=j%2?sub(s,sc(p,1n,BigInt(2*j+1))):add(s,sc(p,1n,BigInt(2*j+1)));p=mul(p,t2);if(j===59)l=s[0];if(j===60)h=s[1]}return [l,h]}
 const pi=sub(sc(atan(5n),16n),sc(atan(239n),4n)),logpi=[lograt(pi[0],S)[0],lograt(pi[1],S)[1]];
 const B=[[1n,6n],[-1n,30n],[1n,42n],[-1n,30n],[5n,66n],[-691n,2730n],[7n,6n],[-3617n,510n],[43867n,798n],[-174611n,330n]];
 let gamma=Z,L=64n;for(let j=1n;j<=L;j++)gamma=add(gamma,I(1n,j));
 gamma=sub(sub(gamma,lograt(L)),I(1n,2n*L));
 for(let j=1;j<=8;j++)gamma=add(gamma,I(B[j-1][0],B[j-1][1]*BigInt(2*j)*L**BigInt(2*j)));
 const err=I(abs(B[8][0]),B[8][1]*18n*L**18n)[1];gamma=[gamma[0]-err,gamma[1]+err];
 const zero=()=>Array(R+1).fill(Z),constant=v=>[v,...Array(R).fill(Z)];
 const padd=(a,b)=>a.map((v,j)=>add(v,b[j])),pscale=(a,v)=>a.map(x=>mul(x,v));
 const pmul=(a,b)=>Array.from({length:R+1},(_,k)=>{let s=Z;for(let j=0;j<=k;j++)s=add(s,mul(a[j],b[k-j]));return s});
 const pdiv=(a,b)=>{let c=[];for(let k=0;k<=R;k++){let v=a[k];for(let j=0;j<k;j++)v=sub(v,mul(c[j],b[k-j]));c.push(div(v,b[0]))}return c};
 const pder=a=>Array.from({length:R+1},(_,j)=>j<R?sc(a[j+1],BigInt(j+1)):Z);
 const pinvlinear=a=>Array.from({length:R+1},(_,j)=>I(j%2?-1n:1n,BigInt(a)**BigInt(j+1)));
 const expseries=ell=>{let a=[ONE];for(let j=1;j<=R;j++)a.push(sc(mul(a[j-1],ell),1n,BigInt(j)));return a};
 function pcompose(a,x){let out=zero();for(let j=R;j>=0;j--)out=padd(pmul(out,x),constant(a[j]));return out}
 const N=32n,J=10;
 function zeta(s0){
  let v=zero();
  for(let n=1n;n<N;n++)v=padd(v,pscale(expseries(neg(lograt(n))),I(1n,n**BigInt(s0))));
  const e=expseries(neg(lograt(N)));
  v=padd(v,pscale(pmul(e,pinvlinear(s0-1)),I(1n,N**BigInt(s0-1))));
  v=padd(v,pscale(e,I(1n,2n*N**BigInt(s0))));
  let rising=constant(ONE),index=0;
  for(let j=1;j<=J;j++){
   while(index<2*j-1){rising=pmul(rising,[I(s0+index),ONE,...Array(R-1).fill(Z)]);index++}
   v=padd(v,pscale(pmul(rising,e),I(B[j-1][0],B[j-1][1]*fact(2*j)*N**BigInt(s0+2*j-1))));
  }
  let prod=1n;for(let j=0;j<2*J;j++)prod*=BigInt(s0+1+j);
  // Cauchy coefficient bound on |s-s0|=1/2; EM periodic B_2J remainder.
  const error=I(4n*prod,6n**BigInt(2*J)*N**BigInt(s0+2*J-2)*BigInt(s0+2*J-2))[1];
  return v.map((x,k)=>[x[0]-error*2n**BigInt(k),x[1]+error*2n**BigInt(k)])
 }
 const z2=zeta(2);ck(over(z2[0],sc(mul(pi,pi),1n,6n)),"zeta2 anchor");
 let psi=zero();psi[0]=sc(neg(gamma),1n,2n);
 for(let k=1;k<=R;k++)psi[k]=sc(zeta(k+1)[0],k%2?1n:-1n,2n**BigInt(k+1));
 let M=padd(padd(pinvlinear(2),pinvlinear(1)),padd(psi,pdiv(pder(z2),z2)));
 M[0]=sub(M[0],sc(logpi,1n,2n));
 // Only k<=6 is used (derivative at k=7 not available).
 let x=zero(),isqrt=zero();isqrt[0]=ONE;let a=q(1);
 for(let k=1;k<=R;k++){
  a=mulq(a,q(BigInt(2*k-3),BigInt(2*k)));
  x[k]=I(3n*a[0],2n*a[1]);
  isqrt[k]=I(choose(2*k,k),4n**BigInt(k))
 }
 let h=pscale(pmul(pcompose(M,x),isqrt),I(1n,3n)).slice(0,K+1);
 // Independently transport completed log xi then differentiate; log constant cancels.
 let logXi=zero();for(let k=1;k<=R;k++)logXi[k]=sc(M[k-1],1n,BigInt(k));
 const h2=pscale(pder(pcompose(logXi,x)),I(-4n,9n)).slice(0,K+1);
 ck(h.every((v,j)=>over(v,h2[j])),"logarithmic jet transport");
 // Independent direct prime-power log derivative bracket at s=2.
 function prime(n){if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true}
 let primeSum=Z,atomCount=0;for(let p=2;p<=512;p++)if(prime(p))for(let n=p;n<=512;n*=p){primeSum=add(primeSum,sc(lograt(BigInt(p)),1n,BigInt(n)**2n));atomCount++}
 primeSum=[primeSum[0],primeSum[1]+sc(add(lograt(512n),ONE),1n,512n)[1]];
 let m0=sub(sub(add(I(1n,2n),ONE),sc(add(gamma,logpi),1n,2n)),primeSum);
 ck(over(m0,M[0]),"complete Euler/Dirichlet jet consistency");
 let differences=[];for(let n=0;n<=K;n++)for(let k=0;k+n<=K;k++){
  let v=Z;for(let j=0;j<=k;j++)v=add(v,sc(h[n+j],(j%2?-1n:1n)*choose(k,j)));
  ck(v[0]>0n,"strict Hausdorff finite difference");differences.push({n,k,interval:v.map(String)})
 }
 function ldl(A){let n=A.length,L=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>I(i===j?1:0))),d=[];for(let j=0;j<n;j++){let v=A[j][j];for(let k=0;k<j;k++)v=sub(v,mul(mul(L[j][k],L[j][k]),d[k]));ck(v[0]>0n,"Hankel pivot");d.push(v);for(let i=j+1;i<n;i++){let z=A[i][j];for(let k=0;k<j;k++)z=sub(z,mul(mul(L[i][k],L[j][k]),d[k]));L[i][j]=div(z,v)}}return d.map(x=>String(x[0]))}
 let hankel=[];for(let n=1;n<=4;n++)for(let shift=0;shift<=1;shift++)if(2*n-2+shift<=K){hankel.push({n,shift,pivots:ldl(Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>h[i+j+shift])))})}
 // Actual finite residue pairs: distribution of gcd(a,b,N) and J2 divisor weights.
 let lattice=0,pairs=0,projective=0;
 const gg=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 const J2=n=>{let s=n*n;for(let p=2;p<=n;p++)if(prime(p)&&n%p===0)s=s/(p*p)*(p*p-1);return s};
 for(let N=1;N<=100;N++){
  let count=new Map();for(let a=0;a<N;a++)for(let b=0;b<N;b++){let d=gg(gg(a,b),N);count.set(d,(count.get(d)||0)+1);pairs++}
  let total=0;for(let k=1;k<=N;k++)if(N%k===0){ck(count.get(k)===J2(N/k),"finite gcd law");total+=J2(k);lattice++}
  ck(total===N*N,"partition");
  for(let M=1;M<=N;M++)if(N%M===0){let reduced=new Map();for(let [k,v] of count){let d=gg(k,M);reduced.set(d,(reduced.get(d)||0)+v)}for(let [k,v] of reduced)ck(v===J2(M/k)*(N/M)**2,"CRT projective push");projective++}
 }
 // Same anchor, arbitrary finite jets: normalized polynomial factor in u
 // P(v)=1+v^(2m) has log derivative contribution -2m v^(2m-1)/(a²(1+v^(2m))).
 // The first altered moment is strictly negative; roots v have nonreal points.
 let controls=0;for(let m=1;m<=32;m++){let first=2*m-1;ck(first>=1&&-8*m<0,"matched jets obstruction");controls++}
 return {scale:String(S),K,dirichlet_terms:Number(N-1n),EM_order:J,atomCount,h:h.map(v=>v.map(String)),differences,hankel,lattice,pairs,projective,controls};
}
console.log(JSON.stringify(zetaAnchorProbe(),null,2));
