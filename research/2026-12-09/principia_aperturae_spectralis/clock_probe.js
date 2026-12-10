"use strict";
function clockProbe(){
 const assert=(x,m)=>{if(!x)throw Error(m)},mod=(a,m)=>(a%m+m)%m,gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n},Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const d=gcd(a,b);return [a/d,b/d]},add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),inv=(a,m)=>{if(m===1n)return 0n;let b=m,x=1n,y=0n;a=mod(a,m);while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}assert(a===1n,"inverse");return mod(x,m)},num=(a,b)=>Number(a*1000000000000000n/b)/1e15;
 const g=n=>[[60,8*n-7],[-30,8*n-4],[-15,8*n-3],[-15,8*n-2]].map(([a,b])=>Q(a,b)).reduce(add,Q(0));
 let R=Q(0),n=0,steps=0,clockLabels=0,predChecks=0,phaseChecks=0;const rows=[];
 for(const B of [32,64,128,256,512]){while(n<2*B+1){n++;R=add(mul(Q(16),R),g(n));steps++;}const [a,q]=R;let q35=1n,E=q;for(const p of [3n,5n])while(E%p===0n){E/=p;q35*=p;}const c=mod(a*inv(E,q35),q35),u=mod(a*inv(q35,E),E),z=(a-c*E-u*q35)/q,S=16n**BigInt(B);assert(a===z*q+c*E+u*q35,"CRT");const w=mod(z+c*inv(q35,S),S),lock=mod(c*inv(q35,S),S),P=[];let cp=c,b=inv(16n,q35);for(let t=1;t<=B;t++){cp=mod(cp*b,q35);P.push(num(cp,q35));}
 for(const [name,word]of [["actual",w],["lock",lock]]){
  const ds=[];let x=word;for(let t=0;t<B;t++){ds.push(Number(x%16n));x/=16n;}const phases=[];let v=0;for(const d of ds){v=(d+v)/16;phases.push(v);}
  const mean=(arr)=>{let a=0,b=0;for(const x of arr){a+=Math.cos(2*Math.PI*x);b+=Math.sin(2*Math.PI*x);}return Math.hypot(a,b)/arr.length;};const actualMean=mean(P.map((x,i)=>x+phases[i]));
  for(const M of [4,8,16,32,64].filter(M=>M<=B/4)){
   const H=B/2;assert(H%M===0,"aligned fixture");const hist=Array.from({length:M},()=>Array(16).fill(0)),aSum=Array.from({length:M},()=>[0,0]);for(let i=0;i<B;i++){const r=i%M;hist[r][ds[i]]++;aSum[r][0]+=Math.cos(2*Math.PI*P[i]);aSum[r][1]+=Math.sin(2*Math.PI*P[i]);assert((i%H)%M===r,"column label");clockLabels++;}
   const guess=hist.map(h=>h.indexOf(Math.max(...h)));let errors=0,entropy=0;for(let r=0;r<M;r++){const c=hist[r].reduce((a,b)=>a+b,0);errors+=c-hist[r][guess[r]];for(const d of hist[r])if(d)entropy-=d/B*Math.log(d/c);}
   const error=errors/B;assert(error<=entropy+1e-12,"entropy vs error");
   // Exact digit error budget. Common denominator 16^B, zero padded predicted prefix.
   let av=0n,pv=0n,den=1n,total=0n;for(let i=0;i<B;i++){av+=BigInt(ds[i])*den;pv+=BigInt(guess[i%M])*den;den*=16n;const diff=av-pv;total+=(diff<0n?-diff:diff)*(S/den);assert(total<=BigInt(errors)*S,"digit budget partial");predChecks++;}
   const tv=aSum.reduce((a,b)=>a+Math.hypot(...b),0)/B;let initial=0;for(let j=-M;j<0;j++)initial=(guess[mod(BigInt(j),BigInt(M))]+initial)/16; // convergent periodic past
   // exact periodic initial in floating arithmetic: repeat until stable.
   for(let r=0;r<12;r++)for(const d of guess)initial=(d+initial)/16;
   const preds=[];let pval=initial;for(let i=0;i<B;i++){pval=(guess[i%M]+pval)/16;preds.push(pval);}
   const predMean=mean(P.map((x,i)=>x+preds[i]));assert(predMean<=tv+1e-11,"conditional primary total variation");assert(actualMean<=tv+2*Math.PI*(error+1/(15*B))+1e-10,"prediction bound");phaseChecks+=2;
   rows.push({B,M,case:name,mode_error:error,entropy_nats:entropy,primary_projection:tv,signed_return:actualMean,predicted_return:predMean});
  }
 }
 }
 return {steps,clockLabels,predChecks,phaseChecks,rows,scope:"Exact source, CRT and digit error tests; entropy/phase magnitudes floating diagnostics. H=B/2 aligned illustrative cut, not asymptotic TR-07 schedule."}
}
console.log(JSON.stringify(clockProbe(),null,2));
