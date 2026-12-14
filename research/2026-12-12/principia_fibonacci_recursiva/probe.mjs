// Exact integer checks of the golden natural compiler, cyclic Fourier polynomial identity, and harmonic excess positivity.
function probe(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 function isqrt(n){if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let y=(x+n/x)/2n;if(y>=x)return x;x=y}}
 const A=n=>(n+isqrt(5n*n*n))/2n, B=n=>A(n)+n, fl=n=>(isqrt(5n*n*n)-n)/2n;
 const N=60000, parent=new Map(),bits=[];
 for(let n=1n;n<=BigInt(N);n++){
  for(let [label,v] of [[1,A(n)],[0,B(n)]])if(v<=N){
   ok(!parent.has(Number(v)),"unique source");parent.set(Number(v),[Number(n),label]);}
 }
 let edges=0,wordChecks=0,depthSum=0,maxDepth=0;
 let prev="0",w="1";while(w.length<N){[prev,w]=[w,w+prev]}
 for(let n=1;n<=N;n++){
  let pair=parent.get(n);ok(!!pair,"coverage");
  let e=Number(fl(BigInt(n+1))-fl(BigInt(n)));
  ok(e===pair[1]&&w[n-1]===String(e),"Fibonacci word");
  let m=n,depth=0;
  while(m>1){let [p,tag]=parent.get(m);ok(p<m,"decreasing inverse");ok(Number(tag?A(BigInt(p)):B(BigInt(p)))===m,"decode");m=p;depth++}
  depthSum+=depth;maxDepth=Math.max(maxDepth,depth);wordChecks++;
 }
 let fib=[0,1];while(fib.at(-1)<50000)fib.push(fib.at(-1)+fib.at(-2));
 const mod=(x,m)=>(x%m+m)%m;
 let clocks=0,agreement=0,green=0,cassini=0,modeCases=0,coeffTerms=0,loops=0;
 for(let j=2;j<fib.length-1;j++){
  const p=fib[j],q=fib[j+1],epsilon=j%2?-1:1; // Cassini p^2=(-1)^(j+1) modulo q
  const sign=-epsilon,inv=mod(sign*p,q);
  ok(mod(p*p,q)===mod(sign,q)&&mod(p*inv,q)===1%q,"Cassini");cassini++;
  let sum=0,sq=0;
  for(let n=0;n<q;n++){
   let u=2*mod(n*p,q)-(q-1),un=2*mod((n+1)*p,q)-(q-1),a=Math.floor((n+1)*p/q)-Math.floor(n*p/q);
   ok(u-un===2*(q*a-p),"exact discrete derivative");sum+=u;sq+=u*u;green++;
   if(n>=1&&n<=q-2){ok(a===Number(fl(BigInt(n+1))-fl(BigInt(n))),"convergent word prefix");agreement++}
  }
  ok(sum===0&&BigInt(sq)*3n===BigInt(q)*(BigInt(q)*BigInt(q)-1n),"Green norm");
  if(q<=610){
   for(let h=1;h<q;h++){
    let R=mod(-inv*h,q),diff=new Map();
    function inc(i,v){let z=(diff.get(i)||0)+v;if(z)diff.set(i,z);else diff.delete(i);}
    for(let n=0;n<q;n++)if(Math.floor((n+1)*p/q)-Math.floor(n*p/q)){
      let e=mod(-h*n,q);inc(e,1);inc(mod(e+R,q),-1);coeffTerms++;
    }
    ok(diff.size===2&&diff.get(h)===1&&diff.get(0)===-1,"cyclotomic numerator");
    let k=h,d=0;do{k=mod(-inv*k,q);d++;ok(d<=4,"short phase orbit")}while(k!==h);
    ok((j%2?2:4)%d===0,"orbit order");modeCases++;loops++;
   }
  }
  clocks++;
 }
 // Exact finite excess increments, combined A and B: rational sign via product.
 let harmonicTerms=0;
 for(let n=1n;n<=60000n;n++){
   let a=A(n),b=B(n);
   ok(n*(a+b)>a*b,"positive reciprocal excess");harmonicTerms++;
 }
 return {wordChecks,depthSum,maxDepth,clocks,cassini,agreement,green,modeCases,coeffTerms,loops,harmonicTerms};
}
console.log(JSON.stringify(probe(),null,2));
