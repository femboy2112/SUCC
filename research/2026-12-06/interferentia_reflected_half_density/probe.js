// Focused exact arithmetic probe. Run: node probe.js
function probe(){
  const ok=(c,m)=>{if(!c)throw Error(m)};
  const abs=x=>x<0n?-x:x;
  function gcd(a,b){a=abs(a);b=abs(b);while(b){let z=a%b;a=b;b=z;}return a;}
  function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"zero denominator");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];}
  const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
  const neg=a=>[-a[0],a[1]];
  const sub=(a,b)=>add(a,neg(b));
  const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]);
  const div=(a,b)=>R(a[0]*b[1],a[1]*b[0]);
  const pow=(a,k)=>k>=0?R(a[0]**BigInt(k),a[1]**BigInt(k)):pow(R(a[1],a[0]),-k);
  const cmp=(a,b)=>{let z=a[0]*b[1]-b[0]*a[1];return z<0n?-1:z>0n?1:0;};
  const eq=(a,b)=>cmp(a,b)===0;
  const fmt=x=>x.map(String).join("/");
  const val=x=>Number(x[0])/Number(x[1]);
  const P=[R(4),R(0),R(0),R(-2),R(-1),R(-1),R(0),R(0)];
  const Q=[R(0),R(4),R(2),R(2),R(0),R(0),R(-1,2),R(0)];
  const A=P.map((v,j)=>add(v,Q[j])),Y=P.map((v,j)=>sub(v,Q[j]));
  const evalPoly=(w,t)=>w.reduceRight((z,a)=>add(a,mul(z,t)),R(0));
  const G=t=>div(sub(R(2),pow(t,2)),add(pow(sub(t,R(1)),2),R(1)));
  const refl=t=>div(mul(R(2),sub(R(1),t)),sub(R(2),t));
  const density=(w,t)=>div(evalPoly(w,t),sub(R(16),pow(t,8)));
  let reflection=0,kernel=0;
  for(let d=1;d<=24;d++)for(let n=0;n<=d;n++){
    const t=R(n,d),u=refl(t),w=sub(R(2),t),J=div(R(2),pow(w,2));
    ok(eq(refl(u),t)&&eq(G(u),G(t)),"reflection and radial invariance");
    ok(eq(mul(J,density(P,u)),density(Q,t))&&eq(mul(J,density(Q,u)),density(P,t)),"differential exchange");
    ok(eq(mul(w,sub(R(2),u)),R(2)),"inversion coordinate");
    const c=div(add(w,div(R(2),w)),R(2)),h=div(sub(w,div(R(2),w)),R(2));
    const a=sub(R(2),c),b=sub(c,R(1)),g=mul(h,add(div(R(1),a),div(R(1),b)));
    ok(eq(sub(pow(c,2),pow(h,2)),R(2))&&cmp(a,R(0))>0&&cmp(b,R(0))>0,"cosh domain");
    const gp=add(div(sub(mul(R(2),c),R(2)),pow(a,2)),div(sub(R(2),c),pow(b,2)));
    ok(cmp(gp,R(0))>0,"positive kernel derivative");
    ok(eq(g,mul(R(4),mul(w,density(Y,t)))),"signed source kernel");
    reflection++;kernel++;
  }
  ok(!eq(G(R(1,3)),G(R(2,3))),"naive reflection mutation");
  function source(w,N,q=1){
    let z=R(0);
    for(let m=q;m<=8*N;m+=q)z=add(z,div(w[(m-1)%8],R(BigInt(m)*16n**BigInt(Math.ceil(m/8)))));
    return z;
  }
  function tail(w,N){
    let S=w.reduce((z,a)=>add(z,R(abs(a[0]),a[1])),R(0));
    return div(S,R(15n*16n**BigInt(N)*BigInt(8*N+1)));
  }
  function around(x,e){return[sub(x,e),add(x,e)];}
  function overlap(a,b){return cmp(a[0],b[1])<=0&&cmp(b[0],a[1])<=0;}
  const scale=(a,k)=>k[0]<0n?[mul(a[1],k),mul(a[0],k)]:a.map(x=>mul(x,k));
  const iadd=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])];
  function atanInv(q,J){
    let sum=R(0);
    for(let k=0;k<J;k++)sum=add(sum,R(k%2?-1:1,BigInt(2*k+1)*BigInt(q)**BigInt(2*k+1)));
    const term=R(J%2?-1:1,BigInt(2*J+1)*BigInt(q)**BigInt(2*J+1)),other=add(sum,term);
    return cmp(sum,other)<0?[sum,other]:[other,sum];
  }
  function log713(J){
    const x=R(3,10);let sum=R(0);
    for(let k=0;k<J;k++)sum=add(sum,div(pow(x,2*k+1),R(2*k+1)));
    const e=div(pow(x,2*J+1),mul(R(2*J+1),sub(R(1),pow(x,2))));
    return [mul(R(-2),add(sum,e)),mul(R(-2),sum)];
  }
  const rows=[];
  for(const N of [8,17,33,65]){
    const p=source(P,N),q=source(Q,N),p3=source(P,N,3),q3=source(Q,N,3),a3=source(A,N,3),y3=source(Y,N,3);
    ok(eq(a3,add(p3,q3))&&eq(y3,sub(p3,q3)),"finite two-path cancellation");
    const ap=atanInv(5,N+8),aq=atanInv(239,N+8),lr=log713(2*N+8);
    const pi16=iadd(ap,scale(aq,R(-1,4)));
    ok(overlap(around(p,tail(P,N)),pi16)&&overlap(around(q,tail(Q,N)),pi16),"Machin original and complementary");
    ok(overlap(around(mul(R(6),a3),mul(R(6),tail(A,N))),ap),"three-sector atan5");
    ok(overlap(around(mul(R(12),y3),mul(R(12),tail(Y,N))),lr),"three-sector log7/13");
    const m239=sub(mul(R(24),a3),mul(R(4),p)),e239=add(mul(R(24),tail(A,N)),mul(R(4),tail(P,N)));
    ok(overlap(around(m239,e239),aq),"three-sector plus original atan239");
    ok(!overlap(around(mul(R(12),y3),mul(R(12),tail(Y,N))),[R(0),R(0)]),"nonzero radial sector mutation");
    // Scale the finite interval debt to the actual radix state, without underflowing.
    const scaled=16n**BigInt(N);
    rows.push({N,atan5ScaledDebt:fmt(mul(R(6n*scaled),tail(A,N))),atan239ScaledDebt:fmt(mul(R(scaled),e239)),radialScaledDebt:fmt(mul(R(12n*scaled),tail(Y,N)))});
  }
  const complexMul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
  const a=complexMul([5n,1n],[5n,1n]),b=complexMul(a,a);
  ok(b[0]===476n&&b[1]===480n&&complexMul([1n,1n],[478n,2n]).every((v,i)=>v===b[i]),"Gaussian Machin composition");
  return {reflectionPoints:reflection,kernelPoints:kernel,sourceHorizons:rows,mutationRejections:1+rows.length,gaussianMachin:[b[0].toString(),b[1].toString()]};
}
console.log(JSON.stringify(probe(),null,2));
