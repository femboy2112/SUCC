// Exact rational cycle compiler, marked unit-circle spectral and root-comb controls.
function probe(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const mod=(a,b)=>(a%b+b)%b;
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
 const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,F(-b[0],b[1])),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],abs=a=>F(a[0]<0n?-a[0]:a[0],a[1]),sum=a=>a.reduce(add,F(0)),pow=(a,k)=>F(a[0]**BigInt(k),a[1]**BigInt(k));
 const T=(n,a)=>mod(n,2n)===0n?n/2n:(a*n+1n)/2n;
 const d=(n,a)=>Number(mod(n,2n)===mod(T(n,a),2n));
 const weight=n=>F(1,(2n*n-1n)**2n);
 let rationalWords=0,rationalReturns=0,integerPoints=0,positivePoints=0,compilerCases=0,compiledLabels=0,exhaustiveLabels=0;
 const periods=[];
 for(let a of [3n,5n,9n]){
  let banks=[[{b:0n,c:0n,g:1n}]];
  for(let m=1;m<=11;m++){
   const A=1n<<BigInt(m-1);
   banks.push(banks[m-1].flatMap(w=>[{...w},{b:w.b+A,c:a*w.c+A,g:a*w.g}]));
  }
  let cycles=[null];
  for(let p=1;p<=11;p++){
   const A=1n<<BigInt(p);
   let found=[];
   for(let w of banks[p]){
    let D=A-w.g, x=F(w.c,D), y=x;
    let first=Number(w.b&1n),second=Number((w.b>>BigInt(p===1?0:1))&1n);
    // Actual rational arithmetic; denominator odd, parity numerator modulo 2.
    for(let j=0;j<p;j++){
      let b=mod(y[0],2n);ok(b===((w.b>>BigInt(j))&1n),"rational word legality");
      y=b?div(add(mul(F(a),y),F(1)),F(2)):div(y,F(2));rationalReturns++;
    }
    ok(eq(x,y),"rational closure");rationalWords++;
    if(x[1]===1n){
     integerPoints++;
     if(x[0]>0n){positivePoints++;found.push({y:x[0],f:Number(first===second)});}
    }
   }
   ok(new Set(found.map(v=>String(v.y))).size===found.length,"cycle uniqueness");
   cycles.push(found);
   periods.push({a:Number(a),p,count:found.length});
  }
  for(let p=1;p<=9;p++)for(let t=0;t<=7;t++){
   let At=1n<<BigInt(t), list=new Map();
   for(let v of cycles[p])for(let u of banks[t]){
    let num=At*v.y-u.c;
    if(num<=0n||num%u.g)continue;
    let n=num/u.g;
    ok(!list.has(String(n)),"unique source candidate");
    let y=n;
    for(let j=0;j<t;j++)y=T(y,a);
    ok(y===v.y&&d(y,a)===v.f,"literal prefix and defect");
    list.set(String(n),v.f);compiledLabels++;
   }
   let max=cycles[p].reduce((x,v)=>v.y>x?v.y:x,0n)*At;
   // Independent brute force on every bounded case; proved bound n<=2^t max(y).
   if(max<=150000n){
    let seen=0;
    for(let n=1n;n<=max;n++){
     let y=n;for(let j=0;j<t;j++)y=T(y,a);
     let z=y;for(let j=0;j<p;j++)z=T(z,a);
     let has=z===y;
     ok(has===list.has(String(n)),"complete return compiler");
     if(has){ok(list.get(String(n))===d(y,a),"defect mark");seen++;}
     exhaustiveLabels++;
    }
    ok(seen===list.size,"complete finite census");compilerCases++;
   }
  }
 }
 // Actual eventual cycle data and an explicitly synthetic nonrepeating control.
 // Exact Abel periodogram coefficients computed by geometric sums, and verified
 // via the positive finite double-sum Gram coefficients with a rigorous tail.
 let spectralCases=0,gramChecks=0,poissonChecks=0,rootCombChecks=0;
 for(let [a,n] of [[3n,1n],[3n,3n],[3n,7n],[3n,27n],[3n,-1n],[3n,-5n],[3n,-17n],[5n,1n],[5n,13n],[5n,26n],[9n,1n],[0n,0n]]){
  let path=[],seen=new Map(),x=n, tau=null,p=null;
  if(a===0n){path=Array.from({length:180},(_,j)=>BigInt(j));}
  else{
   for(let j=0;j<500;j++){
    let key=String(x);
    if(seen.has(key)){tau=seen.get(key);p=j-tau;break;}
    seen.set(key,j);path.push(x);x=T(x,a);
   }
   // Do not classify unresolved finite paths as escape.
   if(p===null)continue;
  }
  const get=j=>a===0n?BigInt(j):path[j<path.length?j:tau+(j-tau)%p];
  for(let type of [0,1]){
   const f=j=>type?(a===0n?1:d(get(j),a)):1;
   for(let r of [F(1,2),F(2,3),F(9,10)]){
    const rho=mul(r,r),om=sub(F(1),rho);
    let tr=F(0),cy=F(0);
    if(a===0n){tr=F(1);}
    else{
     for(let j=0;j<tau;j++)tr=add(tr,mul(om,mul(pow(rho,j),F(f(j)))));
     for(let i=0;i<p;i++)cy=add(cy,mul(om,mul(pow(rho,tau+i),F(f(tau+i)))));
     cy=div(cy,sub(F(1),pow(rho,p)));
    }
    const mass=add(tr,cy);ok(le(mass,F(1)),"mass");
    for(let k=0;k<=16;k++){
     let pred=k===0?mass:(p!==null&&k%p===0?mul(pow(r,k),cy):F(0));
     let trunc=F(0),N=160;
     // independently form finite temporal Fourier Gram coefficient
     for(let j=0;j+k<N;j++)if(get(j)===get(j+k)){
      trunc=add(trunc,mul(om,mul(pow(r,2*j+k),F(f(j)*f(j+k)))));
     }
     const tail=mul(pow(r,k),pow(rho,N-k));
     ok(le(trunc,pred)&&le(sub(pred,trunc),tail),"exact Gram envelope");gramChecks++;
     if(k>0){
      const direct=p!==null&&k%p===0?cy:F(0);
      ok(eq(pred,mul(pow(r,k),direct)),"lag identity");poissonChecks++;
     }
    }
    // At roots of order Q, sum Fourier coefficients using orthogonality.
    for(let Q of [1,2,3,5,6,12]){
     let A=sub(F(1),pow(r,Q));
     let H=tr;
     if(p!==null){
      let L=Number(BigInt(p)*BigInt(Q)/gcd(BigInt(p),BigInt(Q)));
      H=add(H,mul(cy,div(add(F(1),pow(r,L)),sub(F(1),pow(r,L)))));
     }
     let R=mul(div(A,add(F(1),r)),H);
     // Independent finite double-sum of the root-comb Gram matrix.
     let N=90,finite=F(0);
     for(let j=0;j<N;j++)for(let k=j;k<N;k+=Q){
      if(get(j)===get(k)&&f(j)&&f(k))finite=add(finite,mul(pow(r,j+k),F(k===j?1:2)));
     }
     finite=mul(mul(A,sub(F(1),r)),finite);
     // omitted pairs <= sum of geometric weights with j or k >=N,
     // ignoring the congruence, giving the stated nonnegative bound.
     const rem=mul(F(2),div(mul(A,pow(r,N)),sub(F(1),r)));
     ok(le(finite,R)&&le(sub(R,finite),rem),"root comb finite Gram bound");
     rootCombChecks++;
    }
    spectralCases++;
   }
  }
 }
 return {rationalWords,rationalReturns,integerPoints,positivePoints,compilerCases,compiledLabels,exhaustiveLabels,spectralCases,gramChecks,poissonChecks,rootCombChecks,periods};
}
console.log(JSON.stringify(probe(),null,2));
