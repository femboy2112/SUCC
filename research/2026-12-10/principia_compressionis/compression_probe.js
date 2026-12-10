"use strict";
function run(){
  const counts={},cases=[],mutations={};
  function ok(k,v){if(!v)throw Error("FAIL "+k);counts[k]=(counts[k]||0)+1}
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
  const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("division by zero");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
  const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),neg=a=>[-a[0],a[1]],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
  const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
  const zero=(m,n)=>Array.from({length:m},()=>Array(n).fill(0n));
  const sub=(A,r,c)=>r.map(i=>c.map(j=>A[i][j]));
  const mm=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((s,x,k)=>s+x*B[k][j],0n)));
  const rank=A=>{if(!A.length||!A[0].length)return 0;A=A.map(r=>r.slice());let d=0;for(let c=0;c<A[0].length&&d<A.length;c++){let p=A.findIndex((r,i)=>i>=d&&r[c]!==0n);if(p<0)continue;[A[d],A[p]]=[A[p],A[d]];for(let i=d+1;i<A.length;i++){if(!A[i][c])continue;let a=A[d][c],b=A[i][c];A[i]=A[i].map((x,j)=>a*x-b*A[d][j]);let g=A[i].reduce(gcd,0n);if(g>1n)A[i]=A[i].map(x=>x/g)}d++}return d};
  // A[target][source]. Parallel successor and divisor channels remain counted.
  function fan(N){let A=zero(N,N);for(let i=1;i<=N;i++){if(i<N)A[i][i-1]++;for(let d=2;d*i<=N;d++)A[d*i-1][i-1]++}return A}
  function mirror(A){return A.map((row,i)=>row.map((_,j)=>{let n=A[j][i]*fact(j+1),d=fact(i+1);if(n%d)throw Error("nonintegral fixture");return n/d}))}
  // Independent direct walk enumeration with first return to retained boundary.
  function paths(A,B){const N=A.length,R=B.map(()=>B.map(()=>Array(N+1).fill(0n))),lookup=new Map(B.map((i,j)=>[i,j]));
    for(let b=0;b<B.length;b++){
      function walk(u,k,w){if(k&&lookup.has(u)){R[lookup.get(u)][b][k]+=w;return}if(k>=N)throw Error("not DAG");for(let v=0;v<N;v++)if(A[v][u])walk(v,k+1,w*A[v][u])}
      walk(B[b],0,1n);
    }return R}
  // Exact polynomial star-mesh elimination on a DAG; zero constant, no self loops.
  function eliminate(A,B,order){const N=A.length,P=A.map(r=>r.map(x=>{let p=Array(N+1).fill(0n);p[1]=x;return p})),live=new Set(A.map((_,i)=>i));
    for(let v of order){if(!live.has(v)||B.includes(v))throw Error("bad elimination");if(P[v][v].some(Boolean))throw Error("loop pivot");
      for(let i of live)if(i!==v)for(let j of live)if(j!==v){for(let a=1;a<=N;a++)if(P[i][v][a])for(let b=1;b<=N;b++)if(P[v][j][b]){if(a+b>N)throw Error("degree overflow");P[i][j][a+b]+=P[i][v][a]*P[v][j][b]}}
      live.delete(v)
    }return B.map(i=>B.map(j=>P[i][j]))}
  function markov(A,B,I){const n=I.length;if(!n)return [];let X=sub(A,I,B),C=sub(A,B,I),T=sub(A,I,I),hs=[];for(let k=0;k<n;k++){hs.push(mm(C,X));X=mm(T,X)}ok("nilpotent_tail",mm(C,X).every(r=>r.every(x=>x===0n)));return hs}
  function hankel(hs,b){const n=hs.length;return Array.from({length:n*b},(_,i)=>Array.from({length:n*b},(_,j)=>hs[Math.floor(i/b)+Math.floor(j/b)]?.[i%b][j%b]??0n))}
  for(let N=3;N<=15;N++){let A=fan(N),G=mirror(A);for(let B of [[0,N-1],[0,Math.floor(N/2),N-1],[1,N-1]]){
    let I=Array.from({length:N},(_,i)=>i).filter(i=>!B.includes(i)),P=paths(A,B),E=eliminate(A,B,I),F=eliminate(A,B,I.slice().reverse()),R=paths(G,B),S=eliminate(G,B,I);
    const hs=markov(A,B,I);
    for(let i=0;i<B.length;i++)for(let j=0;j<B.length;j++)for(let k=0;k<=N;k++){let v=P[i][j][k];ok("walk_vs_elimination",v===E[i][j][k]);ok("order_independence",v===F[i][j][k]);ok("gamma_mirror",R[j][i][k]*fact(B[j]+1)===v*fact(B[i]+1));ok("mirror_elimination",R[i][j][k]===S[i][j][k]);let m=k===0?0n:k===1?A[B[i]][B[j]]:hs[k-2]?.[i][j]??0n;ok("markov_vs_walk",v===m)}
    const h=rank(hankel(hs,B.length)),staticRank=rank(P.map(r=>r.map(p=>p.reduce((a,b)=>a+b,0n))));ok("hankel_upper_bound",h<=I.length);
    if(B.length===2&&B[0]===0){ok("full_hidden_memory",h===N-2);ok("static_rank_one",staticRank===1);ok("longest_successor_path",P[1][0][N-1]===2n);cases.push({N,boundary:[1,N],static_rank:staticRank,hankel_rank:h,walk_polynomial:P[1][0].map(String)})}
  }}
  // Equal static response; different delays. Direct edge versus a two-edge path.
  const X=[[0n,0n,0n],[0n,0n,0n],[1n,0n,0n]],Y=[[0n,0n,0n],[1n,0n,0n],[0n,1n,0n]];
  const px=paths(X,[0,2])[1][0],py=paths(Y,[0,2])[1][0];ok("static_delay_alias",px.reduce((a,b)=>a+b,0n)===py.reduce((a,b)=>a+b,0n)&&px[1]!==py[1]);mutations.static_delay_alias={direct:px.map(String),hidden:py.map(String)};
  // Independent BBP source recurrence and perturbation transfer; rational arithmetic.
  function r(n){let a=BigInt(8*n);return add(add(Q(4n,a-7n),Q(-2n,a-4n)),add(Q(-1n,a-3n),Q(-1n,a-2n)))}
  function trace(tape,s=Q(0)){let out=[s];for(let v of tape)out.push(add(mul(Q(16),out[out.length-1]),v));return out}
  const source=Array.from({length:32},(_,i)=>r(i+1)),u=trace(source);
  ok("source_first",eq(source[0],Q(47,15)));ok("source_second",eq(source[1],Q(106,819)));
  for(let n=1;n<=source.length;n++){
    let sum=Q(0);for(let j=1;j<=n;j++)sum=add(sum,mul(Q(16n**BigInt(n-j)),source[j-1]));ok("source_path_expansion",eq(u[n],sum));
    let T=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>j<=i?16n**BigInt(i-j):0n));ok("full_tape_rank",rank(T)===n);
    for(let cut=1;cut<n;cut++)ok("chronological_cross_rank",rank(sub(T,Array.from({length:n-cut},(_,i)=>cut+i),Array.from({length:cut},(_,i)=>i)))===1);
  }
  for(let j=0;j<31;j++){let t=source.slice(),delta=Q(BigInt(j+1),17);t[j]=add(t[j],delta);t[j+1]=add(t[j+1],neg(mul(Q(16),delta)));let v=trace(t);ok("endpoint_forcing_alias",eq(v[32],u[32])&&!eq(v[j+1],u[j+1]));for(let i=j+2;i<=32;i++)ok("post_mutation_rejoins",eq(v[i],u[i]))}
  for(let cut=1;cut<=30;cut++){let a=source.slice(0,cut),b=source.slice(cut),prefix=trace(a).at(-1);ok("authenticated_boundary_composition",eq(trace(b,prefix).at(-1),u[32]));let changed=add(prefix,Q(1,19));ok("boundary_seed_detected",!eq(trace(b,changed).at(-1),u[32]))}
  return {scope:"Exact standalone BigInt/Fraction-pair replay; no native suite or independent referee",counts,cases,mutations,source_steps:32};
}
console.log(JSON.stringify(run(), null, 2));
