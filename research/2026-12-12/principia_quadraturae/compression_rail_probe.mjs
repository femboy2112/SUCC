// Exact integer rail packing and collision moments; entropy outputs are numerical diagnostics.
function railProbe(){
 const check=(v,msg)=>{if(!v)throw Error(msg)};
 const T=n=>n%2?(3*n+1)/2:n/2;
 const choose=(m,s)=>{let c=1;for(let i=1;i<=s;i++)c=c*(m-i+1)/i;return Math.round(c)};
 let words=0,fibers=0,rankChecks=0,momentChecks=0,independent=0;
 const samples=[];
 for(let m of [2,4,6,8,10,12,14,16,18,20]){
  const X=2**m, middle=m/2, maps=Array.from({length:m+1},()=>new Map());
  // Literal trajectories in increasing source order; no affine recursion used.
  for(let r=0;r<X;r++){
   let y=X+r,s=0;
   for(let j=0;j<m;j++){s+=y%2;y=T(y)}
   if(m>12&&s!==middle)continue;
   const G=3**s,z=y-G;
   check(z>=0&&z<G&&(s===0||z%3!==0),"endpoint register and unit");
   let a=maps[s].get(z);
   if(!a){a={min:r,max:r,d:0,rank1:0n,rank2:0n,disp1:0n,disp2:0n};maps[s].set(z,a)}
   let k=BigInt(a.d),d=BigInt(r-a.min);
   check(d>=k,"exclusion packing");
   a.rank1+=k;a.rank2+=k*k;a.disp1+=d;a.disp2+=d*d;a.d++;a.max=r;words++;rankChecks++;
   check(a.max-a.min<2**(m-s)||s===0,"carry range cap");
  }
  for(let s=0;s<=m;s++){
   if(m>12&&s!==middle)continue;
   const map=maps[s],N=BigInt(choose(m,s));let total=0n,C2=0n,C3=0n,R1=0n,R2=0n,D1=0n,D2=0n,entropy=0,max=0;
   for(let a of map.values()){
    let d=BigInt(a.d);total+=d;C2+=d*d;C3+=d*d*d;R1+=a.rank1;R2+=a.rank2;D1+=a.disp1;D2+=a.disp2;
    check(2n*a.rank1===d*(d-1n)&&6n*a.rank2===d*(d-1n)*(2n*d-1n),"per-fiber rank sums");
    check(a.disp1>=a.rank1&&a.disp2>=a.rank2,"physical-coordinate proxy");
    entropy+=a.d*Math.log(a.d);max=Math.max(max,a.d);fibers++;momentChecks+=2;
   }
   check(total===N&&2n*R1===C2-N&&6n*R2===2n*C3-3n*C2+N,"global moment identities");
   if(m<=12){
    // Independent literal word-convolution enumeration and modular endpoint formula.
    let count=new Map(),G=BigInt(3**s),P=BigInt(X);
    let inv=0n;if(G>1n){let z=1n;for(let j=0;j<m;j++)z=(z+(z%2n)*G)/2n;inv=z}
    for(let code=0;code<X;code++){
     let b=0n,k=0;for(let j=0;j<m;j++){let e=(code>>j)&1;if(e){b=3n*b+(1n<<BigInt(j));k++}}
     if(k!==s)continue;
     let z=Number(b*inv%G);count.set(z,(count.get(z)||0)+1);
    }
    check(count.size===map.size,"independent support");
    for(let [z,v] of count){check(map.get(z).d===v,"independent multiplicity");independent++}
   }
   if(s===middle){
    const U=2*3**(s-1),Nn=Number(N);
    const deficit=Math.log(U)-Math.log(Nn)+entropy/Nn;
    samples.push({m,s,words:Nn,unitCells:U,occupied:map.size,maxMultiplicity:max,collisionPairs:String(C2),meanRank:Number(R1)/Nn,meanDisplacement:Number(D1)/Nn,deficitNats:deficit,deficitPerOdd:deficit/s});
   }
  }
 }
 // A sharp abstract concentrated occupancy control, capacity does not force low pressure.
 const c=[8,0,0,0];check(c.reduce((a,b)=>a+b,0)===8&&Math.max(...c)===8,"concentrated control");
 return {words,fibers,rankChecks,momentChecks,independent,samples};
}
console.log(JSON.stringify(railProbe(),null,2));
