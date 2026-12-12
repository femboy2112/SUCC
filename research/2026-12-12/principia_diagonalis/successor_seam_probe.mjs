// Exact BigInt successor seam and ternary odometer regression. Node.js, no dependencies.
function successorSeamProbe(){
 const check=(v,m)=>{if(!v)throw Error(m)};
 const mod=(x,m)=>(x%m+m)%m;
 const v=(x,p)=>{if(x===0n)throw Error("zero");let k=0;while(x%p===0n){x/=p;k++}return k};
 const R=x=>4n*x+1n;
 let periods=0,residues=0,hexResidues=0,returns=0,repunitChecks=0,groupChecks=0,stopChecks=0;
 for(let r=1;r<=7;r++){
  const m=3n**BigInt(r);
  for(const x of [0n,1n,5n,13n,21n,-2n,-31n]){
   let y=mod(x,m),z=y,seen=new Set(),hex=new Set();
   for(let t=0n;t<m;t++){
    seen.add(String(y));hex.add(String(z));
    y=mod(R(y),m);z=mod(R(R(z)),m);
    residues++;hexResidues++;
   }
   check(BigInt(seen.size)===m && y===mod(x,m),"ternary cycle");
   check(BigInt(hex.size)===m && z===mod(x,m),"hex decimation cycle");
   periods+=2;
  }
 }
 for(const x of [0n,1n,5n,13n,21n,-2n,-31n]){
  let y=x;
  for(let t=0;t<=100;t++){
   let P=4n**BigInt(t),L=(P-1n)/3n;
   check(y===x+(3n*x+1n)*L,"repunit representation");
   check(3n*y+1n===P*(3n*x+1n),"literal signal scaling");
   if(t>0)check(v(y-x,3n)===v(BigInt(t),3n),"ternary return");
   check(v(3n*y+1n,2n)===2*t+v(3n*x+1n,2n),"binary resolution");
   y=R(y);repunitChecks++;
  }
  for(let r=0;r<=5;r++){
    let t=3n**BigInt(r),P=4n**t;
    let y=x+(3n*x+1n)*(P-1n)/3n;
    check(v(y-x,3n)===r,"exact 3adic return depth");
    check(v(3n*y+1n,2n)===2*Number(t)+v(3n*x+1n,2n),"binary at return");
    returns++;
  }
 }
 const L=t=>(4n**BigInt(t)-1n)/3n;
 for(let s=0;s<=32;s++)for(let t=0;t<=32;t++){
   check(L(s+t)===L(s)+L(t)+3n*L(s)*L(t),"group law");groupChecks++;
 }
 for(let t=1;t<=64;t++){
   let x=L(t);
   check(3n*x+1n===4n**BigInt(t),"root rail");
   if(t===1){check(x===1n,"root");continue}
   let j=0;
   while(x!==1n){x=x%2n?(3n*x+1n)/2n:x/2n;j++;check(j<=2*t,"termination cap")}
   check(j===2*t,"first hitting clock");stopChecks++;
 }
 return {periods,residues,hexResidues,returns,repunitChecks,groupChecks,stopChecks};
}
console.log(JSON.stringify(successorSeamProbe(),null,2));
