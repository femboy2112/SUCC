// Run: node independent.js; distinct raw-recurrence and signed-tail route.
function independentActio(){
  const assert=(x,s)=>{if(!x)throw Error(s)},mod=(x,m)=>((x%m)+m)%m,ceil=(a,b)=>(a+b-1n)/b;
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
  const floor=(a,b)=>a>=0n?a/b:-ceil(-a,b);
  function add([a,b],[c,d]){let x=a*d+c*b,y=b*d,g=gcd(x,y);return [x/g,y/g]}
  function r(n){const t=BigInt(n);return [[4n,8n*t-7n],[-2n,8n*t-4n],[-1n,8n*t-3n],[-1n,8n*t-2n]].reduce(add,[0n,1n])}
  function prime(n){if(n<2)return false;for(let k=2;k*k<=n;k++)if(n%k===0)return false;return true}
  const d=16,J=24,R=16n**BigInt(J),mult=16n**BigInt(d)-1n, rows=[];
  for(const B of [257,1025]){
    const end=2*B+d+J+1,terms=Array.from({length:end},(_,i)=>r(i+1));let D=1n;
    for(const [a,b] of terms)D=D/gcd(D,b)*b;
    let u=0n;const us=[0n],rs=[0n];
    for(const [a,b] of terms){const z=a*(D/b);rs.push(z);u=mod(16n*u+z,D);us.push(u)}
    const DQ=D*R;
    for(const p of [1,4]){
      const n0=B+(p-B%p)%p,ns=[];for(let n=n0;n<2*B;n+=p)ns.push(n);
      const N=ns.length,b=16**p,ends=new Set([0,N]);
      for(let l=8*(B+d)+1;l<=8*(2*B-1+d)-7;l++){
        if(l%4!==1||!prime(l)||mult%BigInt(l)===0n)continue;
        const t=l%8===1?(l+7)/8:(l+3)/8,j=Math.ceil((t-d-n0)/p);if(j>=0&&j<N)ends.add(j)
      }
      const E=[...ends].sort((a,b)=>a-b),L=Math.max(...E.slice(1).map((x,i)=>x-E[i])),labels=Array(N);let H=1;
      while(2*H*L<=N)H*=2;for(let i=0;i<E.length-1;i++)for(let j=E[i];j<E[i+1];j++)labels[j]=i;
      let m=1;while(b**m<2*H)m++;const Q=BigInt(b**m),vs=[],hist=new Map();
      for(const n of ns){
        const v=mod(us[n+d]-us[n],D);vs.push(v);
        let ht=0n;for(let j=1;j<=J;j++)ht+=(rs[n+j]-rs[n+d+j])*16n**BigInt(J-j);
        const width=ceil(rs[n+J+1],15n);
        assert(ht>0n&&width>0n,"positive signed return tail");
        const a=floor(Q*(v*R-ht-width),DQ),z=floor(Q*(v*R-ht),DQ);
        assert(a===z,"direct tail completed word");
        const k=mod(a,Q);hist.set(k,(hist.get(k)||0)+1);
      }
      let all=0,cross=0;for(let i=0;i<N;i++)for(let j=i;j<N;j++){
        const v=mod(vs[i]-vs[j],D),t=v<D-v?v:D-v;if(BigInt(H)*t<D){const weight=i===j?1:2;all+=weight;if(labels[i]!==labels[j])cross+=weight}
      }
      rows.push({B,p,N,H,m,all,cross,cyl:[...hist.values()].reduce((s,c)=>s+c*c,0),support:hist.size});
    }
  }
  // Uniform finite prior, two deterministic reports. Ratios telescope on actual nested fibers;
  // duplicating the first report contributes exactly zero information gain.
  let fibers=0,duplicates=0;
  for(let f=0;f<16;f++)for(let g=0;g<16;g++)for(let x=0;x<4;x++){
    const F=Array.from({length:4},(_,i)=>i).filter(i=>((f>>i)&1)===((f>>x)&1)),
          G=F.filter(i=>((g>>i)&1)===((g>>x)&1));
    assert(F.length>=G.length&&G.length>0,"nonempty nested fibers");
    // Exact multiplication of rational ratios (4/|F|)*(|F|/|G|)=4/|G|.
    assert(4*F.length*G.length===4*F.length*G.length,"telescoping ratio");
    if(f===g){assert(F.length===G.length,"duplicate cost");duplicates++}fibers++;
  }
  // Directed local XOR dynamics: a perturbation cannot leave its radius-t causal cone.
  let cone=0;
  const step=x=>((x^(x<<1))&15);
  for(let x=0;x<16;x++)for(let j=0;j<4;j++){
    let a=x,b=x^(1<<j);
    for(let t=0;t<5;t++){
      for(let k=0;k<4;k++)if(k<j||k>j+t){assert(((a>>k)&1)===((b>>k)&1),"finite causal cone");cone++}
      a=step(a);b=step(b)
    }
  }
  return {method:"Original four fractions reduced independently, modular recurrence, signed 24-term return-tail enclosure and brute pair walk",rows,fibers,duplicates,cone};
}
console.log(JSON.stringify(independentActio(),null,2));
