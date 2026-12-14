// Exact rational and integer controls for affine curvature, action density and retrieval forests.
function probe(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,Q(-b[0],b[1])),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],sum=a=>a.reduce(add,Q(0));
 let diamonds=0,variationChecks=0,integerChecks=0;
 for(let p=2;p<=7;p++)for(let q=2;q<=8;q++)for(let b=-2;b<=3;b++)for(let c=-2;c<=3;c++){
   let k=(p-1)*c-(q-1)*b;
   let coeff=[q,1,-p,-1].map(x=>Q(x)),w=[Q(2),Q(3,2),Q(5),Q(7,3)];
   let G=sum(coeff.map((x,i)=>div(sq(x),w[i]))),e=coeff.map((x,i)=>div(mul(Q(k),x),mul(w[i],G)));
   let action=v=>div(sum(v.map((x,i)=>mul(w[i],sq(x)))),Q(2));
   let S=div(Q(k*k),mul(Q(2),G));
   ok(eq(sum(e.map((x,i)=>mul(x,coeff[i]))),Q(k))&&eq(action(e),S),"diamond optimum");
   for(let i=0;i<3;i++){
     let z=e.slice();z[i]=add(z[i],Q(3,7));z[3]=add(z[3],mul(coeff[i],Q(3,7)));
     ok(eq(sum(z.map((x,i)=>mul(x,coeff[i]))),Q(k))&&le(S,action(z)),"diamond variation");variationChecks++;
   }
   diamonds++;
 }
 for(let x=1;x<=15;x++)for(let u=-3;u<=3;u++)for(let v=-3;v<=3;v++)for(let z=-8;z<=8;z++){
   let a=2*x+u,b=3*x+1+v,y=6*x+1+z;
   let e=[u,y-(3*a+1),v,y-2*b];
   ok(3*e[0]+e[1]-2*e[2]-e[3]===1,"native curvature");
   ok(e.reduce((s,x)=>s+x*x,0)>=1,"integer gap");integerChecks++;
 }
 let grids=0,faceChecks=0,integerGridChecks=0,realGridChecks=0;
 for(let p=2;p<=6;p++)for(let q=2;q<=7;q++)for(let m=1;m<=8;m++)for(let n=1;n<=7;n++){
   const P=BigInt(p),Qq=BigInt(q),F=m*n,den=(p-1)**2+(q-1)**2;
   const r=Q((p-1)*(q-1),den),s=Q(-((p-1)**2),den),shift=div(r,Q(p-1));
   const values=(kind,i,j)=>{
      let t=P**BigInt(i)*Qq**BigInt(j);
      if(kind===0)return Q(t*2n);
      if(kind===1)return sub(mul(Q(t),add(Q(2),shift)),shift);
      return Q(t*2n+BigInt(((i*13+j*7+i*j*3+p*q)%9)-4));
   };
   const calc=kind=>{
     let R=Array.from({length:n+1},(_,j)=>Array.from({length:m},(_,i)=>sub(values(kind,i+1,j),mul(Q(p),values(kind,i,j)))));
     let S=Array.from({length:n},(_,j)=>Array.from({length:m+1},(_,i)=>sub(sub(values(kind,i,j+1),mul(Q(q),values(kind,i,j))),Q(1))));
     let edges=R.flat().concat(S.flat()),energy=div(sum(edges.map(sq)),Q(2)),positive=new Set();
     for(let j=0;j<n;j++)for(let i=0;i<m;i++){
        let a=[[mul(Q(q),R[j][i]),"r"+i+":"+j],[S[j][i+1],"s"+(i+1)+":"+j],[mul(Q(-p),S[j][i]),"s"+i+":"+j],[mul(Q(-1),R[j+1][i]),"r"+i+":"+(j+1)]];
        ok(eq(sum(a.map(v=>v[0])),Q(p-1)),"grid curl");
        let e=a.find(v=>v[0][0]>0n);ok(e&&!positive.has(e[1]),"distinct positive edge");positive.add(e[1]);faceChecks++;
     }
     ok(le(Q((p-1)**2*F*F,2*(den*F+2*q*m+2*p*n)),energy),"real lower");
     if(kind!==1){ok(le(Q(F,2),energy),"integer lower");integerGridChecks++}
     return energy;
   };
   ok(eq(calc(0),Q((m+1)*n,2)),"integer upper");
   ok(eq(calc(1),div(add(mul(Q(m*(n+1)),sq(r)),mul(Q((m+1)*n),sq(s))),Q(2))),"real upper");realGridChecks++;
   calc(2);grids++;
 }
 let forests=0,dp=[0,0];
 for(let n=2;n<=100;n++){let best=Infinity;for(let i=1;i<n;i++)best=Math.min(best,n+dp[i]+dp[n-i]);dp[n]=best}
 let A=Array.from({length:101},()=>Array(101).fill(Infinity));A[0][0]=0;
 for(let C=1;C<=100;C++)for(let D=C;D<=100;D++){
   for(let n=1;n<=D-C+1;n++)A[C][D]=Math.min(A[C][D],dp[n]+A[C-1][D-n]);
   let m=0;while(C*2**m<D)m++;
   ok(A[C][D]===D*(m+1)-C*2**m,"forest optimum");forests++;
 }
 return {diamonds,variationChecks,integerChecks,grids,faceChecks,integerGridChecks,realGridChecks,forests};
}
console.log(JSON.stringify(probe(),null,2));
