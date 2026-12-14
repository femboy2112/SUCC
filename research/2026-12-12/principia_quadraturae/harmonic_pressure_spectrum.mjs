// BigInt parametric mincut peeling of actual harmonic Collatz sheets.
function actualPressureSpectrum(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const B=1n<<29n,A=1n<<40n;
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a||1n};
 const rat=(a,b)=>{let g=gcd(a,b);return [a/g,b/g]};
 const cmp=(x,y)=>x[0]*y[1]-y[0]*x[1];
 function weights(H){let w=Array.from({length:H},(_,i)=>A/BigInt(i+1)),s=w.reduce((x,y)=>x+y,0n),p=w.map(v=>v*B/s),r=Number(B-p.reduce((x,y)=>x+y,0n));ck(r>=0&&r<H,"round");for(let i=0;i<r;i++)p[i]++;return p}
 function T(x){let y=x%2?(3*x+1)/2:x/2;ck(Number.isSafeInteger(y),"actual step");return y}
 function indices(mask,K){let out=[];for(let j=0;j<K;j++)if(mask&(1n<<BigInt(j)))out.push(j);return out}
 function network(rows,Q,Y,a,b){
   let offset=rows.length+2,N=offset+Q.length,adj=Array.from({length:N},()=>[]),edges=[],total=rows.reduce((s,r)=>s+r.p,0n)*b,INF=total+1n;
   function add(i,j,c){adj[i].push({j,r:adj[j].length,c});adj[j].push({j:i,r:adj[i].length-1,c:0n});edges.push([i,j,c])}
   for(let i=0;i<rows.length;i++){add(0,i+2,rows[i].p*b);for(let j of indices(rows[i].mask&Y,Q.length))add(i+2,offset+j,INF)}
   for(let j of indices(Y,Q.length))add(offset+j,1,Q[j]*a);
   let lv=new Int32Array(N),pos=new Int32Array(N),q=new Int32Array(N),flow=0n;
   function dfs(i,c){if(i===1)return c;for(;pos[i]<adj[i].length;pos[i]++){let e=adj[i][pos[i]];if(e.c&&lv[e.j]===lv[i]+1){let v=dfs(e.j,e.c<c?e.c:c);if(v){e.c-=v;adj[e.j][e.r].c+=v;return v}}}return 0n}
   for(;;){lv.fill(-1);lv[0]=0;q[0]=0;let h=0,t=1;while(h<t){let i=q[h++];for(let e of adj[i])if(e.c&&lv[e.j]<0){lv[e.j]=lv[i]+1;q[t++]=e.j}}if(lv[1]<0)break;pos.fill(0);for(;;){let f=dfs(0,INF);if(!f)break;flow+=f}}
   // Maximal source-side mincut = complement of the vertices with a residual path to sink.
   let rev=new Uint8Array(N);rev[1]=1;q[0]=1;let h=0,t=1;
   while(h<t){let i=q[h++];for(let e of adj[i])if(!rev[e.j]&&adj[e.j][e.r].c){rev[e.j]=1;q[t++]=e.j}}
   ck(!rev[0],"no augmenting path");ck(edges.reduce((s,[i,j,c])=>s+(!rev[i]&&rev[j]?c:0n),0n)===flow,"maximal mincut");
   let selected=rows.filter((r,i)=>!rev[i+2]),p=selected.reduce((s,r)=>s+r.p,0n),mask=selected.reduce((s,r)=>s|(r.mask&Y),0n),v=indices(mask,Q.length).reduce((s,j)=>s+Q[j],0n);
   ck(p*b-a*v===total-flow,"max ratio oracle");
   return {selected,p,mask,v,D:total-flow};
 }
 let reports=[],flows=0,breakpoints=0;
 for(let H of [256,4096,16384]){
  const K=Math.sqrt(H),P=weights(H),Q=weights(K);
  for(let d of [32,64]){
   let hubs=new Map();
   for(let j=0;j<K;j++){let x=j+1;for(let i=0;i<=d;i++){hubs.set(x,(hubs.get(x)||0n)|(1n<<BigInt(j)));x=T(x)}}
   let groups=new Map();
   for(let i=0;i<H;i++){let x=i+1,mask=0n;for(let j=0;j<=d;j++){mask|=hubs.get(x)||0n;x=T(x)}groups.set(mask,(groups.get(mask)||0n)+P[i])}
   let missing=groups.get(0n)||0n,all=[...groups].filter(([m])=>m).map(([mask,p],id)=>({id,mask,p})),rows=all.slice(),Y=(1n<<BigInt(K))-1n,whole=Y,ls=[],prev=null;
   while(rows.length){
    let r=[0n,1n],last=null;
    for(;;){
     const f=network(rows,Q,Y,r[0],r[1]);flows++;
     ck(f.selected.length>0&&f.v>0n,"positive density block");
     if(f.D===0n){last=f;break}
     let next=rat(f.p,f.v);ck(cmp(next,r)>0n,"strict ratio increase");r=next;
    }
    ck(!prev||cmp(r,prev)<0n,"strict layer order");prev=r;
    ls.push({p:last.p,q:last.v,r,targets:indices(last.mask,K).length,rows:last.selected.length});
    const gone=new Set(last.selected.map(o=>o.id));rows=rows.filter(x=>!gone.has(x.id));Y&=~last.mask;
    ck(rows.every(o=>o.mask&Y),"residual legal rows");
   }
   ck(ls.reduce((s,x)=>s+x.p,0n)+missing===B,"mass");
   for(let c of [[1n,2n],[1n,1n],[5n,4n],[2n,1n],[4n,1n],...ls.map(x=>x.r)]){
    let D=c[1]*missing;for(let l of ls){let q=c[1]*l.p-c[0]*l.q;if(q>0n)D+=q}
    let f=network(all,Q,whole,c[0],c[1]);flows++;ck(D===f.D+c[1]*missing,"full sheet breakpoint");breakpoints++;
   }
   reports.push({H,K,d,missing:String(missing),capacity:String(B),layers:ls.map(l=>({p:String(l.p),q:String(l.q),rho:l.r.map(String).join("/"),density:Number(l.r[0])/Number(l.r[1]),targets:l.targets,rows:l.rows})),unusedTargets:indices(Y,K).length});
  }
 }
 return {flows,breakpoints,reports};
}
console.log(JSON.stringify(actualPressureSpectrum(),null,2));
