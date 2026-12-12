// Exact rational affine and two-place rail checks, Node.js, no dependencies.
function closureProbe(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const f=(a,b=1n)=>{if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
 const eq=([a,b],[c,d])=>a*d===b*c;
 const add=([a,b],[c,d])=>f(a*d+b*c,b*d);
 const neg=([a,b])=>[-a,b];
 const mul=([a,b],[c,d])=>f(a*c,b*d);
 const div=([a,b],[c,d])=>f(a*d,b*c);
 const sq=a=>mul(a,a);
 const comp=([m,b],[n,c])=>[mul(m,n),add(mul(m,c),b)];
 const inv=([m,b])=>[div(f(1n),m),div(neg(b),m)];
 const apply=([m,b],x)=>add(mul(m,x),b);
 const conjugate=(a,b)=>comp(comp(a,b),inv(a));
 const fix=([m,b])=>div(b,add(f(1n),neg(m)));
 const eqMap=(a,b)=>eq(a[0],b[0])&&eq(a[1],b[1]);
 const I=f(1n),Z=f(0n),C=f(1n,2n);
 const I0=[f(2n),Z],F0=[C,Z],F1=[C,C];
 const R_C=conjugate(F1,comp(F0,F0));
 assert(eqMap(R_C,[f(1n,4n),f(3n,8n)]),"C rail");
 assert(eq(fix(R_C),C),"C center");
 const comm=(a,b)=>comp(comp(a,b),inv(comp(b,a)));
 assert(eqMap(comm(F0,F1),[I,f(-1n,4n)]),"binary commutator");
 let carriers=0,centerChecks=0,commutatorChecks=0,closureMatches=[];
 for(let a=3n;a<=63n;a+=2n)for(let c=1n;c<=63n;c+=2n){
   const I1=[f(2n,a),f(-c,a)];
   const A=apply(I1,Z),B=apply(I0,fix(I1));
   const R_A=conjugate(I1,comp(I0,I0)),R_B=conjugate(I0,comp(I1,I1));
   assert(eq(A,f(-c,a))&&eq(B,f(-2n*c,a-2n)),"centers formula");
   assert(eq(fix(R_A),A)&&eq(fix(R_B),B),"conjugacy fixed points");
   assert(eqMap(R_A,[f(4n),f(3n*c,a)]),"A affine");
   assert(eqMap(R_B,[f(4n,a*a),f(-2n*c*(a+2n),a*a)]),"B affine");
   assert(eqMap(comm(I0,I1),[I,A]),"source commutator");
   const closure=eq(R_A[0],sq(B))&&eq(R_B[0],sq(mul(A,B)));
   assert(closure===(a===3n&&c===1n),"closure discriminant");
   if(closure)closureMatches.push([String(a),String(c)]);
   carriers++;centerChecks+=2;commutatorChecks++;
 }
 const val=(x,p)=>{if(x===0n)throw Error("zero val");let k=0;while(x%p===0n){k++;x/=p}return k};
 let pairs=0,deltaChecks=0;
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 for(let y=1n;y<=127n;y+=2n)if(y%3n!==0n){
   const k0=y%3n===1n?2:1, xs=[];
   for(let t=0;t<18;t++){
     const k=k0+2*t,x=((1n<<BigInt(k))*y-1n)/3n;
     assert(4n*x+1n-x===3n*x+1n,"rail displacement");
     xs.push(x);deltaChecks++;
   }
   for(let t=0;t<xs.length;t++)for(let u=t+1;u<xs.length;u++){
     const x=xs[t],z=xs[u],d=z-x,k=k0+2*t;
     assert(val(d,2n)===k&&val(d,3n)===val(BigInt(u-t),3n),"paired valuations");
     let xj=x,zj=z;
     for(let j=0;j<k;j++){assert(xj%2n===zj%2n,"prefix");xj=T(xj);zj=T(zj)}
     assert(xj%2n!==zj%2n,"first distinction");
     const residual=d/(2n**BigInt(k)*3n**BigInt(val(BigInt(u-t),3n)));
     assert(residual===y*(4n**BigInt(u-t)-1n)/3n**BigInt(1+val(BigInt(u-t),3n)),"residual");
     pairs++;
   }
 }
 return {carriers,centerChecks,commutatorChecks,closureMatches,deltaChecks,pairs};
}
console.log(JSON.stringify(closureProbe(),null,2));
