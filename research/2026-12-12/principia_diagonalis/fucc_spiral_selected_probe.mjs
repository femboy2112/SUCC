// Exact mirror rail and source-selected gap prefix checks. Node.js, no dependencies.
function selectedProbe(){
 const check=(b,m)=>{if(!b)throw Error(m)};
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 const mod=(a,m)=>(a%m+m)%m;
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const f=(a,b=1n)=>{let g=gcd(a,b);return [a/g,b/g]};
 const add=([a,b],[c,d])=>f(a*d+b*c,b*d);
 const mul=([a,b],[c,d])=>f(a*c,b*d);
 const eq=([a,b],[c,d])=>a*d===b*c;
 const I=(y,e)=>e===0?mul(y,f(2n)):mul(add(mul(y,f(2n)),f(-1n)),f(1n,3n));
 // Independent rational backward complement on terminating endpoints.
 const omega=x=>{let w=[];for(let j=0;x!==1n;j++){check(j<2000,"cap");w.push(Number(x%2n));x=T(x)}let y=f(2n);for(let j=w.length-1;j>=0;j--)y=I(y,1-w[j]);return y};
 let mirrorChecks=0;
 for(let y=1n;y<64n;y+=2n)if(y%3n!==0n){
  let v=omega(y),k0=y%3n===1n?2:1,x=((1n<<BigInt(k0))*y-1n)/3n;
  for(let t=0;t<12;t++){
   const k=k0+2*t,u=omega(x);
   check(eq(add(u,f(2n)),mul(mul(f(2n),f(2n**BigInt(k-1),3n**BigInt(k-1))),add(v,f(1n)))),"mirror affine");
   const uNext=omega(4n*x+1n);
   check(eq(add(uNext,f(2n)),mul(f(4n,9n),add(u,f(2n)))),"mirror scale");
   x=4n*x+1n;mirrorChecks++;
  }
 }
 const tape=BigInt("0x3243f6a8885a308d313198a2e03707344a4093822299f31d0082efa98ec4e6c8").toString(2).padStart(256,"0");
 const positions=Array.from(tape.matchAll(/1/g),x=>x.index);
 const gaps=positions.slice(1).map((x,i)=>x-positions[i]);
 const pow=(x,k)=>x**BigInt(k);
 const inv=(a,m)=>{let r0=a,r1=m,t0=1n,t1=0n;while(r1){let q=r0/r1;[r0,r1]=[r1,r0-q*r1];[t0,t1]=[t1,t0-q*t1]}check(r0===1n,"inverse");return mod(t0,m)};
 let B=0n,K=0, gates=0, previousR=0n;
 for(let m=1;m<=gaps.length;m++){
   B=3n*B+pow(2n,K);K+=gaps[m-1];
   let M=pow(3n,m),P=pow(2n,K),R=mod(B*inv(P,M),M);
   check(R%3n!==0n,"unit gate");
   let y=R;if(y%2n===0n)y+=M;
   let x=(P*y-B)/M;
   check(x>0n&&x%2n===1n,"positive lift");
   for(let i=0;i<m;i++){let d=3n*x+1n,k=gaps[i];check(d%pow(2n,k)===0n&&(d/pow(2n,k))%2n===1n,"gap");x=d/pow(2n,k)}
   check(x===y,"endpoint");gates++;
   previousR=R;
 }
 const hist={};for(let k of gaps)hist[k]=(hist[k]||0)+1;
 return {mirrorChecks,gates,firstOne:positions[0],lastOne:positions.at(-1),totalGaps:gaps.length,totalClocks:K,gapCounts:hist,terminalResidue:previousR.toString(),modulus:pow(3n,gaps.length).toString()};
}
console.log(JSON.stringify(selectedProbe(),null,2));
