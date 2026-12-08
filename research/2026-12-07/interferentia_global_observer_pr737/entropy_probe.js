// Run node entropy_probe.js. Exact prime-log entropy and stationary controls.
function entropyProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)};
 const inc=(m,k)=>m.set(k,(m.get(k)||0)+1);
 function factors(n,w,out){for(let p=2;p*p<=n;p++)while(n%p===0){out.set(p,(out.get(p)||0n)+w);n/=p}if(n>1)out.set(n,(out.get(n)||0n)+w)}
 const add=(a,b)=>{let m=new Map(a);for(const [p,v]of b)m.set(p,(m.get(p)||0n)+v);return m},neg=a=>new Map([...a].map(([p,v])=>[p,-v])),sub=(a,b)=>add(a,neg(b));
 const eq=(a,b)=>[...new Set([...a.keys(),...b.keys()])].every(p=>(a.get(p)||0n)===(b.get(p)||0n));
 function E(rows,key){let hist=new Map(),out=new Map();for(const x of rows)inc(hist,JSON.stringify(key(x)));factors(rows.length,BigInt(rows.length),out);for(const n of hist.values())factors(n,-BigInt(n),out);return out}
 const zero=new Map(),I=(rows,a,b,c)=>sub(add(E(rows,x=>[a(x),c(x)]),E(rows,x=>[b(x),c(x)])),add(E(rows,x=>[a(x),b(x),c(x)]),E(rows,c)));
 const HC=(rows,a,c)=>sub(E(rows,x=>[a(x),c(x)]),E(rows,c));
 const numeric=(a,N)=>[...a].reduce((s,[p,v])=>s+Number(v)*Math.log2(p),0)/N;
 const constant=()=>0;
 function db(b,k){const a=Array(b*k+1).fill(0),seq=[];function go(t,p){if(t>k){if(k%p===0)for(let j=1;j<=p;j++)seq.push(a[j])}else{a[t]=a[t-p];go(t+1,p);for(let j=a[t-p]+1;j<b;j++){a[t]=j;go(t+1,t)}}}go(1,1);ok(seq.length===b**k,"de Bruijn length");return seq}
 function counts(rows,fn){let m=new Map();for(const x of rows)inc(m,JSON.stringify(fn(x)));return m}
 const same=(a,b)=>a.size===b.size&&[...a].every(([k,v])=>b.get(k)===v);
 let stationarity=0,chain=0,fullClock=0,uniform=0,copy=0,phaseLock=0,subadd=0,rateControls=0,clockIndependence=0;
 const records=[];
 for(const [b,K] of [[2,5],[4,3],[16,2]])for(const type of ["debruijn","balanced","lock"]){
  const seq=type==="debruijn"?db(b,K):type==="balanced"?Array.from({length:b},(_,i)=>i):[0],T=seq.length;
  const word=(i,r)=>Array.from({length:r},(_,j)=>seq[(i+j)%T]);
  for(const clock of ["independent","coupled"]){
   const M=8,L=Math.max(T,M),rows=[];
   for(let i=0;i<L;i++)for(let o=0;o<(clock==="independent"?M:1);o++)for(let u=0;u<2;u++)rows.push({i:i%T,c:(i+o)%M,u});
   const C=r=>[r.u,r.c],Cc=r=>[r.u,(r.c+1)%M];
   for(let j=1;j<=K+1;j++){
    const A=r=>word(r.i,j),B=r=>word(r.i+1,j),phase=r=>A(r), atom=r=>phase(r);
    ok(same(counts(rows,r=>[C(r),A(r)]),counts(rows,r=>[Cc(r),B(r)])),"stationary clock-word joining");stationarity++;
    const a=E(rows,A),g=HC(rows,A,C),info=I(rows,A,C,constant),pair=I(rows,A,atom,C),hAll=HC(rows,A,r=>[C(r),atom(r)]);
    const max=new Map();factors(b,BigInt(j*rows.length),max);
    ok(eq(sub(max,g),add(sub(max,a),info)),"clock conditional deficit");chain++;
    ok(eq(sub(max,hAll),add(add(sub(max,a),info),pair))&&eq(hAll,zero),"copy-atom coupling ledger");chain++;copy++;
    const fc=HC(rows,A,r=>[r.u,r.i,r.c]);ok(eq(fc,zero),"full clock singleton trap");fullClock++;
    ok(eq(HC(rows,A,r=>[C(r),A(r)]),zero),"phase-selected local lock");phaseLock++;
    if(clock==="independent"){ok(eq(g,a)&&eq(info,zero),"independent clock");clockIndependence++}
    if(type==="debruijn"&&j<=K){ok(eq(a,max),"uniform de Bruijn prefix");uniform++}
    if(j<=K){const next=HC(rows,r=>word(r.i,j+1),C),single=HC(rows,r=>word(r.i+j,1),C);
     ok(numeric(next,rows.length)<=numeric(add(g,single),rows.length)+1e-9,"conditional subadditivity from stationary finite counts");subadd++;
    }
    if(j===K){records.push({b,K,type,clock,rows:rows.length,wordEntropyBits:numeric(a,rows.length),conditionalEntropyBits:numeric(g,rows.length),clockInformationBits:numeric(info,rows.length),phaseSelectedEntropyBits:0,copyAtomConditionalBits:0})}
   }
   // Periodic output is determined by finite phase index at any length; entropy <= log T.
   const long=E(rows,r=>word(r.i,4*K+4)),state=E(rows,r=>r.i);ok(eq(long,state),"eventually periodic sequence phase recovery");rateControls++;
  }
 }
 // Independent vs copied Haar-grid strand at every fixed finite bin scale.
 let jointControls=0;
 for(const q of [4,16,64]){
  const rows=[];for(let s=0;s<q;s++)for(let u=0;u<q;u++)rows.push({s,u,h:(s+u)%q,c:(q-u)%q});
  const S=r=>r.s,H=r=>r.h,C=r=>r.c;
  ok(eq(I(rows,H,C,constant),zero)&&eq(HC(rows,S,r=>[H(r),C(r)]),zero),"normal-like independent replay pair");jointControls++;
  ok(eq(I(rows,H,C,S),E(rows,H)),"conditioning on original output produces maximal replay coupling");jointControls++;
  ok(eq(I(rows,H,C,r=>r.u),zero),"marker-conditioned replay correction deterministic");jointControls++;
  const locked=rows.filter(r=>r.s===0);
  ok(eq(I(locked,H,C,constant),E(locked,H)),"locked original full coupling");jointControls++;
 }
 return{stationarity,chain,fullClock,uniform,copy,phaseLock,subadd,rateControls,clockIndependence,jointControls,records};
}
console.log(JSON.stringify(entropyProbe(),null,2));
