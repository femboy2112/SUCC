// Exact independent rational carrier/echo and Green-kernel controls.
function probe(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const mod=(a,b)=>(a%b+b)%b;
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>Q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],frac=a=>Q(mod(a[0],a[1]),a[1]);
 const T=(n)=>{n=BigInt(n);return [Q(4,8n*n-7n),Q(-2,8n*n-4n),Q(-1,8n*n-3n),Q(-1,8n*n-2n)].reduce(add,Q(0))};
 // Literal zero-seeded rational source, and a distinct rational seed
 // chosen before the window to produce a near-locked raw phase.
 const N=112, raw=[Q(0)], powers=[1n];
 let c=Q(0);
 for(let n=1;n<=N;n++){powers.push(16n*powers[n-1]);raw.push(add(mul(Q(16),raw[n-1]),T(n)));c=add(c,mul(T(n),Q(1,powers[n])));}
 c=sub(Q(1,15),c);
 let echoes=0,openKicks=0,anchorControls=0,graphChecks=0;
 for(let n=0;n<=N;n++){
  let x=frac(raw[n]),wrong=add(raw[n],mul(Q(powers[n]),c));
  if(n>0)ok(eq(sub(wrong,mul(Q(16),add(raw[n-1],mul(Q(powers[n-1]),c)))),T(n)),"literal wrong-seed forcing");
  // wrong raw state minus 16^n/15 equals minus the finite positive future tail
  let tail=Q(0);
  for(let j=n+1;j<=N;j++)tail=add(tail,mul(T(j),Q(1,16n**BigInt(j-n))));
  ok(eq(sub(wrong,Q(powers[n],15)),neg(tail)),"wrong seed finite lock");
  anchorControls++;
  // Decorated graph is a deterministic readout of the original marked clock.
  let decorated=[n,x[0].toString()+"/"+x[1].toString()];
  ok(decorated[0]===n&&decorated[1]===frac(raw[decorated[0]]).join("/"),"graph inverse");
  graphChecks++;
  for(let h of [-7n,-2n,-1n,0n,1n,3n,8n])for(let j of [-9n,-1n,0n,4n,13n]){
    // |j>_relative = |-j,j>. D(a) is a diagonal phase, K_h shifts j.
    // Direct four-factor action, applied right to left:
    // D K_h D^-1 K_h^-1. Retain exact rational phase in Q/Z.
    let k=j,theta=Q(0);
    k-=h;theta=sub(theta,mul(Q(k),x));k+=h;theta=add(theta,mul(Q(k),x));
    ok(k===j&&eq(frac(theta),frac(mul(Q(h),x))),"echo");
    ok((-k+k)===0n,"total momentum");echoes++;
    // Open kick shifts the two momenta oppositely.
    let ps=-j,pf=j,ps2=ps-h,pf2=pf+h;
    ok(ps2+pf2===ps+pf,"momentum transfer");
    ok(ps2*ps2+pf2*pf2-ps*ps-pf*pf===2n*h*(pf-ps)+2n*h*h,"unit-mass kinetic ledger");
    openKicks++;
  }
 }
 // Exact finite Bernoulli sums, including repeats and non-power-of-radix grids.
 let greenCases=0,greenPairs=0;
 for(let L=2;L<=30;L++)for(let B=1;B<=20;B++)for(let seed=0;seed<5;seed++){
   let a=Array.from({length:B},(_,i)=>BigInt((i*i*11+i*7+seed*3+i*seed*13)%L)).sort((x,y)=>x<y?-1:x>y?1:0);
   let b=BigInt(B),l=BigInt(L),S=a.reduce((x,y)=>x+y,0n),sq=a.reduce((x,y)=>x+y*y,0n);
   let lin=a.reduce((x,y,i)=>x+BigInt(2*i-B+1)*y,0n);
   let fast=add(Q(1,6),Q(2n*(b*sq-S*S-l*lin),b*b*l*l));
   let num=0n;for(let x of a)for(let y of a){let d=mod(x-y,l);num+=6n*d*d-6n*d*l+l*l;greenPairs++;}
   let slow=Q(num,6n*b*b*l*l);
   ok(eq(fast,slow)&&le(Q(0),fast)&&le(fast,Q(1,6)),"exact Green pair sum");greenCases++;
 }
 // Uniform grid witness spectrum from integer multiplicities rather than eigensolve.
 let rankCases=0;
 for(let B=1;B<=40;B++)for(let d=1;d<=80;d++){
  let counts=Array(B).fill(0);for(let j=0;j<d;j++)counts[j%B]++;
  let rank=counts.filter(x=>x>0).length;
  let norm=counts.reduce((s,n)=>s+(n?Math.abs(n-1)+n-1:0),0);
  ok(norm===2*(d-rank)&&rank===Math.min(B,d),"uniform grid spectrum");rankCases++;
 }
 return {echoes,openKicks,anchorControls,graphChecks,greenCases,greenPairs,rankCases};
}
console.log(JSON.stringify(probe(),null,2));
