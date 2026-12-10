"use strict";
function falseFriendProbe(){
 const ck=(v,m)=>{if(!v)throw Error(m)},mod=(a,m)=>(a%m+m)%m,gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const inv=(a,m)=>{if(m===1n)return 0n;let r=m,s=mod(a,m),t=0n,u=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[t,u]=[u,t-q*u]}ck(r===1n,"inverse");return mod(t,m)};
 const v2=a=>{if(a===0n)return Infinity;let v=0;while((a&1n)===0n){a>>=1n;v++}return v};
 let embeddings=0,uniformWords=0,signPairs=0,lowDepth=0,crtChecks=0;
 for(let B of [1,2,3,4])for(let Q of (B===4?[1,3]:[1,3,5,15]))for(let P of [1,2,3,4,5,8,15,16,32]){
  let W=16**B,M=Q*W,a=Math.min(4*B,v2(BigInt(P))),L=Math.max(0,Math.floor((4*B-a-1)/4)),K=16**L,groups=new Map();
  for(let u=1;u<M;u+=2)if(gcd(BigInt(u),BigInt(Q))===1n){
   let odd=u%Q,arr=groups.get(odd);if(!arr){arr=new Uint32Array(K);groups.set(odd,arr)}
   const x=(u*P)%M,idx=Math.floor(x*K/M);arr[idx]++;embeddings++;
  }
  for(let [odd,arr] of groups){let c=arr[0];ck(arr.every(x=>x===c),"exact digit distribution");uniformWords+=arr.length}
  for(let t=1;t<=B;t++){let at=Math.max(0,4*t-a);if(at<2){lowDepth++;continue}let A=2**at;
   for(let u=1;u<A;u+=2){let v=(u+A/2)%A;ck(v%2===1&&((v-u)%A+A)%A===A/2,"paired sign");signPairs++}
  }
 }
 // Native terminal packet, literal 15-scaled recurrence and exact independent rational grouping.
 const F=(a,b)=>{let d=gcd(a,b);return[a/d,b/d]};
 const r=n=>{let x=BigInt(n),d=[8n*x-7n,8n*x-4n,8n*x-3n,8n*x-2n],D=d.reduce(lcm,1n),a=15n*(4n*(D/d[0])-2n*(D/d[1])-D/d[2]-D/d[3]);return F(a,D)};
 const H=4097,ts=Array.from({length:H},(_,i)=>r(i+1)),den=ts.reduce((d,t)=>lcm(d,t[1]),1n);
 let num=0n,packetRows=[],sourceChecks=0;
 const grid=1n<<48n;
 const entropy=arr=>{let c=new Map;for(let x of arr)c.set(x,(c.get(x)||0)+1);let h=0;for(let k of c.values()){let p=k/arr.length;h-=p*Math.log(p)}return h};
 const block=(digits,k)=>{let vals=[];for(let i=0;i+k<=digits.length;i++)vals.push(digits.slice(i,i+k).join(","));return{length:k,H:entropy(vals),deficit:k*Math.log(16)-entropy(vals),count:vals.length}};
 for(let n=1;n<=H;n++){
  let [a,b]=ts[n-1];let j=a*(den/b);num=16n*num+j;sourceChecks++;
  if(n%2!==1||n<17)continue;let B=(n-1)/2;if((B&(B-1))!==0)continue;
  let [A,q]=F(num,den),Q=1n,E=q;for(let p of [3n,5n])while(E%p===0n){E/=p;Q*=p}
  let c=mod(A*inv(E,Q),Q),u=mod(A*inv(Q,E),E),z=(A-c*E-u*Q)/q;ck(A===z*q+c*E+u*Q,"CRT packet");crtChecks++;
  let P=z*Q+c,rows=[];
  for(let [tag,p] of [["selected",P],["deleted",c]]){
   let W=16n**BigInt(B),M=Q*W,x=mod(p,M),a=Math.min(4*B,v2(p)),L=Math.max(0,Math.floor((4*B-a-1)/4)),dig=[],cur=x;
   let cos=0,sin=0,real=0,imag=0;const ell=15n;
   for(let t=B;t>=1;t--){let d=16n*cur/M;dig.push(Number(d));cur=mod(cur*16n,M);
     let den=Q*16n**BigInt(t),phase=mod(p,den),e=mod(ell*p,den);ck(mod(x*16n**BigInt(B-t),M)*den===phase*M,"radix shift");crtChecks++;
     let th=2*Math.PI*Number(phase*grid/den)/Number(grid),tt=2*Math.PI*Number(e*grid/den)/Number(grid);real+=Math.cos(th)/B;imag+=Math.sin(th)/B;cos+=Math.cos(tt)/B;sin+=Math.sin(tt)/B;
   }
   let vv=Math.min(4*B,v2(ell*p)),low=Math.min(B,Math.floor((vv+1)/4)),high=B-low;
   rows.push({tag,valuation:a,uniformDigits:L,lowDepths:low,traceLower:high/B**2,traceUpper:(high+low**2)/B**2,mean:{re:real,im:imag},echo:{re:cos,im:sin},digitEntropy:[1,2,3].map(k=>block(dig,k)),head:dig.slice(0,12)});
  }
  packetRows.push({B,Q:Q.toString(),denBits:q.toString(2).length,rows})
 }
 // Exact nonuniform control with uniform one-digit marginal.
 const periodic=Array.from({length:4096},(_,i)=>i%16),lock=Array(4096).fill(0);
 // de Bruijn cyclic sequence of order 3, then append first two digits, so every 3-word is counted once.
 const k=16,n=3,a=Array(k*n).fill(0),db=[];
 function build(t,p){if(t>n){if(n%p===0)for(let j=1;j<=p;j++)db.push(a[j])}else{a[t]=a[t-p];build(t+1,p);for(let j=a[t-p]+1;j<k;j++){a[t]=j;build(t+1,t)}}}build(1,1);
 ck(db.length===4096,"de Bruijn");let words=new Set();for(let i=0;i<db.length;i++)words.add([db[i],db[(i+1)%db.length],db[(i+2)%db.length]].join(","));
 ck(words.size===4096,"exact word coverage");
 return {scope:"exact finite Galois conditional digit counts and sign pairs; native terminal packet CRT/radix comparisons; floating entropy and trigonometric diagnostics, no asymptotic proof",embeddings,uniformWords,signPairs,lowDepth,crtChecks,sourceChecks,packetRows,controls:{periodic:[1,2,3].map(k=>block(periodic,k)),locked:[1,2,3].map(k=>block(lock,k)),deBruijn:[1,2,3].map(k=>block(db.concat(db.slice(0,k-1)),k)),deBruijnWords:words.size}};
}
console.log(JSON.stringify(falseFriendProbe(),null,2));
