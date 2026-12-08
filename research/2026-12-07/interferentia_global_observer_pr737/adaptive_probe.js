// Run node adaptive_probe.js. Exact source and adaptive frame changes.
function adaptiveProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 const floor=(a,b)=>{if(b<0n){a=-a;b=-b}return a>=0n?a/b:-((-a+b-1n)/b)};
 function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const round=(a,b)=>floor(2n*a+b,2n*b);
 const P=[4n,0n,0n,-2n,-1n,-1n,0n],Z=[8n,-8n,-4n,-8n,-2n,-2n,1n],b=16n,d=16,end=1082;
 let L=1n;for(let k=1n;k<=8n*BigInt(end);k++)L=L/gcd(L,k)*k;
 const U=[0n],V=[0n],FP=[0n],FZ=[0n];
 for(let n=1;n<=end;n++){let p=0n,z=0n;for(let i=0;i<7;i++){const t=L/BigInt(8*(n-1)+i+1);p+=P[i]*t;z+=Z[i]*t}FP.push(p);FZ.push(z);U.push(b*U.at(-1)+p);V.push(b*V.at(-1)+z)}
 const D=(u,n)=>u[n+d]-u[n],K=(f,n,l)=>{let a=0n;for(let j=1;j<=l;j++)a=b*a+f[n+d+j]-f[n+j];return a};
 const stats={state:0,connectionOmissions:0,frozen:0,frozenOmissions:0,actualReturn:0,returnOmissions:0,delayed:0,delayedOmissions:0,untransport:0,exactTarget:0,quantizedTarget:0,lockBins:0,support:0,entropy:0,naiveError:0};
 const rows=[];
 function H(m,N){let s=0;for(const v of m.values()){let p=v/N;s-=p*Math.log2(p)}return s}
 const inc=(m,k)=>m.set(k,(m.get(k)||0)+1);
 function updateSet(m,k,x){if(!m.has(k))m.set(k,new Set());m.get(k).add(x)}
 for(const B of [67,257,521]){
  let ell=0,Q=1n;while(Q*65536n<=BigInt(B)**2n){ell+=4;Q*=65536n}
  const BB=BigInt(B),B2=BB*BB,starts=Array.from({length:B},(_,i)=>B+i).filter(n=>n%4===0);
  for(const q of [4,16,64]){
   const qq=BigInt(q),G=qq*BigInt(d)*Q,M=G*L,xiDen=BigInt(d)*L;
   for(const mode of ["constant","alternating","lock","target"]){
    const J=new Map(),A=new Map(),T=new Map(),jointA=new Map(),jointJ=new Map(),Fcount=new Map(),AB=new Map(),JB=new Map(),out=new Map();
    let localWrong=0,localReturnWrong=0,localConnectionWrong=0,localDelayedWrong=0;
    const last=2*B+d+ell;
    for(let n=B-1;n<=last;n++){
     let j=mode==="constant"?2n*qq:mode==="alternating"?(n%2?2n:-3n)*qq:0n;
     if(n>=B&&n<2*B&&(mode==="lock"||mode==="target")){
      const a=mod(Q*D(U,n),L),xi=B2*D(V,n),td=mode==="lock"?1n:BB,tn=mode==="lock"?0n:BigInt(n-B);
      ok(xi<0n&&-xi*40n>=xiDen&&-xi*7n<=xiDen,"marker arc bound");
      const num=BigInt(d)*(tn*L-td*a),den=td*xi; // j*=num/den, normalize sign.
      const pn=den<0n?-num:num,pd=abs(den);
      ok(pn*xi===pd*BigInt(d)*(tn*L-td*a)/td || pn*xi*td===pd*BigInt(d)*(tn*L-td*a),"exact rational target equality");
      // Use cross multiplication, no integer-division approximation.
      ok(pn*xi*td===pd*BigInt(d)*(tn*L-td*a),"exact target cross product");
      stats.exactTarget++;
      j=round(qq*pn,pd);ok(abs(j)<=40n*qq,"bounded policy");
      const err=(a*td-tn*L)*qq*BigInt(d)+j*xi*td;
      ok(abs(err)*14n<=td*xiDen,"quantized target bound");stats.quantizedTarget++;
      if(mode==="lock"&&n%4===0){
       const marker=floor(128n*qq*xi,xiDen),ab=qq*a/L;
       const hbin=qq*mod(Q*(G*D(U,n)+j*B2*D(V,n)),M)/M;
       ok(hbin===0n||hbin===qq-1n,"lock in seam bins");stats.lockBins++;
       updateSet(AB,`${marker}/${j}`,String(ab));updateSet(JB,`${marker}/${ab}`,String(j));
       inc(jointA,`${marker}/${ab}`);inc(jointJ,`${marker}/${j}`);inc(Fcount,String(marker));inc(out,String(hbin));
      }
     }
     J.set(n,j);
    }
    const X=n=>G*U[n]+B2*J.get(n)*V[n],Y=n=>G*D(U,n)+B2*J.get(n)*D(V,n);
    let naive=X(B-1),diff=0n;
    for(let n=B-1;n<last;n++){
     const j=J.get(n),j1=J.get(n+1),conn=b*B2*(j1-j)*V[n],f=G*FP[n+1]+B2*j1*FZ[n+1];
     ok(X(n+1)===b*X(n)+f+conn,"state connection");stats.state++;
     if(conn){ok(X(n+1)!==b*X(n)+f,"omitted state connection");stats.connectionOmissions++;localConnectionWrong++}
     naive=b*naive+f;diff=b*diff+conn;ok(X(n+1)-naive===diff,"naive error convolution");stats.naiveError++;
    }
    for(const n of starts){
     const j=J.get(n),j1=J.get(n+1),jd=J.get(n+d),jl=J.get(n+ell);
     const fp=FP[n+d+1]-FP[n+1],fz=FZ[n+d+1]-FZ[n+1],conn=b*B2*(j1-j)*D(V,n);
     ok(Y(n+1)===b*Y(n)+G*fp+B2*j1*fz+conn,"frozen return connection");stats.frozen++;
     if(conn){ok(Y(n+1)!==b*Y(n)+G*fp+B2*j1*fz,"omitted return connection");stats.frozenOmissions++}
     const actualExtra=B2*(jd-j)*V[n+d];ok(X(n+d)-X(n)===Y(n)+actualExtra,"actual vs frozen return");stats.actualReturn++;
     if(actualExtra){ok(X(n+d)-X(n)!==Y(n),"return omission");stats.returnOmissions++;localReturnWrong++}
     const replay=G*K(FP,n,ell)+B2*j*K(FZ,n,ell),switchExtra=B2*(jl-j)*D(V,n+ell);
     ok(Y(n+ell)===Q*Y(n)+replay+switchExtra,"delayed switch");stats.delayed++;
     if(switchExtra){ok(Y(n+ell)!==Q*Y(n)+replay,"omitted delay switch");stats.delayedOmissions++;localDelayedWrong++}
     ok(Q*Y(n)-Q*B2*j*D(V,n)+G*K(FP,n,ell)===G*D(U,n+ell),"objective global replay");stats.untransport++;
     ok(X(n)-B2*j*V[n]===G*U[n],"objective untransport");
    }
    if(mode==="lock"){
     let amax=0,jmax=0;for(const v of AB.values()){ok(v.size<=3,"inverse support");amax=Math.max(amax,v.size);stats.support++}
     for(const v of JB.values()){ok(v.size<=256,"policy support");jmax=Math.max(jmax,v.size);stats.support++}
     const N=starts.length,ha=H(jointA,N)-H(Fcount,N),hj=H(jointJ,N)-H(Fcount,N);
     ok(hj>=ha-Math.log2(3)-1e-10&&hj<=ha+8+1e-10,"conditional entropy bounds");stats.entropy++;
     rows.push({B,q,ell,mode,N,markerCells:Fcount.size,maxOriginalBinsPerPolicy:amax,maxPolicyChoicesPerOriginalBin:jmax,conditionalSourceEntropyDisplay:ha,conditionalPolicyEntropyDisplay:hj,lockedBinEntropyDisplay:H(out,N),connectionOmissions:localConnectionWrong,returnOmissions:localReturnWrong,delayOmissions:localDelayedWrong});
    }
    if(mode==="constant"){ok(localConnectionWrong===0&&localReturnWrong===0&&localDelayedWrong===0,"constant chart control")}
    if(ell===0)ok(localDelayedWrong===0,"zero delay control");
   }
  }
 }
 ok(stats.connectionOmissions>0&&stats.returnOmissions>0&&stats.delayedOmissions>0,"nontrivial switch coverage");
 return{denominatorBits:L.toString(2).length,lastClock:end,stats,rows};
}
console.log(JSON.stringify(adaptiveProbe(),null,2));
