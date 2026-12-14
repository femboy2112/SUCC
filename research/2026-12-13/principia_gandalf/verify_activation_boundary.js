// Exact finite-difference Bernoulli and activation controls. node verify_activation_boundary.js
function verifyActivationBoundary(){
 const assert=(c,msg)=>{if(!c)throw Error(msg)};
 const abs=n=>n<0n?-n:n,mod=(n,q)=>(n%q+q)%q;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const F=(n,d=1n)=>{assert(d!==0n,"den");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,F(-b[0],b[1])),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],power=(a,k)=>F(a[0]**BigInt(k),a[1]**BigInt(k));
 function choose(n,k){let a=1n;for(let j=1;j<=k;j++)a=a*BigInt(n-j+1)/BigInt(j);return a}
 // Independent Bernoulli polynomial by finite differences, via sum of powers.
 function B(n,a){let v=F(0n);for(let k=0;k<=n;k++){let s=F(0n);for(let j=0;j<=k;j++)s=add(s,mul(F((j%2?-1n:1n)*choose(k,j)),power(add(a,F(BigInt(j))),n)));v=add(v,mul(F(1n,BigInt(k+1)),s))}return v}
 const hz=(d,a)=>mul(F(-1n,BigInt(d+1)),B(d+1,a));
 const one=F(1n);
 let levels=0,partitionMoments=0,reflectionChecks=0;
 for(let m=0;m<=9;m++){
  let A=2n**BigInt(m);
  for(let d=0;d<=3;d++){
   let pos=F(0n),neg=F(0n);
   for(let r=1n;r<=A;r++){
    let a=F(r,A),b=r===A?one:sub(one,a);
    let p=mul(F(A**BigInt(d)),hz(d,a)),q=mul(F(A**BigInt(d)),hz(d,b));
    pos=add(pos,p);neg=add(neg,q);
    let signed=add(p,mul(F(d%2?-1n:1n),q));
    if(d===0&&r===A)signed=add(signed,one);
    assert(signed[0]===0n,"all-residue bilateral finite part");reflectionChecks++;
   }
   assert(eq(pos,hz(d,one))&&eq(neg,hz(d,one)),"partition Riemann zeta");partitionMoments++;
  }
  levels++;
 }
 const examples=[];
 for(let m=3;m<=10;m++){
  let A=2n**BigInt(m+1),B=3n**BigInt(m),c=B-2n**BigInt(m),q=B-A;
  assert(q>2n**BigInt(m)&&gcd(c,q)===1n,"expanding near-seam denominator");
  let r=A%q,k=1;while(r!==1n){r=r*A%q;k++;assert(k<=Number(q),"order search")}
  let a=F(2n**BigInt(m),q),gap=sub(hz(1,a),F(-1n,12n));
  let check=1n,base=A%q,ex=BigInt(k);while(ex){if(ex&1n)check=check*base%q;base=base*base%q;ex>>=1n}assert(check===1n,"independent modular return");
  assert(mod(c-2n**BigInt(m),q)===0n&&gap[1]===q*q&&gap[0]>0n,"near-seam gap");
  examples.push({m,q:String(q),order:k,alpha:String(a[0])+"/"+String(a[1]),gap:String(gap[0])+"/"+String(gap[1])});
 }
 // Equal source cutoff, first moment of one literal positive Collatz step:
 // even branch y=x/2; odd branch y=(3x+1)/2.
 const even=hz(1,one),odd=add(mul(F(3n),hz(1,F(1n,2n))),mul(F(1n,2n),hz(0,F(1n,2n))));
 assert(eq(add(even,odd),F(1n,24n)),"first step finite part");
 return {levels,partitionMoments,reflectionChecks,nearSeamExpandingExamples:examples,oneStepFinitePart:"1/24"};
}
console.log(JSON.stringify(verifyActivationBoundary(),null,2));
