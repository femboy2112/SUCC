"use strict";
function probe(){
 const check=(b,m)=>{if(!b)throw Error(m)};
 const abs=a=>a<0n?-a:a;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 const mod=(a,m)=>(a%m+m)%m;
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),u=0n,v=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}check(r===1n,"inverse");return mod(u,m)}
 function F(a,b=1n){if(b<0n){a=-a;b=-b}check(b>0n,"denominator");const d=gcd(a,b);return [a/d,b/d]}
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),scale=(a,k)=>F(a[0]*k,a[1]),div=(a,k)=>F(a[0],a[1]*k);
 const frac=a=>F(mod(a[0],a[1]),a[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
 const residue=(a,m)=>mod(a[0]*inv(a[1],m),m);
 const sum=xs=>xs.reduce(add,F(0n));
 function force(n){return scale(sum([F(4n,8n*n-7n),F(-2n,8n*n-4n),F(-1n,8n*n-3n),F(-1n,8n*n-2n)]),15n)}
 function grouped(n){return scale(sum([F(4n,8n*n-7n),F(-1n,8n*n-3n),F(-(3n*n-1n),(2n*n-1n)*(4n*n-1n))]),15n)}
 function vp(a,p){a=abs(a);check(a!==0n,"zero valuation");let v=0;while(a%p===0n){a/=p;v++}return v}
 // Explicit finite representative of a chart: [real rational, rational integral at 2, integer constant on all odd components].
 function crtRegister(z2,zo,d){let tw=1n,odd=d;while(odd%2n===0n){tw*=2n;odd/=2n}
  const o=mod(zo,odd),r=residue(z2,tw);return o+odd*mod((r-o)*inv(odd,tw),tw)
 }
 function port(x,d){return frac(div(sub(x[0],F(crtRegister(x[1],x[2],d))),d))}
 const lift=r=>[r,r,0n];
 const zero=lift(F(0n));
 const nmax=160,states=[F(0n)],D=[1n],B=[1n];
 let sourceChecks=0,packetChecks=0,oldDyadicChecks=0,birthChecks=0,ladderChecks=0;
 for(let i=1;i<=nmax;i++){
  const n=BigInt(i),g=force(n);check(eq(g,grouped(n)),"literal source grouping");check(g[1]%2n===1n,"odd denominator");sourceChecks++;
  D[i]=D[i-1]/gcd(D[i-1],g[1])*g[1];B[i]=B[i-1]*16n;
  states[i]=add(scale(states[i-1],16n),g);check(D[i]%states[i][1]===0n,"state denominator");
  const K=B[i]*D[i],unwrapped=states[i][0]*(D[i]/states[i][1]),packet=mod(unwrapped,K);
  check(unwrapped===packet+2n*K,"native branch 2");check(eq(F(packet+2n*K,D[i]),states[i]),"packet reconstruction");packetChecks++;
  for(let r=0;r<=4;r++){
   const d=16n**BigInt(r),x=states[i],a=port(lift(x),d),direct=F(mod(x[0]*inv(d,x[1]),x[1]),x[1]);check(eq(a,direct),"inherited dyadic inverse torsion");oldDyadicChecks++;
  }
 }
 for(const p of [3n,5n,7n,11n,13n,19n,29n,43n,73n])for(let a=1;a<=4;a++){
  const depth=a+(p===3n||p===5n?1:0),q=p**BigInt(depth);
  const lane=p===3n||p===5n?3n:7n;let n=mod(lane*inv(8n,q),q);if(!n)n=q;
  const g=force(n),val=vp(g[0],p)-vp(g[1],p);check(val<=-a,"prime-depth witness");check(eq(g,grouped(n)),"witness grouping");
  if(n<=BigInt(nmax))check(D[Number(n)]%(p**BigInt(a))===0n,"actual D witness");birthChecks++;
 }
 for(let d=1n;d<=64n;d++){let odd=d;while(odd%2n===0n)odd/=2n;check(D[nmax]%odd===0n,"cofinal finite bank");ladderChecks++}
 const seeds=[zero,lift(F(1n,17n)),lift(F(-23n,7n)),[F(3n,11n),F(5n,9n),-7n],[F(0n),F(1n),0n],[F(0n),F(-17n,3n),0n],[F(0n),F(0n),9n]];
 let transportChecks=0,restrictionChecks=0,gaugeChecks=0,nativeAliasChecks=0,hiddenDistinctions=0,hiddenClasses=0,precisionChecks=0,nativePacketMismatch=0;
 const stages=[1,2,7,16,33,64,96,160],E=[];
 for(const n of stages){
  const k=BigInt(Math.ceil(Math.log2(n+1))),m=2n**k,e=m*D[n],M=B[n]*e,K=B[n]*D[n];E.push(e);
  const nativeSourcePort=port(lift(states[n]),K),nativeAngle=frac(div(states[n],B[n]));if(!eq(nativeSourcePort,nativeAngle))nativePacketMismatch++;
  for(const seed of seeds){
   const r=states[n],X=[add(scale(seed[0],B[n]),r),add(scale(seed[1],B[n]),r),seed[2]*B[n]],Y=frac(sub(port(X,M),port(lift(r),M)));
   check(eq(Y,port(seed,e)),"affine backtransport");transportChecks++;
   const sh=-13n;check(eq(port([add(X[0],F(sh)),add(X[1],F(sh)),X[2]+sh],M),port(X,M)),"diagonal gauge");gaugeChecks++;
   for(let d=1n;d<=64n;d++)if(e%d===0n){
    check(eq(frac(scale(Y,e/d)),port(seed,d)),"cofinal restriction");restrictionChecks++;
    // directed phase bin (not floating angles); transporting its radius pays the multiplication factor
    const bits=BigInt(e.toString(2).length+n),den=2n**bits;
    const lo=F(Y[0]*den/Y[1],den),err=sub(Y,lo);
    check(!lt(err,F(0n))&&lt(err,F(1n,den)),"floor bin");
    check(lt(scale(err,e/d),F(1n,2n**BigInt(n)*d)),"paid restriction error");precisionChecks++;
   }
   const Xnat=frac(sub(port(X,K),nativeSourcePort));check(eq(Xnat,port(seed,D[n])),"native denominator collapse");
  }
  const distinct=new Set();
  for(let a=0n;a<m;a++){
   const seed=[F(0n),F(a),0n],r=states[n],X=[r,add(r,F(B[n]*a)),0n];
   check(eq(port(X,K),nativeSourcePort),"exact native hidden alias");nativeAliasChecks++;
   const y=frac(sub(port(X,M),port(lift(r),M)));
   const direct=F(mod(-a*inv(D[n],m),m),m);check(eq(y,direct),"pure binary phase");hiddenDistinctions++;
   distinct.add(y.join("/"));
  }
  check(distinct.size===Number(m),"sharp binary alphabet");hiddenClasses+=distinct.size;
 }
 for(let j=1;j<E.length;j++)check(E[j]%E[j-1]===0n,"nested repaired depth");
 // Explicit rational-lift sequence approaches a pure dyadic nonzero hidden point.
 let rationalLimitChecks=0;
 for(let k=1;k<=32;k++){
  const q=2n**BigInt(k)+1n,r=F(1n,q);check(residue(r,q-1n)===1n,"2-adic approach");
  check(lt(r,F(1n,q-1n)),"real approach");for(const d of [3n,5n,9n,15n,35n])check(eq(port(lift(r),d),div(r,d)),"odd port approaches zero");
  const d=2n**BigInt(k),target=port([F(0n),F(1n),0n],d),actual=port(lift(r),d);
  check(eq(frac(sub(actual,target)),div(r,d)),"deep phase approach");rationalLimitChecks++;
 }
 // A source blind cancellation control: pure real seed shift -beta would make the completed real orbit zero.
 // Finite exact proxy: use beta_N=R_N/16^N, check earlier raw values equal the negative finite future-tail.
 let lockChecks=0;const N=80,anchor=neg(div(states[N],B[N]));
 for(let j=0;j<=N;j+=5){
  const locked=add(states[j],scale(anchor,B[j]));let tail=F(0n);
  for(let t=j+1;t<=N;t++)tail=add(tail,div(force(BigInt(t)),16n**BigInt(t-j)));
  check(eq(locked,neg(tail)),"same-forcing finite tail lock");lockChecks++;
 }
 return {status:"PASS",method:"exact BigInt rational arithmetic; literal four poles versus independently grouped forcing; CRT chart and direct transported phases",scope:"declared adelic lift, exact finite implementations only; not a physical sensor or selected statistical estimate",nmax,sourceChecks,packetChecks,oldDyadicChecks,birthChecks,ladderChecks,transportChecks,restrictionChecks,gaugeChecks,nativeAliasChecks,hiddenDistinctions,hiddenClasses,precisionChecks,nativePacketMismatch,rationalLimitChecks,lockChecks,stages,limits:"no full repository gates or external referee; no pi normality, physical implementation or global higher-jet reconstruction claimed"};
}
console.log(JSON.stringify(probe(),null,2));
