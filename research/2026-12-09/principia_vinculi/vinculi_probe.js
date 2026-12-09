// Node.js standalone exact arithmetic and floating spectrum diagnostic.
console.log(JSON.stringify((function vinculiProbe(){
 const b=16n, A=(x,s)=>{if(!x)throw Error(s)},mod=(a,m)=>(a%m+m)%m;
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}A(r===1n,"inverse");return mod(x,m)}
 function pow(a,k,m){let x=1n%m;for(a=mod(a,m);k;k>>=1n,a=a*a%m)if(k&1n)x=x*a%m;return x}
 function vp(a,p){if(!a)return Infinity;let k=0;while(a%p===0n){a/=p;k++}return k}
 function factor(n){let ps=[];for(let p=2n;p*p<=n;p=p===2n?3n:p+2n)if(n%p===0n){let a=vp(n,p);ps.push([p,a]);n/=p**BigInt(a)}if(n>1n)ps.push([n,1]);return ps}
 const ceil=(a,d)=>a>=0n?(a+d-1n)/d:a/d;
 const e=(a,d)=>2*Math.PI*Number((mod(a,d)<<52n)/d)/2**52;
 const rnd=x=>Number(x.toPrecision(10)), hb=x=>x<=0||x>=1?0:-x*Math.log2(x)-(1-x)*Math.log2(1-x);
 let counts={nativeTransitions:0,oddPrimeBirthThresholds:0,lowChargePrecisionChecks:0,firstPhaseDefects:0,relativeShiftCosets:0,finiteAlgebraSupportChecks:0,borweinIntegerChecks:0,aliasActivationChecks:0,aliasScreenChecks:0,groupedPhaseIdentities:0,entropyWitnessChecks:0};
 // Finite group: twirl by all character labels of the quotient G/H; scaled-by-2 offdiagonal terms for the +/- states.
 for(const K of [12,24,45,60,105])for(let L=1;L<=K;L++)if(K%L===0){
   const stride=K/L;
   for(let d=1;d<K;d++){
     const accessible=d%stride===0;
     for(let s=0;s<K;s+=stride){A(((s-d)%K+K)%K===0?accessible:true,"support leak");counts.finiteAlgebraSupportChecks++}
     A(Array.from({length:L},(_,i)=>i*stride).includes(d)===accessible,"bridge membership");
   }
 }
 // Exact integer convolution analogue: support and first-crossing count in a no-wrap chart.
 for(const rs of [[1,2,3],[3,3,4],[2,5,7,8],[1,1,1,1,1],[4,6,7,9]]){
   let hist=new Map([[0,1n]]),R=0,tot=1n;
   for(let r of rs){let h=new Map();for(const [x,c] of hist)for(let k=-r;k<=r;k++)h.set(x+k,(h.get(x+k)||0n)+c);hist=h;R+=r;tot*=BigInt(2*r+1)}
   for(let a=0;a<=R+1;a++){let escaped=0n;for(const [x,c] of hist)if(Math.abs(x)>a)escaped+=c;A((escaped===0n)===(a>=R),"support plateau");const d=R-a;if(d>0&&d<=Math.min(...rs.map(r=>2*r+1))){let C=1n;for(let i=1;i<=rs.length;i++)C=C*BigInt(d-1+i)/BigInt(i);A(escaped===2n*C,"first spill stars bars")}counts.borweinIntegerChecks++}
   A([...hist.values()].reduce((x,y)=>x+y,0n)===tot,"normalization")
 }
 const Bs=[64,256,1024,4096],rows=[{a:0n,D:1n}],terms=[[1,60],[4,-30],[5,-15],[6,-15]];
 let a=0n,D=1n;
 for(let n=1;n<=2*Bs.at(-1)+1;n++){
   let d=1n;for(let [j] of terms)d=lcm(d,BigInt(8*n-8+j));
   let g=0n;for(let [j,w] of terms)g+=BigInt(w)*(d/BigInt(8*n-8+j));
   let c=gcd(g,d);g/=c;d/=c;
   const dn=lcm(D,d);
   for(const [p] of factor(dn/D)){
     const k=vp(dn,p),Q=p**BigInt(k);A(vp(d,p)===k,"primitive birth");
     const num=mod(g*inv((d/Q)*pow(b,BigInt(n),Q),Q),Q);
     A(num%p!==0n&&D%Q!==0n&&dn%Q===0n,"first activated odd translation");counts.oddPrimeBirthThresholds++;
   }
   a=b*a*(dn/D)+g*(dn/d);D=dn;rows.push({a,D});counts.nativeTransitions++;
 }
 function gram(ph,m,H){
   const n=2*m,M=Array.from({length:n},()=>Array(n).fill(0));
   for(let i=0;i<m;i++)for(let j=0;j<m;j++){let re=0,im=0;for(let k=0;k<H;k++){const d=ph[i*H+k]-ph[j*H+k];re+=Math.cos(d)/(m*H);im+=Math.sin(d)/(m*H)}
     M[i][j]=M[i+m][j+m]=re;M[i][j+m]=-im;M[i+m][j]=im;
   }
   // Cyclic Jacobi eigenvalue iteration on the realification of a Hermitian matrix.
   for(let sweep=0;sweep<80;sweep++){let peak=0;
     for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let v=M[p][q];peak=Math.max(peak,Math.abs(v));if(Math.abs(v)<1e-13)continue;let tau=(M[q][q]-M[p][p])/(2*v),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.hypot(1,tau)),c=1/Math.hypot(1,t),s=t*c;let x=M[p][p],y=M[q][q];M[p][p]=x-t*v;M[q][q]=y+t*v;M[p][q]=M[q][p]=0;for(let k=0;k<n;k++)if(k!==p&&k!==q){let u=M[k][p],w=M[k][q];M[k][p]=M[p][k]=c*u-s*w;M[k][q]=M[q][k]=s*u+c*w}}
     if(peak<1e-12)break;
   }
   let vals=M.map((r,i)=>r[i]).sort((x,y)=>y-x);
   A(vals.at(-1)>-1e-9&&Math.abs(vals.reduce((s,x)=>s+x,0)-2)<1e-8,"gram trace/positivity");
   for(let i=0;i<n;i+=2)A(Math.abs(vals[i]-vals[i+1])<1e-8,"paired realification eigenvalues");
   return {delta:vals[0],entropy:vals.reduce((s,x)=>s-(x>1e-14?x*Math.log2(x)/2:0),0)}
 }
 const out=[];
 for(const B of Bs){
   const N=2*B+1,K=b**BigInt(N),S=b**BigInt(B),r=rows[N],g=gcd(r.a,r.D),q=r.D/g,a=r.a/g;
   let Q=1n,port=[];
   for(const p of [3n,5n]){let k=vp(q,p),Qp=p**BigInt(k),cp=mod(a*inv(q/Qp,Qp),Qp);Q*=Qp;port.push({p,k,Qp,cp});
     A(k>0&&cp%p!==0n,"actual deepest unit charge");
     const lags=[1,2,3,5,7,9,15,25,27,81,125,B-1].filter(x=>x>0&&x<B);
     for(let t of [1,2,Math.floor(B/3),B])for(let d of lags){
       const x=mod(cp*inv(pow(b,BigInt(t),Qp),Qp),Qp), y=mod(cp*inv(pow(b,BigInt(t+d),Qp),Qp),Qp),v=Math.min(k,1+vp(BigInt(d),p));
       for(let j=1;j<=k;j++){let P=p**BigInt(j);A((mod(x-y,P)===0n)===(j<=v),"LTE precision plateau");counts.lowChargePrecisionChecks++}
       if(v<k){A(mod((y-x)/(p**BigInt(v)),p)!==0n,"primitive first phase defect");counts.firstPhaseDefects++}
       counts.relativeShiftCosets++;
     }
   }
   const E=q/Q,E0=gcd(E,rows[B].D),c=mod(a*inv(E,Q),Q);
   // Old-carrier changed-seed control: prescribe all-zero completed word inside zero prefix.
   const j=ceil(4n*a-q,4n*q*S),lo=4n*q*j*S+q-4n*a,hi=lo+2n*q,den=4n*q*K;
   A(lo>=0n&&hi*S<=den,"prefix interior");
   let k=ceil(lo*E0,den),end=ceil(hi*E0,den),attempts=0;
   while(k<end&&gcd(a+(q/E0)*K*k,q)!==1n&&attempts<4096){k++;attempts++}
   const hasAlias=k<end&&gcd(a+(q/E0)*K*k,q)===1n;
   let a2=null,first=null,ord=null;
   if(hasAlias){
     a2=a+(q/E0)*K*k;A(mod(a2-a,Q)===0n&&mod(a2-a,K)===0n&&gcd(a2,q)===1n,"same screen");
     const f=mod(a2,q);A(mod(a2/q,S)===0n&&4n*f>=q&&4n*f<3n*q,"zero interior block");counts.aliasScreenChecks++;
     ord=E0/gcd(k,E0);first=0;while(first<=B&&rows[first].D%ord!==0n)first++;
     A(first<=B&&(first===0||rows[first-1].D%ord!==0n),"minimal alias activation");
     for(let n=0;n<=N;n++){A((rows[n].D%ord===0n)===(n>=first),"alias threshold");counts.aliasActivationChecks++}
   }
   const H=2**Math.ceil(Math.log2(B)/2),m=Math.floor(B/H);A(m*H===B,"full partition");
   const data=[];
   for(const h of [1,7]){
     let phA=[],p0=c,ib=inv(b,Q);for(let t=1;t<=B;t++){p0=mod(p0*ib,Q);phA.push(e(BigInt(h)*p0,Q))}
     const ga=gram(phA,m,H);
     for(const [label,num] of [["selected",a],["zero-word alias",a2]])if(num!==null){
       const u=mod(num*inv(Q,E),E),z=(num-c*E-u*Q)/q;
       A(num===z*q+c*E+u*Q,"CRT");const w=mod(z+c*inv(Q,S),S);
       let phF=[],re=0,im=0,d=1n,rr=0,ri=0;
       for(let t=1;t<=B;t++){d*=b;const P=mod(c*inv(mod(d,Q),Q),Q),W=w%d;
         // Exact grouped reciprocity: P/Q + W/d = (z+c/Q)/d mod 1.
         A(mod(P*d+W*Q-z*Q-c,Q*d)===0n,"grouped phase");counts.groupedPhaseIdentities++;
         const f=e(BigInt(h)*W,d);phF.push(f);const theta=phA[t-1]+f;
         re+=Math.cos(theta)/B;im+=Math.sin(theta)/B;
         const raw=e(BigInt(h)*num,q*d);rr+=Math.cos(raw)/B;ri+=Math.sin(raw)/B;
       }
       A(Math.hypot(re-rr,im-ri)<=2*Math.PI*Math.abs(h)/(B*15)+1e-10,"terminal transport");
       const gf=gram(phF,m,H),ret=Math.min(1,Math.hypot(re,im)),p=ret*ret,lower=p*Math.log2(1/ga.delta)-hb(p);
       A(gf.entropy+1e-8>=lower,"entropy witness");counts.entropyWitnessChecks++;
       data.push({h,label,delta:rnd(ga.delta),primaryEntropyBits:rnd(ga.entropy),complementEntropyBits:rnd(gf.entropy),absPairing:rnd(ret),entropyLowerBoundBits:rnd(Math.max(0,lower)),echoEntropyBits:rnd(hb((1+ret)/2))});
     }
   }
   out.push({B,H,m,ports:port.map(x=>({p:Number(x.p),depth:x.k})),aliasActivation:first,aliasFound:hasAlias,data});
 }
 return {counts,rows:out,notes:"BigInt exact source, support, congruence and alias assertions; realification Jacobi spectra and entropies are floating diagnostics, not interval certificates. Coherent phase states are explicitly prepared mathematical registers, not physical entanglement of the deterministic arithmetic basis state."};
})(),null,2));
