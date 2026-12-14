// Exact Q(phi) arithmetic for the recursive natural tree and interval partition.
function intervalProbe(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const P=(a,b=0n)=>[BigInt(a),BigInt(b)],add=(x,y)=>P(x[0]+y[0],x[1]+y[1]),neg=x=>P(-x[0],-x[1]),sub=(x,y)=>add(x,neg(y)),mul=(x,y)=>P(x[0]*y[0]+x[1]*y[1],x[0]*y[1]+x[1]*y[0]+x[1]*y[1]),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
 const cmp=(x,y)=>{let [a,b]=sub(x,y),c=2n*a+b;if(c===0n)return b>0n?1:b<0n?-1:0;if(b===0n)return c>0n?1:-1;if((c>0n)===(b>0n))return c>0n?1:-1;let z=c*c-5n*b*b;return z>0n?(c>0n?1:-1):z<0n?(b>0n?1:-1):0};
 const phi=P(0,1),lambda=P(-1,1),lambda2=mul(lambda,lambda),phi2=mul(phi,phi),phi3=mul(phi2,phi),one=P(1),zero=P(0);
 function isqrt(n){if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let y=(x+n/x)/2n;if(y>=x)return x;x=y}}
 const A=n=>(n+isqrt(5n*n*n))/2n;
 const u=n=>P(-A(n),n);
 const z=n=>P(A(n)-n,n);
 let level=[{n:2n,q:one,V:phi3}],seen=new Set(),branches=0,intervals=0,samples=0,massChecks=0;
 for(let depth=0;depth<=15;depth++){
  let mass=zero,prev=phi2,next=[];
  for(let o of level){
   let {n,q,V}=o,low=sub(V,mul(phi,q));
   ok(eq(low,prev),"tiling adjacent");prev=V;
   ok(!seen.has(n.toString()),"tree label unique");seen.add(n.toString());
   ok(eq(V,mul(q,z(n))),"normalized carrier");
   ok(cmp(u(n),zero)>0&&cmp(u(n),one)<0,"fractional anchor");
   let scaled=add(V,mul(q,u(n)));
   ok(cmp(scaled,V)>0&&cmp(scaled,add(V,q))<0,"sample offset");
   mass=add(mass,q);samples++;
   if(depth<15){
    let a=A(n),b=a+n,qa=mul(q,lambda),qb=mul(q,lambda2),Va=sub(V,qa);
    ok(eq(u(a),sub(one,mul(lambda,u(n))))&&eq(u(b),mul(lambda2,u(n))),"fractional IFS");
    ok(eq(z(a),sub(mul(phi,z(n)),one))&&eq(z(b),mul(phi2,z(n))),"linearized gate");
    ok(eq(sub(Va,mul(phi,qa)),low)&&eq(sub(V,mul(phi,qb)),Va),"exact child split");
    next.push({n:a,q:qa,V:Va},{n:b,q:qb,V});branches+=2;
   }
   intervals++;
  }
  ok(eq(prev,phi3)&&eq(mass,one),"full aperture");massChecks++;
  level=next;
 }
 return {branches,intervals,samples,massChecks,uniqueTreeLabels:seen.size};
}
console.log(JSON.stringify(intervalProbe(),null,2));
