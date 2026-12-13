// Exact rational-circle Chebyshev and original signed BBP phase-reference tests.
function bbpTrigProbe(){
 const ck=(x,m)=>{if(!x)throw Error(m)},abs=a=>a<0n?-a:a;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const Q=(a,b=1n)=>{ck(b!==0n,"nonzero divisor");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return [a/d,b/d]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],lt=(a,b)=>a[0]*b[1]<b[0]*a[1],one=Q(1n),zero=Q(0n),two=Q(2n);
 const cmul=(a,b)=>[sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0]))];
 const ceq=(a,b)=>eq(a[0],b[0])&&eq(a[1],b[1]);
 const circle=(k,l)=>{let a=Q(k,l),b=mul(a,a);return [div(sub(one,b),add(one,b)),div(mul(two,a),add(one,b))]};
 const cpow=(z,n)=>{let a=[one,zero];for(let i=0;i<n;i++)a=cmul(a,z);return a};
 function T(c,n){let a=one,b=c;if(n===0)return a;for(let i=1;i<n;i++)[a,b]=[b,sub(mul(mul(two,c),b),a)];return b}
 function U(c,n){let a=one,b=mul(two,c);if(n===0)return a;for(let i=1;i<n;i++)[a,b]=[b,sub(mul(mul(two,c),b),a)];return b}
 let phaseCases=0,aliasCases=0,sourceCases=0,seedCases=0,rotationControls=0;
 for(let n=-12n;n<=12n;n++)for(let d=1n;d<=9n;d++){
  const z=circle(n,d),v=cpow(z,16),a=T(z[0],16),b=mul(z[1],U(z[0],15));
  ck(ceq(v,[a,b]),"Chebyshev exact complex power");
  for(let k of [-3n,-1n,1n,2n,5n]){
   let rot=circle(k,7n),end=cmul(rot,v);
   ck(eq(div(sub(a,mul(rot[0],end[0])),rot[1]),end[1]),"two cosines recover endpoint");
   if(U(z[0],15)[0]!==0n)ck(eq(div(sub(mul(rot[0],a),end[0]),mul(rot[1],U(z[0],15))),z[1]),"source sine recovery");
   // Compare mirrored source: same initial cosine, next cosine difference exactly -2 sin(phi) sin(16theta).
   let other=cmul(rot,[v[0],neg(v[1])]);
   ck(eq(sub(end[0],other[0]),neg(mul(two,mul(rot[1],b)))),"mirror discrimination");
   phaseCases++;
  }
 }
 // Explicit merger of i and -i under sixteenth power, regardless of forcing.
 for(let k=-5n;k<=5n;k++){
  let r=circle(k,7n);ck(ceq(cmul(r,cpow([zero,one],16)),cmul(r,cpow([zero,neg(one)],16))),"actual circle alias");aliasCases++;
 }
 // Original four signed BBP poles and literal zero seed, all rational.
 const force=n=>{let a=8n*n-7n;return sub(sub(sub(Q(4n,a),Q(2n,a+3n)),Q(1n,a+4n)),Q(1n,a+5n))};
 const frac=a=>Q((a[0]%a[1]+a[1])%a[1],a[1]);
 let x=zero,shadow=Q(1n,3n),aliasClocks=[];
 for(let n=1n;n<=512n;n++){
  let a=8n*n-7n,r=force(n);
  let r2=add(add(Q(6n,a*(a+3n)),Q(4n,a*(a+4n))),Q(5n,a*(a+5n)));
  ck(eq(r,r2),"literal four-pole compensation");
  ck(!lt(r,Q(15n,a*(a+5n)))&&!lt(Q(15n,a*a),r),"exact force bracket");
  if(n>=2n)ck(lt(zero,r)&&lt(r,Q(1n,4n)),"known nonzero phase reference");
  x=frac(add(mul(Q(16n),x),r));shadow=frac(add(mul(Q(16n),shadow),r));
  ck(eq(frac(sub(shadow,x)),Q(1n,3n)),"same-forcing changed-anchor control");
  if(mul(Q(32n),x)[1]===1n)aliasClocks.push(Number(n));
  sourceCases++;seedCases++;
 }
 // The positive phase reference is necessary: absent rotation, all cosine
 // reports remain equal on mirrored trajectories.
 for(let k=1n;k<=16n;k++){
  const z=circle(k,13n),v=cpow(z,16),w=cpow([z[0],neg(z[1])],16);
  ck(eq(v[0],w[0])&&eq(v[1],neg(w[1])),"zero-forcing cosine ambiguity");rotationControls++;
 }
 return {phaseCases,aliasCases,sourceCases,seedCases,rotationControls,aliasClocks};
}
console.log(JSON.stringify(bbpTrigProbe(),null,2));
