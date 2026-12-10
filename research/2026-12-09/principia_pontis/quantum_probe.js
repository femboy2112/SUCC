"use strict";
function quantumGeometryProbe(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],ge=(a,b)=>sub(a,b)[0]>=0n;
 const sum=a=>a.reduce(add,F(0));
 const matmul=(a,b)=>a.map(r=>b[0].map((_,j)=>sum(r.map((v,k)=>mul(v,b[k][j])))));
 const tr=a=>a[0].map((_,i)=>a.map(r=>r[i]));
 const diag=d=>d.map((x,i)=>d.map((_,j)=>i===j?x:F(0)));
 const same=(a,b)=>a.every((r,i)=>r.every((v,j)=>eq(v,b[i][j])));
 let mirrors=0,compositions=0,adjointFailures=0;
 for(let n of [2,3])for(let s=1;s<=9;s++){
  const d=Array.from({length:n},(_,i)=>F(1+(s+i*3)%7)),D=diag(d),Di=diag(d.map(x=>div(F(1),x)));
  const matrices=Array.from({length:8},(_,k)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>F(((i+2)*(j+3)*(k+1)+s)%9-4,1+(i+j+k)%3))));
  const mir=A=>matmul(matmul(D,tr(A)),Di);
  for(let A of matrices){let M=mir(A);ck(same(matmul(A,D),matmul(D,tr(M))),"actual weighted mirror contraction");mirrors++;
   if(!same(mir(tr(A)),tr(M)))adjointFailures++;
   for(let B of matrices){ck(same(mir(matmul(A,B)),matmul(mir(B),mir(A))),"actual anti composition");compositions++}
  }
 }
 const Z=(r,i=F(0))=>[r,i],zadd=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],zmul=(a,b)=>[sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0]))],zc=a=>[a[0],neg(a[1])],zeq=(a,b)=>eq(a[0],b[0])&&eq(a[1],b[1]);
 const zmulmat=(a,b)=>a.map(r=>b[0].map((_,j)=>r.map((v,k)=>zmul(v,b[k][j])).reduce(zadd,Z(F(0)))));
 const ztrace=a=>a.map((r,i)=>r[i]).reduce(zadd,Z(F(0)));
 const zdet=a=>zadd(zmul(a[0][0],a[1][1]),zc(zmul(zmul(a[0][1],a[1][0]),Z(F(-1))))); // determinant used only Hermitian where off-diagonal product is real
 let fidelities=0,pureFidelities=0,negativities=0;
 for(let den=1;den<=12;den++)for(let num=-den;num<=den;num++){
  const C=F(num,den),half=F(1,2),cross=mul(half,C),rho=[[Z(half),Z(cross)],[Z(cross),Z(half)]];
  for(let [co,si] of [[F(1),F(0)],[F(0),F(1)],[F(3,5),F(4,5)],[F(5,13),F(-12,13)],[F(-7,25),F(24,25)]]){
   ck(eq(add(sq(co),sq(si)),F(1)),"phase");
   let u=Z(sub(sq(co),sq(si)),mul(F(2),mul(co,si)));
   let rd=[[Z(half),zmul(Z(cross),zc(u))],[zmul(Z(cross),u),Z(half)]];
   let det=zdet(rho),det2=zdet(rd);ck(zeq(det,det2)&&det[1][0]===0n,"determinant");
   const T=ztrace(zmulmat(rho,rd));ck(T[1][0]===0n,"real trace");
   let fidelity=add(T[0],mul(F(2),det[0])),prediction=sub(F(1),mul(sq(C),sq(si)));
   ck(eq(fidelity,prediction),"mixed fidelity");fidelities++;
   const p=F(num+den,2*den),q=sub(F(1),p),o=Z(co,mul(sub(p,q),si));
   ck(eq(add(sq(o[0]),sq(o[1])),sub(F(1),mul(mul(F(4),mul(p,q)),sq(si)))),"pure overlap");pureFidelities++;
   // PT nontrivial block [[0,C/2],[C/2,0]] has eigenvectors (1,+/-1) with eigenvalues +/- C/2.
   for(let sign of [-1,1]){let v=[F(1),F(sign)],out=matmul([[F(0),cross],[cross,F(0)]],v.map(x=>[x]));let e=mul(F(sign),cross);ck(out.every((r,i)=>eq(r[0],mul(e,v[i]))),"PT eigenvector");negativities++}
  }
 }
 // Exhaustive phase-word reduction of coherent |clock,sign> x Bell code.
 let words=0,partialTraces=0,purities=0,entropyControls=0;
 const roots=[[1,0],[0,1],[-1,0],[0,-1]];
 for(let B=1;B<=7;B++)for(let code=0;code<4**B;code++){
  let k=code,a=0,b=0,columns=[];for(let j=0;j<B;j++){let [x,y]=roots[k%4];k=Math.floor(k/4);a+=2*x;b+=y-y;columns.push([x,y],[x,-y])}
  // Amplitudes per row of (00,11) are (1,phase)/sqrt(4B).
  let rr=0,ii=0,diag1=0,diag2=0;for(let [x,y] of columns){rr+=x;ii-=y;diag1++;diag2+=x*x+y*y}
  ck(rr===a&&ii===b&&diag1===2*B&&diag2===2*B,"explicit partial trace");partialTraces++;
  const den=4*B,ptN2=rr*rr; // N^2=rr^2/den^2; 4 N^2 + 2(1-purity)=1
  const purityNumer=diag1*diag1+diag2*diag2+2*(rr*rr+ii*ii);
  ck(4*ptN2+2*(den*den-purityNumer)===den*den,"tangle transfer");purities++;
  let C=rr/(2*B),p=(1+C)/2,H=(p>0?-p*Math.log(p):0)+(p<1?-(1-p)*Math.log(1-p):0),def=Math.LN2-H;
  ck(def+1e-12>=C*C/2&&def<=Math.LN2*C*C+1e-12,"entropy bounds");entropyControls++;words++;
 }
 // Graph QFI/Bures Hessian algebra on weighted rational conductances.
 let laplacians=0,quadraticChecks=0;
 for(let n=2;n<=5;n++)for(let k=0;k<100;k++){
  let L=Array.from({length:n},()=>Array.from({length:n},()=>F(0))),edges=[];
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let w=sq(F(((i+1)*(j+2)+k)%11-5,5));edges.push([i,j,w]);L[i][i]=add(L[i][i],w);L[j][j]=add(L[j][j],w);L[i][j]=sub(L[i][j],w);L[j][i]=sub(L[j][i],w)}
  ck(L.every(r=>eq(sum(r),F(0))),"common phase null");laplacians++;
  for(let l=0;l<5;l++){let x=Array.from({length:n},(_,i)=>F((i*l+k+i*i)%9-4,1+(i+l)%3));let a=sum(x.map((v,i)=>mul(v,sum(L[i].map((w,j)=>mul(w,x[j])))))),b=sum(edges.map(([i,j,w])=>mul(w,sq(sub(x[i],x[j])))));ck(eq(a,b)&&ge(a,F(0)),"geometry quadratic form");quadraticChecks++}
 }
 return{scope:"exact rational weighted mirror, mixed two-level fidelity, PT block, phase-word partial trace and graph Dirichlet; entropy floating inequalities only",mirrors,compositions,adjointFailures,fidelities,pureFidelities,negativities,words,partialTraces,purities,entropyControls,laplacians,quadraticChecks};
}
console.log(JSON.stringify(quantumGeometryProbe(),null,2));
