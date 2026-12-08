// Run: node return_lag_probe.js. Exact shortened return-lag identities.
function returnProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 function vp(x){if(!x)return Infinity;let n=0;while(x%2n===0n){x/=2n;n++}return n}
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let k=r/s;[r,s]=[s,r-k*s];[x,y]=[y,x-k*y]}ok(r===1n,"unit");return mod(x,m)}
 const lcm=(a,b)=>a/gcd(a,b)*b,odd=a=>{while(a%2n===0n)a/=2n;return a},floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
 let M=1n;for(let j=1n;j<=2048n;j++)M=lcm(M,odd(j));
 const U=[0n];let fractionComparisons=0,ru=0n,rv=1n;
 for(let n=1;n<=256;n++){
   const t=BigInt(n),a=120n*t*t-89n*t+16n,b=(2n*t-1n)*(4n*t-1n)*(8n*t-7n)*(8n*t-3n),g=gcd(a,b);
   ok(M%(b/g)===0n,"common envelope");U.push(16n*U.at(-1)+a/g*(M/(b/g)));
   if(n<=64){
     // Separate reduced rational replay using individual four lanes.
     ru*=16n;
     for(const [w,d] of [[4n,8n*t-7n],[-2n,8n*t-4n],[-1n,8n*t-3n],[-1n,8n*t-2n]]){
       let A=ru*d+w*rv,B=rv*d,G=gcd(A,B);ru=A/G;rv=B/G;
     }
     ok(ru*M===rv*U[n],"independent reduced source recurrence");fractionComparisons++;
   }
 }
 const D=n=>U[n+16]-U[n];let applicable=0,skips=0,clockChecks=0,borrowOne=0,borrowZero=0,collisions=0,noncollisions=0,windowChecks=0,pairChecks=0,triangular=0,shiftChecks=0;const rows=[];
 for(const B of [17,37,65])for(const q0 of [64,256,512,1024,4096])for(const L of [2,4,8]){
   const ns=Array.from({length:B},(_,i)=>B+i).filter(n=>n%4===0),N=ns.length,g=4*Math.max(1,q0/256);
   if(ns.at(-1)+(L-1)*g+16>256){skips++;rows.push({B,q:q0,L,g,applicable:false});continue}
   applicable++;const q=BigInt(q0),ri=inv(M,q),z=n=>mod(mod(D(n),M)*ri,q);
   let S=0n,T=0n,unshift=0n;
   function hit(n,d){
     const a=D(n),b=D(n+d),delta=b-a,borrow=mod(b,M)<mod(a,M)?1n:0n;
     ok(vp(delta)===vp(BigInt(d))+6&&mod(delta*ri,q)===0n,"strong return clock valuation");clockChecks++;
     const w=mod(mod(delta,M)*ri,q),h=z(n)===z(n+d);
     ok(w===mod(z(n+d)-z(n)+borrow,q)&&h===(w===borrow)&&h===(mod(floor(delta,M)+borrow,q)===0n),"shortened return lag residue");
     if(borrow)borrowOne++;else borrowZero++;if(h)collisions++;else noncollisions++;
     return h?1n:0n
   }
   for(const n of ns){
     let hist=new Map(),p=0n;
     for(let i=0;i<L;i++){const a=String(z(n+i*g));hist.set(a,(hist.get(a)||0n)+1n)}
     for(let i=0;i<L;i++)for(let j=0;j<L;j++){if(z(n+i*g)===z(n+j*g))p++;pairChecks++}
     const x=[...hist.values()].reduce((a,b)=>a+b*b,0n);ok(x===p,"histogram");windowChecks++;S+=x;
   }
   for(let k=1;k<L;k++){
     let base=0n;for(const n of ns)base+=hit(n,k*g);unshift+=BigInt(L-k)*base;
     for(let j=0;j<L-k;j++){
       let v=0n;for(const n of ns)v+=hit(n+j*g,k*g);
       ok(abs(v-base)<=BigInt(j*g/4),"shift cost");shiftChecks++;T+=v;
     }
   }
   ok(S===BigInt(N*L)+2n*T&&24n*abs(T-unshift)<=BigInt(g*L*(L-1)*(L-2)),"triangular and boundary");triangular++;
   let num=q*S,den=BigInt(N*L*L),h=gcd(num,den);
   rows.push({B,q:q0,L,g,applicable:true,energy:`${num/h}/${den/h}`});
 }
 ok(borrowOne>0&&borrowZero>0&&collisions>0&&noncollisions>0,"nontrivial control");
 return{fractionComparisons,applicable,skips,clockChecks,borrowOne,borrowZero,collisions,noncollisions,windowChecks,pairChecks,triangular,shiftChecks,rows};
}
console.log(JSON.stringify(returnProbe(),null,2));
