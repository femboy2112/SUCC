// Run: node tape_probe.js. Exact rational, source-clock and memory checks.
function tapeProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},mod=(a,m)=>((a%m)+m)%m,abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ok(b>0n,"den");const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),ceil=([a,b])=>-floor([-a,b]),frac=a=>sub(a,R(floor(a)));
 const pw=n=>16n**BigInt(n);
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"inverse");return mod(x,m)}
 const residue=(a,m)=>mod(a[0]*inv(a[1],m),m);
 function r(n){let t=BigInt(n);return R(120n*t*t-89n*t+16n,(2n*t-1n)*(4n*t-1n)*(8n*t-7n)*(8n*t-3n))}
 function orig(n){let t=BigInt(n);return [[4n,8n*t-7n],[-2n,8n*t-4n],[-1n,8n*t-3n],[-1n,8n*t-2n]].reduce(add,R(0))}
 const cycles=[];let comparisons=0,resetComparisons=0;
 for(let k=1;k<=3;k++){
  let M=pw(k),N=Number(M),F=[],seen=new Set();
  for(let n=0;n<N;n++){
    let a=0n;for(let j=0;j<k;j++)a=mod(a+pw(j)*residue(r(n-j),M),M);
    ok(!seen.has(String(a)),"permutation");seen.add(String(a));F.push(a);
  }
  ok(F[0]===0n,"zero anchor finite");
  const S=new Array(N);
  let u=0n;
  for(let n=0;n<N;n++){
    const x=F[n],y=F[(n+1)%N];
    ok(x===u&&y===mod(16n*x+residue(r(n+1),M),M),"selected affine path");
    u=y;S[Number(x)]=y;comparisons++;
  }
  ok(new Set(S.map(String)).size===N,"autonomous permutation");
  let a=Array.from({length:N},(_,j)=>BigInt(j)),sizes=[N];
  for(let n=1;n<=k;n++){
    a=a.map(v=>mod(16n*v+residue(r(n),M),M));
    const size=new Set(a.map(String)).size;
    ok(size===Number(pw(k-n)),"external clock collapse");
    for(let j=0;j<N;j++){ok(mod(a[j]-F[n],M)===mod(pw(n)*BigInt(j),M),"seed difference");resetComparisons++;}
    sizes.push(size);
  }
  cycles.push({k,states:N,externalDistinctCounts:sizes,autonomousDistinctCount:N});
 }
 const N=128,H=80,scale=pw(N+4);let lo=0n;const U=[R(0)];
 for(let n=1;n<=N;n++){
   const f=r(n);ok(eq(f,orig(n))&&f[0]>0n,"source agreement");
   lo+=floor(mul(R(pw(N+4-n)),f));U.push(add(mul(R(16),U[n-1]),f));
 }
 const hi=lo+BigInt(N)+ceil(mul(R(pw(4),15),r(N+1))),xl=R(lo,scale),xh=R(hi,scale);
 const seeds=[R(0),R(1,3),R(2,15),R(4,5),R(6,7),...Array.from({length:30},(_,i)=>R(i+1,31)),R(2,37)];
 let prefixes=0,carries=0,changed=0,seams=0,internalSeams=0,ambiguous=0,memoryChecks=0,firstInternal=null,blankPrefix="";
 for(const s of seeds){
  let previous=null;
  for(let n=0;n<=H;n++){
    let bs=mul(R(pw(n)),s),u=add(U[n],bs),W=floor(u),Tlo=sub(mul(R(pw(n)),xl),U[n]),Thi=sub(mul(R(pw(n)),xh),U[n]);
    ok(Tlo[0]>0n&&floor(Thi)===0n,"positive tail bound");
    const L=add(u,Tlo),Hh=add(u,Thi),J=floor(L);
    if(J!==floor(Hh)){ambiguous++;previous=null;continue;}
    prefixes++;const seam=J-W,w=sub(R(J),bs);
    ok(seam===0n||seam===1n,"seam range");
    ok(eq(w,sub(add(R(W),R(seam)),bs)),"memory ledger");
    if(seam){seams++;if(n>0){internalSeams++;if(!firstInternal)firstInternal={seed:s.map(String),n,seam:String(seam)}}}
    if(previous){
      const C=W-16n*previous.W,d=J-16n*previous.J;
      ok(d>=0n&&d<16n&&d===C+seam-16n*previous.seam,"corrected digit");
      ok(eq(w,add(mul(R(16),previous.w),R(d))),"tape append");memoryChecks++;carries++;
      if(C!==d)changed++;
      if(s[0]===0n)blankPrefix+=d.toString(16);
    }
    previous={W,J,seam,w};
  }
 }
 ok(ambiguous===0&&internalSeams>0&&changed>0,`seam control ambiguous=${ambiguous} internal=${internalSeams} changed=${changed}`);
 return{cycles,comparisons,resetComparisons,seedCount:seeds.length,prefixes,carries,changed,seams,internalSeams,ambiguous,memoryChecks,firstInternal,blankPrefix};
}
console.log(JSON.stringify(tapeProbe(),null,2));
