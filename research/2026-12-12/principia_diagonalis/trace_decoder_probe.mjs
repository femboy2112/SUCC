// Exact affine collision-return and causal decoder regression; Node.js, no dependencies.
function decoderProbe(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const mod=(a,m)=>(a%m+m)%m;
 const vp=(x,p)=>{if(!x)throw Error("zero valuation");let k=0;while(x%p===0n){x/=p;k++}return k};
 let words=0,phaseChecks=0,fibers=0,mutations=0,returns=[];
 for(let m=1;m<=15;m++)for(let w=0;w<2**m;w++){
   let a=-1n,d=2n;
   for(let j=0;j<m;j++){let e=(w>>j)&1;a=e?3n*a+d:a;d*=2n}
   let D=a+d/2n;
   assert(D>0n&&D%2n===1n&&D<=3n**BigInt(m)-2n**BigInt(m),"exact return numerator");
   assert(vp(D,3n)<m,"return depth");
   words++;
 }
 for(let r=1;r<=10;r++){
   const q=3**r,h=(q+1)/2,c=(q-1)/2;
   const g0=z=>(z*h)%q,g1=z=>((3*z+1)*h)%q;
   for(let z=0;z<q;z++){
     const t=2n*BigInt(z)+1n;
     assert((g0(z)===g1(z))===(z===c),"unique collision");
     const v=vp(t,3n),d=z%3===1?1:0;
     assert((2*v-d>=2*r-1)===(z===c),"Eisenstein collision");
     phaseChecks++;
   }
   let dist=Array(q).fill(-1),queue=[g0(c)],best=-1;dist[queue[0]]=1;
   for(let i=0;i<queue.length;i++){
     let z=queue[i],d=dist[z];
     if(z===c){best=d;break;}
     for(let y of [g0(z),g1(z)])if(dist[y]<0){dist[y]=d+1;queue.push(y)}
   }
   assert(best>=r+1,"BFS return gap");returns.push([r,best]);
   if(r<=4){
     const m=8;
     for(let start=0;start<q;start++){
       const paths=new Map();
       for(let w=0;w<2**m;w++){
         let z=start,key=String(z),k=0,last=-r-1;
         for(let j=0;j<m;j++){
           let e=(w>>j)&1;
           if(z===c){assert(j-last>=r+1,"path separation");k++;last=j}
           z=e?g1(z):g0(z);key+=","+z;
         }
         const p=paths.get(key)||[0,k];
         assert(p[1]===k,"path erasure count");p[0]++;paths.set(key,p);
       }
       for(const [count,k] of paths.values()){assert(count===2**k,"fiber cardinality");fibers++}
     }
   }
   let z=0,y=0,count=0,last=-r-1;
   const lock="001110101101000101111001011000101";
   for(let j=0;j<4096;j++){
     const e=Number(lock[j%lock.length]);
     if(z===c){assert(j-last>=r+1,"mutation separation");last=j;count+=e;}
     z=e?g1(z):g0(z);
     const u=y===c?0:e;y=u?g1(y):g0(y);
     assert(z===y,"unmarked path invariant");
     mutations++;
   }
 }
 return {words,phaseChecks,fibers,mutations,shortestReturns:returns};
}
console.log(JSON.stringify(decoderProbe(),null,2));
