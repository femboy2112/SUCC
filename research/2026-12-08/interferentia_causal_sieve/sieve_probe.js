// Run node sieve_probe.js
function probe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const end=520,sv=new Uint8Array(8*(end+1)+1);let D=1n;
 for(let p=3;p<sv.length;p+=2)if(!sv[p]){for(let j=p*p;j<sv.length;j+=2*p)sv[j]=1;let a=p;while(a*p<sv.length)a*=p;D*=BigInt(a)}
 let X=[0n],Y=[0n],S=[0n],H=1n,C=[0n],forces=0;
 for(let n=1;n<=end;n++){const t=BigInt(n),p=8n*(D/(8n*t-7n))-D/(2n*t-1n)-2n*(D/(8n*t-3n))-D/(4n*t-1n),q=4n*(D/(4n*t-3n))+4n*(D/(8n*t-5n))+D/(2n*t-1n)-D/(8n*t-1n);
  ok(p%2n===0n&&q%2n===0n,"odd envelopes");ok(p/2n*(2n*t-1n)*(4n*t-1n)*(8n*t-7n)*(8n*t-3n)===D*(120n*t*t-89n*t+16n),"source numerator");forces++;
  X.push(mod(16n*X.at(-1)+p/2n,D));Y.push(mod(16n*Y.at(-1)+q/2n,D));S.push(mod(X[n]+Y[n],D));H=lcm(H,lcm(3n,2n*t-1n));C.push((X[n]*H/D)*(D/H));ok((X[n]-C[n])*H<D,"cofactor")
 }
 function primes(B,only=false){let a=[];for(let p=8*B+1;p<=8*(2*B-1);p+=2)if(!sv[p]&&(!only||p%4===1))a.push(p);return a}
 let ports=0,pairs=0,far=0,maskChecks=0,energy=0,roots=0,moments=0,triangular=0,binInject=0;const rows=[];
 for(const B of [31,67,127,259]){
  const ps=primes(B),P=ps.reduce((a,p)=>a*BigInt(p),1n),blocks=[],counts=[0];let j=0,i=0;
  for(let n=B;n<2*B;n++){if(i<ps.length&&Math.ceil(ps[i]/8)===n){j++;counts.push(0);while(i<ps.length&&Math.ceil(ps[i]/8)===n)i++}blocks.push(j);counts[j]++}
  ok(i===ps.length,"all prime births");const max=Math.max(...counts),K=Math.floor(B**.2),A=S.slice(B,2*B).map(x=>x%P);
  for(const p of ps){const pp=BigInt(p),t=Math.ceil(p/8),w=p%8===1?4n:p%8===3?2n:p%8===5?-1n:-(pp+1n)/2n;ok(D/pp%pp!==0n,"simple prime envelope");let e=mod(D/pp*w,pp);
    for(let n=B;n<2*B;n++){if(n<t)ok(S[n]%pp===0n,"prebirth zero");else{ok(S[n]%pp===e&&e!==0n,"fresh primary");e=e*16n%pp}ports++}}
  let full=0n,near=0n,avg=0n,avgCount=0;
  for(let i=0;i<B;i++)for(let j=0;j<B;j++){let d=abs(C[B+i]-C[B+j]);d=d<D-d?d:D-d;const k=16n*(D>16n*d?D-16n*d:0n)-D;full+=k;
    const isNear=Math.abs(blocks[i]-blocks[j])<=K;if(isNear)near+=k;
    if(A[i]===A[j]){ok(blocks[i]===blocks[j]&&isNear,"exact far projector zero");avg+=k;avgCount++;maskChecks++}else if(!isNear)far++;pairs++}
  ok(full>=0n&&avg>=0n&&avg<=15n*D*BigInt(B*max)&&avgCount<=B*max,"projected energy bound");energy++;
  const scale=D*BigInt(B)**2n,d=z=>Number(z*1000000000n/scale)/1e9;
  rows.push({B,primes:ps.length,blocks:counts.length,M:max,primeProductBits:P.toString(2).length,unmodulated:d(full),unmodulatedFar:d(full-near),frequencyMean:d(avg),constantAmplitudeMean:avgCount/B**2,farMean:"0"});
 }
 // The first attempt used B=7, with possible p²|D; B=11 ensures all test primes are simple in this larger envelope.
 const ps=primes(11,true).filter((p,i,a)=>i===0||Math.ceil(p/8)!==Math.ceil(a[i-1]/8)).slice(0,3),P=ps.reduce((a,p)=>a*BigInt(p),1n),A=ps.map(p=>X[Math.ceil(p/8)]%P);
 ok(A.length===3&&ps.every(p=>D/BigInt(p)%BigInt(p)!==0n),"three simple prime controls");
 function walk(i,z,nz){if(i===A.length){ok((mod(z,P)===0n)===!nz,"bounded character independence");roots++;return}for(let k=-3;k<=3;k++)walk(i+1,z+BigInt(k)*A[i],nz||k!==0)}walk(0,0n,false);
 const fact=k=>{let x=1n;for(let j=1;j<=k;j++)x*=BigInt(j);return x};
 for(let k=1;k<=3;k++){let c=new Map();function rec(i,z){if(i===k){let t=String(mod(z,P));c.set(t,(c.get(t)||0)+1);return}for(const a of A)rec(i+1,z+a)}rec(0,0n);let m=[...c.values()].reduce((s,x)=>s+BigInt(x*x),0n),v=0n;
  for(let i=0;i<=k;i++)for(let j=0;j<=k-i;j++)v+=(fact(k)/(fact(i)*fact(j)*fact(k-i-j)))**2n;
  ok(m===v&&m<=fact(k)*3n**BigInt(k),"exact complex moment");moments++}
 const bank=ps.slice(0,2),P2=bank.reduce((a,p)=>a*BigInt(p),1n),Q=D/P2,states=bank.map(p=>X[Math.ceil(p/8)]),seen=new Set(),bins=new Set();
 for(let i=0;i<bank[0];i++)for(let j=0;j<bank[1];j++){let z=mod(BigInt(i)*states[0]+BigInt(j)*states[1],D),p=String(z%P2),q=String(z%Q),t=String(z*P2/D);ok(!seen.has(p),"triangular uniform bank");seen.add(p);triangular++;const key=q+"/"+t;ok(!bins.has(key),"conditional bin injection");bins.add(key);binInject++}
 ok(BigInt(seen.size)===P2,"complete prime bank");
 return{forces,ports,pairs,far,maskChecks,energy,roots,moments,triangular,binInject,bank,rows}
}
console.log(JSON.stringify(probe(),null,2));
