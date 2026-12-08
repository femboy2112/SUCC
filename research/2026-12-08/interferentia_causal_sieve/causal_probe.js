// Run node causal_probe.js
function probe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function v2(a){a=abs(a);ok(a>0n,"nonzero");let v=0;while(a%2n===0n){a/=2n;v++}return v}
 function fact(k){let v=1n;for(let j=1;j<=k;j++)v*=BigInt(j);return v}
 function diff(a,n,s,k){let c=1n,z=0n;for(let i=0;i<=k;i++){z+=((k-i)%2?-c:c)*a[n+i*s];if(i<k)c=c*BigInt(k-i)/BigInt(i+1)}return z}
 const M=180,sv=new Uint8Array(8*(M+1)+1),pow=Array.from({length:M+2},(_,n)=>16n**BigInt(n));let D=1n;
 for(let p=3;p<sv.length;p+=2)if(!sv[p]){for(let j=p*p;j<sv.length;j+=2*p)sv[j]=1;let a=p;while(a*p<sv.length)a*=p;D*=BigInt(a)}
 let U=[0n],R=[0n],H=[1n];for(let n=1;n<=M+1;n++){const t=BigInt(n),r=(8n*(D/(8n*t-7n))-D/(2n*t-1n)-2n*(D/(8n*t-3n))-D/(4n*t-1n))/2n;ok(r*(2n*t-1n)*(4n*t-1n)*(8n*t-7n)*(8n*t-3n)===D*(120n*t*t-89n*t+16n),"source");R.push(r);U.push(16n*U.at(-1)+r);H.push(lcm(H.at(-1),lcm(3n,2n*t-1n)))}
 const L=15n*pow[M],N=15n*U[M],Nh=N+R[M+1];let corrections=0,optimal=0;
 for(const n of [24,48,96])for(const s of [1,2,3])for(let k=1;k<=8;k++)for(const a of [...new Set([0,s*Math.floor(k/2),s*k])]){
  const q=(pow[s]-1n)**BigInt(k),u=pow[a]*diff(U,n-a,s,k);
  ok(v2(u)===4*a+k-1+v2(fact(k))+k*v2(BigInt(s)),"shifted binary");
  const lo=u*L-N*pow[n]*q,hi=u*L-Nh*pow[n]*q,pos=k%2===1;ok(pos?hi>0n:lo<0n,"signed enclosure");
  let den=1n;for(let j=1;j<=k+2;j++)den*=BigInt(8*(n-a)+j);
  ok((pos?lo:-hi)*den<=pow[a]*fact(k+1)*(8n*BigInt(s))**BigInt(k)*L*D,"beta upper bound");corrections++;
 }
 const opts=[];
 for(const n of [16,32,64,96]){
  const k=Math.round(15*n/31),q=15n**BigInt(k),u=pow[k]*diff(U,n-k,1,k),err=abs(u*L-N*pow[n]*q)+pow[n]*q*(Nh-N);
  ok(err*31n**BigInt(n)<=2n*Nh*q*16n**BigInt(n),"causal envelope");optimal++;
  opts.push({n,k,v2:v2(u),Hbits:H[n].toString(2).length,errorUpperBits:(L*D*q).toString(2).length-err.toString(2).length})
 }
 return{sourceTerms:M+1,corrections,checksPerCorrection:3,optimal,opts}
}
console.log(JSON.stringify(probe(),null,2));
