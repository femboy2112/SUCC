// Rigorous binary-carry Euler acceleration, zero-independent completed moment intervals.
function carryEtaIntervalProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)},S=10n**125n,J=400,K=12,R=K+1;
 const abs=x=>x<0n?-x:x,fd=(a,b)=>{ck(b>0n,"denominator");return a>=0n?a/b:-((-a+b-1n)/b)},cd=(a,b)=>-fd(-a,b);
 const I=(a,b=1n)=>[fd(BigInt(a)*S,BigInt(b)),cd(BigInt(a)*S,BigInt(b))];
 const Z=I(0),ONE=I(1),min=a=>a.reduce((x,y)=>x<y?x:y),max=a=>a.reduce((x,y)=>x>y?x:y);
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
 const mul=(a,b)=>{let v=a.flatMap(x=>b.map(y=>x*y));return [fd(min(v),S),cd(max(v),S)]};
 const div=(a,b)=>{ck(b[0]>0n||b[1]<0n,"division through zero");let c=b[1]<0n?neg(b):b;let inv=[fd(S*S,c[1]),cd(S*S,c[0])];return mul(a,b[1]<0n?neg(inv):inv)};
 const sc=(a,b,c=1n)=>mul(a,I(b,c)),over=(a,b)=>a[0]<=b[1]&&b[0]<=a[1];
 const fact=[1n];for(let j=1;j<=J;j++)fact.push(fact[j-1]*BigInt(j));
 const choose=(n,k)=>fact[n]/(fact[k]*fact[n-k]);
 function logunit(a,b){
  ck(a>=b&&a<=2n*b,"log unit");let t=I(a-b,a+b),t2=mul(t,t),p=t,v=Z;
  for(let j=0;j<160;j++){v=add(v,sc(p,2n,BigInt(2*j+1)));p=mul(p,t2)}
  let rem=div(sc(p,2n,321n),sub(ONE,t2));return [v[0],v[1]+rem[1]]
 }
 const log2=logunit(2n,1n);
 function lograt(a,b=1n){let k=0;while(a>=2n*b){b*=2n;k++}while(a<b){a*=2n;k--}return add(logunit(a,b),sc(log2,BigInt(k)))}
 function atan(a){let t=I(1n,a),t2=mul(t,t),p=t,s=Z,l,h;for(let j=0;j<=160;j++){s=j%2?sub(s,sc(p,1n,BigInt(2*j+1))):add(s,sc(p,1n,BigInt(2*j+1)));p=mul(p,t2);if(j===159)l=s[0];if(j===160)h=s[1]}return [l,h]}
 const pi=sub(sc(atan(5n),16n),sc(atan(239n),4n)),logpi=[lograt(pi[0],S)[0],lograt(pi[1],S)[1]];
 const log=Array.from({length:J},(_,j)=>lograt(BigInt(j+1)));
 // Euler accelerated eta weights: one combined integer coefficient per integer address.
 const W=Array(J).fill(0n);
 for(let j=0;j<J;j++){let c=1n,d=1n<<BigInt(J-j-1);for(let k=0;k<=j;k++){W[k]+=c*d;c=c*BigInt(j-k)/BigInt(k+1)}}
 const den=1n<<BigInt(J);
 ck(W.every(x=>x>0n&&x<=den),"finite Euler coefficients");
 function eta(s0,R0){
  const a=Array(R0+1).fill(Z);
  for(let j=0;j<J;j++){
   let v=I((j%2?-1n:1n)*W[j],den*BigInt(j+1)**BigInt(s0));a[0]=add(a[0],v);
   for(let k=1;k<=R0;k++){v=sc(mul(v,neg(log[j])),1n,BigInt(k));a[k]=add(a[k],v)}
  }
  // On |s-s0|=1/4, s0>=1, Gamma(sigma)/|Gamma(s)|<2.
  // Cauchy coefficient remainder <= 2^(1-J)*4^k.
  return a.map((v,k)=>{let e=I(2n*4n**BigInt(k),den)[1];return [v[0]-e,v[1]+e]})
 }
 let e1=eta(1,1);ck(over(e1[0],log2),"eta(1) normalization");
 let gamma=add(div(e1[1],log2),sc(log2,1n,2n));
 ck(gamma[0]>I(577n,1000n)[1]&&gamma[1]<I(578n,1000n)[0],"Euler constant from binary carry");
 const zeta=s=>div(eta(s,0)[0],sub(ONE,I(1n,2n**BigInt(s-1))));
 ck(over(zeta(2),sc(mul(pi,pi),1n,6n)),"zeta2 calibration");
 const empty=()=>Array(R+1).fill(Z),constant=x=>[x,...Array(R).fill(Z)],pa=(a,b)=>a.map((v,k)=>add(v,b[k])),pn=a=>a.map(neg),ps=(a,b)=>a.map(v=>mul(v,b));
 const pm=(a,b)=>Array.from({length:R+1},(_,k)=>{let s=Z;for(let j=0;j<=k;j++)s=add(s,mul(a[j],b[k-j]));return s});
 function pd(a,b){let c=[];for(let k=0;k<=R;k++){let v=a[k];for(let j=0;j<k;j++)v=sub(v,mul(c[j],b[k-j]));c.push(div(v,b[0]))}return c}
 const der=a=>Array.from({length:R+1},(_,k)=>k<R?sc(a[k+1],BigInt(k+1)):Z);
 const invlin=a=>Array.from({length:R+1},(_,k)=>I(k%2?-1n:1n,BigInt(a)**BigInt(k+1)));
 const expseries=l=>{let a=[ONE];for(let k=1;k<=R;k++)a.push(sc(mul(a[k-1],l),1n,BigInt(k)));return a};
 const compose=(a,x)=>{let v=empty();for(let k=R;k>=0;k--)v=pa(pm(v,x),constant(a[k]));return v};
 let e2=eta(2,R),D=pn(ps(expseries(neg(log2)),I(1n,2n)));D[0]=add(D[0],ONE);
 let psi=empty();psi[0]=sc(neg(gamma),1n,2n);
 for(let k=1;k<=K;k++)psi[k]=sc(zeta(k+1),k%2?1n:-1n,2n**BigInt(k+1));
 // Full M(s)=xi'(s)/xi(s), at s=2+x; all pole, Gamma, and eta factors.
 let M=pa(pa(invlin(2),invlin(1)),pa(psi,pa(pd(der(e2),e2),pn(pd(der(D),D)))));
 M[0]=sub(M[0],sc(logpi,1n,2n));
 let x=empty(),inv=empty();inv[0]=ONE;let c=ONE;
 for(let k=1;k<=R;k++){c=sc(c,BigInt(2*k-3),BigInt(2*k));x[k]=sc(c,3n,2n);inv[k]=I(choose(2*k,k),4n**BigInt(k))}
 const h=ps(pm(compose(M,x),inv),I(1n,3n)).slice(0,K+1);
 // Independent formal log-completion transport: differentiate after substitution.
 let L=empty();for(let k=1;k<=R;k++)L[k]=sc(M[k-1],1n,BigInt(k));
 let h2=ps(der(compose(L,x)),I(-4n,9n)).slice(0,K+1);ck(h.every((v,j)=>over(v,h2[j])),"log transport identity");
 let sheets=[],minimum=null;
 for(let n=0;n<=K;n++)for(let k=0;n+k<=K;k++){let v=Z;for(let j=0;j<=k;j++)v=add(v,sc(h[n+j],(j%2?-1n:1n)*choose(k,j)));ck(v[0]>0n,"strict finite sheet");if(minimum===null||v[0]<minimum)minimum=v[0];sheets.push({n,k,interval:v.map(String)})}
 function ldl(A){let n=A.length,L=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>I(i===j?1:0))),d=[];for(let j=0;j<n;j++){let v=A[j][j];for(let k=0;k<j;k++)v=sub(v,mul(mul(L[j][k],L[j][k]),d[k]));ck(v[0]>0n,"Hankel positive pivot");d.push(v);for(let i=j+1;i<n;i++){let z=A[i][j];for(let k=0;k<j;k++)z=sub(z,mul(mul(L[i][k],L[j][k]),d[k]));L[i][j]=div(z,v)}}return d.map(x=>String(x[0]))}
 let hankel=[];for(let n=1;2*n-2<=K;n++)for(let shift=0;shift<=1;shift++)if(2*n-2+shift<=K)hankel.push({n,shift,pivots:ldl(Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>h[i+j+shift])))});
 return {scale:String(S),J,K,h:h.map(v=>v.map(String)),gamma:gamma.map(String),eta1:e1.map(v=>v.map(String)),sheets,hankel,minimum:String(minimum),scope:"Rigorous outward rational Euler-accelerated eta, gamma from eta(1) jet, completed source; no nontrivial zero input."};
}
console.log(JSON.stringify(carryEtaIntervalProbe(),null,2));
