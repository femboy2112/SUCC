// Exact rational species/resolvent transfer, energy balance, finite conditioning bridge.
function kernelProbe(){
 const ck=(v,msg)=>{if(!v)throw Error(msg)};
 const R=(t,N)=>(4*t+1)%N;
 const gcd=(a,b)=>{a=a<0n?-a:a;while(b){[a,b]=[b,a%b]}return a};
 const norm=(f,d)=>{let g=d;for(let v of f)g=gcd(v,g);return {f:f.map(v=>v/g),d:d/g}};
 const equal=(a,b)=>a.f.length===b.f.length&&a.f.every((v,i)=>v*b.d===b.f[i]*a.d);
 const sum=f=>f.reduce((a,b)=>a+b,0n);
 const sq=f=>sum(f.map(x=>x*x));
 function A(u){
  const N=u.f.length,D=4n**BigInt(N)-1n;let t=0,v=0n;
  for(let j=1;j<=N;j++){t=R(t,N);v=4n*v+3n*u.f[t]}
  ck(t===0,"cycle closes");
  const a=Array(N).fill(0n),seen=new Set();t=0;
  for(let i=0;i<N;i++){ck(!seen.has(t),"R full cycle");seen.add(t);a[t]=v;t=R(t,N);v=4n*v-3n*D*u.f[t]}
  ck(v===a[0],"resolvent cycle consistency");
  return norm(a,D*u.d);
 }
 function B(u){
  const N=u.f.length,V=3*N,b=Array(V).fill(0n);
  for(let t=0;t<N;t++){b[3*t+1]=u.f[t];b[(2*(3*t+1))%V]=2n*u.f[t]}
  return {f:b,d:u.d};
 }
 const L=u=>B(A(u));
 function direct(u){
  const N=u.f.length,V=3*N,P=2*N,D=2n**BigInt(P)-1n,b=Array(V).fill(0n);
  let inv=1,weight=2n**BigInt(P-1);
  // Forward stochastic affine maps x -> (3x+1)*2^{-a}.
  for(let a=1;a<=P;a++){
   inv=(inv+(inv%2)*V)/2;
   for(let x=0;x<N;x++)b[((3*x+1)*inv)%V]+=3n*weight*u.f[x];
   weight/=2n;
  }
  ck(inv===1,"complete gap cycle");
  return norm(b,D*u.d);
 }
 const lift=u=>({f:Array.from({length:3*u.f.length},(_,i)=>u.f[i%u.f.length]),d:u.d});
 const project=u=>{let N=u.f.length/3;return norm(Array.from({length:N},(_,i)=>u.f[i]+u.f[i+N]+u.f[i+2*N]),3n*u.d)};
 const difference=(u,v)=>norm(u.f.map((a,i)=>a*v.d-v.f[i]*u.d),u.d*v.d);
 let tests=0,levels=[],previous={f:[1n],d:1n},detail=null;
 for(let m=0;m<=6;m++){
  const N=3**m;
  const arbitrary={f:Array.from({length:N},(_,i)=>BigInt((i*i+7*i+3)%17-8)),d:1n};
  for(const u of [arbitrary,previous]){
   const g=A(u),v=B(g);
   ck(sum(g.f)*u.d===sum(u.f)*g.d,"A mean");
   ck(sum(v.f)===3n*sum(g.f),"B mean");
   ck(sum(v.f.map(a=>a<0n?-a:a))===3n*sum(g.f.map(a=>a<0n?-a:a)),"B L1");
   ck(sq(v.f)===5n*sq(g.f),"B L2");
   const grad=sq(g.f.map((a,t)=>a-g.f[R(t,N)]));
   ck(9n*sq(u.f)*g.d*g.d===(9n*sq(g.f)+4n*grad)*u.d*u.d,"energy identity");
   if(m<=4)ck(equal(v,direct(u)),"independent forward geometric operator");
   ck(equal(L(lift(u)),lift(v)),"lift intertwining");
   if(m>0)ck(equal(project(v),L(project(u))),"projection intertwining");
   tests++;
  }
  const next=L(previous);
  ck(equal(project(next),previous),"consistent reference tower");
  const newDetail=difference(next,lift(previous));
  if(detail)ck(equal(newDetail,L(detail)),"detail recursion");
  const ratio=(a,b)=>{if(a===0n)return 0;const sign=a<0n?-1:1;a=a<0n?-a:a;let A=a.toString(),B=b.toString();return sign*Number(A.slice(0,15))/Number(B.slice(0,15))*10**(Math.max(0,A.length-15)-Math.max(0,B.length-15))};
  const tv=ratio(sum(newDetail.f.map(x=>x<0n?-x:x)),2n*BigInt(newDetail.f.length)*newDetail.d);
  levels.push({n:m+1,detailTV:tv,energy:ratio(sq(next.f),BigInt(next.f.length)*next.d*next.d)});
  previous=next;detail=newDetail;
 }
 // Exact conditioning bridge: enumerate all words and all compositions.
 let words=0,compositionChecks=0,groups=0;
 const T=x=>x%2?(3*x+1)/2:x/2;
 for(let m=0;m<=12;m++){
  const X=2**m,actual=Array.from({length:m+1},()=>new Map()),compiled=actual.map(()=>new Map());
  for(let n=X;n<2*X;n++){let y=n,s=0;for(let j=0;j<m;j++){s+=y%2;y=T(y)}const z=y-3**s;ck(0<=z&&z<3**s,"endpoint range");actual[s].set(z,(actual[s].get(z)||0)+1);words++}
  for(let s=0;s<=m;s++){
   const G=3**s;
   function visit(i,budget,z){
    if(i===s){compiled[s].set(z,(compiled[s].get(z)||0)+1);compositionChecks++;return}
    let inv=1;
    for(let a=1;a<=budget-(s-i-1);a++){inv=(inv+(inv%2)*G)/2;visit(i+1,budget-a,((3*z+1)*inv)%G)}
   }
   visit(0,m,0); // remaining budget = initial even prefix; each composition has weight 2^(-m-1)
   ck(actual[s].size===compiled[s].size&&[...actual[s]].every(([z,v])=>compiled[s].get(z)===v),"composition conditional count");
   groups++;
  }
 }
 return {tests,levels,words,compositionChecks,groups};
}
console.log(JSON.stringify(kernelProbe(),null,2));
