// Exact floor recursion, Q(lambda) golden transfer and positive non-Euler controls.
function recursiveCarryProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ck(b!==0n,"zero divisor");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const qa=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),qn=a=>[-a[0],a[1]],qs=(a,b)=>qa(a,qn(b)),qm=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),qd=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),qe=(a,b)=>a[0]===b[0]&&a[1]===b[1],fl=a=>{ck(a[0]>=0n,"nonnegative floor");return a[0]/a[1]};
 const zero=Q(0),one=Q(1);
 let floors=0,trees=0,partitions=0;
 for(let denom=2;denom<=12;denom++)for(let r=1;r<denom;r++){
  const w=[Q(r,denom),Q(denom-r,denom)];
  const K=t=>fl(t)-fl(qm(w[0],t))-fl(qm(w[1],t));
  function tree(t){if(fl(t)===0n)return 0n;let c=K(t);ck(c===0n||c===1n,"binary carry");return c+tree(qm(w[0],t))+tree(qm(w[1],t))}
  for(let n=0;n<=24;n++)for(let b=1;b<=5;b++){
   let t=Q(7*n+b,7),v=K(t);ck(v===0n||v===1n,"positive carry");
   ck(v+fl(qm(w[0],t))+fl(qm(w[1],t))===fl(t),"carry partition");floors++;
   if(b===1){ck(tree(t)===fl(t),"finite actual floor count");trees++}
  }partitions++;
 }
 // Exact Q(lambda), lambda^2=1-lambda. All operations preserve the real embedding.
 const ga=(a,b)=>[qa(a[0],b[0]),qa(a[1],b[1])],gn=a=>[qn(a[0]),qn(a[1])],gs=(a,b)=>ga(a,gn(b)),
 gm=(a,b)=>[qa(qm(a[0],b[0]),qm(a[1],b[1])),qs(qa(qm(a[0],b[1]),qm(a[1],b[0])),qm(a[1],b[1]))],ge=(a,b)=>qe(a[0],b[0])&&qe(a[1],b[1]),G=n=>[Q(n),zero],lam=[zero,one],phi=[one,one],lp=gm(lam,lam);
 const gg=n=>{let r=G(1);for(let j=0;j<n;j++)r=gm(r,lam);return r};
 // Exact sign via rational comparison: a+b*lambda=(2a-b+b sqrt5)/2.
 function sign(x){let a=qs(qm(Q(2),x[0]),x[1]),b=x[1];if(b[0]===0n)return a[0]<0n?-1:a[0]>0n?1:0;if(a[0]===0n)return b[0]<0n?-1:1;
  const sa=a[0]>0n?1:-1,sb=b[0]>0n?1:-1;if(sa===sb)return sa;
  let d=qs(qm(a,a),qm(Q(5),qm(b,b)));return d[0]>0n?sa:d[0]<0n?sb:0}
 function gf(x,upper){let l=0,h=upper+1;while(l+1<h){let m=(l+h)>>1;if(sign(gs(x,G(m)))>=0)l=m;else h=m}return BigInt(l)}
 let golden=0,goldenLayers=0,markov=0,projective=0,trace=0;
 const matmul=(A,B)=>Array.from({length:2},(_,i)=>Array.from({length:2},(_,j)=>ga(gm(A[i][0],B[0][j]),gm(A[i][1],B[1][j]))));
 const M=[[G(0),G(1)],[G(1),G(1)]],P=[[G(0),G(1)],[lp,lam]];
 ck(ge(ga(lam,lp),G(1)),"golden partition");
 // Unnormalized stationary row (lambda^2,1).
 let pi=[lp,G(1)];ck(pi.every((x,j)=>ge(x,ga(gm(pi[0],P[0][j]),gm(pi[1],P[1][j])))),"stationary row");
 let A=[[G(1),G(0)],[G(0),G(1)]],L0=2n,L1=1n;
 for(let j=0;j<=64;j++){
  let L=j===0?L0:L1;
  ck(ge(ga(A[0][0],A[1][1]),G(L)),"Lucas trace");trace++;
  if(j>=1)[L0,L1]=[L1,L0+L1];A=matmul(A,M);
 }
 let x=Q(0);for(let n=0;n<64;n++){
  let y=qd(one,qa(one,x)),X=[x,zero],Y=[y,zero],r=gs(X,lam),s=ga(X,phi);
  // (F(x)-lambda)/(F(x)+phi)= -lambda^2*(x-lambda)/(x+phi).
  ck(ge(gm(gs(Y,lam),s),gm(gn(lp),gm(r,ga(Y,phi)))),"projective ratio");projective++;
  x=y;
 }
 // Literal floor renewal for golden weights. Cost-j multiplicity is F_(j+1).
 for(let n=0;n<=256;n++)for(let off of [0,1,2]){
  let t=[Q(3*n+off,3),zero],F0=1n,F1=1n,T=t,total=0n;
  for(let j=0;j<128;j++){
   let v=gf(T,n+1);if(!v)break;
   let k=v-gf(gm(lam,T),n+1)-gf(gm(lp,T),n+1);
   ck(k===0n||k===1n,"golden carry");total+=F0*k;goldenLayers++;
   T=gm(T,lam);[F0,F1]=[F1,F0+F1];
  }
  ck(total===fl(t[0]),"golden grouped renewal");golden++;
 }
 let pwr=P;
 for(let j=1;j<=40;j++){
  for(let i=0;i<2;i++)ck(ge(ga(pwr[i][0],pwr[i][1]),G(1))&&pwr[i].every(x=>sign(x)>=0),"Markov transport");
  // stationary correction multiplied by (-lambda²)^j.
  const den=ga(lp,G(1)),r=gg(2*j),sg=j%2?gn(r):r;
  for(let i=0;i<2;i++)for(let k=0;k<2;k++)ck(ge(gs(gm(den,pwr[i][k]),pi[k]),gm(sg,gs(gm(den,G(i===k?1:0)),pi[k]))),"exact golden mixing mode");
  pwr=matmul(pwr,P);markov++;
 }
 // Exact non-Euler positive Dirichlet multiplier A(s)=1+7*9^-s+9*81^-s.
 // Its polynomial roots in x lie in (-1,-1/3) and (-1/3,-1/9).
 const poly=x=>qa(qa(one,qm(Q(7),x)),qm(Q(9),qm(x,x)));
 ck(poly(Q(-1))[0]>0n&&poly(Q(-1,3))[0]<0n&&poly(Q(-1,9))[0]>0n,"two off-critical root brackets");
 const d=9n,a=7n;
 let mutantChecks=0,carryMutants=0;
 for(let n=1;n<=200;n++){
  const x=Q(n,13),xp=qd(one,qm(Q(d),x));
  ck(qe(poly(xp),qd(poly(x),qm(Q(d),qm(x,x)))),"conductor-81 reciprocal polynomial");mutantChecks++;
  const C=t=>fl(t)-2n*fl(qd(t,Q(2)));
  let v=C(x)+a*C(qd(x,Q(9)))+d*C(qd(x,Q(81)));
  ck(v>=0n&&v<=17n,"positive counterfeit carry");carryMutants++;
 }
 return {partitions,floors,trees,golden,goldenLayers,trace,projective,markov,mutantChecks,carryMutants};
}
console.log(JSON.stringify(recursiveCarryProbe(),null,2));
