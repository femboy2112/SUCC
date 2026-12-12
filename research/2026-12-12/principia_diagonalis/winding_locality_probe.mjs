// Uniform finite-memory winding and one-state tail substitution checks.
function localWindingProbe(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const F=[[1,2],[0,2],[1,0]];
 const step=(a,e)=>F[a][e],wind=(a,e)=>(1-2*e)*(a===0?1:-1);
 const winds=(w,a=0)=>{let d=[];for(let e of w){d.push(wind(a,e));a=step(a,e)}return d};
 const Js=[[0],[0,1],[0,2],[0,1,2],[0,3,7],[0,1,3,7],[0,7,11,19,23]];
 const prod=(d,j,J)=>J.reduce((v,k)=>v*d[j+k],1);
 function local(w,L,J){
   let m=J.at(-1)+1;
   assert(w.length===L+m,"local word width");
   if(w.slice(0,L).every(e=>e===w[0])){
      if(w.every(e=>e===w[0]))return J.length%2?0:(J.reduce((a,b)=>a+b,0)%2?-1:1);
      return 0;
   }
   return prod(winds(w),L,J);
 }
 let localChecks=0,runChecks=0,constantChecks=0,maxRunError=0;
 function test(w){
  for(let a=0;a<3;a++){
   const d=winds(w,a);
   for(let J of Js)for(let L of [1,2,4,8,16,32,64]){
     let m=J.at(-1)+1,N=w.length-L-m+1;if(N<=0)continue;
     let err=0;
     for(let j=L;j<L+N;j++)err+=prod(d,j,J)-local(w.slice(j-L,j+m),L,J);
     assert(Math.abs(err)*L<=(m+1)*w.length,"uniform local approximation");localChecks++;
   }
  }
  let runs=[];for(let e of w){if(runs.length&&runs.at(-1)[0]===e)runs.at(-1)[1]++;else runs.push([e,1])}
  if(runs.length>=3){
    let d=winds(w),start=runs[0][1],end=w.length-runs.at(-1)[1];
    let rhs=3*runs.slice(1,-1).reduce((s,[e,l])=>s+(l%2?(1-2*e):0),0);
    const err=Math.abs(d.slice(start,end).reduce((a,b)=>a+b,0)-rhs);
    assert(err<=4,"run winding sum");maxRunError=Math.max(maxRunError,err);runChecks++;
  }
 }
 for(let w=0;w<256;w++)test(Array.from({length:8},(_,j)=>(w>>j)&1));
 for(let c=0;c<2;c++)for(let r of [64,127,512,1024]){
   test([1-c,c,1-c,...Array(r).fill(c),...Array(r+1).fill(1-c),...Array(r+2).fill(c),1-c,c]);
 }
 for(let J of Js)for(let L of [1,2,4,8,16,32]){
   let K=L+J.at(-1)+1;
   assert(local(Array(K).fill(0),L,J)===local(Array(K).fill(1),L,J),"matched constant words");constantChecks++;
 }
 const hex=[...Array(32).fill(7),...Array.from({length:6},(_,i)=>[i+1,...Array(512+i*11).fill(0),15]).flat(),...Array(32).fill(9),1].map(x=>x.toString(16)).join("");
 let num=BigInt("0x"+hex),den=16n**BigInt(hex.length),X=[],Y=[];
 const mod=(x,m)=>(x%m+m)%m;
 for(let n=0;n<hex.length;n++){
   let td=(1n<<96n)*BigInt(n+1)**2n;
   X.push(num);Y.push([mod(num*td-den,den*td),den*td]);
   num=16n*num%den;
 }
 const read=(q,K)=>q.toString(2).padStart(K,"0").split("").map(Number);
 const B=32,M=hex.length-64,N=4*M;
 let rows=[],sourceChecks=0;
 for(let J of Js)for(let L of [4,8,16,32,64]){
   let K=L+J.at(-1)+1,H=96-K-3;
   if(H<1)continue;
   let count=0,bad=0,err=0,nonconstant=0;
   for(let n=B;n<B+M;n++)for(let b=0;b<4;b++){
     const s=1n<<BigInt(b),p=1n<<BigInt(K),x=mod(s*X[n],den)*p/den;
     const [a,d]=Y[n],y=mod(s*a,d)*p/d;
     if(x!==y){bad++;assert(y===mod(x-1n,p),"one-sided code decrement");if(x!==0n)nonconstant++}
     err+=local(read(x,K),L,J)-local(read(y,K),L,J);count++;
   }
   assert(nonconstant<=K*(Math.ceil((N+K)/H)+1),"long run count");
   assert(Math.abs(err)<=2*nonconstant&&count===N,"constant background cancellation");
   rows.push({L,K,H,bad,nonconstant,err});sourceChecks++;
 }
 return {localChecks,runChecks,maxRunError,constantChecks,sourceChecks,syntheticHex:hex.length,rows:rows.filter(x=>x.L===8).slice(0,7)};
}
console.log(JSON.stringify(localWindingProbe(),null,2));
