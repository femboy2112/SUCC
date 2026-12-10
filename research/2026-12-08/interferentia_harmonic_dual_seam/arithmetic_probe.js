// Run: node arithmetic_probe.js
function arithmeticProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function v2(x){x=abs(x);ok(x>0n,"nonzero");let n=0;while(x%2n===0n){n++;x/=2n}return n}
 function fact(k){let a=1n;for(let j=1;j<=k;j++)a*=BigInt(j);return a}
 function diff(a,n,s,k){let c=1n,z=0n;for(let i=0;i<=k;i++){z+=((k-i)%2?-c:c)*a[n+i*s];if(i<k)c=c*BigInt(k-i)/BigInt(i+1)}return z}
 const M=192,sv=new Uint8Array(8*(M+1)+1),pows=Array.from({length:M+2},(_,i)=>16n**BigInt(i));let D=1n;
 for(let p=3;p<sv.length;p+=2)if(!sv[p]){for(let j=p*p;j<sv.length;j+=2*p)sv[j]=1;let a=p;while(a*p<sv.length)a*=p;D*=BigInt(a)}
 const U=[0n],r=[0n],H=[1n];let A=0n,J=1n,L=1n,harmonic=0,largePrime=0,forces=0;
 for(let n=1;n<=M+1;n++){
  let t=BigInt(n),z=8n*(D/(8n*t-7n))-D/(2n*t-1n)-2n*(D/(8n*t-3n))-D/(4n*t-1n);
  ok(z%2n===0n,"odd denominator");let f=z/2n;
  ok(f*(2n*t-1n)*(4n*t-1n)*(8n*t-7n)*(8n*t-3n)===D*(120n*t*t-89n*t+16n),"four pole numerator");forces++;
  r.push(f);U.push(16n*U.at(-1)+f);
  J=lcm(J,2n*t-1n);H.push(lcm(3n,J));A+=D/(2n*t-1n);const reduced=D/gcd(A,D);L=lcm(L,reduced);ok(L===J,"harmonic historical envelope");harmonic++;
  for(let p=3;p<=2*n-1;p+=2)if(!sv[p]&&p>(2*n-1)/3){ok(reduced%BigInt(p)===0n,"odd harmonic fresh prime");largePrime++}
 }
 const f1=Array.from({length:M+1},(_,n)=>r[n+1]),f2=Array.from({length:M},(_,n)=>16n*r[n+1]+r[n+2]);
 const XD=15n*pows[M],XN=15n*U[M],XH=XN+r[M+1]; // x in [XN/(D XD), XH/(D XD)]
 function certificate(num,q,scale,n,steps,sign){
  const lo=XD*num-scale*XN*q,hi=XD*num-scale*XH*q;
  if(sign>0)ok(hi>0n,"positive signed real error");else ok(lo<0n,"negative signed real error");
  const e=sign>0?lo:-hi;
  let betaNum=fact(steps.length+1),betaDen=1n;
  for(const s of steps)betaNum*=8n*BigInt(s);
  for(let j=1;j<=steps.length+2;j++)betaDen*=BigInt(8*n+j);
  // q=(16^s-1)^K cancels in the beta upper bound.
  ok(e*betaDen<=D*XD*betaNum,"exact real beta bound");
 }
 let telescopes=0,valuations=0,forceVals=0,real=0,lagTel=0,lagVals=0,lagReal=0,cofactor=0,ports=0,harmonicTail=0,seed=0;
 for(const s of [1,2]){
  const Q=pows[s]-1n,f=s===1?f1:f2;
  for(let n=0;n<=64;n++)for(let k=1;k<=8;k++){
   let q=Q**BigInt(k),C=diff(U,n,s,k),P=0n;for(let j=0;j<k;j++)P+=diff(f,n,s,j)*Q**BigInt(k-j-1);
   ok(U[n]*q+P===C,"Pascal telescope");telescopes++;
   const v=k-1+v2(fact(k))+k*v2(BigInt(s));ok(v2(C)===v,"repeated-step state");valuations++;
   ok(v2(diff(f,n,s,k))===v,"repeated-step forcing");forceVals++;
   certificate(C,q,pows[n],n,Array(k).fill(s),(-1)**(k+1));real++;
   if(n===0)for(const e of [Math.max(0,v-1),v,v+1]){
    const z=C+(2n**BigInt(e))*D*q;
    ok(z!==0n&&(v2(z)===v)===(e>v),"exact finite seed threshold");seed++;
   }
   if(s===2&&[0,7,31,64].includes(n))for(let h=1;h<=12;h++){
    const dC=diff(U,n+h,s,k)-C;let Z=0n;for(let j=0;j<k;j++)Z+=(diff(f,n+h,s,j)-diff(f,n,s,j))*Q**BigInt(k-j-1);
    ok(q*(U[n+h]-U[n])+Z===dC,"lag Pascal telescope");lagTel++;
    if(h%2===0){ok(v2(dC)===2*k+v2(fact(k+1))+v2(BigInt(h)),"mixed even signature");lagVals++}
    certificate(dC,q,pows[n]*(pows[h]-1n),n,[h,...Array(k).fill(s)],(-1)**(k+2));lagReal++;
    let a=mod(U[n],D),b=mod(U[n+h],D),v0=(a*H[n]/D)*(D/H[n]),v1=(b*H[n+h]/D)*(D/H[n+h]);
    ok(abs((b-a)-(v1-v0))*H[n]<D,"actual cofactor displacement");cofactor++;
   }
  }
 }
 for(const n of [10,31,60])for(const h of [20,40,70])for(const k of [1,4,8]){
   const l=n+h,Q=255n**BigInt(k),C=diff(U,l,2,k)-diff(U,n,2,k),red=D*Q/gcd(C,D*Q);
   for(let p=Math.max(8*(n+2*k)+1,4*l+1);p<=8*l;p++)if(p>17&&p%4===1&&!sv[p]){
    const P=BigInt(p);let eligible=true;
    for(let j=1;j<=2*k;j++)if(D/gcd(r[l+j],D)%P===0n)eligible=false;
    if(eligible){ok(red%P===0n,"fresh long-lag corrected port");ports++}
   }
 }
 const T=U.map((a,n)=>pows[n]===undefined?0n:pows[n]*XN-XD*a);
 for(let n=0;n<32;n++)for(const len of [1,2,7,16,32,64]){
   const a=T.slice(n,n+len).reduce((s,x)=>s+x,0n),f=r.slice(n+1,n+len+1).reduce((s,x)=>s+x,0n);
   ok(15n*a===XD*f+T[n+len]-T[n],"harmonic tail telescope");harmonicTail++;
 }
 return{M,denominatorBits:D.toString(2).length,forces,harmonic,largePrime,telescopes,valuations,forceVals,real,lagTel,lagVals,lagReal,cofactor,ports,harmonicTail,seed}
}
console.log(JSON.stringify(arithmeticProbe(),null,2));
