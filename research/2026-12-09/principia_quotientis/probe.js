function replay(){
 const A=(x,m)=>{if(!x)throw Error(m)};
 const mod=(a,m)=>(a%m+m)%m;
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const pow=(a,n,m)=>{let r=1n%m;a=mod(a,m);while(n){if(n&1n)r=r*a%m;a=a*a%m;n>>=1n}return r};
 const counts={prehistoryGauge:0,fibers:0,stride:0,frequency:0,rootProjector:0,sourceSteps:0,quotient:0,carry:0,entropy:0,finiteLock:0,finiteLift:0};
 for(const m of [2,3,5,7,9,16]){const hist=Array(m).fill(0);for(let x=0;x<m;x++)for(let y=0;y<m;y++)for(let z=0;z<m;z++){hist[z]++;const u=-x,v=-y;A((y-x+v-u)%m===0&&((z-y-v)%m+m)%m===z,"gauge");counts.prehistoryGauge++}A(hist.every(x=>x===m*m),"fibers");counts.fibers+=m}
 function sched(q,h){let d=q/gcd(q,h),v=0;while(d%2n===0n){d/=2n;v++}v=Math.ceil(v/4);let T=1;if(d>1n){let x=16n%d;while(x!==1n){x=x*16n%d;T++;A(BigInt(T)<=d,"order")}}return [v,T]}
 for(const q of [1n,2n,3n,5n,7n,9n,16n,25n,32n,97n,255n])for(const h of [-5n,1n,2n,16n]){
  const [v,T]=sched(q,h);A(mod(h*16n**BigInt(v)*(16n**BigInt(T)-1n),q)===0n,"stride");counts.stride++;
  const f=Array.from({length:4},(_,j)=>h*16n**BigInt(v+j*T));
  for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j){A((f[i]-f[j])%q===0n&&f[i]!==f[j],"frequency");counts.frequency++}
  for(let n=0;n<6;n++){const a=h*pow(16n,BigInt(n),q);const hist=new Map();for(let k=0n;k<q;k++){const z=mod(a*k,q);hist.set(z,(hist.get(z)||0)+1)}const d=gcd(a,q);A(BigInt(hist.size)===q/d&&[...hist.values()].every(x=>BigInt(x)===d),"root subgroup");counts.rootProjector++}
 }
 const rows=[{a:0n,D:1n}];let a=0n,D=1n;
 const lanes=[[1,60],[4,-30],[5,-15],[6,-15]];
 for(let n=1;n<=257;n++){
  let d=1n;for(const [j] of lanes)d=lcm(d,BigInt(8*n-8+j));let c=0n;for(const [j,w] of lanes)c+=BigInt(w)*(d/BigInt(8*n-8+j));const g=gcd(c,d);c/=g;d/=g;
  const next=lcm(D,d);a=16n*a*(next/D)+c*(next/d);D=next;rows.push({a,D});counts.sourceSteps++;
 }
 const H=xs=>{const n=xs.reduce((a,b)=>a+b,0);return xs.reduce((s,x)=>x?s-x/n*Math.log(x/n):s,0)};
 const angle=(n,d)=>2*Math.PI*Number((mod(n,d)<<52n)/d)/2**52;
 const out=[];
 for(const B of [16,32,64,127,128]){
  const N=2*B,M=256n;
  for(const q of [3n,7n,16n,25n]){
   let ha=Array(256).fill(0),hb=Array(256).fill(0),hs=Array(Number(q)).fill(0);
   for(let n=B+1;n<=N;n++){
    const {a,D}=rows[n],r=mod(a,D),k=pow(16n,BigInt(n),q),z=r*q+k*D,den=D*q;
    A(mod(q*z-q*r*q,den)===0n,"quotient");counts.quotient++;
    const x=M*r/D,y=M*k/q,c=((M*r)%D*q+(M*k)%q*D)/den;
    const zword=M*mod(z,den)/den;
    A((c===0n||c===1n)&&zword===mod(x+y+c,M),"carry");counts.carry++;
    ha[Number(x)]++;hb[Number(zword)]++;hs[Number(k)]++;
   }
   const diff=Math.abs(H(ha)-H(hb)),lim=H(hs)+Math.log(2);A(diff<=lim+1e-10,"entropy");counts.entropy++;
   const [v,T]=sched(q,1n),R=4,m=1009n,alpha=317n;let re=0,im=0;
   for(let n=B+1;n<=N;n++){const t=angle(alpha*pow(16n,BigInt(n),m),m);re+=Math.cos(t)/B;im+=Math.sin(t)/B}
   let e=0;
   for(let i=0;i<R;i++)for(let j=0;j<R;j++)if(i!==j){const k=(16n**BigInt(v+i*T)-16n**BigInt(v+j*T))/q;let x=0,y=0;for(let n=B+1;n<=N;n++){const t=angle(q*k*alpha*pow(16n,BigInt(n),m),m);x+=Math.cos(t)/B;y+=Math.sin(t)/B}e+=Math.hypot(x,y)/(R*R)}
   const bound=(2*v+(R-1)*T)/B+Math.sqrt(1/R+e);A(Math.hypot(re,im)<=bound+1e-10,"lift");counts.finiteLift++;
   out.push({B,q:Number(q),period:T,entropyDifference:diff,entropyBound:lim,toyLiftBound:bound});
  }
  // Exact shell-dependent rational lock. Use common native denominators;
  // avoid computing a huge reduced fraction for each clock.
  const terminal=rows[N];
  for(let n=B+1;n<=N;n++){const r=rows[n],p=16n**BigInt(N-n),num=r.a*(terminal.D/r.D)*p-terminal.a,den=p*terminal.D;A(num<=0n&&-num*BigInt(B*B)<=15n*den,"lock");counts.finiteLock++}
 }
 return {counts,rows:out,scope:"Exact modular, source, carry and lock assertions. Entropy and toy Weyl inequalities use floating diagnostics, not certificates of the asymptotic claims."}
}
console.log(JSON.stringify(replay(),null,2));
