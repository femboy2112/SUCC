// Run: node local_lag_probe.js. Exact source lag collision and borrow checks.
function localLagProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,m)}
 function vp(x){if(!x)return Infinity;let k=0;while(x%2n===0n){x/=2n;k++}return k}
 const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
 const odd=a=>{while(a%2n===0n)a/=2n;return a};
 let M=1n;for(let i=1n;i<=2048n;i++)M=lcm(M,odd(i));
 const U=[0n];
 for(let n=1;n<=256;n++){
  const t=BigInt(n),a=120n*t*t-89n*t+16n,b=(2n*t-1n)*(4n*t-1n)*(8n*t-7n)*(8n*t-3n),g=gcd(a,b);
  ok(M%(b/g)===0n,"odd common denominator supports forcing");
  const f=a/g*(M/(b/g));U.push(16n*U.at(-1)+f);
 }
 let applicable=0,skips=0,windows=0,ordered=0,forward=0,valuations=0,borrowOne=0,borrowZero=0,collisions=0,noncollisions=0,histChecks=0,triangularChecks=0,shiftChecks=0;const rows=[];
 for(const B of [17,37,65,129])for(const q0 of [4,8,16,32])for(const L of [2,4,8]){
   const ns=Array.from({length:B},(_,i)=>B+i).filter(n=>n%4===0),N=ns.length,q=BigInt(q0),Nn=BigInt(N),Ln=BigInt(L);
   if(ns.at(-1)+(L-1)*q0>256){skips++;rows.push({B,q:q0,L,applicable:false});continue}
   applicable++;
   const ri=inv(M,q),raw=n=>mod(U[n],M),z=n=>mod(raw(n)*ri,q),R=(n,d)=>mod(U[n+d]-U[n],M),res=n=>mod(U[n]*ri,q);
   function hit(n,d){
     const m=n+d,A=U[m]-U[n],borr=raw(m)<raw(n)?1n:0n,vd=R(n,d),rho=mod(vd*ri,q);
     ok(res(n)===res(m),"same actual arithmetic clock");ok(vp(A)===vp(BigInt(d)),"source isometry lag");valuations++;
     ok(rho===mod(z(m)-z(n)+borr,q),"exact oriented lag residue");forward++;
     if(borr)borrowOne++;else borrowZero++;
     const same=z(m)===z(n);
     ok(same===(rho===borr)&&same===(mod(floor(A,M)+borr,q)===0n),"lag event iff collision");
     if(same)collisions++;else noncollisions++;
     return same?1n:0n
   }
   let histCount=0n,pairCount=0n,triCount=0n,unshift=0n;
   const byK=[];
   for(const n of ns){
     windows++;const h=new Map();
     for(let j=0;j<L;j++){const k=String(z(n+j*q0));h.set(k,(h.get(k)||0n)+1n)}
     const hc=[...h.values()].reduce((s,x)=>s+x*x,0n);histCount+=hc;
     let pc=0n;
     for(let j=0;j<L;j++)for(let k=0;k<L;k++){if(z(n+j*q0)===z(n+k*q0))pc++;ordered++}
     ok(hc===pc,"exact window histogram vs ordered pairs");histChecks++;pairCount+=pc;
   }
   for(let k=1;k<L;k++){
     let cnt=0n;for(const n of ns)cnt+=hit(n,k*q0);
     unshift+=BigInt(L-k)*cnt;
     let total=0n;
     for(let j=0;j<L-k;j++){
       let shifted=0n;for(const n of ns)shifted+=hit(n+j*q0,k*q0);
       ok(abs(shifted-cnt)<=BigInt(j*q0/4),"exact shift cost");shiftChecks++;total+=shifted;
     }
     triCount+=total;byK.push({k,baseHits:String(cnt),shiftedHits:String(total)});
   }
   ok(histCount===pairCount&&histCount===Nn*Ln+2n*triCount,"exact triangular energy identity");triangularChecks++;
   // Difference in unnormalized hit sums is <= q0*L*(L-1)*(L-2)/24.
   ok(24n*abs(triCount-unshift)<=q*Ln*(Ln-1n)*(Ln-2n),"unshifted triangular error");
   const num=q*histCount,den=Nn*Ln*Ln,g=gcd(num,den);
   rows.push({B,q:q0,L,N,applicable:true,energy:`${num/g}/${den/g}`,diagonal:`${q}/${Ln}`,shiftedHits:String(triCount),unshiftedHits:String(unshift),lagCounts:byK});
 }
 ok(borrowOne>0&&borrowZero>0&&collisions>0&&noncollisions>0&&skips>0,"all controls exercised");
 return{denominatorBits:M.toString(2).length,applicable,skips,windows,ordered,forward,valuations,borrowOne,borrowZero,collisions,noncollisions,histChecks,triangularChecks,shiftChecks,rows};
}
console.log(JSON.stringify(localLagProbe(),null,2));
