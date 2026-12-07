// Run: node tent_probe.js. Exact prior-port tent and independent interval sweep.
function tentProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const lcm=(a,b)=>a/gcd(a,b)*b,odd=a=>{while(a%2n===0n)a/=2n;return a};
 const end=2144;let M=1n;for(let i=1n;i<=8n*BigInt(end);i++)M=lcm(M,odd(i));
 const U=[0n];for(let n=1;n<=end;n++){const t=BigInt(n),a=120n*t*t-89n*t+16n,b=(2n*t-1n)*(4n*t-1n)*(8n*t-7n)*(8n*t-3n),g=gcd(a,b);ok(M%(b/g)===0n,"envelope");U.push(16n*U.at(-1)+(a/g)*(M/(b/g)))}
 const D=n=>U[n+16]-U[n];let windows=0,pairs=0,originChecks=0,lagChecks=0,shiftChecks=0,applicable=0,skips=0,wraps=0,nonzeroOffDiag=0;const rows=[];
 function tent(x,Q,b){const v=mod(x,Q),d=v<Q-v?v:Q-v,t=Q-b*d;return t>0n?b*b*t:0n}
 // Common scale T=Q*b. Pair numerators tent(x,Q,b) represent kernel times T.
 function window(xs,Q,b){
   const T=Q*b,N=BigInt(xs.length);let p=0n;
   for(let i=0;i<xs.length;i++)for(let j=0;j<xs.length;j++){const z=tent(xs[i]-xs[j],Q,b);p+=z;pairs++;if(i!==j&&z>0n)nonzeroOffDiag++}
   const events=new Map();const inc=(k,v)=>events.set(k,(events.get(k)||0n)+v);
   function interval(l,r){if(l===r)return;inc(l,1n);inc(r,-1n)}
   for(const x of xs){const v=b*mod(x,Q),a=mod(v-Q,T);if(a<=v)interval(a,v);else{interval(a,T);interval(0n,v);wraps++}}
   let c=0n,last=0n,sum=0n;for(const t of [...events.keys()].sort((a,b)=>a<b?-1:a>b?1:0)){sum+=c*c*(t-last);c+=events.get(t);last=t}
   sum+=c*c*(T-last);ok(c===0n&&p===b*b*sum,"exact origin sweep equals tent pair sum");originChecks++;
   return p;
 }
 for(const B of [17,37,65])for(const q0 of [256,1024,65536])for(const L of [2,3,8])for(const b0 of [16,65536]){
   const ns=Array.from({length:B},(_,i)=>B+i).filter(n=>n%4===0),g=q0/64;
   if(ns.at(-1)+(L-1)*g+16>end){skips++;rows.push({B,q:q0,L,b:b0,applicable:false});continue}
   applicable++;
   const q=BigInt(q0),Q=q*M,b=BigInt(b0),T=Q*b,N=BigInt(ns.length),J=BigInt(L);
   let energy=0n,actual=0n,base=0n;
   for(const n of ns){energy+=window(Array.from({length:L},(_,i)=>D(n+i*g)),Q,b);windows++}
   for(let k=1;k<L;k++){
    const f=n=>tent(D(n+k*g)-D(n),Q,b);
    const a=ns.reduce((v,n)=>v+f(n),0n);base+=BigInt(L-k)*a;
    for(let j=0;j<L-k;j++){const v=ns.reduce((s,n)=>s+f(n+j*g),0n);ok(abs(v-a)<=BigInt(j*g/4)*b*T,"bounded translated shell charge");shiftChecks++;actual+=v}
   }
   ok(energy===N*J*b*T+2n*actual,"exact local tent lag expansion");lagChecks++;
   ok(24n*abs(actual-base)<=BigInt(g)*J*(J-1n)*(J-2n)*b*T,"aggregate shifted charge");
   const den=N*J*J*T;ok(energy>=den,"positive normalized energy >=1");
   rows.push({B,q:q0,L,b:b0,g,applicable:true,energyFloor6:Number(energy*1000000n/den)/1e6,diagonal:b0/L});
 }
 const q=16n,b=16n,T=q*b;
 ok(window(Array.from({length:16},(_,i)=>BigInt(i)),q,b)===16n*16n*T,"uniform grid energy 1");
 ok(window(Array(16).fill(0n),q,b)===16n*16n*b*T,"lock energy radix");
 return{sourceClocks:end,denominatorBits:M.toString(2).length,windows,pairs,originChecks,lagChecks,shiftChecks,applicable,skips,wraps,nonzeroOffDiag,rows};
}
console.log(JSON.stringify(tentProbe(),null,2));
