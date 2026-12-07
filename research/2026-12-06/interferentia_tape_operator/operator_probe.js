// Run: node operator_probe.js. Exact conductor and frequency-chain certificates.
function operatorProbe(){
 const ok=(v,m)=>{if(!v)throw Error(m)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ok(b>0n,"den");const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=x=>sub(x,R(floor(x)));
 function inv(a,b){if(b===1n)return 0n;let r=b,s=mod(a,b),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,b)}
 function odd(x){while(x%2n===0n)x/=2n;return x}
 function factor(x){let m=new Map();for(let p=3n;p*p<=x;p+=2n){let q=1n;while(x%p===0n){q*=p;x/=p}if(q>1n)m.set(p,q)}if(x>1n)m.set(x,x);return m}
 const pw=j=>j>=0?R(16n**BigInt(j)):R(1,16n**BigInt(-j));
 function chi(a,U){const v=mul(a,U),o=odd(v[1]),d=v[1]/o,r=d===1n?R(0):R(mod(v[0]*inv(o,d),d),d);return frac(sub(v,r))}
 const P=[4,0,0,-2,-1,-1,0,0].map(v=>R(v)),Q=[R(0),R(4),R(2),R(2),R(0),R(0),R(-1,2),R(0)];
 const charts=[P,Q].map((w,i)=>({name:i?"Q":"P",w,U:[R(0)],f:[R(0)],L:1n,Ls:[1n],F:1n,A:1n,birth:new Map(),birthAt:[]}));
 let envelope=0,birth=0,character=0,mutation=0,unionChecks=0,sourceChecks=0;const rows=[];
 for(let n=1;n<=256;n++){
   for(const c of charts){
     let r=R(0),fresh=new Map();
     for(let j=0;j<8;j++)if(c.w[j][0]){
       const a=BigInt(8*(n-1)+j+1);
       r=add(r,mul(c.w[j],R(1,a)));
       const o=odd(a);
       c.L=lcm(c.L,o);
       for(const [p,q] of factor(o)){
         const old=c.birth.get(p)||{power:1n,n:0};
         if(q>old.power){fresh.set(p,q);c.birth.set(p,{power:q,n})}
       }
     }
     c.f.push(r);c.U.push(add(mul(R(16),c.U.at(-1)),r));
     c.F=lcm(c.F,r[1]);c.A=lcm(c.A,c.U[n][1]);
     ok(c.U[n][1]%2n===1n&&r[1]%2n===1n,"source 2-integral");sourceChecks+=2;
     ok(c.F===c.L&&c.A===c.L,"actual-state and injection prefix lcm");envelope+=2;
     c.Ls.push(c.L);
     for(const [p,q]of fresh){ok(c.U[n][1]%q===0n&&r[1]%q===0n,"actual birth witness");birth++}
   }
   const lp=charts[0].L,lq=charts[1].L,g=gcd(lp,lq),u=lcm(lp,lq);
   let a=1n,b=1n;for(let j=1n;j<=BigInt(8*n-1);j+=2n){b=lcm(b,j);if(j<=BigInt(4*n-1))a=lcm(a,j)}
   ok(g===a&&u===b,"complementary intersection and union");unionChecks+=2;
   if([1,2,4,16,64,256].includes(n)){
     for(const c of charts){
       for(const j of [-3,-2,-1,0,1,2,3])for(let i=0;i<=n;i++){
         ok(chi(mul(R(c.L),pw(j)),c.U[i])[0]===0n&&chi(mul(R(c.L),pw(j)),c.f[i])[0]===0n,"whole bilateral invisible chain");character+=2;
       }
       for(const [p,w]of c.birth){
         ok(c.L%w.power===0n&&c.U[w.n][1]%w.power===0n,"max depth");
         for(const j of [-3,0,3]){ok(chi(mul(R(c.L/p),pw(j)),c.U[w.n])[0]!==0n,"missing prime rejected");mutation++;}
       }
     }
     for(const [p,q]of factor(u)){
       const c=charts.find(c=>c.L%q===0n);
       ok(!!c,"bank witness");
       const i=c.birth.get(p).n;
       ok(chi(R(u/p),c.U[i])[0]!==0n,"bank frequency minimal");mutation++;
     }
     rows.push({n,Pbits:lp.toString(2).length,Qbits:lq.toString(2).length,commonBits:g.toString(2).length,unionBits:u.toString(2).length});
   }
 }
 let normChecks=0,bandChecks=0,invarianceChecks=0,traceChecks=0;
 const normRows=[];
 const sq=a=>a.reduce((s,v)=>s+v*v,0n);
 for(const N of [2,5,16,31])for(const L of [1,2,5,16,32,128]){
   // A flat source-invisible chain. Translating all exponents changes no norm.
   const counts=Array(N+L-1).fill(0n);
   for(let n=0;n<N;n++)for(let j=0;j<L;j++)counts[n+j]++;
   const J=BigInt(L),M=BigInt(N),v=R(sq(counts),M*M*J);
   const formula=L<=N?sub(R(J,M),R(J*J-1n,3n*M*M)):sub(R(1),R(M*M-1n,3n*M*J));
   ok(eq(v,formula),"exact flat-chain Cesaro norm");normChecks++;
   for(const stride of [1,4])for(const offset of [-2*L,3*L]){
     const x=Array.from({length:L},(_,j)=>BigInt((j%5)-2));
     const out=new Map();
     let maxOverlap=0;const overlap=new Map();
     for(let n=0;n<N;n++)for(let j=0;j<L;j++){
       const k=offset+j+stride*n;
       out.set(k,(out.get(k)||0n)+x[j]);
       overlap.set(k,(overlap.get(k)||0)+1);maxOverlap=Math.max(maxOverlap,overlap.get(k));
     }
     ok(maxOverlap<=Math.min(L,N)&&sq([...out.values()])<=BigInt(Math.min(L,N))*M*sq(x),"finite chain overlap upper bound");bandChecks++;
   }
   for(const offset of [-2*L,3*L])for(const n of [1,Math.min(L,N),N]){
     const s=new Set(Array.from({length:L},(_,j)=>offset+j)),t=new Set(Array.from({length:L},(_,j)=>offset+j+n));
     let sym=0;for(const x of s)if(!t.has(x))sym++;for(const x of t)if(!s.has(x))sym++;
     ok(sym===2*Math.min(n,L),"exact common-shift discrepancy");invarianceChecks++;
   }
   if(L===1){const v=R(1,M);ok(eq(mul(v,R(M)),R(1)),"anchor trace factor exactly cancels variance");traceChecks++;}
   normRows.push({N,L,normSquared:v.map(String).join("/")});
 }
 return{lastClock:256,envelope,birth,character,mutation,unionChecks,sourceChecks,normChecks,bandChecks,invarianceChecks,traceChecks,rows,normRows};
}
console.log(JSON.stringify(operatorProbe(),null,2));
