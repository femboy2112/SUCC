// Run: node exact_probe.js. Exact rational, carry and large-clock modular prefix checks.
function exactProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"den");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b);
 const frac=x=>sub(x,R(floor(x)));
 function inv(a,b){let x=0n,y=1n,r=b,s=mod(a,b);while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"inverse");return mod(x,b)}
 const res=(a,m)=>m===1n?0n:mod(a[0]*inv(a[1],m),m);
 function pow(a,e,m){let r=1n;a=mod(a,m);while(e){if(e&1n)r=r*a%m;a=a*a%m;e>>=1n}return r%m}
 function depth(n,p){let k=0,q=1n;while(q*p<=8n*n){q*=p;k++}return[k,q]}
 const W=[4n,0n,0n,-2n,-1n,-1n,0n,0n];
 function force(n){let a=R(0);for(let j=0;j<8;j++)if(W[j])a=add(a,R(W[j],8n*(BigInt(n)-1n)+BigInt(j+1)));return a}
 function prefix(n,p,L){
   if(n===0n)return 0n;
   const [k,q]=depth(n,p),M=p**BigInt(L),phi=M-M/p;let sum=0n;
   for(let h=0;h<L&&h<=k;h++){
     const scale=q/p**BigInt(h),bound=8n*n/scale;
     for(let u=1n;u<=bound;u++)if(u%p){
       const a=scale*u,j=Number((a-1n)%8n),w=W[j];
       if(w)sum=mod(sum+p**BigInt(h)*w*pow(16n,(n-1n-(a-1n)/8n)%phi,M)*inv(u,M),M)
     }
   }
   return sum
 }
 function parts(x,limit){let D=x[1],a=new Map();for(let p=2n;p<=BigInt(limit)&&D>1n;p++){if(D%p)continue;let q=1n;while(D%p===0n){q*=p;D/=p;}a.set(p,R(res(mul(R(q),x),q),q));}ok(D===1n,"factor all");return a}
 function total(a){return [...a.values()].reduce(add,R(0))}
 const U=[R(0)],rs=[R(0)];for(let n=1;n<=144;n++){rs.push(force(n));U.push(add(mul(R(16),U[n-1]),rs[n]))}
 let states=0,returns=0,localCarries=0,ledger=0,highlow=0,freeHighlow=0,mutation1=0,mutation2=0,firstSeam=null,firstLow=null,maxC=0;
 const S=[5n,37n,73n];
 for(let n=0;n<=128;n++){
   const x=U[n],y=U[n+16],D=sub(y,x);
   for(const p of S)for(let L=1;L<=3;L++){
     const q=depth(BigInt(n),p)[1],q2=depth(BigInt(n+16),p)[1],M=p**BigInt(L);
     const a=prefix(BigInt(n),p,L),b=prefix(BigInt(n+16),p,L);
     ok(a===res(mul(R(q),x),M),"exact prefix state");states++;
     ok(mod(b-(q2/q)*a,M)===res(mul(R(q2),D),M),"exact return");returns++;
   }
   if(n===128)continue;
   const a=parts(x,8*n),b=parts(rs[n+1],8*(n+1)),c=parts(U[n+1],8*(n+1));
   const sa=total(a),sb=total(b),sc=total(c),ca=floor(sa),cb=floor(sb),cc=floor(sc);
   maxC=Math.max(maxC,Number(ca),Number(cc));
   const za=sub(x,sa),zb=sub(rs[n+1],sb),zc=sub(U[n+1],sc);ok(za[1]===1n&&zb[1]===1n&&zc[1]===1n,"integer residual");
   let sum=0n;
   for(const p of new Set([...a.keys(),...b.keys(),...c.keys()])){
     const f=add(mul(R(16),a.get(p)||R(0)),b.get(p)||R(0)),z=floor(f);
     ok(eq(frac(f),c.get(p)||R(0)),"local cocycle");sum+=z;localCarries++;
   }
   ok(zc[0]===16n*za[0]+zb[0]+sum,"integer ledger");
   const carry=floor(U[n+1])-16n*floor(x);
   ok(carry===zb[0]+sum+cc-16n*ca,"global cocycle");ledger++;
   if(carry!==zb[0]+sum){mutation1++;if(!firstSeam)firstSeam={clock:n+1,correct:String(carry),omitted:String(zb[0]+sum)}}
   for(const p of S){
     const [k,q]=depth(BigInt(n+1),p);
     if(k===0)continue;
     const v=res(mul(R(q),x),q),w=res(mul(R(q),rs[n+1]),q),vn=res(mul(R(q),U[n+1]),q);
     for(let L=1;L<=Math.min(k,3);L++){
       const m=p**BigInt(L),lo=v%m,hi=v/m,wl=w%m,wh=w/m,carr=(16n*lo+wl)/m;
       ok(vn%m===mod(16n*lo+wl,m)&&vn/m===mod(16n*hi+wh+carr,q/m),"mantissa quotient");
       highlow++;
       if(wl===0n){ok(vn%m===mod(16n*lo,m),"free low rotation");freeHighlow++}
       if(vn/m!==mod(16n*hi+wh,q/m)){mutation2++;if(!firstLow)firstLow={clock:n+1,p:String(p),L,carry:String(carr)}}
     }
   }
 }
 ok(mutation1&&mutation2,"nontrivial mutations");
 const giant=[];
 for(const n0 of [10n**18n+123n,10n**24n+457n,10n**30n+789n]){
   const Ls=[4,2,2],a=180n,d=16n,vals=S.map((p,i)=>{
     const L=Ls[i],M=p**BigInt(L),[k,q]=depth(n0,p),v=mod((16n**d-1n)*prefix(n0,p,L),M);
     let e=0,u=v;while(e<L&&u%p===0n){u/=p;e++;}
     const s=p===5n?2:1,r=L-e,g=p**BigInt(Math.max(0,r-s));
     return {p,L,M,k,q,v,e,s,r,g};
   });
   const P=vals.reduce((a,x)=>a*x.g,1n),last=n0+a*(P-1n),end=last+d;
   const good=vals.every(x=>depth(end,x.p)[0]===x.k&&8n*end/(x.q/x.p**BigInt(x.L-1))===8n*n0/(x.q/x.p**BigInt(x.L-1)));
   const row={n0:String(n0),period:String(P),span:String(end-n0+1n),free:good,depths:vals.map(x=>({p:String(x.p),available:x.k,precision:x.L,loss:x.e,period:String(x.g),start:String(x.v)}))};
   if(!good){giant.push(row);continue}
   let samples=0;
   for(const j of new Set([0n,1n,7n,P/2n,P-1n].filter(z=>z>=0n&&z<P))){
     const n=n0+a*j;
     for(const x of vals){
       const v=mod(prefix(n+d,x.p,x.L)-prefix(n,x.p,x.L),x.M);
       ok(v===mod(x.v*pow(16n,a*j,x.M),x.M),"giant actual return check");samples++;
     }
   }
   ok(P<=67525n,"grid limit");
   const seen=new Set();let cur=vals.map(x=>x.v),step=vals.map(x=>pow(16n,a,x.M));
   for(let j=0n;j<P;j++){
     let key=0n,m=1n;
     for(let i=0;i<vals.length;i++){
       const x=vals[i],v=cur[i],pd=x.p**BigInt(x.e);
       ok(v%pd===0n,"valuation");
       const s=x.p**BigInt(Math.min(x.r,x.s)),base=(x.v/pd)%s,u=v/pd;
       ok(u%s===base,"unit coset");const label=u/s;
       ok(label>=0n&&label<x.g,"label");
       key+=label*m;m*=x.g;cur[i]=v*step[i]%x.M;
     }
     ok(!seen.has(key),"joint unique");seen.add(key);
   }
   ok(BigInt(seen.size)===P&&cur.every((v,i)=>v===vals[i].v),"joint grid complete");
   row.directSamples=samples;row.gridSize=seen.size;giant.push(row);
 }
 return {states,returns,localCarries,ledger,highlow,freeHighlow,mutation1,mutation2,firstSeam,firstLow,maxC,giant}
}
console.log(JSON.stringify(exactProbe(),null,2));
