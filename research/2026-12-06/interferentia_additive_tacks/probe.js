// Run: node probe.js. Exact rational states and finite additive-tack probes.
function probe(){
 const ok=(v,s)=>{if(!v)throw Error(s)};
 const abs=x=>x<0n?-x:x,mod=(a,b)=>((a%b)+b)%b;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"denominator");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const ar=a=>R(abs(a[0]),a[1]);
 const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),ceil=a=>-floor(neg(a)),frac=a=>sub(a,R(floor(a)));
 const dist=a=>{let z=frac(a);return cmp(z,R(1,2))>0?sub(R(1),z):z};
 const power=n=>16n**BigInt(n);
 const P=[R(4),R(0),R(0),R(-2),R(-1),R(-1),R(0),R(0)];
 const Q=[R(0),R(4),R(2),R(2),R(0),R(0),R(-1,2),R(0)];
 const oddpart=n=>{while(n%2n===0n)n/=2n;return n};
 function inv(a,b){let x=0n,y=1n,r=b,s=mod(a,b);while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,b)}
 function anchor(u,v,lp,lq){const G=gcd(lp,lq),A=lp/G,B=lq/G,L=G*A*B,z=mul(R(L),sub(u,v));ok(z[1]===1n,"compatible");return A===1n?R(0):R(mod(z[0]*inv(B,A),A),lp)}
 const U=[R(0)],V=[R(0)],Lp=[1n],Lq=[1n],G=[1n],alpha=[R(0)],forces=[R(0)];let lp=1n,lq=1n,anchorChecks=0;
 const end=2*131+16;
 for(let n=1;n<=end;n++){
   let p=R(0),q=R(0);
   for(let j=1;j<=8;j++){const k=BigInt(8*(n-1)+j);p=add(p,mul(P[j-1],R(1,k)));q=add(q,mul(Q[j-1],R(1,k)));if(P[j-1][0])lp=lcm(lp,oddpart(k));if(Q[j-1][0])lq=lcm(lq,oddpart(k))}
   U.push(add(mul(R(16),U[n-1]),p));V.push(add(mul(R(16),V[n-1]),q));forces.push(p);Lp.push(lp);Lq.push(lq);G.push(gcd(lp,lq));alpha.push(anchor(U[n],V[n],lp,lq));
   ok(lp%U[n][1]===0n&&lq%V[n][1]===0n&&G[n]%G[n-1]===0n,"lattice");
   const k=mul(R(G[n]),sub(frac(U[n]),alpha[n]));ok(k[1]===1n&&k[0]===floor(mul(R(G[n]),frac(U[n]))),"quantized phase");
   const k0=mul(R(G[n-1]),sub(frac(U[n-1]),alpha[n-1]));
   const c=mul(R(G[n]),sub(add(mul(R(16),alpha[n-1]),p),alpha[n]));
   ok(c[1]===1n&&mod(16n*(G[n]/G[n-1])*k0[0]+c[0],G[n])===k[0],"selected affine step");
   anchorChecks++;
 }
 let tackChecks=0;const tackRows=[];
 for(const start of [1,2,3]){
   const g=G[start];let count=0;
   for(let j=0n;j<g;j++){
     const s=R(j,g);
     for(let n=start;n<=12;n++){
       const delta=mul(R(power(n-start)),s),x=add(U[n],delta),y=add(V[n],delta);
       ok(mul(R(G[n]),sub(x,alpha[n]))[1]===1n,"nested future tack");
       ok(Lp[n]%x[1]===0n&&Lq[n]%y[1]===0n&&eq(sub(x,y),sub(U[n],V[n])),"same chart difference");
       tackChecks++;
     }count++;
   }
   ok(BigInt(count)===g,"all candidates survive");
   const bad=add(U[start],R(1,g+2n));ok(mul(R(g),sub(bad,alpha[start]))[1]!==1n,"bad odd offset rejected");
   if(G[start+1]>g){
     const s=R(1,G[start+1]);ok(mul(R(g),s)[1]!==1n,"earliest tack needed");
     for(let n=start+1;n<=12;n++)ok(mul(R(G[n]),mul(R(power(n-start)),s))[1]===1n,"future-only offset");
   }
   tackRows.push({start,order:String(g),survivors:count});
 }
 const d=16,Cd=power(d)-1n;
 const raw=n=>frac(sub(U[n+d],U[n]));
 function prime(n){if(n<2)return false;for(let i=2;i*i<=n;i++)if(n%i===0)return false;return true}
 let gridBinChecks=0,projectionChecks=0,explicitTranslations=0,wrongProjection=0;const shells=[];
 for(const B of [67,131])for(const p of [1,4]){
   const n0=B+(p-B%p)%p,N=Math.floor((2*B-1-n0)/p)+1,ns=Array.from({length:N},(_,i)=>n0+p*i);
   const cuts=new Set([0,N]);
   for(let ell=8*(B+d)+1;ell<=8*(2*B-1+d)-7;ell++){
     if(ell%4!==1||!prime(ell)||Cd%BigInt(ell)===0n)continue;const t=(ell-(ell%8))/8+1,j=Math.ceil((t-d-n0)/p);if(j>=0&&j<N)cuts.add(j);
   }
   const es=[...cuts].sort((a,b)=>a-b),M=Math.max(...es.slice(1).map((v,i)=>v-es[i]));let H=1;while(2*H*M<=N)H*=2;
   const g=G[n0],ord=g/gcd(g,Cd),q=2*H,counts=Array(q).fill(0n),xs=ns.map(raw);
   for(const x of xs){
     const y=frac(mul(R(ord),x));let sum=0n;
     for(let j=0;j<q;j++){
       const lo=ceil(sub(R(ord*BigInt(j),q),y)),hi=ceil(sub(R(ord*BigInt(j+1),q),y)),c=hi-lo;
       ok(c===ord/BigInt(q)||c===(ord+BigInt(q)-1n)/BigInt(q),"grid count certificate");
       counts[j]+=c;sum+=c;gridBinChecks++;
     }
     ok(sum===ord,"full grid size");
   }
   ok(counts.reduce((s,v)=>s+v,0n)===BigInt(N)*ord,"aggregate grid size");
   const proj=[];
   for(const m of [1,7,11,49]){
     if(ord%BigInt(m)!==0n)continue;
     for(const k of [16,32]){
       const z=Array(m*k).fill(0),y=Array(k).fill(0);
       for(const x of xs){
         const b=Number(floor(mul(R(k),frac(mul(R(m),x)))));y[b]++;
         const w=Number(floor(mul(R(m*k),x)));
         ok(w%k===b,"exact quotient");projectionChecks++;
         if(Number(floor(mul(R(k),x)))!==b)wrongProjection++;
         for(let a=0;a<m;a++){
           const lab=Number(floor(mul(R(m*k),frac(add(x,R(a,m))))));
           ok(lab===(w+a*k)%(m*k),"translated bin");
           z[lab]++;explicitTranslations++;
         }
       }
       ok(z.every((v,i)=>v===y[i%k]),"uniform branch counts");
       const H0=cs=>{let total=cs.reduce((s,c)=>s+c,0);return cs.reduce((s,c)=>c?s-c/total*Math.log(c/total):s,0)};
       proj.push({m,k,identityError:(Math.log(m*k)-H0(z))-(Math.log(k)-H0(y))});
     }
   }
   shells.push({B,p,N,M,H,gridResolution:q,tackOrderBits:g.toString(2).length,returnOrderBits:ord.toString(2).length,exactBins:counts.map(String).slice(0,4),projections:proj});
 }
 ok(wrongProjection>0,"omitted multiplier mutation");
 const xm=mul(U[64],R(1,power(64))),rnext=forces[65],tail=mul(rnext,R(1,15n*power(64)));
 const bound=n=>R(16n*BigInt(d),BigInt(8*n+1)*BigInt(8*n+2)*BigInt(8*n+3));
 let digitEnumeration=0,transportChecks=0;const closure=[];
 for(const n of [9,17]){
   for(const K of [1,2,3]){
     const xs=Array.from({length:K},(_,j)=>raw(n+j)),base=frac(mul(R(Cd*power(n)),xm));
     let D=base[1],e=R(0);
     for(let j=0;j<K;j++){
       D=lcm(D,xs[j][1]);const approx=frac(mul(R(power(j)),base));
       const er=add(bound(n+j),mul(R(Cd*power(n+j)),tail));
       ok(cmp(dist(sub(xs[j],approx)),er)<=0,"certified raw-completed transport");
       e=add(e,mul(R(15),er));
     }
     const bs=base[0]*(D/base[1]),raws=xs.map(x=>x[0]*(D/x[1])),seen=new Uint8Array(16**K);
     for(let m=0;m<16**K;m++){
       let t=m,s=0n,rebuild=0;
       for(let j=0;j<K;j++){const a=t%16;t=Math.floor(t/16);rebuild+=a*16**j;s+=BigInt(a)*raws[j];}
       ok(rebuild===m&&!seen[rebuild],"additive coefficient bijection");seen[rebuild]=1;digitEnumeration++;
       const dd=mod(s-BigInt(m)*bs,D),dd2=dd<D-dd?dd:D-dd;
       ok(cmp(R(dd2,D),e)<=0,"complete raw block transport");transportChecks++;
     }
     closure.push({n,K,combinations:16**K,transportBound:e.map(String).join("/")});
   }
 }
 return {stateHorizon:end,anchorChecks,tackChecks,tackRows,gridBinChecks,projectionChecks,explicitTranslations,wrongProjection,digitEnumeration,transportChecks,closure,shells};
}
console.log(JSON.stringify(probe(),null,2));
