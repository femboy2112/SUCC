// Run: node controls.js
function controls(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function v2(x){x=abs(x);ok(x>0n,"nonzero");let a=0;while(x%2n===0n){x/=2n;a++}return a}
 function fact(k){let a=1n;for(let j=1;j<=k;j++)a*=BigInt(j);return a}
 const lcm=(a,b)=>a/gcd(a,b), // replaced below
       pows=Array.from({length:220},(_,i)=>16n**BigInt(i));
 const M=192,sv=new Uint8Array(8*(M+1)+1);let D=1n;
 for(let p=3;p<sv.length;p+=2)if(!sv[p]){for(let j=p*p;j<sv.length;j+=2*p)sv[j]=1;let q=p;while(q*p<sv.length)q*=p;D*=BigInt(q)}
 let U=[0n],f=[0n],H=[1n];for(let n=1;n<=M+1;n++){
  const t=BigInt(n),r=(8n*(D/(8n*t-7n))-D/(2n*t-1n)-2n*(D/(8n*t-3n))-D/(4n*t-1n))/2n;
  f.push(r);U.push(16n*U.at(-1)+r);
  let a=2n*t-1n;H.push((H.at(-1)*a/gcd(H.at(-1),a))*3n/gcd(H.at(-1)*a/gcd(H.at(-1),a),3n));
 }
 const den=15n*D*pows[M],lo=15n*U[M],hi=lo+f[M+1];
 function diff(a,n,s,k){let z=0n,c=1n;for(let i=0;i<=k;i++){z+=((k-i)%2?-c:c)*a[n+i*s];if(i<k)c=c*BigInt(k-i)/BigInt(i+1)}return z}
 let seedChecks=0,reflections=0,carryChecks=0,tubeChecks=0,clusterChecks=0,sourceClusters=0;
 const locks=[];
 for(const B of [31,67]){
   const order=8,R=2*order-1+v2(fact(order))+1,W=2n**BigInt(R);
   const q=pows[2*B+16]+1n,N=W*((2n*lo*q+den*W)/(2n*den*W)),S=-N;
   ok(v2(S)>=R,"binary seed depth");
   const err=abs(S*den+lo*q)+q*(hi-lo),ed=den*q;
   ok(err*pows[2*B]*65536n<ed,"small completed phase all shell");
   let prior=null;
   for(let n=B;n<2*B;n++){
     for(let k=1;k<=order;k++){
       const z=diff(U,n,2,k)*q+pows[n]*S*D*255n**BigInt(k);
       ok(v2(z)===2*k-1+v2(fact(k)),"late finite signature");seedChecks++;
     }
     // exact reflection for a rational endpoint substitute, not claiming it is pi.
     const V=U[n]*den*q/D+pows[n]*S*den;
     const T=pows[n]*lo*q-U[n]*den*q/D;
     const reflected=-V-2n*T;
     if(prior!==null){ok(reflected===16n*prior+f[n]*den*q/D,"affine reflection successor");reflections++}
     prior=reflected;
     const Z=pows[n]*(S*den+lo*q);ok(abs(Z)<=err*pows[n],"locked endpoint enclosure");seedChecks++;
     const raw=mod(V,den*q),h=H[n],v=(h*raw/(den*q))*(den*q/h); // H divides D, hence den*q
     ok(v<=raw&&(raw-v)*h<den*q,"changed seed cofactor rounding");carryChecks++;
   }
   // actual vs locked-shadow completed phases: for all ordered distinct pairs, cofactor gap tracks T_n-T_l
   // compare at rational lower endpoint; charge the certified x uncertainty, seed phase and two cofactor offsets.
   for(let n=B;n<2*B;n++)for(let l=n+1;l<2*B;l++){
     const t0=pows[n]*lo-U[n]*den/D,t1=pows[l]*lo-U[l]*den/D;
     const R0=mod(U[n]*q+pows[n]*S*D,D*q),R1=mod(U[l]*q+pows[l]*S*D,D*q);
     const v0=R0*H[n]/(D*q)*(D*q/H[n]),v1=R1*H[l]/(D*q)*(D*q/H[l]);
     let a=mod((v1-v0)*(den/D)-(t0-t1)*q,den*q);a=a<den*q-a?a:den*q-a;
     ok(a*H[n]<=(err*(pows[l]-pows[n]))*H[n]+den*q,"near-lock tube budget");tubeChecks++;
   }
   locks.push({B,order,seedV2:v2(S)-v2(q),denBits:(q/gcd(S,q)).toString(2).length,phaseUpperBound:"1/65536"});
 }
 function inspect(A,Q,rn,rd,kind){
   const N=A.length,d=(a,b)=>{let z=mod(a-b,Q);return z<Q-z?z:Q-z};
   let best=[],c=A[0],edges=0;
   for(let n=0;n<N;n++){let hits=[];for(let l=0;l<N;l++)if(d(A[n],A[l])*rd<=rn*Q){hits.push(l);edges++}
     if(hits.length>best.length){best=hits;c=A[n]}
   }
   ok(best.length*N>=edges,"cluster averaging");clusterChecks++;
   if(best.length<2)return{kind,N,hits:best.length,edges,applicable:false};
   let s=N;for(let k=1;k<best.length;k++)s=Math.min(s,best[k]-best[k-1]);
   ok(s*(best.length-1)<=N-1,"pigeonhole lag");clusterChecks++;
   const S=16n**BigInt(s)-1n,p=(2n*c*S+Q)/(2n*Q);
   ok(d(c*S,p*Q)*rd<=(S+2n)*rn*Q,"alias center bound");clusterChecks++;
   for(let j of best){
    let z=mod(A[j]*S-p*Q,Q*S);z=z<Q*S-z?z:Q*S-z;
    ok(z*rd<=(2n*S+2n)*rn*Q,"bounded periodic alias");clusterChecks++;
   }
   return{kind,N,hits:best.length,edges,gap:s,alias:`${p/gcd(p,S)}/${S/gcd(p,S)}`,applicable:true}
 }
 const rows=[];
 for(const [p,q,N,rn,rd] of [[1n,7n,80,1n,4096n],[1n,15n,64,1n,4096n],[0n,1n,40,1n,65536n],[1n,65537n,80,1n,256n],[1789n,1000003n,120,1n,64n]]){
  let A=[],x=p;for(let n=0;n<N;n++){A.push(x);x=mod(16n*x,q)}
  rows.push(inspect(A,q,rn,rd,"synthetic completed"));
 }
 for(const B of [31,67]){
   // rational lower enclosure has the exact radix successor; interval uncertainty is paid for true phase.
   let A=Array.from({length:B},(_,i)=>mod(pows[B+i]*lo,den));
   let row=inspect(A,den,1n,BigInt(B*B),"certified endpoint lower enclosure");
   ok((hi-lo)*pows[2*B]*BigInt(B*B)<den,"endpoint uncertainty < radius");sourceClusters++;rows.push(row)
 }
 return{seedChecks,reflections,carryChecks,tubeChecks,clusterChecks,sourceClusters,locks,rows}
}
console.log(JSON.stringify(controls(),null,2));
