// Certified finite harmonic-pressure experiment: exact integer proxy capacities and min-cut checks.
function harmonicPressureProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const B=2**29,A=1n<<40n;
 const T=n=>{ck(Number.isSafeInteger(n)&&n>0,"actual integer");const z=n%2?(3*n+1)/2:n/2;ck(Number.isSafeInteger(z),"safe step");return z};
 function path(n,d){let p=new Set([n]);for(let k=0;k<d;k++){n=T(n);p.add(n)}return p}
 function weights(H){
  let w=Array.from({length:H},(_,i)=>A/BigInt(i+1)),S=w.reduce((a,b)=>a+b,0n),p=w.map(v=>Number(v*BigInt(B)/S)),R=B-p.reduce((a,b)=>a+b,0);
  ck(R>=0&&R<H,"rounding remainder");for(let i=0;i<R;i++)p[i]++;
  ck(p.reduce((a,b)=>a+b,0)===B&&p.every(v=>v>0),"probability mass");return p;
 }
 function maxFlow(N,edges){
  let adj=Array.from({length:N},()=>[]);
  for(const [i,j,c] of edges){ck(Number.isSafeInteger(c)&&c>=0,"integer capacity");adj[i].push({j,r:adj[j].length,c});adj[j].push({j:i,r:adj[i].length-1,c:0})}
  let level=new Int32Array(N),pos=new Int32Array(N),queue=new Int32Array(N),f=0;
  function dfs(i,c){if(i===1)return c;for(;pos[i]<adj[i].length;pos[i]++){let e=adj[i][pos[i]];if(e.c>0&&level[e.j]===level[i]+1){let v=dfs(e.j,Math.min(c,e.c));if(v){e.c-=v;adj[e.j][e.r].c+=v;return v}}}return 0}
  for(;;){level.fill(-1);level[0]=0;queue[0]=0;let h=0,t=1;while(h<t){let i=queue[h++];for(let e of adj[i])if(e.c&&level[e.j]<0){level[e.j]=level[i]+1;queue[t++]=e.j}}if(level[1]<0)break;pos.fill(0);for(;;){let v=dfs(0,Number.MAX_SAFE_INTEGER);if(!v)break;f+=v}}
  let cut=edges.reduce((s,[i,j,c])=>s+(level[i]>=0&&level[j]<0?c:0),0);ck(cut===f,"exact min cut");return {f,level};
 }
 let rows=[],checks=0,paths=0,edgeCount=0;
 for(let H of [64,256,1024,4096,16384]){
  let K=Math.sqrt(H),P=weights(H),Q=weights(K);ck(Number.isInteger(K),"square height");
  const err=(H+K)*(1/Number(A)+1/B);
  let old=B;
  for(let d of [0,4,8,16,32,64]){
   let hubs=new Map(),targetPaths=[],base=2+H+K;
   for(let z=1;z<=K;z++){let p=path(z,d);targetPaths.push(p);for(let y of p)if(!hubs.has(y))hubs.set(y,base+hubs.size);paths+=p.size}
   let srcPaths=[],missing=0,missingRows=0;
   for(let n=1;n<=H;n++){let p=[...path(n,d)].filter(y=>hubs.has(y));srcPaths.push(p);paths+=d+1;if(!p.length){missing+=P[n-1];missingRows++}}
   // A source or target with one common witness creates a lawful actual cospan.
   let pressure=[];
   const ratios=(H<=4096||d===0||d===64)?[[1,2],[1,1],[5,4],[2,1],[4,1]]:[[1,1]];
   for(let [a,b] of ratios){
    let cap=B*b,edges=[];
    for(let i=0;i<H;i++){edges.push([0,2+i,b*P[i]]);for(let w of srcPaths[i])edges.push([2+i,hubs.get(w),cap]);}
    for(let j=0;j<K;j++){let t=2+H+j;edges.push([t,1,a*Q[j]]);for(let w of targetPaths[j])edges.push([hubs.get(w),t,cap]);}
    let {f,level}=maxFlow(base+hubs.size,edges),D=cap-f;
    let Arows=0,Ycols=0;for(let i=0;i<H;i++)if(level[2+i]>=0)Arows+=b*P[i];for(let j=0;j<K;j++)if(level[2+H+j]>=0)Ycols+=a*Q[j];
    ck(Arows-Ycols===D&&D>=b*missing,"Hall cut and empty row lower bound");
    if(a===b){ck(D<=old,"depth monotonic");old=D}
    pressure.push({c:`${a}/${b}`,deficitUnits:D,denom:cap,approx:D/cap,errorBound:(H*(1/Number(A)+1/B))+a/b*K*(1/Number(A)+1/B)});
    checks++;edgeCount+=edges.length;
   }
   rows.push({H,K,d,emptyRows:missingRows,missingUnits:missing,missingApprox:missing/B,weightErrorBound:err,pressure});
  }
 }
 return {B,proxyDenom:String(A),checks,paths,edgeCount,rows};
}
console.log(JSON.stringify(harmonicPressureProbe(),null,2));
