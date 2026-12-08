// Exact harmonic successor and four-pole BBP arrival probe. Run: node probe.js
function harmonicProbe(){
 const check=(x,s)=>{if(!x)throw Error(s)},mod=(x,m)=>((x%m)+m)%m,ceil=(a,b)=>(a+b-1n)/b;
 const S=1n<<60n;
 // Interval logs: atanh series with t<=1/3, 32 terms, tail < one fixed-point unit.
 function logpart(a,b){let u=a,v=b,z=0n;for(let j=0;j<32;j++){z+=2n*S*u/(v*BigInt(2*j+1));u*=a*a;v*=b*b}return [z,z+33n]}
 const l2=logpart(1n,3n),cache=new Map([[1n,[0n,0n]]]);
 function ln(x){x=BigInt(x);check(x>=1n,"positive log");if(cache.has(x))return cache.get(x);const k=BigInt(x.toString(2).length-1),z=1n<<k,v=logpart(x-z,x+z),r=[k*l2[0]+v[0],k*l2[1]+v[1]];cache.set(x,r);return r}
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]],times=(a,n)=>[a[0]*BigInt(n),a[1]*BigInt(n)];
 function avg(a,n){n=BigInt(n);return [a[0]>=0n?a[0]/n:-ceil(-a[0],n),a[1]>=0n?ceil(a[1],n):-((-a[1])/n)]}
 const show=a=>a.map(x=>Number(x)/Number(S));
 function harmonic(n){const a=[0n];for(let j=1;j<=n;j++)a.push(a[j-1]+S/BigInt(j));return a}
 function span(h,M,c){let z=h[M+c-1]-h[M-1];return [z,z+BigInt(c)]}
 function charge(h,M,counts){let l=0n,u=0n;for(const c of counts){const x=span(h,M,c);l+=x[0];u+=x[1]}return avg([l,u],counts.length)}
 function entropyDeficit(words,Q){const bins=new Map;for(const w of words)bins.set(w,(bins.get(w)||0)+1);let acc=[0n,0n];for(const c of bins.values())acc=add(acc,times(ln(c),c));return {D:add(sub(ln(Q),ln(words.length)),avg(acc,words.length)),bins}}
 function audit(words,Q,b,H,M,low,high){
   const N=words.length,h=harmonic(N+M+H+1),a=charge(h,M,low),z=charge(h,M,high),Srange=[a[0],z[1]],D=entropyDeficit(words,Q).D;
   const cap=add(add(sub(ln(BigInt(Q)*BigInt(M)),ln(N)),[S,S]),Srange);
   const converse=add(add(D,ln(6*b+4)),[S/BigInt(M),ceil(S,BigInt(M))]);
   // Disjoint interval check of both finite comparisons (upper endpoints retained if overlap).
   check(D[0]<=cap[1]&&Srange[0]<=converse[1],"capacity two-way inequality");
   const hclock=[h[H],h[H]+BigInt(H)];
   return {charge_nats:show(Srange),D_nats:show(D),clock:show(hclock),ratio:[Number(Srange[0])/Number(hclock[1]),Number(Srange[1])/Number(hclock[0])],upperCertified:D[1]<=cap[0],converseCertified:Srange[1]<=converse[0]}
 }
 function lower(a,x){let l=0,r=a.length;while(l<r){const m=(l+r)>>1;if(a[m]<x)l=m+1;else r=m}return l}
 function upper(a,x){let l=0,r=a.length;while(l<r){const m=(l+r)>>1;if(a[m]<=x)l=m+1;else r=m}return l}
 function arrivals(xs,D,K,blocks,pad){
   const a=[...new Set(xs)].sort((x,y)=>x<y?-1:x>y?1:0),tree=new Int32Array(a.length+1),counts=[[],[]];let inserted=0;
   function ins(v){for(let i=lower(a,v)+1;i<tree.length;i+=i&-i)tree[i]++}
   function pre(i){let s=0;for(;i>0;i-=i&-i)s+=tree[i];return s}
   function segment(l,r){return r<l?0:pre(upper(a,r))-pre(lower(a,l))}
   function query(v,w){const z=D+BigInt(K)*w;if(z<=0n)return 0;const R=(z-1n)/BigInt(K);if(2n*R>=D)return inserted;let l=v-R,r=v+R;if(l<0n)return segment(0n,r)+segment(l+D,D-1n);if(r>=D)return segment(l,D-1n)+segment(0n,r-D);return segment(l,r)}
   for(const [l,r] of blocks){for(let i=l;i<r;i++){counts[0].push(query(xs[i],-pad));counts[1].push(query(xs[i],pad))}for(let i=l;i<r;i++)ins(xs[i]);inserted+=r-l}
   return counts
 }
 function brute(xs,D,K,blocks,pad){const a=[[],[]];for(const [l,r] of blocks)for(let i=l;i<r;i++)for(let s=0;s<2;s++){let c=0;const t=D+BigInt(K)*(s?pad:-pad);for(let j=0;j<l;j++){const d=mod(xs[i]-xs[j],D),w=d<D-d?d:D-d;if(BigInt(K)*w<t)c++}a[s].push(c)}return a}
 const eq=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
 let controls=0;
 for(let D=3n;D<=16n;D++)for(let K=2;K<=6;K++)for(let t=0;t<Number(D);t++){
   const xs=[0n,BigInt(t),BigInt(t),mod(2n*BigInt(t)+1n,D),mod(3n*BigInt(t)+2n,D)],bs=[[0,2],[2,3],[3,5]];
   for(let p=0n;p<=2n;p++){const a=arrivals(xs,D,K,bs,p),b=brute(xs,D,K,bs,p);check(eq(a[0],b[0])&&eq(a[1],b[1]),"sweep/brute controls");controls++}
 }
 // Exact harmonic rank sum in integer common denominators for all length-8 binary words and 3-label words.
 let rankChecks=0;const DEN=840n,hs=[0n];for(let i=1;i<=8;i++)hs.push(hs[i-1]+DEN/BigInt(i));
 for(let mask=0;mask<3**8;mask++){let t=mask;const c=[0,0,0];let sum=0n;for(let j=0;j<8;j++){const w=t%3;t=Math.floor(t/3);sum+=hs[c[w]];c[w]++}let rhs=0n;for(const l of c)if(l)rhs+=BigInt(l)*(hs[l]-DEN);check(sum===rhs,"exact rank harmonic identity");rankChecks++}
 const synthetic=[];
 for(const H of [16,256,4096,65536]){
   const M=4,N=H*M,b=2,Q=2*H,R=4*(H/Math.round(H**.25)),h=harmonic(N+M+H+1);
   for(const mode of ["uniform","sparse_cluster","locked"]){
     const previous=new Int32Array(H),cs=[],words=[];for(let n=0;n<N;n+=M){const ws=[];for(let j=0;j<M;j++){const i=n+j,w=mode==="locked"||(mode==="sparse_cluster"&&i<R)?0:i%H;ws.push(w);cs.push(previous[w]);words.push(2*w)}for(const w of ws)previous[w]++}
     const c=cs.reduce((a,b)=>a+b,0),r=charge(h,M,cs),clock=[h[H],h[H]+BigInt(H)],D=entropyDeficit(words,Q).D;
     synthetic.push({H,N,M,mode,edited:mode==="sparse_cluster"?R:0,cross:2*c,A:2*H*c/N**2,charge:show(r),ratio:Number(r[1])/Number(clock[0]),D_nats:show(D)})
   }
 }
 const Bs=[259,1027,8195,32773,65539],d=16,T=2*Math.max(...Bs)+d+32,bits=4*(T+4),gridDen=1n<<80n,mult=16n**BigInt(d)-1n;
 function r(n){const t=BigInt(n),a=8n*t-7n,b=8n*t-4n,c=8n*t-3n,e=8n*t-2n;return [4n*b*c*e-2n*a*c*e-a*b*e-a*b*c,a*b*c*e]}
 let lo=0n;for(let n=1;n<=T;n++){const [a,b]=r(n);check(a>0n,"positive forcing");lo+=((1n<<BigInt(bits-4*n))*a)/b}
 const [ta,tb]=r(T+1),width=BigInt(T)+ceil((1n<<16n)*ta,15n*tb),product=lo*mult,w=width*mult;
 const maxP=8*(2*Math.max(...Bs)+d),sieve=new Uint8Array(maxP+1);sieve.fill(1,2);for(let p=2;p*p<=maxP;p++)if(sieve[p])for(let q=p*p;q<=maxP;q+=p)sieve[q]=0;
 const ps=Array.from(sieve.keys()).filter(x=>sieve[x]),rows=[];
 for(const B of Bs)for(const p of [1,4]){
   const n0=B+(p-B%p)%p,N=Math.floor((2*B-1-n0)/p)+1,b=16**p,ends=new Set([0,N]);
   for(const ell of ps){if(ell<=8*(B+d)||ell%4!==1||mult%BigInt(ell)===0n)continue;if(ell>8*(2*B-1+d)-7)break;const t=ell%8===1?(ell+7)/8:(ell+3)/8,j=Math.ceil((t-d-n0)/p);if(j>=0&&j<N)ends.add(j)}
   const e=[...ends].sort((a,b)=>a-b),bs=e.slice(0,-1).map((x,i)=>[x,e[i+1]]),M=Math.max(...bs.map(([a,z])=>z-a));let H=1;while(2*H*M<=N)H*=2;check(H>=2&&H*M<=N&&N<2*H*M,"mesh");
   let m=1;while(b**m<2*H)m++;const Q=b**m,den=BigInt(8*B+1)*BigInt(8*B+2)*BigInt(8*B+3);check(2n*BigInt(H)*16n*BigInt(d)<den,"strict cell containment");
   const pad=1n+ceil(w*gridDen,1n<<BigInt(bits-4*(2*B-1)))+ceil(gridDen*16n*BigInt(d),den),grid=[],words=[];
   for(let j=0;j<N;j++){const n=n0+j*p,shift=BigInt(bits-4*n),l=(product*BigInt(Q))>>shift,u=((product+w)*BigInt(Q))>>shift;check(l===u,"completed cell ambiguity");words.push(Number(l%BigInt(Q)));grid.push((product>>(shift-80n))&(gridDen-1n))}
   const [lower,upper]=arrivals(grid,gridDen,H,bs,pad),total=[lower,upper].map(a=>2*a.reduce((s,c)=>s+c,0)),ambiguous=lower.filter((c,i)=>c!==upper[i]).length;
   const a=audit(words,Q,b,H,M,lower,upper),high={};
   // Exact exceptions c > M H^(1/4) and c > M H^(1/2), avoiding floating threshold.
   for(const k of [2,4])high["power_1_"+k]=[lower,upper].map(cs=>cs.filter(c=>BigInt(c)**BigInt(k)>BigInt(M)**BigInt(k)*BigInt(H)).length);
   const ranks=new Map;let rankChecks=0;
   for(let j=0;j<N;j++){const k=(ranks.get(words[j])||0)+1;ranks.set(words[j],k);check(k<=M+upper[j],"completed cylinder arrival rank");rankChecks++}
   const hist={};for(const c of lower)hist[c]=(hist[c]||0)+1;
   rows.push({B,p,n0,N,H,M,m,Q,blocks:bs.length,pad:String(pad),cross:total,A:total.map(x=>H*x/N**2),ambiguous,high,maxCount:Math.max(...upper),...a,rankChecks,hist,smallCounts:B<=1027?lower:undefined,smallUpper:B<=1027?upper:undefined})
 }
 return {terms:T,controls,rankChecks,synthetic,rows}
}
console.log(JSON.stringify(harmonicProbe(),null,2));
