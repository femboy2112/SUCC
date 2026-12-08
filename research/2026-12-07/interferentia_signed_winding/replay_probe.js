// Run: node replay_probe.js. Exact common-denominator integer replay and conditional bin search.
function replayProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 function pow(a,n,m){let z=1n;while(n>0n){if(n&1n)z=z*a%m;a=a*a%m;n>>=1n}return z}
 const P=[4n,0n,0n,-2n,-1n,-1n,0n],Z=[8n,-8n,-4n,-8n,-2n,-2n,1n],d=16,b=16n,end=1066;
 let L=1n;for(let i=1n;i<=8n*BigInt(end);i++)L=L/gcd(L,i)*i;
 const FP=[0n],FZ=[0n],U=[0n],V=[0n];
 for(let n=1;n<=end;n++){let p=0n,z=0n;for(let i=0;i<7;i++){let a=L/BigInt(8*(n-1)+i+1);p+=P[i]*a;z+=Z[i]*a}FP.push(p);FZ.push(z);U.push(mod(b*U.at(-1)+p,L));V.push(b*V.at(-1)+z)}
 const DD=(a,n)=>a[n+d]-a[n],K=(f,n,k)=>{let a=0n;for(let i=1;i<=k;i++)a=b*a+f[n+d+i]-f[n+i];return a};
 const rows=[],banks={};let states=0,marker=0,range=0,monotone=0,chronological=0,delayed=0,replay=0,mutations=0,pairs=0,crossings=0;
 for(const B of [67,257,521]){
  let k=0,Q=1n;while(Q*65536n<=BigInt(B)**2n){Q*=65536n;k+=4}
  const BB=BigInt(B),ns=Array.from({length:B},(_,i)=>B+i).filter(n=>n%4===0),xs=[],den=BigInt(d)*L,G=BigInt(d)*Q,M=L*G;
  const charts=[1,7].map(j=>({j,J:BigInt(j)*BB*BB,S:[0n]}));
  for(const c of charts)for(let n=1;n<=2*B+d+k;n++){
   let s=0n;for(let i=0;i<7;i++)s+=(G*P[i]+c.J*Z[i])*(L/BigInt(8*(n-1)+i+1));
   c.S.push(mod(b*c.S.at(-1)+s,M));
   ok(c.S.at(-1)===mod(G*U[n]+c.J*V[n],M),"independent gauge recurrence");states++;
  }
  let badSign=0;
  for(const n of ns){
   const dp=DD(U,n),dz=DD(V,n),pp=DD(U,n+k),zz=DD(V,n+k),kp=K(FP,n,k),kz=K(FZ,n,k);
   ok(dz<0n,"signed marker");marker++;ok(abs(dz)*8n*BigInt(n)**2n<=BigInt(d)*L,"null range");range++;
   xs.push(BB*BB*dz);
   ok(mod(Q*dp+kp-pp,L)===0n&&Q*dz+kz===zz,"causal propagation");chronological+=2;
   ok(kp<=0n&&abs(kp)*BB**3n<=BigInt(d)*Q*L,"P delay bound");delayed++;
   for(const c of charts){
    const H=mod(Q*DD(c.S,n),M),re=G*kp+c.J*kz,correct=mod(DD(c.S,n+k),M);
    ok(H===mod(Q*G*dp+Q*c.J*dz,M),"marker split");replay++;
    ok(mod(H+re,M)===correct,"exact delayed replay");replay++;
    if(mod(H-re,M)!==correct){mutations++;badSign++}
   }
  }
  for(let i=1;i<xs.length;i++){
   const z=xs[i]-xs[i-1],step=BigInt(ns[i]-ns[i-1]);
   ok(z*512n*BB>=step*den&&z*4n*BB<=step*den,"signed monotone marker");monotone++;
  }
  if(B<=257)for(const h of [1,2,7,31])for(const s of [3,5,7,9]){
   const t=1n<<BigInt(s);
   for(let i=0;i<xs.length;i++){let count=0;for(let j=0;j<xs.length;j++){let r=mod(BigInt(h)*(xs[j]-xs[i]),den);if(r>den-r)r=den-r;if(r*t<=den)count++;pairs++}ok(BigInt(count)*t<=BigInt(4*(h+1))*t+4096n*BB,"near resonance count");crossings++}
  }
  banks[B]={ns,xs,k,Q,den,G,M};rows.push({B,delay:k,Q:String(Q),starts:ns.length,firstMarkerApprox:Number(xs[0]*1000000n/den)/1e6,lastMarkerApprox:Number(xs.at(-1)*1000000n/den)/1e6,wrongSignWitnesses:badSign});
 }
 ok(mutations>0&&rows[0].wrongSignWitnesses===0,"sign negative control");
 const bin=(a,D,q)=>Number(BigInt(q)*mod(a,D)/D),inc=(m,k)=>m.set(k,(m.get(k)||0)+1);
 function entropy(m,N){let s=0;for(const c of m.values()){const p=c/N;s-=p*Math.log2(p)}return s}
 let visits=0,searches=0,binCarries=0,entropyChecks=0,selectedChecks=0,unpaidBinCases=0;const searchRows=[];
 for(const B of [257,521]){
  const {ns,xs,k,Q,den,G,M}=banks[B],BB=BigInt(B),N=ns.length;
  let pp=1n;while(pp*5n<=8n*BB)pp*=5n;const tap=pp%8n===1n?4n:-1n,birth=(pp+7n)/8n;
  const atom=ns.map(n=>mod(tap*(b**BigInt(d)-1n)*pow(b,BigInt(n+k)-birth,pp),pp));
  const rp=ns.map(n=>DD(U,n+k)),pre=ns.map(n=>DD(U,n)),kp=ns.map(n=>K(FP,n,k)),kz=ns.map(n=>K(FZ,n,k));
  for(const q of [4,16]){
   const C=rp.map(x=>bin(x,L,q)),A=atom.map(x=>bin(x,pp,q)),words=Array.from({length:64},(_,i)=>xs.map(x=>bin(BigInt(i+1)*x,den,q)));
   for(const Lg of [16,64])for(const mode of ["coarse","atom"]){
    const keys=ns.map((n,i)=>mode==="coarse"?`${C[i]}`:`${n%36}/${A[i]}/${C[i]}`),freq=new Map();for(const key of keys)inc(freq,key);
    let best=1,score=Infinity;
    for(let j=1;j<=Lg;j++){const hist=new Map();for(let i=0;i<N;i++){inc(hist,keys[i]+"/"+words[j-1][i]);visits++}let sum=0;for(const [key,c] of freq)for(let a=0;a<q;a++)sum+=Math.abs(q*(hist.get(key+"/"+a)||0)-c);if(sum<score){score=sum;best=j}}
    searches++;
    const J=BigInt(best)*BB*BB,Hm=new Map(),Cm=new Map(),HmCm=new Map(),Am=new Map(),Zm=new Map(),AmZm=new Map();let paid=0;
    for(let i=0;i<N;i++){
     const n=ns[i],H=mod(Q*(G*pre[i]+J*DD(V,n)),M),cor=mod(G*kp[i]+J*kz[i],M),a=C[i],z=words[best-1][i],h=bin(H,M,q),c=bin(cor,M,q);
     ok(mod(H+cor-G*rp[i]-J*DD(V,n+k),M)===0n,"selected gauge replay");selectedChecks++;
     ok(mod(cor+Q*J*DD(V,n)-G*kp[i]-J*DD(V,n+k),M)===0n,"correction sign ledger");
     if(BigInt(q)*abs(kp[i])<L&&BigInt(q)*abs(G*kp[i]+J*DD(V,n+k))<M){
      const hd=mod(BigInt(h-a-z),BigInt(q)),cd=mod(BigInt(c+z),BigInt(q));
      ok([-1,0,1,2].some(v=>hd===mod(BigInt(v),BigInt(q)))&&[-2,-1,0,1].some(v=>cd===mod(BigInt(v),BigInt(q))),"bin carry");binCarries++;paid++;
     }else unpaidBinCases++;
     inc(Hm,h);inc(Cm,c);inc(HmCm,`${h}/${c}`);inc(Am,a);inc(Zm,z);inc(AmZm,`${a}/${z}`);
    }
    const hv=entropy(Hm,N),cv=entropy(Cm,N),joint=entropy(HmCm,N),orig=entropy(Am,N),markerH=entropy(Zm,N),origMarker=entropy(AmZm,N);
    if(paid===N){ok(Math.abs(joint-origMarker)<=4+1e-9,"bounded joint entropy");entropyChecks++}
    searchRows.push({B,q,L:Lg,mode,cells:freq.size,selected:best,tvNumerator:score,tvDenominator:2*q*N,TV:score/(2*q*N),paidBinCases:paid,mutualInformationBits:hv+cv-joint,originalDeficitBits:Math.log2(q)-orig,markerEntropyBits:markerH});
   }
  }
 }
 return{commonDenominatorBits:L.toString(2).length,rows,marker,monotone,range,chronological,delayed,replay,mutations,states,pairs,crossings,visits,searches,binCarries,unpaidBinCases,entropyChecks,selectedChecks,searchRows}
}
console.log(JSON.stringify(replayProbe(),null,2));
