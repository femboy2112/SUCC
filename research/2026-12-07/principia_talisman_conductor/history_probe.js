// Run: node history_probe.js
function historyProbe(){
 const ck=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b,lc=a=>a.reduce(lcm,1n);
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
 const fmt=a=>a.map(String).join("/");
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ck(r===1n,"unit");return mod(x,m)}
 const end=1024,sv=new Uint8Array(8*end+1);let D=1n;
 for(let p=3;p<=8*end;p+=2)if(!sv[p]){for(let j=p*p;j<=8*end;j+=2*p)sv[j]=1;let v=p;while(v*p<=8*end)v*=p;D*=BigInt(v)}
 let x=0n,y=0n,u=0n,H=1n,G=1n,lp=1n,lq=1n,hOdd=3n,oldK=0n,oldA=0n;
 const X=[0n],CO=[0n],HH=[1n],AL=[0n],gs=[1n],gg=[1n];
 let local=0,history=0,carry=0,primeBirth=0,forceMut=0;
 for(let n=1;n<=end;n++){
  const t=BigInt(n),p=lc([2n*t-1n,4n*t-1n,8n*t-7n,8n*t-3n]),q=lc([2n*t-1n,4n*t-3n,8n*t-5n,8n*t-1n]);
  const f=(8n*(D/(8n*t-7n))-D/(2n*t-1n)-2n*(D/(8n*t-3n))-D/(4n*t-1n))/2n;
  const z=(4n*(D/(4n*t-3n))+4n*(D/(8n*t-5n))+D/(2n*t-1n)-D/(8n*t-1n))/2n;
  const g=gcd(p,q),L=lcm(p,q),a=p/g,b=q/g,r=(f-z)*L/D;
  ck(r*D===(f-z)*L,"exact null injection");const gamma=mod(r*inv(b,a),a)*(D/p);
  ck(gamma*g<D&&mod(f-gamma,D)===0n,"null-derived local phase");local++;
  const oldH=H;H=lcm(H,g);hOdd=lcm(hOdd,2n*t-1n);lp=lcm(lp,p);lq=lcm(lq,q);G=gcd(lp,lq);
  ck(H===hOdd&&G%H===0n,"chronological conductor");history++;
  x=mod(16n*x+f,D);y=mod(16n*y+z,D);u=mod(16n*u+gamma,D);
  ck(x===u,"authentic phase from local null grammar");
  const an=mod(u*H,D)/H; // use exact integer alpha below via Euclidean cut
  const k=u*H/D,alpha=u-k*(D/H);ck(alpha>=0n&&alpha*H<D,"history anchor");
  const c=(16n*oldA+gamma-alpha)*H/D;
  ck(c*D===(16n*oldA+gamma-alpha)*H&&mod(16n*(H/oldH)*oldK+c,H)===k,"chronological cofactor carry");carry++;
  if(n>2&&!sv[2*n-1]){
   const p0=2n*t-1n;ck(oldH%p0!==0n&&H%p0===0n&&g%p0===0n&&mod(k,p0)===mod(c,p0),"actual history fresh prime");primeBirth++;
   ck(p%p0===0n&&q%p0===0n&&f>0n&&(f+D/p0)*g>=D,"positive common mutation fits envelopes but violates tiny injection");forceMut++;
  }
  X.push(x);CO.push(k*(D/H));HH.push(H);AL.push(alpha);gs.push(g);gg.push(G);oldK=k;oldA=alpha;
 }
 let fiber=0,enumSteps=0;
 let old=new Set(["0"]),h=1n;
 for(let n=1;n<=6;n++){
  const g=gs[n],H=HH[n],next=new Set;
  for(const k of old)for(let j=0n;j<g;j++){next.add(String(mod(16n*BigInt(k)*(H/h)+j*(H/g),H)));enumSteps++}
  ck(BigInt(next.size)===H,"complete reachable phase fiber");fiber++;old=next;h=H;
 }
 const b=16,bin=(x,m,u)=>Number(BigInt(m)*mod(x*u[1]+u[0]*D,D*u[1])/(D*u[1]));
 function hist(arr,fn){let z=new Map;for(const a of arr){const k=fn(a);z.set(k,(z.get(k)||0)+1)}return z}
 function dot(a,b){if(a.size>b.size)[a,b]=[b,a];let x=0n;for(const[k,v]of a)x+=BigInt(v)*BigInt(b.get(k)||0);return x}
 function branch(words,q){const a=hist(words,k=>k),v=hist(words,k=>k%q);return BigInt(q)*(16n*dot(a,a)-dot(v,v))}
 function tab(words,q){return{all:hist(words,k=>k),av:hist(words,k=>Math.floor(k/b)),vc:hist(words,k=>k%(b*q)),v:hist(words,k=>Math.floor(k%(b*q)/b))}}
 function K(a,z){return 256n*dot(a.all,z.all)-16n*dot(a.av,z.av)-16n*dot(a.vc,z.vc)+dot(a.v,z.v)}
 function blocks(B){let a=[{l:B,p:0}];for(let n=B+1;n<2*B;n++)if(!sv[2*n-1])a.push({l:n,p:2*n-1});for(let i=0;i<a.length;i++)a[i].r=i+1<a.length?a[i+1].l:2*B;return a}
 let comparisons=0,disagreements=0,innovation=0,nearChecks=0;
 const rows=[];
 for(const B of [63,127,259,509]){
  const bs=blocks(B),M=Math.max(...bs.map(x=>x.r-x.l)),kk=Math.floor((B/M)**0.25);
  let qa=1,qm=1;while(qa*qa*256*M<=B)qa*=16;while(qm*16*M<=B)qm*=16;
  for(const u of [[0n,1n],[1n,7n],[3n,17n]])for(const top of [...new Set([qa,qm,16,256])]){
   const a=[],c=[];for(let n=B;n<2*B;n++){a.push(bin(X[n],b*top,u));c.push(bin(CO[n],b*top,u));comparisons++;disagreements+=Number(a.at(-1)!==c.at(-1))}
   let sum=0n,near=0n,far=0n;
   for(let q=1;q<top;q*=16){
    let words=c.map(k=>Math.floor(k/(top/(b*q)))),all=tab(words,q),T=bs.map(z=>tab(words.slice(z.l-B,z.r-B),q));
    const I=BigInt(q)*K(all,all);let N=0n;for(let i=0;i<T.length;i++)for(let j=Math.max(0,i-kk);j<=Math.min(T.length-1,i+kk);j++)N+=BigInt(q)*K(T[i],T[j]);
    ck(I>=0n&&I===branch(words,b*q)-branch(words.map(k=>Math.floor(k/b)),q),"history signed innovation");innovation++;
    ck(abs(N)<=BigInt(q*(b-1)**2*(2*kk+1)*M*B),"history near budget");nearChecks++;
    sum+=I;near+=N;far+=I-N;
   }
   const E=branch(c,top),base=branch(c.map(k=>Math.floor(k/top)),1);
   ck(E===base+sum&&sum===near+far,"history dual ledger");
   rows.push({B,q:top,M,blocks:bs.length,origin:fmt(u),E:fmt(R(E,B*B)),near:fmt(R(near,B*B)),far:fmt(R(far,B*B)),adaptiveVanishing:top===qa,adaptiveBounded:top===qm})
  }
 }
 // True history births: all offsets preserve both local denominator envelopes; verify grid drift.
 let grid=0,drift=0,admissibleSupport=0;
 const grids=[];
 for(const B of [7,11]){
  const a=blocks(B).find(z=>z.p),p=BigInt(a.p),q=16,T=2n**12n,L=a.r-a.l,sums=Array(b*q).fill(0n);
  for(let u=0n;u<p;u++){
   let z=T*mod(u*inv(T,p),p);ck(z%T===0n&&mod(z,p)===u&&gs[a.l]%p===0n,"support compatible charged lift");admissibleSupport++;
   let counts=Array(b*q).fill(0),v=Array(q).fill(0);
   for(let n=a.l;n<a.r;n++){
    let offset=mod(u*16n**BigInt(n-a.l),p)*D/p;
    ck(offset*HH[n]%D===0n,"history-compatible offset");
    let k=bin(CO[n]+offset,b*q,[0n,1n]);counts[k]++;v[k%q]++;grid++;
   }
   for(let k=0;k<sums.length;k++)sums[k]+=BigInt(b*counts[k]-v[k%q]);
  }
  const s=sums.reduce((x,y)=>x+y*y,0n);ck(s<=BigInt(L*L*b**3*q),"history fresh grid drift");drift++;
  grids.push({B,p:String(p),L,meanNumeratorSquared:String(s)})
 }
 return{local,history,carry,primeBirth,forceMut,fiber,enumSteps,comparisons,disagreements,innovation,nearChecks,grid,drift,admissibleSupport,rows,grids};
}
console.log(JSON.stringify(historyProbe(),null,2));
