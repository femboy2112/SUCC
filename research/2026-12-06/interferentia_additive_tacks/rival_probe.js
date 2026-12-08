// Run: node rival_probe.js. Exact finite matched-lattice Newton interpolation checks.
function rivalProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,b)=>((a%b)+b)%b;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"nonzero denominator");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const ar=a=>R(abs(a[0]),a[1]),floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=a=>sub(a,R(floor(a))),pow16=n=>16n**BigInt(n);
 const odd=n=>{while(n%2n===0n)n/=2n;return n};
 const v2i=n=>{n=abs(n);if(n===0n)return Infinity;let k=0;while(n%2n===0n){n/=2n;k++}return k};
 const v2=x=>v2i(x[0])-v2i(x[1]);
 const P=[R(4),R(0),R(0),R(-2),R(-1),R(-1),R(0),R(0)];
 const Q=[R(0),R(4),R(2),R(2),R(0),R(0),R(-1,2),R(0)];
 const A=P.map((x,i)=>add(x,Q[i]));
 const configs=[{q:3,b:5,m:4,sign:1,r:R(-1,239)},{q:5,b:9,m:7,sign:-1,r:R(4765,441284)}];
 const end=64,N=24,M=120,depth=34,precision=3;
 const U=[R(0)],V=[R(0)],rp=[R(0)],rq=[R(0)],LP=[1n],LQ=[1n],G=[1n],alphas=[R(0)],charts=[[]],lattices=[[]],hybrids=configs.map(c=>({...c,E:R(0),J:0,ata:R(0),l:1n,last:0,Ws:[R(0)],Hs:[1n]}));
 function inverse(a,b){let x=0n,y=1n,r=b,s=mod(a,b);while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,b)}
 function pairAnchor(L1,L2,delta){const g=gcd(L1,L2),a=L1/g,b=L2/g,L=g*a*b,z=mul(R(L),delta);ok(z[1]===1n,"compatible difference");return a===1n?R(0):R(mod(z[0]*inverse(b,a),a),L1)}
 function fullAnchor(states,denoms){let a=R(0),g=denoms[0];for(let j=1;j<states.length;j++){const off=pairAnchor(g,denoms[j],sub(sub(states[0],states[j]),a));a=add(a,off);g=gcd(g,denoms[j]);a=sub(a,R(floor(mul(R(g),a)),g));}return [a,g]}
 let envelopeChecks=0;
 for(let n=1;n<=M+1;n++){
   let p=R(0),q=R(0),lp=LP[n-1],lq=LQ[n-1];
   for(let j=1;j<=8;j++){
     let k=BigInt(8*(n-1)+j);
     p=add(p,mul(P[j-1],R(1,k)));q=add(q,mul(Q[j-1],R(1,k)));
     if(P[j-1][0])lp=lcm(lp,odd(k));if(Q[j-1][0])lq=lcm(lq,odd(k));
   }
   rp.push(p);rq.push(q);U.push(add(mul(R(16),U[n-1]),p));V.push(add(mul(R(16),V[n-1]),q));LP.push(lp);LQ.push(lq);
   if(n>end)continue;
   const states=[U[n],V[n]],denoms=[lp,lq];
   for(const h of hybrids){
     let e=R(0);for(let j=1;j<=8;j++){const k=8*(n-1)+j;if(k%h.q===0)e=add(e,mul(A[j-1],R(1,k)))}
     h.E=add(mul(R(16),h.E),e);
     let J=1;while(BigInt(h.b)**BigInt(2*J+1)<pow16(n))J++;
     for(let k=h.J;k<J;k++){
       const e=2*k+1,term=R((k%2?-1n:1n)*h.r[0]**BigInt(e),BigInt(e)*h.r[1]**BigInt(e));
       h.ata=add(h.ata,term);
     }
     h.J=J;const cut=Math.floor(8*n/h.q);
     for(let k=h.last+1;k<=cut;k++)if(k%2)h.l=lcm(h.l,BigInt(k));
     h.last=cut;
     const W=add(mul(R(h.m*h.q*h.sign,2),h.E),mul(R(pow16(n),4),h.ata));
     const H=4n*h.l*h.r[1]**BigInt(2*J-1);
     ok(H%W[1]===0n&&H%h.Hs[n-1]===0n,"hybrid envelope");
     h.Ws.push(W);h.Hs.push(H);states.push(W);denoms.push(H);
   }
   const [a,g]=fullAnchor(states,denoms);ok(g%G[n-1]===0n&&g%2n===1n,"nested odd common conductor");
   ok(mul(R(g),sub(frac(U[n]),a))[1]===1n,"original anchor");
   G.push(g);alphas.push(a);charts.push(states);lattices.push(denoms);
   for(let i=0;i<states.length;i++){ok(denoms[i]%states[i][1]===0n,"original chart envelope");envelopeChecks++}
 }
 const lo=mul(U[M],R(1,pow16(M))),hi=add(lo,mul(rp[M+1],R(1,15n*pow16(M))));
 const prefix=floor(mul(R(pow16(depth)),lo));
 ok(prefix===floor(mul(R(pow16(depth)),hi)),"certified common prefix");
 function suffix(kind,l){if(kind==="normal"){let s="";for(let k=1;s.length<l;k++)s+=k.toString(16);return s.slice(0,l)}return Array.from({length:l},(_,i)=>Number.isInteger(Math.sqrt(i+1))?"1":"0").join("")}
 const bin=(n,j)=>{let z=1n;for(let i=1;i<=j;i++)z=z*BigInt(n-i+1)/BigInt(i);return z};
 const rows=[];let isometry=0,modChecks=0,tackChecks=0,intervalChecks=0,injectionChecks=0;
 for(const kind of ["normal","sparse_nonnormal"]){
   const s=suffix(kind,160),a=prefix*pow16(s.length)+BigInt("0x"+s),den=pow16(depth+s.length);
   const delta=[sub(R(a,den),hi),sub(R(a+1n,den),lo)];
   const mid=mul(add(delta[0],delta[1]),R(1,2)),beta=[R(0)],Z=[R(0)],steps=[R(0)],Es=[R(0)],up=[R(0)],vp=[R(0)];
   let prevK=0n,maxInjectionBits=0,maxRatioNum=0;
   for(let n=1;n<=end;n++){
     let past=R(0);for(let j=1;j<n;j++)past=add(past,mul(beta[j],R(bin(n,j))));
     let step=R(0),b=R(0);
     if(n>N){
       step=R(2n**BigInt(precision+1+Math.floor(Math.log2(n))),G[n]);
       const goal=sub(mul(R(pow16(n)),mid),past),q=mul(goal,R(step[1],step[0]));
       b=mul(step,R(floor(add(q,R(1,2)))));
     }
     beta.push(b);const z=add(past,b);Z.push(z);steps.push(step);
     ok(G[n]%z[1]===0n,"common state perturbation lattice");
     if(n<=N)ok(z[0]===0n,"matched prefix");
     else {
       const e1=sub(z,mul(R(pow16(n)),delta[1])),e2=sub(z,mul(R(pow16(n)),delta[0]));
       ok(cmp(ar(e1),step)<0&&cmp(ar(e2),step)<0,"whole target interval precision");intervalChecks++;
     }
     const dr=sub(z,mul(R(16),Z[n-1]));Es.push(dr);ok(cmp(add(rp[n],dr),R(0))>0&&cmp(add(rq[n],dr),R(0))>0,"positive mutated forcing");
     const x=add(U[n],z),y=add(V[n],z);up.push(x);vp.push(y);
     ok(eq(x,add(mul(R(16),up[n-1]),add(rp[n],dr)))&&eq(y,add(mul(R(16),vp[n-1]),add(rq[n],dr))),"exact mutated recurrence");
     ok(v2(z)>=precision,"same mod 8");modChecks++;
     const shifted=charts[n].map(v=>add(v,z));
     for(let i=0;i<shifted.length;i++){
       ok(lattices[n][i]%shifted[i][1]===0n&&eq(sub(shifted[0],shifted[i]),sub(charts[n][0],charts[n][i])),"exact same lattice and tack differences");tackChecks++;
     }
     const [an,gn]=fullAnchor(shifted,lattices[n]);ok(eq(an,alphas[n])&&gn===G[n],"same full anchor");
     const oldK=mul(R(G[n]),sub(frac(U[n]),an)),newK=mul(R(G[n]),sub(frac(x),an));
     const gz=mul(R(G[n]),z);ok(oldK[1]===1n&&newK[1]===1n&&gz[1]===1n&&mod(oldK[0]+gz[0],G[n])===newK[0],"cofactor coordinate shift");
     const inj=mul(R(G[n]),dr);ok(inj[1]===1n,"integer injection change");
     const oldinj=mul(R(G[n]),sub(add(mul(R(16),alphas[n-1]),rp[n]),an));
     ok(oldinj[1]===1n&&mod(16n*(G[n]/G[n-1])*prevK+oldinj[0]+inj[0],G[n])===newK[0],"exact modified cofactor successor");prevK=newK[0];
     if(n>N+1){
       const cap=mul(R(G[n]),add(steps[n],mul(R(16),steps[n-1])));
       ok(cmp(ar(inj),cap)<0,"quantized injection bound");injectionChecks++;
       if(inj[0])maxInjectionBits=Math.max(maxInjectionBits,abs(inj[0]).toString(2).length);
     }
   }
   for(let n=1;n<=end;n++)for(let m=0;m<n;m++){
     const k=v2i(BigInt(n-m));ok(v2(sub(U[n],U[m]))===k,"authentic finite isometry");
     ok(v2(sub(Z[n],Z[m]))>=k+1,"strict perturbation");
     ok(v2(sub(up[n],up[m]))===k,"mutant finite isometry");isometry++;
   }
   rows.push({kind,firstChangedClock:N+1,lastClock:end,maxPostTransitionInjectionBits:maxInjectionBits,tailLatticeBits:G[end].toString(2).length,cofactorEnvelopeBits:[24,32,48,64].map(n=>({n,bits:G[n].toString(2).length})),lastCoefficient:beta[end].map(String)});
 }
 return {prefixHex:prefix.toString(16).padStart(depth,"0"),endpointTerms:M,matchedClocks:N,finalClock:end,precision,originalChartEnvelopeChecks:envelopeChecks,targetIntervalChecks:intervalChecks,exactTackComparisons:tackChecks,mod8Comparisons:modChecks,pairIsometryComparisons:isometry,injectionBoundChecks:injectionChecks,rows};
}
console.log(JSON.stringify(rivalProbe(),null,2));
