// Run: node shell_probe.js. Modular direct recurrence and natural-shell finite certificates.
function shellProbe(){
 const ck=(x,s)=>{if(!x)throw Error(s)},mod=(x,m)=>((x%m)+m)%m;
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ck(r===1n,"inverse");return mod(x,m)}
 const W=[4n,0n,0n,-2n,-1n,-1n,0n,0n],d=16,Bs=[257,1025,8193,32771],max=2*Math.max(...Bs)+d;
 const specs=[[5,4],[37,2],[73,2]],streams=new Map();
 for(const [p0,L] of specs){
   const p=BigInt(p0),M=p**BigInt(L),a=new Int32Array(max+1),k=new Int32Array(max+1),q=new Int32Array(max+1);
   q[0]=1;let K=0,Q=1n,z=0n;
   for(let n=1;n<=max;n++){
     let old=Q;while(Q*p<=8n*BigInt(n)){Q*=p;K++}
     z=16n*z*(Q/old);
     for(let j=1;j<=8;j++)if(W[j-1]){
       let v=8n*BigInt(n-1)+BigInt(j),r=Q;
       while(v%p===0n){v/=p;r/=p}
       z+=W[j-1]*r*inv(v,M);
     }
     z=mod(z,M);a[n]=Number(z);q[n]=Number(Q);k[n]=K;
   }
   streams.set(p0,{p:p0,L,M:Number(M),a,k,q});
 }
 const mmod=(x,m)=>((x%m)+m)%m, gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a;};
 function vp(n,p,L){let v=0;while(v<L&&n%p===0){n/=p;v++}return v}
 function pow(a,b,m){let z=1;while(b){if(b%2)z=z*a%m;a=a*a%m;b=Math.floor(b/2)}return z%m}
 function grid(v,p,L,stride){
   const M=p**L,e=vp(v,p,L),s=1+vp(stride,p,100),r=L-e,step=p**Math.min(r,s),P=p**Math.max(0,r-s),scale=p**e,base=(v/scale)%step;
   return {v,p,L,M,e,s,r,step,P,scale,base};
 }
 function label(v,g){ck(v%g.scale===0,"scale");const a=v/g.scale;ck(a%g.step===g.base&&Math.floor(a/g.step)<g.P,"coset");return Math.floor(a/g.step)}
 // All quantities are small exact integers; test two fixed equal-volume rectangles.
 function hit(xs,Ms,which){return xs.every((a,i)=>which===0?2*a<Ms[i]:4*a>=Ms[i]&&4*a<3*Ms[i])}
 function ghit(g,which){let n=0;for(let j=0;j<g.P;j++){const a=g.scale*(g.base+g.step*j);if(which===0?2*a<g.M:4*a>=g.M&&4*a<3*g.M)n++}return n}
 const results=[];let transitionChecks=0,returnChecks=0,completeCycleChecks=0,completeVisits=0,rectangleChecks=0;
 for(const B of Bs){
   const configs=[];
   for(const l of [2,3,4])if(streams.get(5).k[B]>=l)configs.push({ps:[5],ls:[l],stride:9});
   configs.push({ps:[5,37,73],ls:[3,Math.min(2,streams.get(37).k[B]),Math.min(2,streams.get(73).k[B])],stride:18});
   if(B===Bs.at(-1))configs.push({ps:[5,37,73],ls:[3,2,2],stride:180});
   for(const {ps,ls,stride} of configs){
     const ss=ps.map(p=>streams.get(p)),Ms=ps.map((p,i)=>p**ls[i]);ck(ss.every((s,i)=>s.k[B]>=ls[i]&&ls[i]>=1),"available depth");
     function ret(n){return ss.map((s,i)=>mmod(s.a[n+d]-(s.q[n+d]/s.q[n])*s.a[n],Ms[i]))}
     function cut(n){
       return ss.some((s,i)=>{
         if(s.k[n]!==s.k[n-1])return true;
         const q=s.q[n]/s.p**(ls[i]-1);
         return Math.floor(8*n/q)!==Math.floor(8*(n-1)/q);
       })
     }
     const edges=[B];for(let n=B+1;n<2*B+d;n++){
       if(cut(n))edges.push(n);
       else{for(let i=0;i<ss.length;i++)ck(ss[i].a[n]%Ms[i]===16*ss[i].a[n-1]%Ms[i],"free scaled transition");transitionChecks+=ss.length;}
     }edges.push(2*B+d);
     const counts=Array.from({length:stride},()=>({N:0,used:0,hit:[0,0],pred:[0,0],gridDebt:[0,0]}));
     for(let n=B;n<2*B;n++){const c=counts[n%stride];c.N++;const xs=ret(n);for(let w=0;w<2;w++)if(hit(xs,Ms,w))c.hit[w]++}
     let good=0,whole=0,unresolved=0,maxPeriod=1;
     for(let j=0;j<edges.length-1;j++){
       const l=edges[j],r=Math.min(2*B,edges[j+1]-d);if(l>=r)continue;good+=r-l;
       let x=ret(l);
       for(let n=l;n<r;n++){
         const y=ret(n);ck(x.every((a,i)=>a===y[i]),"return rotation");
         for(let i=0;i<ss.length;i++)ck(y[i]===mmod((pow(16,d,Ms[i])-1)*(ss[i].a[n]%Ms[i]),Ms[i]),"return source factor");
         returnChecks+=ss.length;x=x.map((v,i)=>16*v%Ms[i]);
       }
       for(let a=0;a<stride;a++){
         const n=l+mmod(a-l,stride);if(n>=r)continue;
         const len=1+Math.floor((r-1-n)/stride),xs=ret(n),gs=xs.map((v,i)=>grid(v,ps[i],ls[i],stride)),P=gs.reduce((a,g)=>a*g.P,1);
         maxPeriod=Math.max(maxPeriod,P);ck(gs.every((g,i)=>pow(16,stride*P,Ms[i])*g.v%Ms[i]===g.v),"period");
         if(gs.some(g=>g.e===g.L))unresolved+=len;
         const cycles=Math.floor(len/P),used=cycles*P;if(!used)continue;
         const c=counts[a],per=[0,1].map(w=>gs.reduce((a,g)=>a*ghit(g,w),1)),hits=[0,0];let seen=new Set();
         for(let t=0;t<used;t++){
           const z=ret(n+stride*t);let key=0,m=1;
           for(let i=0;i<gs.length;i++){key+=label(z[i],gs[i])*m;m*=gs[i].P}
           ck(!seen.has(key),"complete joint grid unique");seen.add(key);
           for(let w=0;w<2;w++)if(hit(z,Ms,w))hits[w]++;
           if((t+1)%P===0){ck(seen.size===P,"complete product");seen=new Set();completeCycleChecks++}
         }
         completeVisits+=used;whole+=used;c.used+=used;
         for(let w=0;w<2;w++){ck(hits[w]===cycles*per[w],"exact rectangle grid count");c.pred[w]+=hits[w];c.gridDebt[w]+=cycles*Math.abs(2**ps.length*per[w]-P)}
       }
     }
     let maxError=0,maxBound=0;
     for(const c of counts)if(c.N){
       const D=2**ps.length;
       for(let w=0;w<2;w++){
         const bad=c.N-c.used;
         ck(c.hit[w]>=c.pred[w]&&c.hit[w]<=c.pred[w]+bad,"clipped contribution");
         const error=Math.abs(D*c.hit[w]-c.N),bound=D*bad+c.gridDebt[w];
         ck(error<=bound,"exact rectangle discrepancy certificate");rectangleChecks++;
         maxError=Math.max(maxError,error/(D*c.N));maxBound=Math.max(maxBound,bound/(D*c.N));
       }
     }
     results.push({B,ps,ls,stride,plateaus:edges.length-1,good,clipped:B-whole,completeVisits:whole,unresolvedGoodStarts:unresolved,maxPeriod,maxRectangleErrorDisplay:maxError,maxCertifiedBoundDisplay:maxBound});
   }
 }
 return {maxStateClock:max,transitionChecks,returnChecks,completeCycleChecks,completeVisits,rectangleChecks,results};
}
console.log(JSON.stringify(shellProbe(),null,2));
