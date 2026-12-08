// Run: node probe.js; exact rational modular source replay, no digit file.
function gaugeProbe(){
  const check=(c,m)=>{if(!c)throw Error(m)};
  const abs=x=>x<0n?-x:x;
  const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
  const mod=(a,b)=>((a%b)+b)%b;
  const ceil=(a,b)=>(a+b-1n)/b;
  const P=[4n,0n,0n,-2n,-1n,-1n,0n,0n], Z=[8n,-8n,-4n,-8n,-2n,-2n,1n,0n];
  const Bvals=[259,1031,4099], d=16, end=2*Math.max(...Bvals)+d, top=8*end;
  let D=1n;for(let j=1;j<=top;j++){let v=BigInt(j);D=D/gcd(D,v)*v}
  const prime=new Uint8Array(top+1);prime.fill(1,2);for(let p=2;p*p<=top;p++)if(prime[p])for(let j=p*p;j<=top;j+=p)prime[j]=0;
  const ps=Array.from(prime.keys()).filter(x=>prime[x]);
  let u=0n,z=0n;const up=[u],uz=[z];
  for(let n=1;n<=end;n++){
    let a=0n,b=0n;
    for(let j=0;j<8;j++){
      const x=D/BigInt(8*(n-1)+j+1);a+=P[j]*x;b+=Z[j]*x
    }
    u=mod(16n*u+a,D);z=mod(16n*z+b,D);up.push(u);uz.push(z)
  }
  const raw=n=>mod(up[n+d]-up[n],D);
  const nullret=n=>{const z=mod(uz[n+d]-uz[n],D);return 2n*z>D?z-D:z};
  const dz=Array.from({length:end-d+1},(_,n)=>nullret(n));
  let derivativeChecks=0;
  for(let n=2;n<end-d;n++){
    const a=dz[n+1]-dz[n],N=BigInt(n);
    const L=(8n*N+8n*BigInt(d)+7n)*(8n*N+8n*BigInt(d)+8n)*(8n*N+8n*BigInt(d)+9n);
    const U=(8n*N+1n)*(8n*N+2n)*(8n*N+3n);
    check(a>0n && 5n*L*a>=256n*BigInt(d)*D && U*a<=128n*BigInt(d)*D,"exact null slope bounds");
    check(abs(dz[n])*(8n*N+1n)*(8n*N+8n*BigInt(d)+1n)<=8n*BigInt(d)*D,"null displacement");
    derivativeChecks++
  }
  function lower(a,v){let l=0,r=a.length;while(l<r){const m=(l+r)>>1;if(a[m]<v)l=m+1;else r=m}return l}
  function upper(a,v){let l=0,r=a.length;while(l<r){const m=(l+r)>>1;if(a[m]<=v)l=m+1;else r=m}return l}
  function counts(xs,den,H,ends){
    const a=[...new Set(xs)].sort((x,y)=>x<y?-1:x>y?1:0),tree=new Int32Array(a.length+1),out=[];let inserted=0;
    function ins(v){for(let i=lower(a,v)+1;i<tree.length;i+=i&-i)tree[i]++}
    function pre(i){let z=0;for(;i>0;i-=i&-i)z+=tree[i];return z}
    function segment(l,r){return r<l?0:pre(upper(a,r))-pre(lower(a,l))}
    const R=(den-1n)/BigInt(H);
    function query(v){if(2n*R>=den-1n)return inserted;let l=v-R,r=v+R;if(l<0n)return segment(0n,r)+segment(l+den,den-1n);if(r>=den)return segment(l,den-1n)+segment(0n,r-den);return segment(l,r)}
    for(let k=0;k<ends.length-1;k++){let l=ends[k],r=ends[k+1];for(let i=l;i<r;i++)out.push(query(xs[i]));for(let i=l;i<r;i++)ins(xs[i]);inserted+=r-l}
    return out
  }
  function brute(xs,den,H,ends){const out=[];for(let k=0;k<ends.length-1;k++)for(let n=ends[k];n<ends[k+1];n++){let c=0;for(let j=0;j<ends[k];j++){const a=abs(xs[n]-xs[j]),b=a<den-a?a:den-a;if(BigInt(H)*b<den)c++}out.push(c)}return out}
  const scale=1n<<60n;
  function hprefix(n){let a=[0n],b=[0n];for(let i=1;i<=n;i++){a.push(a[i-1]+scale/BigInt(i));b.push(b[i-1]+ceil(scale,BigInt(i)))}return [a,b]}
  function charge(cs,M,H,h){let lo=0n,hi=0n;for(const c of cs){lo+=h[0][M+c-1]-h[0][M-1];hi+=h[1][M+c-1]-h[1][M-1]}return {lower:String(lo),upper:String(hi),unit:String(scale),ratio:[Number(lo)/Number(BigInt(cs.length)*h[1][H]),Number(hi)/Number(BigInt(cs.length)*h[0][H])],max:cs.reduce((a,b)=>Math.max(a,b),0),sum:cs.reduce((a,b)=>a+b,0)}}
  const rows=[];let degreeChecks=0,rankChecks=0,bruteRows=0,localBoundChecks=0;
  for(const B of Bvals)for(const p of [1,4]){
    const n0=B+(p-B%p)%p,N=Math.floor((2*B-1-n0)/p)+1,endsSet=new Set([0,N]);
    for(const ell of ps){if(ell<=8*(B+d)||ell%4!==1||(16n**BigInt(d)-1n)%BigInt(ell)===0n)continue;if(ell>8*(2*B-1+d)-7)break;
      const j=ell%8,t=(ell-j)/8+1,k=Math.ceil((t-d-n0)/p);if(k>=0&&k<N)endsSet.add(k)
    }
    const ends=[...endsSet].sort((a,b)=>a-b),M=Math.max(...ends.slice(1).map((x,i)=>x-ends[i]));
    let H=1,k=0;while(2*H*M<=N){H*=2;k++}
    check(H>=2&&H*M<=N&&N<2*H*M,"mesh");
    const ns=Array.from({length:N},(_,j)=>n0+j*p),xs=ns.map(raw),zs=ns.map(n=>dz[n]);
    const h=hprefix(N+M+H),c0=counts(xs,D,H,ends),base=charge(c0,M,H,h),b=16**p;
    let q=b;while(q<2*H)q*=b;
    const labels=xs.map(v=>Number(v*BigInt(q)/D));
    const variants=[];
    for(const a4 of [0,1,2,3,4]){
      const r=2**Math.floor(a4*k/4),num=BigInt(B)**2n*BigInt(r),den=BigInt(d)*BigInt(H),C=D*den;
      const A=xs.map((v,j)=>mod(v*den+num*zs[j],C)),L=zs.map(v=>mod(num*v,C));
      const cg=counts(A,C,H,ends),cl=counts(L,C,H,ends);
      if(B===259){
        for(const [xx,cc] of [[A,cg],[L,cl]]){const c=brute(xx,C,H,ends);check(cc.every((v,i)=>v===c[i]),"Fenwick/brute");bruteRows++}
      }
      // delta = |lambda| d/(8B^2) = r/(8H), exact upper bound.
      const J=Math.min(q,2*Number(ceil(BigInt(q)*BigInt(r),8n*BigInt(H)))+3);
      const f=new Map,g=new Map(),hists=[new Map(),new Map()];
      for(let j=0;j<N;j++){
        const a=labels[j],b0=Number(A[j]*BigInt(q)/C);
        if(!f.has(a))f.set(a,new Set());f.get(a).add(b0);
        if(!g.has(b0))g.set(b0,new Set());g.get(b0).add(a);
        for(let k0=0;k0<2;k0++){const w=k0===0?a:b0;const t=(hists[k0].get(w)||0)+1;hists[k0].set(w,t);check(t<=M+(k0===0?c0[j]:cg[j]),"rank bound");rankChecks++}
        const offset=abs(num*zs[j]);check(offset*8n*BigInt(H)<=C*BigInt(r),"pointwise gauge displacement");
        // Paper spacing upper bound for all prior points within B/r clocks.
        if(j>0){const gap=(zs[j]-zs[j-1])*num;check(gap>0n&&gap*4n*BigInt(B)*BigInt(H)<=C*BigInt(r*p),"scaled upper gap");check(gap*512n*BigInt(B)*BigInt(H)>=C*BigInt(r*p),"scaled lower gap")}
        localBoundChecks++;
      }
      const maxdeg=Math.max(...[...f.values(),...g.values()].map(x=>x.size));check(maxdeg<=J,"bidirectional conditional support");
      degreeChecks++;
      const U=charge(cg,M,H,h),V=charge(cl,M,H,h);
      if(a4===0){let prior=0;for(let j=0;j<ends.length-1;j++){const len=ends[j+1]-ends[j];for(let i=ends[j];i<ends[j+1];i++)check(cl[i]===prior,"alpha zero locked");prior+=len}}
      variants.push({alpha:a4+"/4",gauge:[String(num),String(den)],r,J,maxdeg,actual:U,zeroPeriod:V})
    }
    rows.push({B,p,N,H,M,q,base,variants})
  }
  return {Bvals,d,terms:end,commonDenominatorBits:D.toString(2).length,derivativeChecks,degreeChecks,rankChecks,bruteRows,localBoundChecks,rows};
}
console.log(JSON.stringify(gaugeProbe(),null,2));
