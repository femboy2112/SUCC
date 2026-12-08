function smallLattice(){
 const abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m,ck=(x,s)=>{if(!x)throw Error(s)},gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a},lcm=(a,b)=>a/gcd(a,b)*b;
 const odd=x=>{while(x%2n===0n)x/=2n;return x};
 function inv(x,m){if(m===1n)return 0n;let a=mod(x,m),b=m,s=1n,t=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[s,t]=[t,s-q*t]}ck(a===1n,"inverse");return mod(s,m)}
 const P=[8n,0n,0n,-4n,-2n,-2n,0n,0n],Q=[0n,8n,4n,4n,0n,0n,-1n,0n],Z=P.map((x,i)=>2n*(x-Q[i]));
 const limit=80,d=16;
 let D=1n;for(let i=1;i<=8*limit;i+=2)D=lcm(D,BigInt(i));
 const half=inv(2n,D),iv=[1n];for(let i=1;i<16;i++)iv.push(iv[i-1]*half%D);
 function force(w,n){let z=0n;for(let j=0;j<8;j++)if(w[j]){const den=2n*BigInt(8*(n-1)+j+1),o=odd(den);let k=0,q=den/o;while(q>1n){q/=2n;k++}z+=w[j]*(D/o)*iv[k]}return mod(z,D)}
 const U=[[0n],[0n],[0n]],LP=[1n],LQ=[1n],G=[1n],L=[1n];let checks=0,updateChecks=0,anchorPrev=0n,kPrev=0n;const rows=[];
 for(let n=1;n<=limit;n++){
  let p=LP[n-1],q=LQ[n-1],g=G[n-1],l=L[n-1];
  for(let j=1;j<=8;j++){let x=BigInt(8*(n-1)+j);if(P[j-1])p=lcm(p,odd(x));if(Q[j-1])q=lcm(q,odd(x));if(j%2)l=lcm(l,x)}
  for(let j=4*n-3;j<=4*n-1;j+=2)g=lcm(g,BigInt(j));
  LP.push(p);LQ.push(q);G.push(g);L.push(l);ck(gcd(p,q)===g&&lcm(p,q)===l,"lattice");
  const f=[P,Q,Z].map(w=>force(w,n));for(let k=0;k<3;k++)U[k].push(mod(16n*U[k][n-1]+f[k],D));
  ck(mod(2n*(U[0][n]-U[1][n]),D)===U[2][n],"bridge");
  ck(U[0][n]%(D/p)===0n&&U[1][n]%(D/q)===0n,"envelope");
  const a=p/g,b=q/g,bridge=mod(U[0][n]-U[1][n],D)/(D/l),i=mod(bridge*inv(b,a),a),anchor=i*(D/p);
  ck(anchor<D/g&&(U[0][n]-anchor)%(D/g)===0n&&U[0][n]>=anchor,"affine fiber");
  const k=(U[0][n]-anchor)/(D/g),c=mod(16n*anchorPrev+f[0]-anchor,D);
  ck(c%(D/g)===0n&&k===mod(16n*(g/G[n-1])*kPrev+c/(D/g),g),"quotient recurrence");
  anchorPrev=anchor;kPrev=k;checks++;updateChecks++;
  if([16,32,64,80].includes(n)){let dp=D/gcd(U[0][n],D),dq=D/gcd(U[1][n],D);rows.push({n,envelopeBits:[p,q,g,l].map(x=>x.toString(2).length),reducedBits:[dp,dq,gcd(dp,dq),lcm(dp,dq)].map(x=>x.toString(2).length),coordinateBits:k.toString(2).length})}
 }
 const gauges=[];let gaugeChecks=0;
 for(const n of [32,64,80]){
  const A=LP[n]/G[n],C=LQ[n]/G[n],a=C,z=U[2][n];ck(z>0n&&2n*z<D,"null unwrapped range");
  let k=(a*(2n+BigInt(n)**3n)+A-1n)/A,b,tries=0;
  do{b=A*k-2n*a;k++;tries++;ck(tries<10000,"search limit")}while(gcd(b,L[n])!==1n||gcd(b,z)!==1n);
  ck(gcd(a,b)===1n&&a*BigInt(n)**3n<=b&&(b+2n*a)%A===0n,"gauge condition");
  for(let j=0;j<=n;j++){
   const numerator=b*U[0][j]+a*U[2][j];ck(numerator%(D/G[n])===0n,"suppressed denominator");
   if(j===n){const wden=b*D/gcd(numerator,b*D);ck(wden%b===0n,"new denominator survives");gauges.push({n,tries,lambda:[String(a),String(b)],exclusiveBits:[A,C].map(x=>x.toString(2).length),newDenominatorBits:wden.toString(2).length})}
   gaugeChecks++;
  }
 }
 return {limit,checks,updateChecks,gaugeChecks,rows,gauges};
}
console.log(JSON.stringify(smallLattice(),null,2));
