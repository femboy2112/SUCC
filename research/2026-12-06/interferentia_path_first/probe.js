// Run: node probe.js. Exact rational path and prime-port replay.
function pathProbe(){
 const ck=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const R=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ck(b!==0n,"den");const g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>R(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const mod=(x,d)=>((x%d)+d)%d;
 const P=[4n,0n,0n,-2n,-1n,-1n,0n,0n],Z=[8n,-8n,-4n,-8n,-2n,-2n,1n,0n],Q2=P.map((x,i)=>2n*x-Z[i]);
 const conv=(a,b)=>{let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c};
 const prod=a=>a.reduce(conv,[1n]);
 const fs=[[2n,0n,-1n],[2n,0n,1n],[2n,-2n,1n],[2n,2n,1n]];
 const pol=prod(fs);ck(pol[0]===16n&&pol[8]===-1n&&pol.slice(1,8).every(x=>!x),"four quadratic factorization");
 const bases=[];for(let i=0;i<4;i++){let d=prod(fs.filter((_,j)=>j!==i));bases.push(conv(d,[fs[i][1],2n*fs[i][2]]),d.concat([0n]))}
 let mat=Array.from({length:8},(_,i)=>bases.map(a=>R(a[i]||0n)));let det=R(1);
 for(let i=0;i<8;i++){let j=i;while(j<8&&!mat[j][i][0])j++;ck(j<8,"independent rational chart");if(j!==i){[mat[i],mat[j]]=[mat[j],mat[i]];det=mul(det,R(-1))}let v=mat[i][i];det=mul(det,v);for(let k=i+1;k<8;k++){let w=div(mat[k][i],v);for(let l=i;l<8;l++)mat[k][l]=sub(mat[k][l],mul(w,mat[i][l]))}}
 for(let i=0;i<8;i++){ck((bases[0][i]||0n)-(bases[4][i]||0n)===2n*Z[i],"radial exact differential");ck((bases[0][i]||0n)-(bases[4][i]||0n)+2n*(bases[5][i]||0n)===8n*P[i],"original angular decomposition")}
 function force(w,n,den=1n){let a=R(0);for(let j=0;j<8;j++)if(w[j])a=add(a,R(w[j],den*BigInt(8*(n-1)+j+1)));return a}
 const S=1n<<56n;
 function harmonic(c,M){let a=0n;for(let j=0;j<c;j++)a+=S/BigInt(M+j);return [a,a+BigInt(c)]}
 function prime(n){for(let k=2;k*k<=n;k++)if(n%k===0)return false;return n>=2}
 const rows=[];let primeChecks=0, recurrenceChecks=0, pairChecks=0;
 for(const B of [259,1031]){
  const d=16,end=2*B+d,terms=[P,Q2,Z].map((w,k)=>Array.from({length:end},(_,i)=>force(w,i+1,k===1?2n:1n)));let D=1n;
  for(const a of terms)for(const f of a)D=D/gcd(D,f[1])*f[1];
  let u=[0n,0n,0n];const us=u.map(x=>[x]);
  for(let n=0;n<end;n++){
   for(let k=0;k<3;k++){const [a,b]=terms[k][n];u[k]=mod(16n*u[k]+a*(D/b),D);us[k].push(u[k])}
   ck(mod(2n*(u[0]-u[1])-u[2],D)===0n,"three separate recurrence paths");recurrenceChecks++;
  }
  function v(k,n){return mod(us[k][n+d]-us[k][n],D)}
  const births=[];
  for(let l=8*(B+d)+1;l<=8*(2*B-1+d)-7;l++){
    if(l%2===0||!prime(l)||(16n**16n-1n)%BigInt(l)===0n)continue;
    const j=l%8,t=(l-j)/8+1,k=l%4===1?0:1,c=BigInt(l);
    ck(D%c===0n&&(D/c)%c!==0n,"simple fresh denominator");
    for(const n of [t-d-1,t-d,t,Math.min(2*B-1,t+1)]){
      if(n<B||n>=2*B)continue;
      const a=v(k,n),b=v(1-k,n);
      ck(b%c===0n&&(a%c!==0n)===(n>=t-d),"disjoint prime ports and actual chronology");primeChecks++;
    }
    if(k===0)births.push(t-d)
  }
  for(const p of [1,4]){
    const n0=B+(p-B%p)%p,ns=[];for(let n=n0;n<2*B;n+=p)ns.push(n);const N=ns.length,ends=new Set([0,N]);for(const n of births){let j=Math.ceil((n-n0)/p);if(j>=0&&j<N)ends.add(j)}
    const e=[...ends].sort((a,b)=>a-b),M=Math.max(...e.slice(1).map((x,i)=>x-e[i]));let H=1;while(2*H*M<=N)H*=2;
    const vs=[ns.map(n=>v(0,n)),ns.map(n=>v(1,n))],counts=[[],[]],pad=R(64n*33n*BigInt(d)*BigInt(B),15n*BigInt(8*B+1)*BigInt(8*B+2)*BigInt(8*B+3));
    let ambiguous=0, changed=0;
    const dist=(a,b)=>{let t=mod(a-b,D);return t<D-t?t:D-t};
    for(let j=0;j<e.length-1;j++)for(let n=e[j];n<e[j+1];n++){
      const cc=[0,0];for(let i=0;i<e[j];i++){
       let a=dist(vs[0][n],vs[0][i]),b=dist(vs[1][n],vs[1][i]);
       ck(abs(a-b)*pad[1]<=D*pad[0],"source path pair-distance transport");pairChecks++;
       let c=BigInt(H)*a<D,f=BigInt(H)*b<D;
       if(abs(BigInt(H)*a-D)*pad[1]<=BigInt(H)*D*pad[0])ambiguous++;
       if(c!==f){ck(abs(BigInt(H)*a-D)*pad[1]<=BigInt(H)*D*pad[0],"changed count inside paid seam");changed++}
       cc[0]+=c;cc[1]+=f
      }
      counts[0].push(cc[0]);counts[1].push(cc[1])
    }
    const charges=counts.map(cs=>{let a=0n,b=0n;for(const c of cs){let x=harmonic(c,M);a+=x[0];b+=x[1]}return [Number(a)/Number(S*BigInt(N)),Number(b)/Number(S*BigInt(N))]});
    rows.push({B,p,N,M,H,pad:pad.map(String),cross:counts.map(a=>2*a.reduce((s,c)=>s+c,0)),changedUnorderedPairs:changed,paidSeamPairs:ambiguous,charges});
  }
 }
 return {basisDet:det.map(String),P:P.map(String),Z:Z.map(String),twiceAlternative:Q2.map(String),recurrenceChecks,primeChecks,pairChecks,rows}
}
console.log(JSON.stringify(pathProbe(),null,2));
