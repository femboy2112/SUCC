// Exact integer enclosure and independent raw modular replay. Run: node probe.js
function probe() {
  const assert=(x,m)=>{if(!x)throw Error(m)};
  const ceil=(a,b)=>(a+b-1n)/b;
  const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a};
  const mod=(a,d)=>((a%d)+d)%d;
  const r=n=>{const t=BigInt(n);return [120n*t*t-89n*t+16n,(2n*t-1n)*(4n*t-1n)*(8n*t-7n)*(8n*t-3n)]};
  function checkR(n){const t=BigInt(n),a=8n*t-7n,b=8n*t-4n,c=8n*t-3n,d=8n*t-2n;const [u,v]=r(n);assert(u*a*b*c*d===v*(4n*b*c*d-2n*a*c*d-a*b*d-a*b*c),"forcing identity")}
  function primes(n){const a=new Uint8Array(n+1);a.fill(1,2);for(let p=2;p*p<=n;p++)if(a[p])for(let k=p*p;k<=n;k+=p)a[k]=0;return Array.from(a.keys()).filter(k=>a[k])}
  function blocks(B,p,d,ps){const N=B/p, ends=new Set([0,N]);for(const ell of ps){if(ell<=8*(B+d)||ell%4!==1||(16n**BigInt(d)-1n)%BigInt(ell)===0n)continue;if(ell>8*(2*B-1+d)-7)break;const t=ell%8===1?(ell+7)/8:(ell+3)/8;const j=Math.ceil((t-d-B)/p);if(j>=0&&j<N)ends.add(j)}const a=[...ends].sort((x,y)=>x-y);return a.slice(0,-1).map((x,i)=>[x,a[i+1]])}
  function count(xs,D,K,pad=0n){ // strict distance* K < D+K*pad, ordered, diagonal included
    const N=xs.length;if(!N)return 0;
    const bound=D+BigInt(K)*pad;if(bound<=0n)return 0;
    if(2n*bound>BigInt(K)*D)return N*N;
    const a=[...xs].sort((x,y)=>x<y?-1:x>y?1:0), ext=a.concat(a.map(x=>x+D));let j=1,total=N;
    for(let i=0;i<N;i++){j=Math.max(j,i+1);while(j<i+N&&BigInt(K)*(ext[j]-a[i])<bound)j++;total+=2*(j-i-1)}
    // At exactly half-circle, strict comparison excludes antipodes, and each close pair has one forward arc.
    return total;
  }
  function brute(xs,D,K,pad=0n){let c=0;for(const x of xs)for(const y of xs){const t=mod(x-y,D),v=t<D-t?t:D-t;if(BigInt(K)*v<D+BigInt(K)*pad)c++}return c}
  let controls=0;
  for(let D=3n;D<=13n;D++)for(let k=2;k<=6;k++)for(let t=0;t<Number(D);t++)for(const pad of [-1n,0n,1n]){const xs=[0n,BigInt(t),BigInt(t),mod(3n*BigInt(t)+1n,D)];assert(count(xs,D,k,pad)===brute(xs,D,k,pad),"count control");controls++}
  const Bs=[256,1024,4096,16384,32768], d=16, M=2*Math.max(...Bs)+d+32, scaleBits=4*(M+4), Q=1n<<80n, mult=16n**BigInt(d)-1n;
  let lo=0n;
  for(let n=1;n<=M;n++){if(n<=128)checkR(n);const [a,b]=r(n);lo+=((1n<<BigInt(scaleBits-4*n))*a)/b}
  const [ta,tb]=r(M+1),width=BigInt(M)+ceil((1n<<16n)*ta,15n*tb), product=lo*mult, w=width*mult;
  const ps=primes(8*(2*Math.max(...Bs)+d)), rows=[];
  function bounds(B,p,K,bs,grid,pad){
    const N=grid.length,low=count(grid,Q,K,-pad),high=count(grid,Q,K,pad);
    const withinLow=bs.reduce((s,[a,z])=>s+count(grid.slice(a,z),Q,K,-pad),0),withinHigh=bs.reduce((s,[a,z])=>s+count(grid.slice(a,z),Q,K,pad),0);
    // Same threshold difference exactly counts cross-block grid pairs.
    assert(low>=withinLow&&high>=withinHigh,"partition");
    const cross=[low-withinLow,high-withinHigh];
    const cert={K,all:[low,high],cross,within:[withinLow,withinHigh],scaledCross:[K*cross[0]/N**2,K*cross[1]/N**2],scaledAll:[K*low/N**2,K*high/N**2],logRatioUpper:K*high/(N**2*Math.log(K)/Math.log(16**p))};
    return cert
  }
  for(const B of Bs)for(const p of [1,4]){
    const N=B/p,bs=blocks(B,p,d,ps),L=Math.max(...bs.map(([a,z])=>z-a)),H=2**Math.floor(Math.log2(N/L));
    const Hden=BigInt(8*B+1)*BigInt(8*B+2)*BigInt(8*B+3);
    // Upper endpoint uncertainty is monotone in n; use worst n=2B-1.
    const pad=1n+ceil(w*Q,1n<<BigInt(scaleBits-4*(2*B-1)))+ceil(Q*16n*BigInt(d),Hden);
    const grid=[];
    for(let n=B;n<2*B;n+=p)grid.push((product>>BigInt(scaleBits-4*n-80))&(Q-1n));
    const mesh=H>=2?bounds(B,p,H,bs,grid,pad):null,unit=bounds(B,p,N,bs,grid,pad);
    if(mesh)assert(H*bs.reduce((s,[a,z])=>s+(z-a)**2,0)<=N*N,"paid local energy");
    let exactReplay=null;
    if(B<=1024){
      let D=1n;const end=2*B+d;for(let n=1;n<=end;n++){const [a,b]=r(n),den=b/gcd(a,b);D=D/gcd(D,den)*den}
      let x=0n;const us=[0n];for(let n=1;n<=end;n++){const [a,b]=r(n),g=gcd(a,b);x=mod(16n*x+(a/g)*(D/(b/g)),D);us.push(x)}
      const vs=[];for(let n=B;n<2*B;n+=p)vs.push(mod(us[n+d]-us[n],D));
      function verify(cert){if(!cert)return null;const all=count(vs,D,cert.K),within=bs.reduce((s,[a,z])=>s+count(vs.slice(a,z),D,cert.K),0);assert(cert.all[0]<=all&&all<=cert.all[1],"exact raw all");assert(cert.cross[0]<=all-within&&all-within<=cert.cross[1],"exact raw cross");if(B===256)assert(all===brute(vs,D,cert.K),"raw brute");return {all,cross:all-within}}
      exactReplay={mesh:verify(mesh),unit:verify(unit)}
    }
    rows.push({B,p,N,blocks:bs.length,L,H,pad80:pad.toString(),mesh,unit,exactReplay})
  }
  // Exact finite synthetic controls; a normal-limit-looking finite grid is not proof of normality.
  const N=128,D=128n,uniform=Array.from({length:N},(_,i)=>BigInt(i)),locked=Array(N).fill(0n);
  assert(count(uniform,D,N)===N&&count(locked,D,N)===N*N,"uniform/locked controls");
  return {M,forcingIdentityChecks:128,orderedPairControls:controls,rawReplayRows:rows.filter(x=>x.exactReplay).length,uniformCount:N,lockedCount:N*N,rows};
}
console.log(JSON.stringify(probe(),null,2));
