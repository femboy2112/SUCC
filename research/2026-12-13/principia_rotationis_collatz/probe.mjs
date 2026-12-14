// Exact signed inverse-bank, symbolic character and defect tests, plus labeled floating smoke checks.
function probe(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const mod=(a,m)=>(a%m+m)%m;
 const T=(x,a=3)=>x%2===0?x/2:(a*x+1)/2;
 function inverse(a,m){let t=0n,nt=1n,r=m,nr=a;while(nr){let q=r/nr;[t,nt]=[nt,t-q*nt];[r,nr]=[nr,r-q*nr];}ok(r===1n,"unit");return mod(t,m);}
 // FUCC word bank by APPEND, not direct seed iteration.
 let bank=[{bits:0,s:0,c:0n,g:1n}],levels=[null],words=0,sourceChecks=0,defectChecks=0,refinements=0;
 for(let m=1;m<=12;m++){
  const M=2**m,P=BigInt(M);
  bank=bank.flatMap(w=>[{...w},{bits:w.bits+2**(m-1),s:w.s+1,c:3n*w.c+(P/2n),g:3n*w.g}]);
  const tab=Array(M).fill(null);
  for(let w of bank){const v=Number(mod(-w.c*inverse(w.g,P),P));ok(tab[v]===null,"bijective inverse");tab[v]=w;words++;}
  for(let n=0;n<M;n++){
   let w=tab[n];
   for(let x of [n,n+M,n-M]){
     let y=x,bits=0,s=0;
     for(let j=0;j<m;j++){let b=mod(y,2);bits+=b*2**j;s+=b;y=T(y);}
     ok(bits===w.bits&&s===w.s&&BigInt(y)*P===w.g*BigInt(x)+w.c,"literal signed word/endpoint");sourceChecks++;
   }
   if(m>1){let p=levels[m-1][n%(M/2)];ok(w.bits%(M/2)===p.bits,"word refinement");refinements++;}
   if(m>=2){let a=(w.bits>>(m-2))&1,b=(w.bits>>(m-1))&1;let y=n;for(let j=0;j<m-2;j++)y=T(y);ok(Number(a===b)===Number(mod(y,2)===mod(T(y),2)),"defect gate");defectChecks++;}
  }
  levels[m]=tab;
 }
 // Exact Fourier coefficient projective consistency. For M'=lM the
 // sum over lifts cancels nonmultiples of l and multiplies the rest by l.
 let kernelCoefficients=0,cardinal=0;
 for(let M of [2,3,4,5,7,8,16,32,64])for(let l of [2,3,5]){
  const N=l*M;
  for(let k=-(N-1);k<N;k++){
    if(k%l===0){let h=k/l;ok(l*(N-Math.abs(k))*M*M===(M-Math.abs(h))*N*N,"coefficient scale");}
    else {let hist=Array(l).fill(0);for(let j=0;j<l;j++)hist[mod(j*k,l)]++;let nonzero=hist.filter(x=>x);ok(nonzero.length>1&&nonzero.every(x=>x===nonzero[0]),"root cancellation");}
    kernelCoefficients++;
  }
 }
 for(let M of [2,3,4,5,7,8,16,32,64])for(let t=0;t<M;t++){
   let h=Array(M).fill(0);for(let j=0;j<M;j++)h[(j*t)%M]++;
   if(t===0)ok(h[0]===M,"integer cardinal");
   else {let v=h.filter(x=>x);ok(v.length>1&&v.every(x=>x===v[0]),"integer zero");}
   cardinal++;
 }
 // Finite survivor inequality on actual prefixes (do not assume universal convergence).
 let survivorPrefixes=0,escapedControls=0,cycleChecks=0,terminalChecks=0;
 for(let n=1;n<=1200;n++){
  const L=n.toString(2).length;
  let x=n,b=mod(x,2),D=0;
  let hit=x<=2?0:null;
  let last=-1;
  for(let j=0;j<250;j++){
    const y=T(x),c=mod(y,2);
    if(b===c){D++;last=j;}
    if(y<=2&&hit===null)hit=j+1;
    if(hit===null){ok(7*D>=j+1-8*L-6,"finite prefix lower bound");survivorPrefixes++;}
    x=y;b=c;
  }
  if(hit!==null){ok(last===hit-1,"exact terminal defect degree");terminalChecks++;}
 }
 for(let [a,n,period] of [[3,-1,1],[3,-5,3],[3,-17,11],[5,13,7]]){
  let x=n,b=mod(x,2),D=0;
  for(let j=0;j<period;j++){let y=T(x,a);D+=Number(mod(y,2)===b);x=y;b=mod(x,2);}
  ok(x===n&&D>0,"nontrivial cycle defect");cycleChecks++;
 }
 // Numerical smoke test of the universal continuum weights, separate from exact identities.
 let continuumCases=0,maximumResidual=0;
 function kernel(M,x){let y=mod(x+M/2,M)-M/2;return Math.abs(y)<1e-12?1:(Math.sin(Math.PI*y)/(M*Math.sin(Math.PI*y/M)))**2;}
 for(let M of [2,4,8,16,32,64,128])for(let x of [-3.3,-.75,.123,1.5,7.8,31.111]){
   let s=0;for(let r=0;r<M;r++){let a=kernel(M,x-r),b=kernel(2*M,x-r)+kernel(2*M,x-r-M);s+=a;maximumResidual=Math.max(maximumResidual,Math.abs(a-b));ok(Math.abs(a-b)<1e-10,"refinement smoke");}
   ok(Math.abs(s-1)<1e-10,"mass smoke");continuumCases++;
 }
 return {words,sourceChecks,refinements,defectChecks,kernelCoefficients,cardinal,survivorPrefixes,cycleChecks,terminalChecks,continuumCases,maximumResidual};
}
console.log(JSON.stringify(probe(),null,2));
