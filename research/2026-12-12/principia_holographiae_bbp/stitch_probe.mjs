// Independent exact phase-stitching controls using raw BBP angles and separately specified finite code periods.
function probe(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,Q(-b[0],b[1])),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),frac=a=>Q((a[0]%a[1]+a[1])%a[1],a[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 let x=Q(0),raw=[];
 for(let n=1n;n<=100n;n++){
   let r=[Q(4,8n*n-7n),Q(-2,8n*n-4n),Q(-1,8n*n-3n),Q(-1,8n*n-2n)].reduce(add,Q(0));
   x=frac(add(mul(Q(16),x),r));raw.push(x);
 }
 let graphs=0,edges=0,decoders=0,cuts=0,phasePairs=0;
 for(let s=2;s<=45;s++)for(const ds of [[2,3,5,7],[4,6,9,10],[6,10,14,22],[5,7,11,13],[3,4,5,7,11]]){
   const lcm=(a,b)=>a*b/Number(gcd(BigInt(a),BigInt(b)));
   if(s<2*Math.max(...ds)||ds.some((_,i)=>ds.filter((_,j)=>i!==j).reduce(lcm,1)<s))continue;
   const labels=Array.from({length:s},(_,i)=>ds.map(d=>i%d));
   const phases=raw.slice(37,37+s);
   const adj=Array.from({length:s},()=>[]);
   for(let omit=0;omit<ds.length;omit++){
     let A=labels.map(v=>v.filter((_,i)=>i!==omit).join(":"));
     ok(new Set(A).size===s,"retained injectivity");cuts++;
     for(let i=0;i<s;i++)for(let j=i+1;j<s;j++){
       let same=labels[i][omit]===labels[j][omit];
       ok(same===(i%ds[omit]===j%ds[omit]),"exact erasure mask");phasePairs++;
       if(same){adj[i].push([j,frac(sub(phases[j],phases[i]))]);adj[j].push([i,frac(sub(phases[i],phases[j]))]);edges++;}
     }
   }
   let g=ds.reduce((a,b)=>Number(gcd(BigInt(a),BigInt(b)))),value=Array(s).fill(null),comps=0;
   for(let i=0;i<s;i++)if(value[i]===null){
     value[i]=Q(0);comps++;
     let queue=[i];
     for(let at=0;at<queue.length;at++){
       let j=queue[at];
       ok(j%g===i%g&&eq(value[j],frac(sub(phases[j],phases[i]))),"phase recovery");decoders++;
       for(let [k,d] of adj[j]){
         let v=frac(add(value[j],d));
         if(value[k]===null){value[k]=v;queue.push(k);}
         else ok(eq(value[k],v),"loop coherence");
       }
     }
   }
   ok(comps===g,"components");graphs++;
 }
 // Independent candidate enumeration and lag multiplicity; retain no-rail case.
 let banks=[];
 for(let B of [1024,4096,8192,16384,65536,131072,262144]){
   const N=2*B-1,s=N-(B+B/4)+1;
   let ps=[],ds=[];
   for(let p=Math.floor(Math.sqrt(8*B))+1;p*p<=8*(B+Math.floor(B/8))-7;p++){
     let prime=p>2;for(let a=2;a*a<=p;a++)if(p%a===0){prime=false;break;}
     if(!prime)continue;ps.push(p);let d=1,v=16%p;while(v!==1){v=v*16%p;d++;}ds.push(d);
   }
   const count=new Uint16Array(s);
   for(let d of ds)for(let j=d;j<s;j+=d)count[j]++;
   let max=0;for(let n of count)max=Math.max(max,n);
   banks.push({B,rails:ps.length,orders:ds,worst:max});
 }
 ok(banks[0].rails===0,"empty finite bank control");
 return {graphs,edges,decoders,cuts,phasePairs,banks};
}
console.log(JSON.stringify(probe(),null,2));
