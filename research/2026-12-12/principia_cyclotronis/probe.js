// Standalone BigInt validation; no random data.
function probe(){
 const ct={firstHit:0,phase:0,wordGate:0,branch:0,logLedger:0,multiplicity:0,newton:0,partition:0,controls:0};
 const check=(p,k)=>{if(!p)throw Error(k);ct[k]++};
 const pow=(a,n)=>a**BigInt(n), T=(x,k=3n)=>x%2n?(k*x+1n)/2n:x/2n;
 function parents(y,k=3n){let out=[2n*y];if((2n*y-1n)%k===0n)out.push((2n*y-1n)/k);return out.filter(x=>x!==1n)}
 function slices(N,k=3n){let A=[[1n]];for(let n=0;n<N;n++)A.push(A[n].flatMap(y=>parents(y,k)));return A}
 function encode(x,n){let d=0n,r=0n,P=0n,s=0, num=1n,den=1n;for(let i=0;i<n;i++){
  let b=x%2n; d=2n*d+b;r+=b*pow(2n,i);P=pow(3n,Number(b))*P+b*pow(2n,i);
  if(b){s++;num*=3n*x+1n;den*=3n*x;}
  check(x!==1n,"firstHit");x=T(x);
 }check(x===1n,"firstHit");return {d,r,P,s,num,den}}
 const A=slices(28);let summary=[];
 for(let n=0;n<A.length;n++){
   let seen=new Set(),codes=new Set(),D=0n;
   if(n>=2)check(A[n].length<=3*A[n-2].length,"branch");
   if(n>=4)check(BigInt(A[n].length)>=pow(2n,Math.floor((n-4)/6)),"branch");
   for(const x of A[n]){
    check(!seen.has(String(x))&&x<=pow(2n,n),"firstHit");seen.add(String(x));D+=x;
    let f=encode(x,n);check(!codes.has(String(f.d)),"phase");codes.add(String(f.d));
    check(pow(2n,n)===pow(3n,f.s)*x+f.P,"wordGate");
    check(pow(2n,n)*f.den===pow(3n,f.s)*x*f.num,"logLedger");
    if(n){let g=encode(T(x),n-1);check(f.d%pow(2n,n-1)===g.d&&f.r===2n*g.r+x%2n,"phase")}
   }
   check(D>=BigInt(A[n].length)*BigInt(A[n].length+1)/2n,"branch");
   if([0,4,6,8,12,16,20,24,28].includes(n))summary.push({n,count:A[n].length,degree:String(D)});
 }
 for(let n=0;n<=13;n++){
  let roots=new Set(A[n].map(String));let valid=new Set();
  for(let d=0;d<2**n;d++){
   let P=0n,s=0,bb=[];for(let j=0;j<n;j++){let b=(d>>j)&1;bb.push(b);P=pow(3n,b)*P+BigInt(b)*pow(2n,j);s+=b;}
   let N=pow(2n,n)-P,M=pow(3n,s);
   if(N<=0n||N%M)continue;
   let x=N/M,z=x,first=true;
   for(let b of bb){check(z%2n===BigInt(b),"wordGate");if(z===1n)first=false;z=T(z)}
   check(z===1n,"wordGate");if(first)valid.add(String(x));
  }
  check(valid.size===roots.size&&[...valid].every(x=>roots.has(x)),"wordGate");
 }
 const r6=A[6].map(x=>encode(x,6).d).map(Number).sort((a,b)=>a-b);
 check(JSON.stringify(r6)===JSON.stringify([0,8,24,32]),"controls");
 check(r6.includes(8)&&!r6.includes(40),"controls"); // automorphism zeta64 -> zeta64^5
 function product(exps,M){let f=Array(M+1).fill(0n);f[0]=1n;for(let x of exps){let d=Number(x);if(d>M)continue;for(let j=M;j>=d;j--)f[j]-=f[j-d]}return f}
 function partition(exps,M){let f=Array(M+1).fill(0n);f[0]=1n;for(let x of exps){let d=Number(x);if(d>M)continue;for(let j=d;j<=M;j++)f[j]+=f[j-d]}return f}
 for(let n=0;n<=12;n++){
  let L=2**n,m=Array(L+1).fill(0);
  for(let x of A[n])for(let d=1;d<=Number(x);d++)if(Number(x)%d===0)m[d]++;
  let rec=Array(L+1).fill(0);let set=new Set(A[n].map(Number));for(let d=L;d>=1;d--){rec[d]=m[d];for(let k=2*d;k<=L;k+=d)rec[d]-=rec[k];check(rec[d]===Number(set.has(d)),"multiplicity")}
  let M=128,f=product(A[n],M),a=Array(M+1).fill(0n);
  for(let j=1;j<=M;j++){a[j]=-BigInt(j)*f[j];for(let k=1;k<j;k++)a[j]-=f[k]*a[j-k];
   let exact=A[n].filter(x=>BigInt(j)%x===0n).reduce((s,x)=>s+x,0n);check(a[j]===exact,"newton");}
 }
 for(let H of [0,4,8,12,16,20,24,28]){
  let M=256,all=Array.from({length:Math.floor((M-3)/12)+1},(_,j)=>BigInt(12*j+3));
  let certSet=new Set(A.slice(0,H+1).flat().map(String));
  let cert=all.filter(x=>certSet.has(String(x))),miss=all.filter(x=>!certSet.has(String(x)));
  let pa=product(all,M),pc=product(cert,M),Q=partition(miss,M);
  for(let j=0;j<=M;j++){let s=0n;for(let k=0;k<=j;k++)s+=pa[k]*Q[j-k];check(s===pc[j],"partition")}
  if(miss.length){let b=Number(miss[0]);check(Q.slice(1,b).every(x=>x===0n)&&Q[b]===1n,"partition")}
 }
 let x=13n;for(let j=0;j<7;j++)x=T(x,5n);check(x===13n,"controls"); // different 5x+1 cycle
 return {counts:ct,total:Object.values(ct).reduce((a,b)=>a+b,0),summary};
}
console.log(JSON.stringify(probe(),null,2));
