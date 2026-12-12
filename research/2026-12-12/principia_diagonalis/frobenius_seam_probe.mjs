// Exact Eisenstein/Frobenius, local phase and fresh BBP source-holdout checks.
function frobeniusProbe(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const mod=(a,m)=>(a%m+m)%m;
 const add=([a,b],[c,d])=>[a+c,b+d],sub=([a,b],[c,d])=>[a-c,b-d];
 const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c-b*d];
 const conj=([a,b])=>[a-b,-b];
 const norm=([a,b])=>a*a-a*b+b*b,trace=([a,b])=>2n*a-b;
 const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],red=(a,m)=>a.map(x=>mod(x,m));
 const scalar=a=>[a,0n],omega=[0n,1n],lambda=[1n,-1n],delta=[1n,2n];
 const vp=(x,p)=>{assert(x!==0n,"zero valuation");let k=0;while(x%p===0n){x/=p;k++}return k};
 const vl=z=>vp(norm(z),3n);
 const divLambda=z=>{let a=mul(z,conj(lambda));assert(a.every(x=>x%3n===0n),"lambda divisibility");return a.map(x=>x/3n)};
 const atLambda=z=>mod(z[0]+z[1],3n);
 const phaseSign=x=>{let n=[x,-1n],d=conj(n);if(vl(n)===1){n=divLambda(n);d=divLambda(d)}return atLambda(n)===atLambda(d)?1:-1};
 assert(eq(mul(delta,delta),scalar(-3n))&&eq(mul(lambda,lambda),[0n,-3n]),"ramification");
 assert(norm(lambda)===3n&&eq(conj(delta),[-1n,-2n]),"conjugation");
 let fieldChecks=0,chartChecks=0,phasePairs=0,localChecks=0;
 for(let a=0n;a<2n;a++)for(let b=0n;b<2n;b++){
  const z=[a,b],f=red(mul(z,z),2n);
  assert(eq(f,red(conj(z),2n)),"residue Frobenius");
  assert(eq(red(add(z,f),2n),scalar(b)),"trace");
  if(a||b){assert(eq(red(mul(mul(z,z),z),2n),scalar(1n)),"group order")}
  fieldChecks++;
 }
 for(let x=-128n;x<=128n;x++){
  let z=[x,-1n],w=conj(z),t=trace(z),n=norm(z),s=phaseSign(x);
  assert(t===2n*x+1n&&n===x*x+x+1n&&t*t-4n*n===-3n,"trace norm chart");
  assert(vp(n,2n)===0&&vl(z)===(mod(x,3n)===1n?1:0),"local norms");
  assert(s===(mod(x,3n)===1n?-1:1),"phase sign");
  const u2=red(mul(z,mul(w,w)),2n);
  assert(eq(u2,red(x%2n===0n?mul(omega,omega):omega,2n)),"binary phase");
  chartChecks++;
  for(let y=x+1n;y<=128n;y++){
    const v=[y,-1n],q=conj(v),num=sub(mul(z,q),mul(v,w));
    assert(eq(num,mul(scalar(x-y),delta)),"phase difference");
    const d=vl(num)-vl(w)-vl(q);
    assert(d===2*vp(x-y,3n)+1-vl(z)-vl(v),"phase valuation");
    phasePairs++;
  }
 }
 for(let a=-16n;a<=16n;a++)for(let b=-16n;b<=16n;b++){
   const z=[a,b],t=trace(z),w=conj(z);
   assert(eq(sub(z,w),mul(scalar(b),delta)),"anti trace");
   assert((t+b)%2n===0n&&(t+b)/2n===a,"index two");
   assert(atLambda(z)===atLambda(w),"inertia mod lambda");
   localChecks++;
 }
 // Fresh certified BBP and independently directed Machin bounds.
 const B=32768,G=64,N=(B+G)/4,S=1n<<BigInt(B+G);
 let lo=0n;
 for(let j=1;j<=N;j++){
   const n=BigInt(j),a=120n*n*n-89n*n+16n,d=(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n);
   lo+=(a*(1n<<BigInt(B+G-4*j)))/d;
 }
 let prefix=lo>>BigInt(G);
 assert(prefix===(lo+BigInt(N)+1n)>>BigInt(G),"BBP bracket");
 function atan(q,scale){
   let l=0n,h=0n,p=q,j=0n;
   while(true){
     const d=scale*(2n*j+1n)*p;
     if(d>S){if(j%2n)l--;else h++;return [l,h,Number(j)]}
     const a=S/d;if(j%2n){l-=a+1n;h-=a}else{l+=a;h+=a+1n}j++;p*=q*q;
   }
 }
 const [a,b,an]=atan(5n,1n),[c,d,cn]=atan(239n,4n);
 assert(prefix===(a-d)>>BigInt(G)&&prefix===(b-c)>>BigInt(G),"Machin bracket");
 assert((prefix>>16384n).toString(16).slice(-32)==="ee8efd85561d99735a969a7aac50c06c","old prefix overlap");
 const tape=prefix.toString(2).padStart(B,"0");
 function zeroRun(word,start,end){
   let z=0n,seen=false,run=0,signs=[],runs=[];
   for(let j=0;j<end;j++){
     if(j>=start){assert(seen,"preinitialization");let s=phaseSign(z);assert(s===(run%2?-1:1),"run phase");signs.push(s);runs.push(run)}
     let e=Number(word[j]);
     z=mod((e?3n*z+1n:z)*2n,3n);
     if(e){seen=true;run=0}else if(seen)run++;
   }
   let M=signs.length,sum=signs.reduce((a,b)=>a+b,0),bounds=0,A=[];
   for(let k=1;k<=16;k++)A.push(runs.filter(v=>v>=k).length);
   for(let L=1;L<16;L++){
     let trunc=M;for(let k=1;k<=L;k++)trunc+=2*(k%2?-1:1)*A[k-1];
     assert(Math.abs(sum-trunc)<=2*A[L],"run remainder");bounds++;
   }
   return {M,plus:(M+sum)/2,minus:(M-sum)/2,signSum:sum,zeroBlockCounts:A,bounds};
 }
 const hold=zeroRun(tape,24576,B),alt=zeroRun("01".repeat(4096),2,8192),lock=zeroRun("1"+"0".repeat(8191),1,8192);
 return {fieldChecks,chartChecks,phasePairs,localChecks,bits:B,bbpTerms:N,machinTerms:[an,cn],lastHex:prefix.toString(16).slice(-32),hold,alt,lock};
}
console.log(JSON.stringify(frobeniusProbe(),null,2));
