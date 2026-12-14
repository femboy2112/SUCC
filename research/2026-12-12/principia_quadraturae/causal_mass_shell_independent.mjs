// Independent two-source affine decoder and integer complex Gram/periodic holonomy checks.
function independentMassProbe(){
 const ck=(ok,msg)=>{if(!ok)throw Error(msg)};
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 // Independent word decoder: use two actual sources in one binary cylinder.
 // The integral homogeneous matrix [G,B;0,X] is inferred from their outputs.
 const mm=(u,v)=>[u[0]*v[0]+u[1]*v[2],u[0]*v[1]+u[1]*v[3],u[2]*v[0]+u[3]*v[2],u[2]*v[1]+u[3]*v[3]];
 const adj=u=>[u[3],-u[1],-u[2],u[0]];
 const peq=(u,v)=>u.every((x,i)=>x*v[3]===v[i]*u[3]);
 const fixed=(h,n)=>h[0]*n+h[1]===h[3]*n;
 function history(n,d){
  const X=1n<<BigInt(d);let x=n,y=n+X;
  for(let j=0;j<d;j++){ck(x%2n===y%2n,"paired literal guards");x=T(x);y=T(y)}
  const G=y-x,B=X*x-G*n;
  ck(G>0n&&B>=0n,"positive affine history");
  return {x,M:[G,B,0n,X]};
 }
 let cylinder=0,meetings=0,loopPairs=0,periodic=0,identical=0,periodChecks=0,gramChecks=0,complexBoosts=0;
 const rows=Array.from({length:48},(_,i)=>Array.from({length:25},(_,j)=>history(BigInt(i+1),j)));
 for(let i=0;i<48;i++)for(let j=0;j<48;j++){
  const hits=[];
  for(let a=0;a<=8;a++)for(let b=0;b<=8;b++)if(rows[i][a].x===rows[j][b].x){
   const M=mm(adj(rows[j][b].M),rows[i][a].M);
   ck(M[0]*BigInt(i+1)+M[1]===M[3]*BigInt(j+1),"actual projected pair");
   hits.push({a,b,M});meetings++;
  }
  if(hits.length<2)continue;
  const first=hits[0];
  for(const second of hits.slice(1)){
   const a=Math.max(first.a,second.a),b1=first.b+a-first.a,b2=second.b+a-second.a;
   const r1=rows[j][b1],r2=rows[j][b2];
   ck(r1.x===r2.x,"aligned source clocks");
   const H=mm(second.M,adj(first.M));
   ck(fixed(H,BigInt(j+1)),"loop stabilizes source");
   if(b1===b2){ck(peq(H,[1n,0n,0n,1n]),"identical holonomy");identical++}
   else{
    let p=1,x=T(r1.x);while(x!==r1.x){x=T(x);p++;ck(p<=Math.abs(b2-b1),"literal periodic orbit")}
    ck(Math.abs(b2-b1)%p===0,"cycle multiple");
    const C=history(r1.x,p).M;
    const e=Math.abs(b2-b1)/p;
    let U=C[0]**BigInt(e),V=C[3]**BigInt(e);
    if(b2>b1)[U,V]=[V,U];
    ck(H[0]*V===H[3]*U&&H[0]!==H[3],"exact periodic slope");
    periodic++;periodChecks++;
   }
   loopPairs++;
  }
 }
 for(let m=0;m<=10;m++){let X=1n<<BigInt(m);for(let n=X;n<2n*X;n++){
  const {M,x}=history(n,m);let [G,B,_,V]=M;
  // A pair of exact sources: unnormalized determinant transport, independent of rationals.
  let u=n*n+(n+X)**2n,v=2n*n+X,w=2n;
  let a=G*G*u+2n*G*B*v+B*B*w,b=V*(G*v+B*w),c=V*V*w;
  ck(a*c-b*b===(G*V)**2n*(u*w-v*v),"homogeneous determinant transport");
  ck(u*w-v*v===X*X,"original pair variance");
  ck(a===V*V*(x*x+(x+G)**2n)&&b===V*V*(2n*x+G),"literal transported Gram");
  cylinder++;
 }}
 const z=(a=0,b=0)=>[BigInt(a),BigInt(b)],plus=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],minus=(a,b)=>plus(a,neg(b)),mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],conj=a=>[a[0],-a[1]],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const dot=(a,b)=>a.reduce((s,x,i)=>plus(s,mul(conj(x),b[i])),z());
 const norm2=a=>a[0]*a[0]+a[1]*a[1];
 const lin=(a,u,b,v)=>u.map((x,i)=>plus(mul(a,x),mul(b,v[i])));
 const mat=(a,b,c,d)=>[a,b,c,d];
 function shell(S,F){
  const a=dot(S,S),d=dot(F,F),b=dot(S,F);ck(a[1]===0n&&d[1]===0n,"real diagonals");
  const det=a[0]*d[0]-norm2(b);
  ck(det>=0n&&(a[0]+d[0])**2n-(a[0]-d[0])**2n-4n*norm2(b)===4n*det,"Hermitian shell");
  gramChecks++;return det;
 }
 for(let j=0;j<400;j++){
  const S=Array.from({length:3},(_,i)=>z((j+7*i)%11-5,(3*j+5*i)%13-6));
  const F=j%7===0?S.map(x=>mul(z(2,-1),x)):Array.from({length:3},(_,i)=>z((7*j+3*i)%17-8,(j+11*i)%19-9));
  const m=shell(S,F);
  const b=z(j%5-2,j%3-1),c=z(j%7-3,j%4-2);
  const G=mat(plus(z(1),mul(b,c)),b,c,z(1));
  ck(eq(minus(mul(G[0],G[3]),mul(G[1],G[2])),z(1)),"SL2 complex determinant");
  // K transforms as K G^dagger, so the new Gram is G Q G^dagger.
  const SS=lin(conj(G[0]),S,conj(G[1]),F),FF=lin(conj(G[2]),S,conj(G[3]),F);
  ck(shell(SS,FF)===m,"exact complex congruence invariance");
  if(j%7===0)ck(m===0n,"dependent rank-one control");
  complexBoosts++;
 }
 return {cylinder,meetings,loopPairs,periodic,identical,periodChecks,gramChecks,complexBoosts};
}
console.log(JSON.stringify(independentMassProbe(),null,2));
