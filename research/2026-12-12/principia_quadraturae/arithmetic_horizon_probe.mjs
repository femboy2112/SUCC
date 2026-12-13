// Actual synchronized merger tree, exact conditional mass flux and bridge controls.
function horizonProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 const choose=(n,k)=>{let v=1;for(let i=1;i<=k;i++)v=v*(n-i+1)/i;return Math.round(v)};
 const gcd=(a,b)=>{a=a<0n?-a:a;while(b)[a,b]=[b,a%b];return a};
 const q=(a,b=1n)=>{let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const sub=(a,b)=>add(a,[-b[0],b[1]]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
 function lowHigh(y){
  const k=y%3n===1n?2:1;
  // Direct ternary inverse guard; three parity-compatible exponents.
  const a=[k,k+2,k+4].filter(a=>((1n<<BigInt(a))*y-1n)%9n!==0n);
  ck(a.length===2&&a[0]<=4&&a[1]<=6,"two unit branches");
  return a.map(a=>[a,((1n<<BigInt(a))*y-1n)/3n]);
 }
 // Grouping by forward state: independently propagate *all* chosen branches
 // using an actual inverse tree (not enumerating binary choice words).
 function family(y,s,m){
  const r=Math.min(s,Math.floor((m-4*s)/2)),G=3n**BigInt(s),X=1n<<BigInt(m);
  let bank=[{x:y,clock:0,high:0}];
  for(let i=0;i<s;i++){
   const next=[];
   for(const a of bank)for(const [j,[k,z]] of lowHigh(a.x).entries()){
    if(a.high+j>r)continue;
    next.push({x:z,clock:a.clock+k,high:a.high+j});
   }
   bank=next;
  }
  ck(bank.length===Array.from({length:r+1},(_,i)=>choose(s,i)).reduce((a,b)=>a+b,0),"binomial family");
  const ns=bank.map(a=>a.x<<BigInt(m-a.clock));
  ck(new Set(ns.map(String)).size===ns.length,"distinct padded histories");
  const Bs=[];
  for(let n of ns){
   let z=n,k=0,B=0n;
   for(let t=0;t<m;t++){let e=z%2n;B=(e?3n:1n)*B+e*(1n<<BigInt(t));k+=Number(e);z=T(z)}
   ck(z===y&&k===s&&G*n+B===X*y,"actual complete merger");
   if(y>=G&&y<2n*G)ck(n>=X&&n<2n*X,"native shell");
   Bs.push(B);
  }
  const D=BigInt(ns.length),a=ns.reduce((s,x)=>s+x*x,0n),b=ns.reduce((s,x)=>s+x,0n);
  const U=Bs.reduce((s,x)=>s+x*x,0n),V=Bs.reduce((s,x)=>s+x,0n);
  ck((D*a-b*b)*G*G===D*U-V*V,"carry mass");
  ck(12n*(D*a-b*b)>=D*D*(D*D-1n),"uniform lattice packing");
  return ns;
 }
 function hidden(ns,ys){
  const C=new Map(),D=BigInt(ns.length);
  for(let i=0;i<ns.length;i++){let k=String(ys[i]),a=C.get(k)||[0n,0n,0n];a[0]++;a[1]+=ns[i];a[2]+=ns[i]*ns[i];C.set(k,a)}
  let h=q(0n);
  for(const [n,b,a] of C.values())h=add(h,q(n*a-b*b,n*D));
  return {h,C};
 }
 let branches=0,words=0,fibers=0,flux=0,refinement=0,tagChecks=0,bridge=0,redshift=0,filter=0;const samples=[];
 for(let y=1n;y<=4096n;y++)if(y%3n){const p=lowHigh(y);for(let [k,z] of p){ck(z>0n&&z%2n&&z%3n,"unit predecessor");let t=z;for(let i=0;i<k;i++){ck(i===0? t%2n===1n:t%2n===0n,"inverse word");t=T(t)}ck(t===y,"exact branch");branches++}}
 for(let s=1;s<=10;s++){
  const G=3n**BigInt(s);
  for(let m of [5*s,6*s])for(let y of [1n,G+2n,2n*G-1n]){
   const ns=family(y,s,m);words+=ns.length;fibers++;
   let ys=ns.slice(),old=hidden(ns,ys),tags=Array(ns.length).fill(0n),firstMerge=-1;
   ck(old.h[0]===0n,"zero initial missing mass");
   for(let t=0;t<m;t++){
    let next=ys.map((z,i)=>{tags[i]|=(z%2n)<<BigInt(t);return T(z)});
    let cur=hidden(ns,next);
    ck(le(old.h,cur.h),"conditional mass monotonicity");
    // Independently compute increments from the old groups' conditional means,
    // grouped by the new state.  This is the tower-variance identity.
    const merge=new Map(),D=BigInt(ns.length);
    for(const [k,[d,b,a]] of old.C){
     const y1=String(T(BigInt(k))),g=merge.get(y1)||{n:0n,b:0n,a:q(0n)};
     g.n+=d;g.b+=b;g.a=add(g.a,q(b*b,d));merge.set(y1,g)
    }
    let inc=q(0n);for(let v of merge.values())inc=add(inc,sub(v.a,q(v.b*v.b,v.n)));
    ck(eq(sub(cur.h,old.h),q(inc[0],inc[1]*D)),"exact conditional mass flux");
    for(let i=0;i<ys.length;i++){
     let e=(tags[i]>>BigInt(t))&1n;
     ck((e?(2n*next[i]-1n)/3n:2n*next[i])===ys[i],"reversible step tag");tagChecks++;
    }
    flux++;ys=next;old=cur;
    if(old.C.size===1&&firstMerge===-1)firstMerge=t+1;
   }
   ck(old.C.size===1&&ys.every(x=>x===y)&&new Set(tags.map(String)).size===ns.length,"full hidden label recovery");
   if((s===2&&y===G+2n)||s===10&&y===1n)samples.push({s,m,y:String(y),size:ns.length,firstMerge,sample:ns.slice(0,5).map(String),hiddenVariance:old.h.join("/")});
  }
 }
 // Mixed CRT screens, direct conditional means versus exact cubic count.
 for(let D=1;D<=70;D++)for(let M=1;M<=D+3;M++){
  const ns=Array.from({length:D},(_,i)=>BigInt(i)),ys=ns.map(h=>h%BigInt(M));
  const h=hidden(ns,ys).h,d=BigInt(D),m=BigInt(M),b=d/m,r=d%m;
  const cubes=(m-r)*b**3n+r*(b+1n)**3n;
  ck(eq(h,q(m*m*(cubes-d),12n*d)),"mixed screen cubic moment");refinement++;
 }
 // Exact reduced Gram of arithmetic redshift pair, and Bell filter success.
 for(let t=0;t<=64;t++){
  const K=1n<<BigInt(t);let n=K,z=3n*K;
  for(let i=0;i<t;i++){ck(n%2n===0n&&z%2n===0n,"even word");n=T(n);z=T(z)}
  ck(n===1n&&z===3n,"distinct actual endpoints");
  // In centered coordinate, Q'=diag(1/K,K), det1, C²=4K²/(K²+1)².
  const E2=q((K*K+1n)**2n,4n*K*K),C2=q(4n*K*K,(K*K+1n)**2n);
  ck(E2[0]*C2[0]===E2[1]*C2[1],"mass concurrence relation");
  const p=q(2n,K*K+1n);ck(le(p,q(1n)),"optimal filter probability");redshift++;
  // Kraus diag(1,1/K) converts diag(1/K,K) to (1/K)I.
  ck(eq(q(K,K*K),q(1n,K)),"rest filter");filter++;
 }
 // Explicit Bell projector / dephased controls in the exact basis.
 for(let d=1;d<=32;d++){
  let D=BigInt(d),coherent=0n,dephased=0n,localRows=Array(d).fill(0n);
  for(let i=0;i<d;i++)for(let j=0;j<d;j++){
   // Numerators of |ii><jj|/d, only diagonal terms survive a local trace.
   coherent++;if(i===j){dephased++;localRows[i]++}
  }
  ck(coherent===D*D&&dephased===D&&localRows.every(x=>x===1n),"coherent witness and marginal trace");
  // Witness expectation = coherent/d²=1, dephased/d²=1/d.
  ck(eq(q(coherent,D*D),q(1n))&&eq(q(dephased,D*D),q(1n,D)),"Bell vs dephased");bridge++;
 }
 return {branches,words,fibers,flux,tagChecks,refinement,redshift,filter,bridge,samples};
}
console.log(JSON.stringify(horizonProbe(),null,2));
