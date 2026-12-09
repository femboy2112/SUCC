// Run node packet_probe.js
console.log(JSON.stringify((function packetProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},b=16n,abs=x=>x<0n?-x:x,gcd=(x,y)=>{x=abs(x);y=abs(y);while(y)[x,y]=[y,x%y];return x},mod=(x,m)=>(x%m+m)%m;
 const q=(a,d=1n)=>{if(d<0n){a=-a;d=-d}let g=gcd(a,d);return [a/g,d/g]},add=(x,y)=>q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),neg=x=>[-x[0],x[1]],mul=(x,y)=>q(x[0]*y[0],x[1]*y[1]),sub=(x,y)=>add(x,neg(y)),floor=(a,d)=>{let r=a/d;return a%d<0n?r-1n:r},ceil=(a,d)=>-floor(-a,d),floorq=x=>floor(...x),frac=x=>q(mod(x[0],x[1]),x[1]),bp=n=>n>=0?q(b**BigInt(n)):q(1n,b**BigInt(-n));
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),t=0n,u=1n;while(s){const k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}ok(r===1n,"unit");return mod(t,m)}
 const res=(x,m)=>mod(x[0]*inv(x[1],m),m);
 function g(n,sg){let x=BigInt(n),terms=sg===1?[[60n,7n,1n],[-30n,4n,1n],[-15n,3n,1n],[-15n,2n,1n]]:[[-60n,6n,1n],[-30n,5n,1n],[-30n,4n,1n],[15n,1n,2n]];return terms.reduce((s,[c,d,k])=>add(s,q(c,k*(8n*x-d))),q(0n))}
 const counts={sourceTransitions:0,negativeTransitions:0,realPacketChecks:0,dyadicPacketChecks:0,endpointPrecisionChecks:0,diamondReconstructions:0,jointPacketFixtures:0,exactDigitCertificates:0,sourceAbstentions:0,syntheticSeam:0,completedDigitHoldouts:0,carryWordChecks:0,carrySubblocks:0,exactPhaseErrors:0};
 const R={},G={};for(let sg of [1,-1]){let v=new Map([[0,q(0n)]]),gg=new Map();for(let n=-16;n<=129;n++)gg.set(n,g(n,sg));G[sg]=gg;
  for(let n=1;n<=129;n++){v.set(n,add(mul(q(b),v.get(n-1)),gg.get(n)));ok(v.get(n)[1]%2n===1n,"forward integral");counts.sourceTransitions++}
  for(let n=0;n>-16;n--){v.set(n-1,mul(q(1n,b),sub(v.get(n),gg.get(n))));ok(v.get(n-1)[1]%2n===1n,"backward integral");counts.negativeTransitions++}R[sg]=v}
 function packet(M,L,kR,k2,sg){
  const v=R[sg],gg=G[sg],endpoint=v.get(M),S=b**BigInt(L),U=1n<<BigInt(kR),K=1n<<BigInt(k2),d0=M-L;
  const code=floor(mod(endpoint[0],endpoint[1]*S)*U,endpoint[1]);ok(code>=0n&&code<S*U,"real packet range");
  let source=0n;for(let j=d0+1;j<=M;j++)source=mod(b*source+res(gg.get(j),K*S),K*S);
  let lift=mod(res(endpoint,K*S)-source,K*S);ok(lift%S===0n,"authenticated low endpoint bits");let a=lift/S;
  ok(a===res(v.get(d0),K),"oldest compressed dyadic record");counts.endpointPrecisionChecks++;
  let x=q(code,U),dyadic=[a],real=new Map([[M,x]]);for(let n=M;n>d0;n--){x=mul(q(1n,b),sub(x,gg.get(n)));real.set(n-1,x)}
  for(let n=d0+1;n<=M;n++){a=mod(b*a+res(gg.get(n),K),K);dyadic.push(a)}
  for(let n=d0;n<=M;n++){let j=M-n,err=frac(sub(v.get(n),real.get(n)));ok(err[0]*(U*b**BigInt(j))<err[1],"real backward interval");counts.realPacketChecks++;ok(dyadic[n-d0]===res(v.get(n),K),"dyadic forward replay");counts.dyadicPacketChecks++}
  return {real,dyadic,K,U,start:d0}
 }
 for(const [M,L] of [[4,12],[32,16],[64,32]])for(const [kR,k2] of [[4,5],[11,17]]){
  const p=packet(M,L,kR,k2,1),m=packet(M,L,kR,k2,-1);
  for(let delay of [Math.floor(L/3),Math.floor(L/2),Math.floor(2*L/3)]){let c=M-delay,T=Math.min(4,delay,L-delay);
   for(let t=-T;t<=T;t++)for(let x=-T+Math.abs(t);x<=T-Math.abs(t);x++){let j=c+t+x,k=c+t-x;ok(p.dyadic[j-p.start]===res(R[1].get(j),p.K)&&m.dyadic[k-m.start]===res(R[-1].get(k),m.K),"actual follower screen");counts.diamondReconstructions++}
  }
 }
 for(let L of [0,1,2])for(let kR of [1,2])for(let k2 of [1,3]){
  const S=b**BigInt(L),U=1n<<BigInt(kR),K=1n<<BigInt(k2),D=3n*K*S*U+1n,C=q(5n,7n);
  for(let I=0n;I<S*U;I+=I===0n?1n:(S*U>128n?17n:1n))for(let r=0n;r<K;r++){
   let lo=mul(q(1n,S),sub(q(I,U),C)),hi=mul(q(1n,S),sub(q(I+1n,U),C)),v=ceil(lo[0]*D,lo[1]),a=v+mod(r*D-v,K);
   ok(a*hi[1]<hi[0]*D,"nonempty joint cell");const x=q(a,D),end=add(mul(q(S),x),C);ok(res(x,K)===r&&floor(mod(end[0],end[1]*S)*U,end[1])===I,"independent record attained");counts.jointPacketFixtures++;
  }
 }
 const tail=M=>q(15n,BigInt(8*M+1)*BigInt(8*M+2));
 function bound(M,C){return [mul(bp(C-M),R[1].get(M)),mul(bp(C-M),add(R[1].get(M),tail(M)))]}
 for(let M of [16,32,64])for(let C of [M,M-1,M-8,Math.floor(M/2),1]){
  const [lo,hi]=bound(M,C),a=floorq(lo),d=floorq(hi);
  if(a!==d){counts.sourceAbstentions++;continue}
  counts.exactDigitCertificates++;const [lo2,hi2]=bound(129,C);ok(floorq(lo2)===a&&floorq(hi2)===a,"completed digit holdout");counts.completedDigitHoldouts++;
 }
 ok(floor(999n,1000n)!==floor(1001n,1000n),"carry seam negative control");counts.syntheticSeam++;
 for(let B of [16,32,64]){
  const N=2*B+1,[a,d]=R[1].get(N);let Q=1n,E=d;for(let p of [3n,5n])while(E%p===0n){Q*=p;E/=p}
  let c=mod(a*inv(E,Q),Q),u=mod(a*inv(Q,E),E),z=(a-c*E-u*Q)/d,S=b**BigInt(B),z2=floorq(sub(R[1].get(N),q(c,Q))),w=mod(z+c*inv(Q,S),S);
  ok(z===z2,"integer screen from primary subtraction");counts.carryWordChecks++;
  let s=q(0n);for(let t=1;t<=B;t++){
   let bT=b**BigInt(t),P=mod(c*inv(bT,Q),Q),F=w%bT;
   ok(mod(P*bT+F*Q-z*Q-c,Q*bT)===0n,"signed screen reconstruction");counts.carryWordChecks++;
   for(let L of [1,2,4,8,16].filter(x=>x<=t)){let S0=b**BigInt(L);ok(F/(bT/S0)===(w/(bT/S0))%S0,"follower complement subblock");counts.carrySubblocks++}
   s=mul(q(1n,b),add(s,G[1].get(N-t+1)));let delta=sub(mul(bp(-t),R[1].get(N)),R[1].get(N-t));ok(delta[0]===s[0]&&delta[1]===s[1],"retarded correction");counts.exactPhaseErrors++;
  }
 }
 return {counts,notes:"Reduced exact rational actual plus/companion rail packets, finite observer diamonds, joint-record broad rational witnesses and completed-digit interval checks; no asymptotic inference."};
})(),null,2));
