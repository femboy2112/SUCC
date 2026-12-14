// Exact original-carrier cone lattice, ordered carry sieve, prefix locks and lag compiler.
function coneProbe(){
 const ck=(x,m)=>{if(!x)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const mod=(x,q)=>(x%q+q)%q;
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 function C(x){let y=3n*x+1n,k=0;while(y%2n===0n){y/=2n;k++}return [y,k]}
 function run(x,m){let B=0n,X=1n,Y=1n,s=0,w=0;for(let j=0;j<m;j++){let e=Number(x%2n);w|=e<<j;B=(e?3n:1n)*B+BigInt(e)*X;Y*=e?3n:1n;X*=2n;s+=e;x=T(x)}return {x,s,w,B,Y,X}}
 let maps=0,polarChecks=0,conceptChecks=0,closureChecks=0;
 for(let N=1;N<=5;N++)for(let code=0;code<N**N;code++){
  let f=[],z=code;for(let i=0;i<N;i++){f.push(z%N);z=Math.floor(z/N)}
  let F=f.map((_,i)=>{let b=0,x=i;while(!(b>>x&1)){b|=1<<x;x=f[x]}return b});
  let A=f.map((_,i)=>F.reduce((b,v,j)=>b|((v>>i&1)<<j),0)),all=(1<<N)-1;
  const polar=(S,rows)=>rows.reduce((b,v,j)=>S>>j&1?b&v:b,all);
  for(let i=0;i<N;i++){
   ck(polar(A[i],F)===F[i]&&polar(F[i],A)===A[i],"principal dual");
   ck((A[i]&A[f[i]])===A[i]&&(F[i]&F[f[i]])===F[f[i]],"inclusion");
   const periodic=Boolean(F[f[i]]>>i&1);
   ck((A[i]===A[f[i]])===periodic&&(F[i]===F[f[i]])===periodic,"strictness");
   polarChecks++;
  }
  for(let S=0;S<=all;S++){
   let U=polar(S,F),D=polar(U,A);
   ck((S&D)===S&&polar(D,F)===U,"closure");closureChecks++;
   if(S===D&&S&&U){ck(F.some((v,i)=>v===U&&A[i]===S),"nonempty concept principal");conceptChecks++}
  }
  maps++;
 }
 let shells=[],words=0,replays=0,locked=0,small=0,lag=0,lagSteps=0;
 for(let m=1;m<=16;m++){
  const X=1n<<BigInt(m),bank=[],maxima=new Map(),minima=new Map(),slices=new Map();
  for(let r=0n;r<X;r++){
   let n=X+r,a=run(n,m),key=a.s+","+mod(a.B,a.Y);
   let b=maxima.get(key);if(!b||b.B<a.B)maxima.set(key,a);
   bank.push({n,...a,key});
  }
  // brute forward reference on ALL smaller positive seeds as a distinct check
  for(let n=1n;n<2n*X;n++){
   let a=run(n,m),key=a.s+","+a.x;
   if(!minima.has(key))minima.set(key,n);
  }
  let survivors=0,maxShift=0n;
  for(let a of bank){
   let b=maxima.get(a.key),d=(b.B-a.B)/a.Y,n=a.n-d;
   ck(d>=0n&&n>0n&&(b.B-a.B)%a.Y===0n,"positive companion");
   let y=run(n,m);ck(y.x===a.x&&y.s===a.s&&y.w===b.w,"legal max carry");
   ck((minima.get(a.s+","+a.x)===a.n)===(d===0n),"exact record test");
   ck(d<(1n<<BigInt(m-a.s))||d===0n,"shift bound");
   if(!d)survivors++;else replays++;
   if(d>maxShift)maxShift=d;
   words++;
  }
  ck(survivors===maxima.size,"one per residue");
  // For each locked prefix L<=3 classify exact carry residue and minimum.
  if(m<=12)for(let L=1;L<=Math.min(3,m);L++){
   let mm=new Map(),actual=new Map(),mask=(1<<L)-1;
   for(let a of bank){
    let key=(a.w&mask)+","+a.key,b=mm.get(key);
    if(!b||b.B<a.B)mm.set(key,a);
   }
   for(let n=1n;n<2n*X;n++){
    let a=run(n,m),key=(a.w&mask)+","+a.s+","+a.x;
    if(!actual.has(key))actual.set(key,n);
   }
   for(let a of bank){
    let b=mm.get((a.w&mask)+","+a.key),d=(b.B-a.B)/a.Y,n=a.n-d,y=run(n,m);
    ck(y.x===a.x&&y.s===a.s&&(y.w&mask)===(a.w&mask)&&d%(1n<<BigInt(L))===0n,"locked companion");
    ck((actual.get((a.w&mask)+","+a.s+","+a.x)===a.n)===(d===0n),"locked record");locked++;
   }
  }
  shells.push({m,seeds:Number(X),records:survivors,lower:Number(X)-survivors,maxShift:String(maxShift)});
 }
 // Offset compiler: preserve an ordinary odd residue and a ternary residue,
 // with exactly m accelerated inverse events and lag m-j at the join.
 for(let n0 of [1n,3n,7n,27n,97n])for(let d=1;d<=4;d++)for(let b=1;b<2**d;b+=2)for(let ell=-3;ell<=3;ell++){
  let m=Math.max(1,d,ell),j=m-ell,y=n0;
  for(let i=0;i<j;i++)y=C(y)[0];
  let u=BigInt(b),w=[],X=1n,G=1n,B=0n;
  for(let i=0;i<m;i++){let [z,k]=C(u);w.push(k);B=3n*B+X;X*=1n<<BigInt(k);G*=3n;u=z}
  for(let a=0;a<=2;a++){
   let Q=3n**BigInt(a),M=Q*G;
   for(let c=0n;c<Q;c++){
    let z=mod(y,M),r=0;
    while(mod(X*z-B-G*c,M)!==0n){z=mod(4n*z+1n,M);r++;ck(BigInt(r)<M,"ternary permutation")}
    let t=((3n*y+1n)*(4n**BigInt(r))-1n)/3n;
    let x=(X*t-B)/G;ck(x>0n&&x%2n===1n&&mod(x,Q)===c&&mod(x,1n<<BigInt(d))===BigInt(b),"mixed lag source");
    let v=x;
    for(let k of w){let [vv,kk]=C(v);ck(kk===k,"exact valuation");v=vv;lagSteps++}
    ck(v===t&&C(v)[0]===C(y)[0]&&m-j===ell,"marked lag");lag++;
   }
  }
 }
 return {maps,polarChecks,conceptChecks,closureChecks,words,replays,locked,lag,lagSteps,shells};
}
console.log(JSON.stringify(coneProbe(),null,2));
