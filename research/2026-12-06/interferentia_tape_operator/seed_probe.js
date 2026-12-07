// Run: node seed_probe.js. Exact rational seed alias and centering checks.
function seedProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ok(b>0n,"den");const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=x=>sub(x,R(floor(x))),key=x=>x.map(String).join("/");
 const cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const pw=n=>16n**BigInt(n);
 function pow(a,e,m){let z=1n;a=mod(a,m);while(e){if(e&1n)z=z*a%m;a=a*a%m;e>>=1n}return z%m}
 function order(q){if(q===1n)return 1;let a=16n%q,j=1;while(a!==1n){a=a*16n%q;j++;ok(j<=Number(q),"order")}return j}
 const W=[4n,0n,0n,-2n,-1n,-1n,0n,0n],U=[R(0)],Nmax=64;
 for(let n=1;n<=Nmax;n++){let r=R(0);for(let j=0;j<8;j++)if(W[j])r=add(r,R(W[j],8*(n-1)+j+1));U.push(add(mul(R(16),U.at(-1)),r))}
 let pairChecks=0,phaseGrouping=0,cosetVisits=0,cosetChecks=0,periodChecks=0,noAlias=0,fullAlias=0,gridCases=0,cylinderChecks=0,rootChecks=0,mutations=0;
 const rows=[];
 function inc(m,k){m.set(k,(m.get(k)||0)+1)}
 function same(a,b){return a.size===b.size&&[...a].every(([k,v])=>b.get(k)===v)}
 const cosets=new Map();
 function checkCoset(q,d){const id=`${q}/${d}`;if(cosets.has(id))return;cosets.set(id,true);const hist=new Map();for(let a=0n;a<q;a++){inc(hist,String(mod(d*a,q)));cosetVisits++}
  const g=gcd(q,d);ok(BigInt(hist.size)===q/g&&[...hist].every(([k,v])=>BigInt(k)%g===0n&&BigInt(v)===g),"exact seed root-of-unity coset");cosetChecks++;
 }
 for(const B of [3,7,19])for(const N of [2,3,4,7,11])for(const K of [1,2,3])for(const h of [1n,15n,17n,255n])for(const kind of ["state","return"]){
   const q=pw(K)-1n,C=kind==="state"?1n:pw(16)-1n,u=h*C;
   const period=order(q/gcd(q,u));ok(K%period===0,"period divides K");periodChecks++;
   const phases=[],freq=[],cells=new Map();
   for(let n=B;n<B+N;n++){
     const V=kind==="state"?U[n]:sub(U[n+16],U[n]);
     phases.push(frac(mul(R(h),V)));freq.push(mod(u*pow(16n,BigInt(n),q),q));
     const id=String(freq.at(-1));if(!cells.has(id))cells.set(id,[]);cells.get(id).push(phases.at(-1));
   }
   const a=new Map(),b=new Map();
   let collisions=0;
   for(let i=0;i<N;i++)for(let j=0;j<N;j++){
     const d=mod(freq[i]-freq[j],q),alias=d===0n;
     ok(alias===((i-j)%period===0),"exact rational-seed alias period");pairChecks++;checkCoset(q,d);
     if(alias){inc(a,key(frac(sub(phases[i],phases[j]))));collisions++}
   }
   for(const group of cells.values())for(const x of group)for(const y of group)inc(b,key(frac(sub(x,y))));
   ok(same(a,b),"formal source-phase sum grouping");phaseGrouping++;gridCases++;
   if(period>=N){ok(a.size===1&&a.get("0/1")===N,"no-alias exact mean square");noAlias++}
   if(period===1){ok(collisions===N*N&&cells.size===1,"all seed responses alias");fullAlias++}
   if(period<N&&period>1&&collisions>N)mutations++;
   if(B===19&&N===11&&h===1n)rows.push({K,kind,period,collisions,formalPhaseTerms:a.size});
 }
 for(const K of [1,2,3]){
   const D=pw(K),q=D-1n;
   for(let a=0n;a<D;a++){
     const y=R(a,q),l=R(a,D),r=R(a+1n,D);
     ok(cmp(y,l)>=0&&cmp(y,r)<=0&&cmp(sub(y,l),R(1,D))<=0&&cmp(sub(r,y),R(1,D))<=0,"exact seed interval coupling");
     cylinderChecks++;
     if(a<q)ok(floor(mul(y,R(D)))===a,"periodic word matches initial K digits");
     else ok(eq(y,R(1)),"duplicate circle endpoint");
   }
 }
 for(const h of [1,2,3,5,8,15,16,17,32,255,256,4096]){
   let g=h;while(g%16===0)g/=16;
   for(let tail=0;tail<17;tail++){
     const hist=new Map(),den=16n*17n;
     for(let j=0;j<16;j++)inc(hist,String(mod(BigInt(g)*(17n*BigInt(j)+BigInt(tail)),den)));
     const d=gcd(BigInt(g),16n);ok(BigInt(hist.size)===16n/d&&hist.size>1&&[...hist.values()].every(v=>BigInt(v)===d),"root-of-unity conditional centering coset");rootChecks++;
   }
 }
 ok(noAlias>0&&fullAlias>0&&mutations>0,"nontrivial alias coverage");
 return{gridCases,pairChecks,phaseGrouping,cosetChecks,cosetVisits,periodChecks,noAlias,fullAlias,cylinderChecks,rootChecks,mutations,rows}
}
console.log(JSON.stringify(seedProbe(),null,2));
