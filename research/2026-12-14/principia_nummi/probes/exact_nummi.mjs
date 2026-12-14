function main(){
  // Exact rational/complex-rational calibration. No spectral zeros.
  const abs=a=>a<0n?-a:a;
  const gcd=(a,b)=>b?gcd(b,a%b):abs(a);
  const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return[n/g,d/g]};
  const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
  const neg=a=>Q(-a[0],a[1]), sub=(a,b)=>add(a,neg(b));
  const mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]), div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]);
  const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1], sq=a=>mul(a,a);
  const sum=a=>a.reduce(add,Q(0)), dot=(a,b)=>sum(a.map((x,i)=>mul(x,b[i])));
  const power=(a,n)=>{let y=Q(1);for(let j=0;j<n;j++)y=mul(y,a);return y};
  const fmt=a=>a[0]+"/"+a[1];
  const Z=(a,b=Q(0))=>[a,b], za=(a,b)=>Z(add(a[0],b[0]),add(a[1],b[1]));
  const zs=(a,b)=>Z(sub(a[0],b[0]),sub(a[1],b[1]));
  const zm=(a,b)=>Z(sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0])));
  const norm=a=>add(sq(a[0]),sq(a[1])), conj=a=>Z(a[0],neg(a[1]));
  const zd=(a,b)=>zm(a,Z(div(b[0],norm(b)),neg(div(b[1],norm(b)))));
  const zsum=a=>a.reduce(za,Z(Q(0))), zp=(a,n)=>{let v=Z(Q(1));while(n--)v=zm(v,a);return v};
  const zeq=(a,b)=>eq(a[0],b[0])&&eq(a[1],b[1]);
  const check=(b,msg)=>{if(!b)throw Error(msg)};
  const one=Q(1),zero=Q(0);
  const A=Q(3,5),B=Q(4,5),D=Q(5,13),E=Q(12,13);
  // Orthogonal scattering: (u,c) first rotates, then (intermediate,v).
  function step(x,u){const [c,v]=x;const h=sub(mul(A,u),mul(B,c));return {x:[add(mul(B,u),mul(A,c)),add(mul(E,h),mul(D,v))],y:sub(mul(D,h),mul(E,v))}}
  function run(us,x=[zero,zero]){let ys=[];for(const u of us){let s=step(x,u);x=s.x;ys.push(s.y);}return{x,ys}}
  let gram=0,initial=0,frequency=0,discrete=0,dyadic=0,euler=0,mutants=0;
  for(let n=1;n<=8;n++){
    const impulses=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>Q(i===j?1:0)));
    const runs=impulses.map(u=>run(u));
    for(let i=0;i<n;i++)for(let j=0;j<n;j++){
      check(eq(dot(impulses[i],impulses[j]),add(dot(runs[i].ys,runs[j].ys),dot(runs[i].x,runs[j].x))),"full path Gram");gram++;
    }
    for(let k=0;k<7;k++){
      let u=Array.from({length:n},(_,i)=>Q((i+2*k)%7-3,3)),v=Array.from({length:n},(_,i)=>Q((2*i+k)%5-2,5));
      let x0=[Q(k-2,3),Q(2,7)],z0=[Q(1,2),Q(k+1,4)];
      const x=run(u,x0),y=run(v,z0);
      check(eq(add(dot(u,v),dot(x0,z0)),add(dot(x.ys,y.ys),dot(x.x,y.x))),"initial-state polarized ledger");initial++;
    }
  }
  // Solve the exact two-state resolvent for F(z).
  function transfer(z){
    const a=sub(one,mul(z,A)), b=zero, c=mul(z,mul(E,B)), d=sub(one,mul(z,D));
    const u=B,v=mul(E,A),det=sub(mul(a,d),mul(b,c));
    const g=[div(sub(mul(d,u),mul(b,v)),det),div(sub(mul(a,v),mul(c,u)),det)];
    const f=sub(mul(D,A),mul(z,add(mul(mul(D,B),g[0]),mul(E,g[1]))));
    return {g,f};
  }
  for(let i=-4;i<=4;i++)for(let j=-4;j<=4;j++){
    let z=Q(i,5),w=Q(j,5),a=transfer(z),b=transfer(w);
    check(eq(sub(one,mul(a.f,b.f)),mul(sub(one,mul(w,z)),dot(b.g,a.g))),"Schur kernel");frequency++;
  }
  // Exact marked three-point interferometer. Phase powers model t-doubling.
  const us=[Q(-1),Q(0),Q(2)], probs=[Q(1,6),Q(1,3),Q(1,2)];
  const mean=sum(us.map((u,i)=>mul(u,probs[i])));
  const centered=us.map(u=>sub(u,mean));
  const variance=sum(centered.map((u,i)=>mul(sq(u),probs[i])));
  const expectation=xs=>zsum(xs.map((z,i)=>zm(Z(probs[i]),z)));
  const phases=[Z(zero,one),Z(one),Z(Q(-1))];
  for(let k=0;k<=16;k++){
    const p=phases.map(z=>zp(z,k));const a=expectation(p), da=expectation(p.map((z,i)=>zm(Z(centered[i]),z)));
    const res=p.map((z,i)=>zs(zs(z,a),zm(Z(div(centered[i],variance)),da)));
    const defect=sub(one,norm(a)), tangent=div(norm(da),variance);
    check(eq(defect,add(tangent,sum(res.map((z,i)=>mul(probs[i],norm(z)))))),"tangent exact split");
    const diff=zs(expectation(p.map(z=>zm(z,z))),zm(a,a));
    check(sub(sq(defect),norm(diff))[0]>=0n,"doubling defect bound");discrete++;
  }
  // Each tensor cell has known modulus; no gain in raw pre/post states.
  const x=Z(Q(1,2),Q(3,8)),y=zs(Z(one),x);
  const choose=(n,k)=>{let b=1n;for(let i=1;i<=k;i++)b=b*BigInt(n-i+1)/BigInt(i);return Q(b)};
  for(let m=0;m<=16;m++){
    const cells=Array.from({length:m+1},(_,k)=>zm(Z(choose(m,k)),zm(zp(x,k),zp(y,m-k))));
    check(zeq(zsum(cells),Z(one)),"signed total");
    let moduli=cells.map((a,k)=>{let expected=mul(choose(m,k),power(Q(5,8),m));check(eq(norm(a),sq(expected)),"cell absolute norm");dyadic++;return expected});
    check(eq(sum(moduli),power(Q(5,4),m)),"total absolute gain");
    check(eq(mul(sq(sum(moduli)),power(Q(16,25),m)),one),"overlap cost");
  }
  // Finite genuine prime weights at sigma=2, arbitrary torus phases (not one real t).
  const primes=[2,3,5,7,11,13], angles=[Z(zero,one),Z(Q(-1)),Z(Q(3,5),Q(4,5)),Z(Q(5,13),Q(-12,13)),Z(one),Z(Q(-1))];
  let total=Z(one),paid=zero;
  for(let i=0;i<primes.length;i++){
    const p=primes[i],q=Q(1,p*p),phase=angles[i];
    const a=zd(Z(sub(one,q)),zs(Z(one),zm(Z(q),phase)));
    const local=div(mul(mul(Q(2),q),sub(one,phase[0])),norm(zs(Z(one),zm(Z(q),phase))));
    check(eq(sub(one,norm(a)),local),"prime attenuation");
    paid=add(paid,mul(norm(total),local));total=zm(total,a);
    check(eq(sub(one,norm(total)),paid),"prime ordered telescoping");euler++;
  }
  // RR-09 exact reflection and off-axis polynomial brackets.
  const poly=(b,x)=>add(add(one,mul(Q(b),x)),mul(Q(6),sq(x)));
  for(let b of [2,6])for(let i=1;i<=20;i++){
    const x=Q(i,11),rx=div(one,mul(Q(6),x));
    check(eq(poly(b,rx),div(poly(b,x),mul(Q(6),sq(x)))),"matched artificial reflection");mutants++;
  }
  check(poly(6,Q(-1,6))[0]>0n&&poly(6,Q(-1,3))[0]<0n&&poly(6,Q(-1))[0]>0n,"off-axis root brackets");
  check(2*2-4*6<0,"on-axis conjugate roots");
  // A cycle returns the same zero output for different coin addresses, but changes hidden rail.
  const cycle=(us)=>{let c=zero,v=zero,y=[];for(let u of us){y.push(v);[c,v]=[u,c]}return{c,v,y}};
  const early=cycle([one,zero]),late=cycle([zero,one]),none=cycle([zero,zero]);
  check(early.y.every(x=>eq(x,zero))&&late.y.every(x=>eq(x,zero))&&none.y.every(x=>eq(x,zero)),"same buttons/output");
  check(eq(early.v,one)&&eq(late.c,one)&&eq(none.c,zero)&&eq(none.v,zero),"different marked coin states");
  return {status:"all exact assertions passed",path_gram_cells:gram,nonzero_initial_polarized_cases:initial,Schur_kernel_pairs:frequency,tangent_and_doubling_cases:discrete,complex_sheet_cells:dyadic,prime_ports:euler,artificial_reflection_cases:mutants,additional_controls:["off-axis brackets","on-axis factor","coin address"],sixteen_copy_gain:fmt(power(Q(5,4),16)),sixteen_copy_success:fmt(power(Q(16,25),16)),finite_euler_defect:fmt(paid)};
}
console.log(JSON.stringify(main(),null,2));
