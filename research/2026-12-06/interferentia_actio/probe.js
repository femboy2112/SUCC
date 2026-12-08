// Exact finite interval logs and direct four-pole BBP nonaligned shell probe. Run: node probe.js
function actioProbe(){
  const assert=(x,s)=>{if(!x)throw Error(s)};
  const mod=(x,m)=>((x%m)+m)%m;
  const ceil=(x,y)=>(x+y-1n)/y;
  const S=1n<<48n;
  // Exact integer log enclosures: log x = k log 2 + 2 atanh((x-2^k)/(x+2^k)).
  // Floor each positive term at 2^48; 24 terms, t<=1/3, tail <1 scaled unit.
  function atanh2(a,b){let z=0n,u=a,v=b;for(let j=0;j<24;j++){z+=(2n*S*u)/(v*BigInt(2*j+1));u*=a*a;v*=b*b}return [z,z+25n]}
  const l2=atanh2(1n,3n), cache=new Map([[1n,[0n,0n]]]);
  function ln(x){x=BigInt(x);assert(x>=1n,"positive log");if(cache.has(x))return cache.get(x);
    const k=BigInt(x.toString(2).length-1),y=1n<<k, [l,h]=atanh2(x-y,x+y),v=[k*l2[0]+l,k*l2[1]+h];cache.set(x,v);return v}
  const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]], minus=(a,b)=>[a[0]-b[1],a[1]-b[0]], times=(a,n)=>[a[0]*BigInt(n),a[1]*BigInt(n)];
  const ratio=(a,n,d)=>{n=BigInt(n);d=BigInt(d);const x=a[0]*n,y=a[1]*n;return [x>=0n?x/d:-ceil(-x,d),y>=0n?ceil(y,d):-((-y)/d)]};
  function hist(xs){const m=new Map;for(const v of xs)m.set(v,(m.get(v)||0)+1);return m}
  function entropy(h,N){let s=[0n,0n];for(const c of h.values())s=plus(s,times(ln(c),c));return minus(ln(N),ratio(s,1,N))}
  function cells(words,b,m,off,k){const u=b**(m-off-k),v=b**k;return hist(words.map(w=>Math.floor(w/u)%v))}
  function tv2(a,b){let s=0;for(const x of new Set([...a.keys(),...b.keys()]))s+=Math.abs((a.get(x)||0)-(b.get(x)||0));return s}
  function audit(words,b,m){
    const N=words.length, h=hist(words), Sm=entropy(h,N), Dm=minus(times(ln(b),m),Sm);
    let marginal=[0n,0n], corr, checks=0, certified=0, equiv=0;
    for(let j=0;j<m;j++)marginal=plus(marginal,minus(ln(b),entropy(cells(words,b,m,j,1),N)));
    corr=minus(Dm,marginal);
    assert(marginal[1]>=0n&&corr[1]>=0n,"deficit decomposition");
    for(let k=1;k<=m;k++){
      const q=Math.floor(m/k),r=m-q*k, initial=cells(words,b,m,0,k),Dk=minus(times(ln(b),k),entropy(initial,N));
      let sub=times(ln(b),r);
      for(let j=0;j<q;j++){
        const other=cells(words,b,m,j*k,k);
        assert(tv2(initial,other)<=2*j*k,"chronological shift TV");
        sub=plus(sub,entropy(other,N));
      }
      assert(Sm[0]<=sub[1],"subadditivity");
      if(m<=N/2){
        const eps=plus(entropy(hist(Array.from({length:N},(_,j)=>j<m?0:1)),N),ratio(times(ln(b),k),m,N));
        const rhs=plus(ratio(Dm,1,q),eps);
        assert(Dk[0]<=rhs[1],"finite entropy amplification");
        if(Dk[1]<=rhs[0])certified++;else equiv++;
      }
      checks++;
    }
    const cyl=[...h.values()].reduce((s,c)=>s+c*c,0);
    const Qlog=minus(plus(ln(cyl),times(ln(b),m)),times(ln(N),2));
    assert(Dm[0]<=Qlog[1],"Renyi vs Shannon");
    return {Dm,marginal,corr,cyl,support:h.size,checks,certified,equiv,entropy:Sm};
  }
  let synthetic=0,finiteChecks=0,certified=0,unresolved=0;
  for(let bits=0;bits<1024;bits++){
    const w=Array.from({length:8},(_,j)=>(bits>>j)&7);
    // Bits extracted in reverse order relative to stream: reconstruct chronological word explicitly.
    const stream=Array.from({length:10},(_,j)=>(bits>>j)&1);
    for(let j=0;j<8;j++)w[j]=4*stream[j]+2*stream[j+1]+stream[j+2];
    const a=audit(w,2,3);synthetic++;finiteChecks+=a.checks;certified+=a.certified;unresolved+=a.equiv;
  }
  // Stationary rational Bernoulli controls via exact weighted words: Q_m=(5/4)^m for (3/4,1/4).
  let bernoulliChecks=0;
  for(let m=1;m<=10;m++){
    let mass=0n,sq=0n;for(let w=0;w<2**m;w++){
      let a=1n;for(let j=0;j<m;j++)if(((w>>j)&1)===0)a*=3n;
      mass+=a;sq+=a*a;
    }
    assert(mass===4n**BigInt(m)&&sq===10n**BigInt(m),"Bernoulli exact collision exponent");
    bernoulliChecks++;
  }
  const alt=entropy(new Map([[0,1],[1,1]]),2),altPair=entropy(new Map([[1,1],[2,1]]),2);
  assert(minus(times(alt,2),altPair)[0]>0n,"alternating correlation");
  const Bvals=[257,1025,8193,32771,49153],d=16,M=2*Math.max(...Bvals)+d+32,scaleBits=4*(M+4),gridDen=1n<<80n,mult=16n**BigInt(d)-1n;
  // Direct original four-pole numerator, not reduced polynomial or prior digit files.
  function forcing(n){const t=BigInt(n),a=8n*t-7n,b=8n*t-4n,c=8n*t-3n,e=8n*t-2n;return [4n*b*c*e-2n*a*c*e-a*b*e-a*b*c,a*b*c*e]}
  let lo=0n;
  for(let n=1;n<=M;n++){const [a,b]=forcing(n);assert(a>0n,"positive forcing");lo+=((1n<<BigInt(scaleBits-4*n))*a)/b}
  const [ta,tb]=forcing(M+1),width=BigInt(M)+ceil((1n<<16n)*ta,15n*tb),product=lo*mult,w=width*mult;
  function primes(n){const a=new Uint8Array(n+1);a.fill(1,2);for(let p=2;p*p<=n;p++)if(a[p])for(let j=p*p;j<=n;j+=p)a[j]=0;return Array.from(a.keys()).filter(k=>a[k])}
  const ps=primes(8*(2*Math.max(...Bvals)+d));
  function blockData(B,p){
    const n0=B+(p-B%p)%p,N=Math.floor((2*B-1-n0)/p)+1,ends=new Set([0,N]);
    for(const ell of ps){
      if(ell<=8*(B+d)||ell%4!==1||mult%BigInt(ell)===0n)continue;
      if(ell>8*(2*B-1+d)-7)break;
      const t=ell%8===1?(ell+7)/8:(ell+3)/8,j=Math.ceil((t-d-n0)/p);
      if(j>=0&&j<N)ends.add(j);
    }
    const e=[...ends].sort((a,b)=>a-b),blocks=e.slice(0,-1).map((x,i)=>[x,e[i+1]]),L=Math.max(...blocks.map(([a,b])=>b-a));
    let H=1;while(2*H*L<=N)H*=2;
    assert(H>=2&&H*blocks.reduce((s,[a,b])=>s+(b-a)**2,0)<=N*N,"mesh local bound");
    return {n0,N,blocks,L,H}
  }
  function count(xs,D,K,pad=0n){
    const N=xs.length;if(!N)return 0;const bound=D+BigInt(K)*pad;if(bound<=0n)return 0;if(2n*bound>BigInt(K)*D)return N*N;
    const a=[...xs].sort((x,y)=>x<y?-1:x>y?1:0),ext=a.concat(a.map(x=>x+D));let j=1,total=N;
    for(let i=0;i<N;i++){j=Math.max(j,i+1);while(j<i+N&&BigInt(K)*(ext[j]-a[i])<bound)j++;total+=2*(j-i-1)}return total
  }
  function bounds(grid,K,blocks,pad){
    const rows=[];
    for(const e of [-pad,pad]){
      const all=count(grid,gridDen,K,e),within=blocks.reduce((s,[a,b])=>s+count(grid.slice(a,b),gridDen,K,e),0);
      rows.push([all,all-within,within]);
    }
    return {all:[rows[0][0],rows[1][0]],cross:[rows[0][1],rows[1][1]],within:[rows[0][2],rows[1][2]]}
  }
  const display=a=>a.map(x=>Number(x)/Number(S));
  const rows=[];
  for(const B of Bvals)for(const p of [1,4]){
    const {n0,N,blocks,L,H}=blockData(B,p),b=16**p;
    let m=1;while(b**m<2*H)m++;const Q=b**m;
    assert(Q>=2*H&&Q<2*b*H,"depth");
    const tailDen=BigInt(8*B+1)*BigInt(8*B+2)*BigInt(8*B+3);
    assert(2n*BigInt(H)*16n*BigInt(d)<tailDen,"strict cell containment");
    const pad=1n+ceil(w*gridDen,1n<<BigInt(scaleBits-4*(2*B-1)))+ceil(gridDen*16n*BigInt(d),tailDen),grid=[],words=[];
    const LQ=product*BigInt(Q),UQ=(product+w)*BigInt(Q);
    for(let j=0;j<N;j++){
      const n=n0+j*p,sh=BigInt(scaleBits-4*n),a=LQ>>sh,z=UQ>>sh;
      assert(a===z,"completed block ambiguity");
      words.push(Number(a%BigInt(Q)));
      grid.push((product>>(sh-80n))&(gridDen-1n));
    }
    const data=audit(words,b,m),c=bounds(grid,H,blocks,pad);
    assert(c.all[0]>=data.cyl,"same-cell completed pair contained in raw pair count");
    assert(H*data.cyl<=N*N+H*c.cross[1],"exact mesh collision budget");
    const cap=minus(plus(ln(Q),ln(BigInt(N*N)+BigInt(H)*BigInt(c.cross[1]))),plus(ln(H),times(ln(N),2)));
    assert(data.Dm[0]<=cap[1],"entropy from raw cross count");
    rows.push({B,p,n0,N,L,H,m,Q,blockCount:blocks.length,raw:c,cyl:data.cyl,support:data.support,A:[H*c.cross[0]/N**2,H*c.cross[1]/N**2],Dm_nats:display(data.Dm),marginal_nats:display(data.marginal),correlation_nats:display(data.corr),cap_nats:display(cap),finiteChecks:data.checks,finiteCertified:data.certified,finiteUnresolved:data.equiv});
  }
  return {M,logScale:S.toString(),synthetic,finiteChecks,certified,unresolved,bernoulliChecks,rows};
}
console.log(JSON.stringify(actioProbe(),null,2));
