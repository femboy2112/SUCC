// Exact BigInt native causal compass replay: node compass_probe.js
console.log(JSON.stringify((function compassProbe(){
 const mod=(a,m)=>(a%m+m)%m, min=(a,b)=>a<b?a:b;
 function inv(a,m){let r=m,s=mod(a,m),t=0n,u=1n;while(s){let k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}if(r!==1n)throw Error("nonunit");return mod(t,m)}
 function vp(x,p){if(x===0n)return Infinity;let a=0;while(x%p===0n){x/=p;a++}return a}
 function fl(p,x){let a=0;while(p**BigInt(a+1)<=x)a++;return a}
 function ok(x){if(!x)throw Error("failed exact assertion")}
 function expect(n,p){let A=fl(p,8n*n);if(p===5n||A%2===0||8n*n>=2n*3n**BigInt(A))return A-1;return 8n*n/3n**BigInt(A-1)===5n?A-3:A-2}
 let depthChecks=0,safeChecks=0,forecasts=0,cycles=0,marginChecks=0;const rows=[];
 for(const B of [1024,4096,16384]){
  for(const p of [3n,5n]){
   const A=fl(p,16n*BigInt(B)), D=p**BigInt(A);let k=0;
   while((p**BigInt(k+1))**5n<=BigInt(B)**2n)k++;
   const q=p**BigInt(k),T=Number(q/p);
   let state=0n,prior=null;const values=[],cuts=[0];
   for(let n=1;n<2*B;n++){
    const N=BigInt(n);let g=0n;
    for(const [c,z] of [[60n,8n*N-7n],[-30n,8n*N-4n],[-15n,8n*N-3n],[-15n,8n*N-2n]]){
     const v=vp(z,p),P=p**BigInt(v);g+=c*(D/P)*inv(z/P,D);
    }
    g=mod(g,D);state=mod(16n*state+g,D);
    if(n<B)continue;
    ok(state!==0n);const a=A-vp(state,p),c=state/p**BigInt(A-a);
    ok(a===expect(N,p)&&a>=k&&c%p!==0n);depthChecks++;
    const y=c%q;
    if(prior!==null){
     const cut=a!==prior.a||g%(p**BigInt(A-a+k))!==0n;
     if(cut)cuts.push(n-B);else{ok(y===16n*prior.y%q);safeChecks++}
    }
    prior={a,y};values.push(y);
   }
   cuts.push(B);
   let rem=0;
   for(let s=0;s<cuts.length-1;s++){
    const lo=cuts[s],hi=cuts[s+1],m=hi-lo;rem+=m%T;
    if(m>=T){
     const v=values.slice(lo,lo+T);ok(new Set(v.map(String)).size===T);
     ok(v.every(x=>x%p===v[0]%p));
     for(let j=lo;j<hi;j++)ok(values[j]===v[(j-lo)%T]);cycles++;
    }
   }
   for(const d of [1,2,3]){
    const M=16n**BigInt(d),K=5n*M+1n;let abstain=0,paidCut=0,nearCount=0,wrong=0;
    for(let s=0;s<cuts.length-1;s++){
     const lo=cuts[s],hi=cuts[s+1];
     for(let i=lo;i<hi;i++){
      const c=values[i],m=mod(M*c,q),near=min(m,q-m)*K<=M*q;
      if(near)nearCount++;
      if(i+d>=hi){paidCut++;abstain++;continue}
      const u=mod((2n*K*c+q)/(2n*q),K),e=mod(M*u,K),margin=min(e,K-e);
      const de=mod(u*q-K*c,K*q);ok(2n*min(de,K*q-de)<=q);marginChecks++;
      if(2n*margin<=M){ok(near);abstain++;continue}
      const word=M*u/K;let actual=0n;
      for(let j=0;j<d;j++)actual=16n*actual+16n*values[i+j]/q;
      ok(actual===M*c/q);ok(values[i+d]===M*c%q);
      if(actual!==word)wrong++;
      ok(actual===word);forecasts++;
     }
    }
    const boundNumer=BigInt(paidCut+rem)*K*BigInt(T)+2n*M*BigInt(B)*BigInt(T)+2n*BigInt(B)*K;
    ok(BigInt(abstain)*K*BigInt(T)<=boundNumer);
    ok(BigInt(nearCount)*K*BigInt(T)<=boundNumer-BigInt(paidCut)*K*BigInt(T));
    rows.push({B,p:Number(p),q:Number(q),T,cuts:cuts.length-1,d,K:Number(K),certified:B-abstain,abstain,paidCut,nearCount,wrong,upperBound:Math.min(1,Number(boundNumer)/Number(BigInt(B)*K*BigInt(T)))});
   }
  }
 }
 // Ambiguous coarse observation: a nearest-grid cell centered at a genuine digit boundary has points on either side.
 // At K=17 (coprime to 16), the cell around 0 wraps and has both digit 0 and digit 15.
 ok(16n*1n/100n===0n&&16n*99n/100n===15n);
 ok((2n*17n*1n+100n)/(200n)%17n===0n&&(2n*17n*99n+100n)/(200n)%17n===0n);
 return {depthChecks,safeChecks,cycles,marginChecks,forecasts,ambiguity_control:"same nearest-grid cell, different digit",rows};
})(),null,2));
