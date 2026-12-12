// Independent forward-affine/Machin/height/terminating-cylinder replay. Run: node slice_probe.mjs
function sliceProbe(){
 const assert=(x,label)=>{if(!x)throw Error(label)};
 const abs=x=>x<0n?-x:x;
 const mod=(x,m)=>(x%m+m)%m;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const F=(a,b=1n)=>{const g=gcd(a,b);return [a/g,b/g]};
 const add=([a,b],[c,d])=>F(a*d+b*c,b*d);
 const scale=([a,b],c,d=1n)=>F(a*c,b*d);
 const lt=([a,b],[c,d])=>a*d<c*b;
 const atan=(q,n)=>{let p=F(0n);for(let j=0n;j<n;j++)p=add(p,F(j%2n?-1n:1n,(2n*j+1n)*q**(2n*j+1n)));let v=add(p,F(n%2n?-1n:1n,(2n*n+1n)*q**(2n*n+1n)));return lt(p,v)?[p,v]:[v,p]};
 const inv=(a,m)=>{let r=m,s=mod(a,m),u=0n,v=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}assert(r===1n,"unit");return mod(u,m)};
 const affine=w=>{let A=1n,B=0n,M=1n;for(const e of w){const a=e==="1"?3n:1n;B=a*B+(e==="1"?M:0n);A*=a;M*=2n}return [A,B,M]};
 const res=w=>{const [A,B,M]=affine(w);return M===1n?0n:mod(-B*inv(A,M),M)};
 const T=x=>x%2n===0n?x/2n:(3n*x+1n)/2n;
 const [a,b]=atan(5n,128n),[c,d]=atan(239n,48n);
 const lo=add(a,scale(d,-1n,4n)),hi=add(b,scale(c,-1n,4n));
 const M=2n**256n,bucket=([x,y])=>x*M/y;
 assert(bucket(lo)===bucket(hi),"Machin prefix");
 const w=bucket(lo).toString(2).padStart(256,"0"),R=res(w);
 assert(bucket(lo).toString(16)==="3243f6a8885a308d313198a2e03707344a4093822299f31d0082efa98ec4e6c8","BBP source match");
 assert(R.toString(16)==="44e05180bd2aae40e479f2c52ae295013216cbc9c5b221dc90bfe36ef674bccc","backward decoder match");
 let liftChecks=0,words=0,terminationChecks=0;
 for(let n=1;n<=10;n++){
  const seen=new Set();
  for(let j=0;j<2**n;j++){
   const v=j.toString(2).padStart(n,"0"),[A,B,D]=affine(v),r=res(v);
   seen.add(String(r));
   for(const k of [0n,1n,7n]){
    let x=r+k*D;const z=x;for(const e of v){assert(x%2n===BigInt(e),"lift parity");x=T(x)}
    assert(D*x===A*z+B,"affine lift");liftChecks++;
   }
   if(n<=8){
    const s=v.split("1").length-1;let k=0n;
    if(s){const target=mod(B*inv(D,A),A);let p=1n;while(p!==target){p=2n*p%A;k++;assert(k<2n*3n**BigInt(s-1),"primitive root enumeration")}}
    while(D*2n**k<=B)k+=s?2n*3n**BigInt(s-1):1n;
    const y=2n**k,z=(D*y-B)/A;
    assert(z>0n && A*z+B===D*y && mod(z,D)===r,"terminating lift");
    let x=z;for(const e of v){assert(x%2n===BigInt(e),"terminating parity");x=T(x)}
    assert(x===y,"power of two endpoint");terminationChecks++;
   }
   words++;
  }
  assert(seen.size===2**n,"word bijection");
 }
 const rows=[];
 for(const n of [4,8,16,32,64,128,256]){
  const v=w.slice(0,n),[A,B,D]=affine(v),r=res(v);
  assert(mod(R,D)===r,"prefix nesting");
  assert(A<D&&B<(D-A)*r,"all positive lifts descend");
  rows.push({n,odd:v.split("1").length-1,residue:r.toString(16),floorThreshold:String(B/(D-A))});
 }
 const H=2n**127n;assert(2n*H*H<M,"Legendre bound");
 let x=R,y=M,p0=0n,p1=1n,q0=1n,q1=0n,convergents=0,candidates=[];
 while(y){const t=x/y;[x,y]=[y,x%y];[p0,p1]=[p1,t*p1+p0];[q0,q1]=[q1,t*q1+q0];convergents++;const numerator=R*q1-M*p1;if(q1%2n&&q1<=H&&abs(numerator)<=H)candidates.push([String(numerator),String(q1)])}
 assert(candidates.length===0,"rational reconstruction exclusion");
 return {words,liftChecks,terminationChecks,rows,convergents,excludedHeight:String(H),candidates};
}
console.log(JSON.stringify(sliceProbe(),null,2));
