"use strict";
function geometryStressProbe(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b){[a,b]=[b,a%b]}return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denom");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],ge=(a,b)=>sub(a,b)[0]>=0n,sum=a=>a.reduce(add,Q(0));
 const inner=(z,d)=>[sum(z.map((a,i)=>add(mul(a[0],d[i][0]),mul(a[1],d[i][1])))),sum(z.map((a,i)=>sub(mul(a[0],d[i][1]),mul(a[1],d[i][0]))))];
 const norm=z=>inner(z,z)[0];
 let fs=0,stress=0,fisher=0,chain=0,phaseControls=0,ward=0,trace=0,cone=0,clock=0,iso=0,initial=0,lawGram=0;
 for(let s=1;s<=256;s++){
   const make=(i,k)=>[Q(((i+2)*(s+k+3)+i*i)%13-6,1+(s+i+k)%3),Q(((i+1)*(s+2*k+1)+k)%11-5,1+(s+k)%4)];
   let z=Array.from({length:7},(_,i)=>make(i,1)),d=Array.from({length:7},(_,i)=>make(i,6));
   // Ensure each component nonzero to avoid the rational chart seam; zeros handled in proof.
   z=z.map(a=>eq(add(sq(a[0]),sq(a[1])),Q(0))?[Q(1),Q(0)]:a);
   let V=norm(z),K=norm(d),[Re,Im]=inner(z,d),Vd=mul(Q(2),Re),totalFS=sub(div(K,V),div(add(sq(Re),sq(Im)),sq(V)));
   let P=[],Pd=[],A=[],G=[],fineF=Q(0),within=Q(0),i0=0;
   for(let size of [2,3,2]){
    let zz=z.slice(i0,i0+size),dd=d.slice(i0,i0+size);i0+=size;
    let v=norm(zz),k=norm(dd),[r,i]=inner(zz,dd),vd=mul(Q(2),r),p=div(v,V),pd=div(sub(mul(vd,V),mul(v,Vd)),sq(V));
    P.push(p);Pd.push(pd);A.push(div(i,v));G.push(sub(div(k,v),div(add(sq(r),sq(i)),sq(v))));
    for(let l=0;l<size;l++){
      let u=norm([zz[l]]),ud=mul(Q(2),inner([zz[l]],[dd[l]])[0]),q=div(u,v),qd=div(sub(mul(ud,v),mul(u,vd)),sq(v));
      within=add(within,mul(p,div(sq(qd),q)));
      let P0=div(u,V),Pd0=div(sub(mul(ud,V),mul(u,Vd)),sq(V));fineF=add(fineF,div(sq(Pd0),P0));
    }
   }
   let I=sum(Pd.map((x,i)=>div(sq(x),P[i]))),mean=sum(A.map((x,i)=>mul(x,P[i]))),varA=sub(sum(A.map((x,i)=>mul(sq(x),P[i]))),sq(mean)),intra=sum(G.map((x,i)=>mul(x,P[i])));
   let rhs=add(div(I,Q(4)),add(intra,varA));ck(eq(totalFS,rhs)&&ge(varA,Q(0))&&ge(intra,Q(0)),"FS split");fs++;
   ck(eq(K,add(div(sq(Vd),mul(Q(4),V)),mul(V,add(totalFS,sq(mean))))),"stress split");stress++;
   ck(eq(fineF,add(I,within)),"Fisher chain");chain++;
   ck(ge(totalFS,div(I,Q(4))),"probability lower bound");fisher++;
   // No new gravitational field is created by a constant isometric duplication.
   const embed=z=>z.flatMap(a=>[a.map(x=>mul(Q(3,5),x)),a.map(x=>mul(Q(4,5),x))]);
   ck(eq(norm(embed(z)),V)&&eq(norm(embed(d)),K)&&inner(embed(z),embed(d)).every((v,i)=>eq(v,[Re,Im][i])),"isometry");iso++;
   // Pure common phase mutation: FS and every family probability constant, physical kinetic current nonzero.
   let alpha=Q(s,17),phase=z.map(a=>[neg(mul(alpha,a[1])),mul(alpha,a[0])]);
   let [r,i]=inner(z,phase),n=norm(phase);
   ck(eq(r,Q(0))&&eq(sub(div(n,V),div(sq(i),sq(V))),Q(0))&&n[0]>0n,"common phase current");phaseControls++;
 }
 // Binomial clock Fisher score via exact rational binomial probabilities in q=sin^2 theta.
 const bin=(n,k)=>{let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a},pow=(a,k)=>Q(a[0]**BigInt(k),a[1]**BigInt(k));
 for(let N=1;N<=20;N++)for(let d=2;d<=10;d++)for(let n=1;n<d;n++){
  let q=Q(n,d),r=sub(Q(1),q),F=Q(0),P=Q(0);
  for(let j=0;j<=N;j++){let p=mul(Q(bin(N,j)),mul(pow(q,j),pow(r,N-j))),score=sub(div(Q(j),q),div(Q(N-j),r));F=add(F,mul(p,sq(score)));P=add(P,p)}
  ck(eq(P,Q(1))&&eq(mul(mul(q,r),F),Q(N)),"clock Fisher");clock++;
 }
 // Positive-frequency native initial constraint algebra for arbitrary internal variance, not only e0.
 for(let n=1;n<=12;n++)for(let s=1;s<=8;s++){
   let R=Q(2+s,5),kap=Q(1+s,3),f0=Q(s+1,20),dm=Q(n-3,1000),C0=Q(n+s,7),Vmag=Q(3,8),eps=Q(1,19),a=Q(2,3),ap=Q(s-4,7),Omega2=Q(n*n+s);
   let f=sub(f0,div(mul(Q(2),dm),R));
   let base=add(div(mul(f0,C0),Q(2)),Vmag);
   let E=add(add(div(mul(f,C0),Q(2)),Vmag),mul(sq(eps),add(mul(f,sq(ap)),mul(Q(2),mul(sq(a),Omega2)))));
   let A=div(mul(mul(kap,R),add(C0,mul(Q(2),mul(sq(eps),sq(ap))))),Q(2));
   let B=div(mul(mul(kap,sq(R)),mul(sq(eps),add(mul(f0,sq(ap)),mul(Q(2),mul(sq(a),Omega2))))),Q(2));
   ck(eq(div(mul(mul(kap,sq(R)),sub(E,base)),Q(2)),sub(B,mul(A,dm))),"constraint");initial++;
 }
 // Independent explicit micro-fiber contractions of actual forward operators on small apertures.
 let g=[1,1,2,6,24],D=g.map(x=>x*x),maps=[n=>n,n=>n+1,n=>2*n,n=>3*n,n=>4*n];
 for(let N=2;N<=4;N++)for(let a of maps)for(let b of maps){
   let actual=Q(0),expected=0;
   for(let n=1;n<=N;n++){
     let m=a(n),l=b(n);if(m>N||l>N||m!==l)continue;expected++;
     for(let x=0;x<D[n];x++){let r=D[m]/D[n];for(let y=0;y<r;y++)actual=add(actual,mul(Q(1,N*D[n]),sq(Q(g[n],g[m]))))}
   }
   ck(eq(actual,Q(expected,N)),"actual fiber Gram");lawGram++;
 }
 // Exact Lorentzian null-cone polarization: tests reconstruct trace-free part from paired null evaluations.
 const evalQ=(A,k)=>sum(k.map((x,i)=>mul(x,sum(k.map((y,j)=>mul(A[i][j],y))))));
 const E=i=>Array.from({length:4},(_,j)=>Q(i===j?1:0)),plus=(a,b)=>a.map((x,i)=>add(x,b[i])),scale=(a,k)=>a.map(x=>mul(x,k));
 for(let t=1;t<=64;t++){
  const A=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>Q(((i+j+1)*(t+i*j+1))%17-8,1+(i+j)%3)));
  let d=[];
  for(let i=1;i<=3;i++){
   let p=evalQ(A,plus(E(0),E(i))),m=evalQ(A,plus(E(0),scale(E(i),Q(-1))));
   ck(eq(div(sub(p,m),Q(4)),A[0][i]),"time-space");ck(eq(div(add(p,m),Q(2)),add(A[0][0],A[i][i])),"diagonal");d.push(div(add(p,m),Q(2)));cone+=2;
  }
  for(let i=1;i<=3;i++)for(let j=i+1;j<=3;j++){
    let v=plus(scale(E(i),Q(3,5)),scale(E(j),Q(4,5))),p=evalQ(A,plus(E(0),v)),m=evalQ(A,plus(E(0),scale(v,Q(-1))));
    let cross=div(sub(div(add(p,m),Q(2)),add(mul(Q(9,25),d[i-1]),mul(Q(16,25),d[j-1]))),Q(24,25));
    ck(eq(cross,A[i][j]),"spatial offdiag");cone++;
  }
  let trA=add(neg(A[0][0]),sum([A[1][1],A[2][2],A[3][3]]));
  ck(eq(div(sub(sum(d),trA),Q(4)),A[0][0]),"trace repair");trace++;
 }
 return {scope:"exact rational complex projective/Fisher/stress decomposition, source isometric fiber Gram, clock score, constraint and null-cone inverse; no PDE or physical measurement",fs,stress,fisher,chain,phaseControls,clock,iso,initial,lawGram,cone,trace};
}
console.log(JSON.stringify(geometryStressProbe(),null,2));
