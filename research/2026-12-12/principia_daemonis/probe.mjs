// Exact finite controls for behavioral equivalence, stealth capacity, entropy ledgers and source anchoring.
function probe(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const range=n=>Array.from({length:n},(_,i)=>i);
 function tuples(n,k){return Array.from({length:n**k},(_,i)=>{let a=[];for(let j=0;j<k;j++){a.push(i%n);i=Math.floor(i/n)}return a;});}
 let machines=0,pairs=0,refinementRounds=0;
 for(let n=1;n<=3;n++)for(const t of tuples(n+1,2*n))for(const o of tuples(2,n)){
   // n is unavailable; two deterministic partial action maps.
   let p=o.slice();
   for(;;){
     let keys=range(n).map(x=>[o[x],...range(2).map(a=>t[2*x+a]===n?"!":p[t[2*x+a]])].join(","));
     let next=keys.map(k=>keys.indexOf(k));
     refinementRounds++;
     if(range(n).every(x=>range(n).every(y=>(p[x]===p[y])===(next[x]===next[y])))){p=next;break;}
     p=next;
   }
   for(let x=0;x<n;x++)for(let y=0;y<n;y++){
     let queue=[[x,y]],seen=new Set(),different=false;
     for(let j=0;j<queue.length;j++){
       let [u,v]=queue[j],key=u+":"+v;if(seen.has(key))continue;seen.add(key);
       if(o[u]!==o[v]){different=true;break;}
       for(let a=0;a<2;a++){
         let u2=t[2*u+a],v2=t[2*v+a];
         if((u2===n)!==(v2===n)){different=true;break;}
         if(u2!==n)queue.push([u2,v2]);
       }
       if(different)break;
     }
     ok((p[x]===p[y])===!different,"behavioral quotient");pairs++;
   }
   machines++;
 }
 let packCases=0,occupancies=0;
 for(let c=1;c<=5;c++)for(let bins=1;bins<=6;bins++)for(let d=1;d<=Math.min(c*bins,19);d++){
   let q=Math.floor(d/c),rem=d%c;
   const power=x=>x===0?1n:BigInt(x)**BigInt(x);
   const optimum=power(c)**BigInt(q)*power(rem);
   let best=0n;
   function visit(i,left,prod){
     if(i===bins){if(left===0){occupancies++;if(prod>best)best=prod;}return}
     for(let x=Math.max(0,left-c*(bins-i-1));x<=Math.min(c,left);x++)visit(i+1,left-x,prod*power(x));
   }
   visit(0,d,1n);ok(best===optimum,"entropy packing");packCases++;
 }
 let liftCases=0,decoded=0;
 for(let b=2;b<=5;b++)for(let n=2;n<=5;n++)for(const w of tuples(3,n)){
   if(w.every(x=>x===0))continue;
   for(let L=1;L<=3;L++){
     let B=b**L,M=n*B,N=w.reduce((x,y)=>x+y,0);
     // E=(K*n+X) with K uniform, X retained as residue mod n.
     let P=range(M).map(j=>w[j%n]);
     let sum=P.reduce((x,y)=>x+y,0);ok(sum===B*N,"normalization");
     for(let x=0;x<n;x++){ok(range(B).reduce((z,k)=>z+P[k*n+x],0)===B*w[x],"decoder");decoded++}
     // TV from uniform: compare integer numerators, denominators cancel.
     let tv=P.reduce((a,v)=>a+Math.abs(n*v-N),0);
     ok(tv===B*w.reduce((a,v)=>a+Math.abs(n*v-N),0),"TV conservation");
     // Coarse K marginal is uniform, even when input is locked.
     for(let k=0;k<B;k++)ok(P.slice(k*n,(k+1)*n).reduce((a,v)=>a+v,0)===N,"coarse blindness");
     liftCases++;
   }
 }
 // Exact logarithmic coefficient arithmetic in units of unnormalized counts.
 const add=(a,b,scale=1)=>{let c=new Map(a);for(let [k,v] of b){let z=(c.get(k)||0)+scale*v;if(z)c.set(k,z);else c.delete(k)}return c};
 const log=(n,c=1)=>{let z=new Map();for(let p=2;p<=n;p++)while(n%p===0){z.set(p,(z.get(p)||0)+c);n/=p}return z};
 const entropy=counts=>{let N=counts.reduce((a,b)=>a+b,0),z=log(N,N);for(let c of counts)if(c)z=add(z,log(c,c),-1);return z};
 const marg=(c,m,n,axis)=>range(axis===0?m:n).map(i=>range(axis===0?n:m).reduce((a,j)=>a+c[axis===0?i*n+j:j*n+i],0));
 let thermalCases=0,correlatedCases=0;
 // All 2x3 arrays with integer counts 1..3; every cyclic shift permutation.
 for(const w of tuples(3,6)){
   let counts=w.map(x=>x+1),N=counts.reduce((a,b)=>a+b,0);
   let X=marg(counts,2,3,0),B=marg(counts,2,3,1);
   let Hi=entropy(counts),Hx=entropy(X),Hb=entropy(B),I0=add(add(Hx,Hb),Hi,-1);
   if(I0.size)correlatedCases++;
   for(let shift=0;shift<6;shift++){
     let out=range(6).map(i=>counts[(i+shift)%6]),Y=marg(out,2,3,0),E=marg(out,2,3,1);
     let Hy=entropy(Y),He=entropy(E),I1=add(add(Hy,He),entropy(out),-1);
     let lhs=add(He,Hb,-1),rhs=add(add(add(Hx,Hy,-1),I1),I0,-1);
     ok(add(lhs,rhs,-1).size===0,"entropy ledger");
     // gamma=B/N; βQ=-Σ (E-B) log gamma. NβQ exact prime log coefficients.
     let heat=new Map(),D=new Map();
     for(let j=0;j<3;j++){heat=add(heat,log(B[j],B[j]-E[j]));D=add(D,log(E[j],E[j]));D=add(D,log(B[j],E[j]),-1)}
     ok(add(heat,add(rhs,D),-1).size===0,"thermal equality");
     thermalCases++;
   }
 }
 // Anchors: same derivative, differing affine forcing; loop is unit translation.
 let holonomy=0;
 for(let a=2;a<=7;a++)for(let b=2;b<=7;b++)for(let x=-15;x<=15;x++){
   const fg=a*(b*x+1),gf=b*(a*x)+1;
   ok(fg-gf===a-1,"affine mismatch");holonomy++;
 }
 // Exact BBP recurrence with different seed; common derivative, normalized seed recovered.
 function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
 const f=(a,b=1n)=>{let g=gcd(a,b);return [a/g,b/g]};
 const plus=(a,b)=>f(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const mul=(a,b)=>f(a[0]*b[0],a[1]*b[1]);
 const eq=(a,b)=>a[0]*b[1]===a[1]*b[0];
 let anchors=0;
 for(let seed of [f(1n,16n),f(-1n,256n),f(7n,13n),f(0n)]){
   let u=f(0n),v=seed;
   for(let n=1n;n<=32n;n++){
     let r=[f(4n,8n*n-7n),f(-2n,8n*n-4n),f(-1n,8n*n-3n),f(-1n,8n*n-2n)].reduce(plus,f(0n));
     u=plus(mul(f(16n),u),r);v=plus(mul(f(16n),v),r);
     let delta=plus(v,mul(f(-1n),u));
     ok(eq(delta,mul(f(16n**n),seed)),"BBP source anchor");
     anchors++;
   }
 }
 return {machines,pairs,refinementRounds,packCases,occupancies,liftCases,decoded,thermalCases,correlatedCases,holonomy,anchors};
}
console.log(JSON.stringify(probe(),null,2));
