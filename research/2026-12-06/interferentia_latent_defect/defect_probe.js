// Run: node defect_probe.js. Exact prime-log likelihood and orthogonal interaction ledgers.
function defectProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"den");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=a=>sub(a,R(floor(a))),key=a=>a.map(String).join("/");
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,m)}
 function rho(a,p){let d=a[1],q=1n;while(d%p===0n){d/=p;q*=p}return q===1n?R(0):R(mod(a[0]*inv(d,q),q),q)}
 function fac(a,w,m){ok(a>0,"positive log");for(let p=2;p*p<=a;p++)while(a%p===0){m.set(p,(m.get(p)||0n)+w);a/=p}if(a>1)m.set(a,(m.get(a)||0n)+w)}
 const sum=(a,b)=>{let m=new Map(a);for(const [p,w]of b)m.set(p,(m.get(p)||0n)+w);return m};
 const neg=a=>new Map([...a].map(([p,w])=>[p,-w])),same=(a,b)=>[...new Set([...a.keys(),...b.keys()])].every(p=>(a.get(p)||0n)===(b.get(p)||0n));
 function logratio(m,w,top,bottom){for(const t of top)fac(t,BigInt(w),m);for(const t of bottom)fac(t,-BigInt(w),m)}
 function numeric(a,N){return [...a].reduce((s,[p,w])=>s+Number(w)*Math.log2(p),0)/N}
 let chainChecks=0,incrementChecks=0,decoderChecks=0,permanentHidden=0;
 function ledger(sample,depths,injective,tag){
   // Uniform actual sample of chronological records; retain its empirical marginals.
   const A=new Map(),S=new Map(),P=new Map();
   for(const [a,s]of sample){
     const ka=key(a),ks=key(s),k=ka+";"+ks;
     if(!A.has(ka))A.set(ka,{v:a,n:0});if(!S.has(ks))S.set(ks,{v:s,n:0});
     A.get(ka).n++;S.get(ks).n++;P.set(k,(P.get(k)||0)+1);
   }
   const N=sample.length,rows=[],total=new Map(),sums=new Set();
   for(const [ka,a]of A)for(const [ks,s]of S){
     const p=P.get(ka+";"+ks)||0,q=a.n*s.n,y=frac(add(a.v,s.v));
     rows.push({p,q,y});if(p)logratio(total,p,[p,N],[q]);
     if(injective){ok(!sums.has(key(y)),"CRT injective full output");sums.add(key(y));decoderChecks++;}
   }
   let prev=null,prevD=new Map();const profile=[];
   for(const j of depths){
     const b=16n**BigInt(j),groups=new Map();
     function bin(y){return String(floor(mul(R(b),y)))}
     for(const r of rows){const k=bin(r.y);if(!groups.has(k))groups.set(k,{p:0,q:0});let z=groups.get(k);z.p+=r.p;z.q+=r.q;}
     const D=new Map(),latent=new Map(),inc=new Map();
     for(const g of groups.values())if(g.p)logratio(D,g.p,[g.p,N],[g.q]);
     for(const r of rows)if(r.p){const z=groups.get(bin(r.y));logratio(latent,r.p,[r.p,z.q],[r.q,z.p]);}
     ok(same(total,sum(D,latent)),"exact KL conservation");chainChecks++;
     if(prev){
       const div=16n**BigInt(j-prev.j);
       for(const [k,z]of groups)if(z.p){const old=prev.groups.get(String(BigInt(k)/div));logratio(inc,z.p,[z.p,old.q],[z.q,old.p]);}
       ok(same(sum(D,neg(prevD)),inc),"exact predictive KL increment");incrementChecks++;
     }
     prev={j,groups};prevD=D;
     profile.push({j,observableBits:numeric(D,N),latentBits:numeric(latent,N),outputCells:groups.size});
   }
   if(injective){ok(same(prevD,total),"full raw report recovers all likelihood");decoderChecks++;}
   else{ok(same(prevD,new Map())&&!same(total,new Map()),"invisible coupling after exact sum");permanentHidden++;}
   return{tag,N,shuffledPairs:rows.length,jointBits:numeric(total,N),profile};
 }
 const U=[R(0)],W=[4n,0n,0n,-2n,-1n,-1n,0n,0n];
 for(let n=1;n<=150;n++){let r=R(0);for(let j=0;j<8;j++)if(W[j])r=add(r,R(W[j],8*(n-1)+j+1));U.push(add(mul(R(16),U.at(-1)),r))}
 const source=[];
 for(const B of [31,67])for(const p of [5n,37n,73n]){
   const ss=[];let L=1n;
   for(let n=B+(4-B%4)%4;n<2*B;n+=4){const v=sub(U[n+16],U[n]),a=rho(v,p),s=frac(sub(v,a));ok(s[1]%p!==0n&&eq(frac(add(a,s)),frac(v)),"actual full prime complement");ss.push([a,s]);L=lcm(L,lcm(a[1],s[1]));}
   let K=0;while(16n**BigInt(K)<L)K++;
   source.push({...ledger(ss,[...new Set([0,1,2,4,8,16,K].filter(j=>j<=K))].sort((a,b)=>a-b),true,`${B}/${p}`),latticeBits:L.toString(2).length,guaranteedDepth:K});
 }
 const synthetic=[];
 for(const q of [3,5,7])synthetic.push(ledger(Array.from({length:q},(_,i)=>[R(i,q),R(i,q)]),[0,1,2],false,`same-prime-copy-${q}`));
 for(const [p,q]of [[3,5],[5,7],[7,11]])for(let t=1;t<=3;t++){
   const sample=[];for(let a=0;a<p;a++)for(let s=0;s<q;s++)for(let i=0;i<1+(a+s*t)%4;i++)sample.push([R(a,p),R(s,q)]);
   synthetic.push(ledger(sample,[0,1,2,3],true,`coprime-${p}-${q}-${t}`));
 }
 let projections=0,parseval=0,lowerOrder=0,locks=0;
 const parity=x=>{let a=1n;while(x){a=-a;x&=x-1;}return a};
 function walsh(g,r){
   const Q=2**r,coeff=[];
   for(let m=0;m<Q;m++){let z=R(0);for(let a=0;a<Q;a++)z=add(z,mul(R(parity(a&m)),g[a]));coeff.push(mul(z,R(1,Q)));}
   return coeff
 }
 for(let r=1;r<=6;r++){
   const Q=2**r,F=Q-1;
   for(const mode of ["constant","proper","lock","mixture"]){
     const g=Array.from({length:Q},(_,a)=>mode==="constant"?R(1):mode==="proper"?R(parity(a&(F>>1))):mode==="lock"?R(parity(a)):add(R(parity(a),3),R(parity(a&(F>>1)),2)));
     const z=walsh(g,r);
     const norm=a=>a.reduce((s,v)=>add(s,mul(v,v)),R(0));
     ok(eq(norm(z),mul(norm(g),R(1,Q))),"orthogonal energy conservation");parseval++;
     let cur=g;
     for(let i=0;i<r;i++){let bit=1<<i;cur=cur.map((v,a)=>sub(v,mul(add(v,cur[a^bit]),R(1,2))));}
     for(let a=0;a<Q;a++){ok(eq(cur[a],mul(z[F],R(parity(a)))),"full-order projection");projections++;}
     if(mode==="constant"||mode==="proper"){ok(z[F][0]===0n,"proper-subset predictor");lowerOrder++}
     if(mode==="lock"){ok(eq(z[F],R(1)),"pure full-order lock");locks++}
     if(mode==="mixture")ok(eq(z[F],R(1,3)),"mixed projection coefficient");
   }
 }
 // Actual coarse (binary) bin interaction diagnostic, deliberately not asymptotic schedule.
 const actual=[];
 for(const B of [31,67]){
   const ps=[5n,37n,73n],as=ps.map(p=>{let Q=1n;while(Q*p<=8n*BigInt(B))Q*=p;return{Q,t:Number((Q+7n)/8n),w:W[Number((Q-1n)%8n)]}});
   const count=Array(8).fill(0),sig=Array(8).fill(0n);let N=0,actualPhase=0n,carryFlips=0;
   for(let n=B+(4-B%4)%4;n<2*B;n+=4){const xs=as.map(a=>frac(R(a.w*(16n**16n-1n)*16n**BigInt(n-a.t),a.Q))),s=frac(sub(sub(U[n+16],U[n]),xs.reduce(add,R(0))));
     const bin=xs.reduce((a,x,i)=>a+Number(floor(mul(R(2),x)))*(1<<i),0),sign=parity(Number(floor(mul(R(2),s)))),v=parity(Number(floor(mul(R(2),frac(sub(U[n+16],U[n]))))));
     count[bin]++;sig[bin]+=sign;actualPhase+=v;if(v!==parity(bin)*sign)carryFlips++;N++;
   }
   const g=count.map((c,a)=>c?R(sig[a],c):R(0)),z=walsh(g,3),emp=R(sig.reduce((s,v,a)=>s+parity(a)*v,0n),N),
     debt=count.reduce((s,v)=>add(s,R(abs(BigInt(8*v-N)),8n*BigInt(N))),R(0));
   ok(cmp(R(abs(sub(emp,z[7])[0]),sub(emp,z[7])[1]),debt)<=0,"actual conditional sign projection TV cost");
   actual.push({B,N,counts:count,fullOrderReference: key(z[7]),empiricalQuantized:key(emp),twiceTV:key(debt),trueOutputParity:key(R(actualPhase,N)),carryFlips});
 }
 return{chainChecks,incrementChecks,decoderChecks,permanentHidden,projections,parseval,lowerOrder,locks,source,synthetic:synthetic.map(({tag,jointBits,profile})=>({tag,jointBits,firstObservedBits:profile[1].observableBits,lastLatentBits:profile.at(-1).latentBits})),actual};
}
console.log(JSON.stringify(defectProbe(),null,2));
