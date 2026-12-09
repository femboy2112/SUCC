// node band_probe.js
console.log(JSON.stringify((function bandProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},b=16n,abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m,gcd=(x,y)=>{x=abs(x);y=abs(y);while(y)[x,y]=[y,x%y];return x},lcm=(x,y)=>x/gcd(x,y)*y;
 const q=(a,d=1n)=>{if(d<0n){a=-a;d=-d}let g=gcd(a,d);return[a/g,d/g]},add=(x,y)=>q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),mul=(x,y)=>q(x[0]*y[0],x[1]*y[1]),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],le=(x,y)=>x[0]*y[1]<=y[0]*x[1],sub=(x,y)=>add(x,[-y[0],y[1]]);
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),t=0n,u=1n;while(s){let k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}ok(r===1n,"unit");return mod(t,m)}
 const dec=(r)=>{let [a,d]=r;let scale=10n**12n;return (a*scale/d).toString().padStart(1,"0")}; // integer in units of 1e-12, not a numerical certificate
 const counts={sourceSteps:0,crtVertices:0,kernelPairs:0,causalEnergyChecks:0,causalOraclePairs:0,periodicRecurrenceChecks:0,periodicCompositionChecks:0,periodicDissipationChecks:0,periodicOraclePairs:0,dcRetentions:0,highpassFalsePasses:0};
 const Bs=[16,32,64,128,256],terms=[[1,60],[4,-30],[5,-15],[6,-15]],states=[{a:0n,D:1n}];let a=0n,D=1n;
 for(let n=1;n<=2*Bs.at(-1)+1;n++){let d=1n;for(const[j]of terms)d=lcm(d,BigInt(8*n-8+j));let c=0n;for(const[j,w]of terms)c+=BigInt(w)*(d/BigInt(8*n-8+j));let g=gcd(c,d);c/=g;d/=g;const nd=lcm(D,d);a=b*a*(nd/D)+c*(nd/d);D=nd;states.push({a,D});counts.sourceSteps++}
 function num(x,D){x=mod(x,D);return 6n*x*x-6n*D*x+D*D}
 function grams(X,D){let B=X.length,G=Array.from({length:B},()=>Array(B).fill(0n));for(let i=0;i<B;i++)for(let j=0;j<=i;j++){G[i][j]=G[j][i]=num(X[i]-X[j],D);counts.kernelPairs++}return G}
 function causal(G,D,H,oracle){let B=G.length,M=BigInt(H),r=M-1n,p=Array.from({length:B},(_,d)=>r**BigInt(d)*M**BigInt(B-1-d)),sum=0n;
  for(let i=0;i<B;i++)for(let j=0;j<=i;j++)sum+=BigInt(i===j?1:2)*p[i-j]*G[i][j];
  const v=q(sum,6n*D*D*BigInt(B)*(2n*M-1n)*M**BigInt(B-1));ok(le(q(0n),v)&&le(v,q(1n,6n)),"causal Green range");counts.causalEnergyChecks++;
  if(oracle){let energy=0n,last=0n;
   for(let n=0;n<B;n++){let s=0n;for(let i=0;i<=n;i++)for(let j=0;j<=n;j++){s+=p[n-i]*p[n-j]*G[i][j];counts.causalOraclePairs++}energy+=s;if(n===B-1)last=s}
   let den=6n*D*D*BigInt(B)*M**BigInt(2*B),direct=q(energy*(2n*M-1n)+last*r*r,den*(2n*M-1n));ok(eq(v,direct),"finite convolution plus IIR tail");}
  return v;
 }
 function periodicWeights(B,H){const M=BigInt(H),r=M-1n,den=M**BigInt(B)-r**BigInt(B),w=Array.from({length:B},(_,j)=>r**BigInt(j)*M**BigInt(B-1-j));
  ok(w.reduce((a,b)=>a+b,0n)===den,"weight mass");counts.dcRetentions++;
  for(let j=0;j<B;j++){ok(M*w[j]-r*w[(j+B-1)%B]===(j===0?den:0n),"cyclic recurrence");counts.periodicRecurrenceChecks++}
  return {den,w,H:M};
 }
 function periodicEnergy(G,D,K,oracle){let B=G.length,{w,den}=K,corr=Array(B).fill(0n),auto=Array(B).fill(0n);
  for(let d=0;d<B;d++)for(let j=0;j<B;j++){corr[d]+=G[j][(j+d)%B];auto[d]+=w[j]*w[(j+d)%B]}
  let s=corr.reduce((a,v,i)=>a+v*auto[i],0n),r=q(s,6n*D*D*BigInt(B)*den*den);
  if(oracle){let n=0n;for(let t=0;t<B;t++)for(let i=0;i<B;i++)for(let j=0;j<B;j++){n+=w[i]*w[j]*G[(t-i+B)%B][(t-j+B)%B];counts.periodicOraclePairs++}ok(eq(r,q(n,6n*D*D*BigInt(B)*den*den)),"cyclic direct convolution")}
  return r;
 }
 let out=[];
 for(const B of Bs){const N=2*B+1,T=states[N],g=gcd(T.a,T.D),A=T.a/g,q0=T.D/g;let Q=1n,E=q0;for(let p of [3n,5n])while(E%p===0n){E/=p;Q*=p}let c=mod(A*inv(E,Q),Q),u=mod(A*inv(Q,E),E),z=(A-c*E-u*Q)/q0,S=b**BigInt(B),M=q0*S,w=mod(z+c*inv(Q,S),S),wl=mod(c*inv(Q,S),S);
  let raw=[],group=[],lock=[],p=c,v=1n;
  for(let t=1;t<=B;t++){v*=b;p=p*inv(b,Q)%Q;let x=mod((z*Q+c)*(S/v),Q*S),y=mod(c*(S/v),Q*S);
    ok(mod(p*S+(w%v)*Q*(S/v),Q*S)===x&&mod(p*S+(wl%v)*Q*(S/v),Q*S)===y,"grouped terminal vertices");counts.crtVertices++;
    raw.push(mod(A*(S/v),M));group.push(x*E);lock.push(y*E);}
  // Reverse t to chronological order. Circular tests are explicit wrapped fixtures, not actual periodicity claims.
  for(const [name,X] of [["raw",raw.reverse()],["grouped",group.reverse()],["lock",lock.reverse()],["constant",Array(B).fill(0n)]]){
   const G=grams(X,M),J=q(G.flat().reduce((s,x)=>s+x,0n),6n*M*M*BigInt(B*B));let H=Math.floor(Math.sqrt(B));
   const Ecausal=causal(G,M,H,B<=32),K1=periodicWeights(B,Math.max(2,Math.floor(H/2))),K2=periodicWeights(B,H),E1=periodicEnergy(G,M,K1,B<=16),E2=periodicEnergy(G,M,K2,B<=16);
   // K2 = K1 * (H1/H2 delta0 + (1-H1/H2) shift K2).
   let rw=K2.w.map((x,j)=>(K2.H-K1.H)*K2.w[(j+B-1)%B]+(j===0?K1.H*K2.den:0n)),rd=K2.H*K2.den;
   ok(rw.reduce((a,c)=>a+c,0n)===rd,"renormalization mass");
   for(let d=0;d<B;d++){let t=0n;for(let j=0;j<B;j++)t+=K1.w[j]*rw[(d-j+B)%B];ok(t*K2.den===K2.w[d]*K1.den*rd,"positive scale composition");counts.periodicCompositionChecks++}
   ok(le(J,E2)&&le(E2,E1),"stationary energy contraction with conserved mean");counts.periodicDissipationChecks++;
   if(name==="constant"){ok(eq(E2,q(1n,6n)),"stationary constant passes DC unchanged");let hp=q(G[0][0]+G[B-1][B-1],6n*M*M*BigInt(B));ok(eq(hp,q(1n,3n*BigInt(B))),"highpass kills constant except edges");counts.highpassFalsePasses++}
   out.push({B,H,name,globalGreenE12:dec(J),causalBandE12:dec(Ecausal),periodicShortE12:dec(E1),periodicLongE12:dec(E2)});
  }
 }
 return {counts,rows:out,notes:"All assertions exact integer/rational. E12 values are truncated energy times 10^12; raw=literal rational terminal approximation, grouped=authenticated CRT projection, lock=changed seed control. Circular steady state is a finite wrapped fixture, not actual periodicity."};
})(),null,2));
