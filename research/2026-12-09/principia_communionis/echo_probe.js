// Run node echo_probe.js
console.log(JSON.stringify((function echoProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},b=16n,abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m,gcd=(x,y)=>{x=abs(x);y=abs(y);while(y)[x,y]=[y,x%y];return x},lcm=(x,y)=>x/gcd(x,y)*y;
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),t=0n,u=1n;while(s){let k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}ok(r===1n,"unit");return mod(t,m)}
 function vp(x,p){if(x===0n)return Infinity;let a=0;while(x%p===0n){x/=p;a++}return a}
 const ratio=(a,d)=>{if(a===0n)return 0;let sign=a<0n?-1:1,aa=abs(a).toString(2),dd=d.toString(2);return sign*Number("0b"+aa.slice(0,53))/Number("0b"+dd.slice(0,53))*2**(Math.max(0,aa.length-53)-Math.max(0,dd.length-53))};
 const counts={sourceSteps:0,lagValuations:0,echoConductors:0,auxiliaryLagBounds:0,finiteConstantDriverCases:0,exactCRT:0,exactEchoVertices:0,transportIdentities:0,greenCellSums:0,bruteGreenCells:0,greenCrossBounds:0,greenWindowChecks:0,phaseEchoDecompositions:0};
 const Bs=[32,64,128,256,512,1024,2048,4096],rows=[],terms=[[1,60],[4,-30],[5,-15],[6,-15]];
 let a=0n,D=1n;for(let n=1;n<=2*Bs.at(-1)+1;n++){let d=1n;for(const[j]of terms)d=lcm(d,BigInt(8*n-8+j));let c=0n;for(const[j,w]of terms)c+=BigInt(w)*(d/BigInt(8*n-8+j));let g=gcd(c,d);c/=g;d/=g;const dn=lcm(D,d);a=b*a*(dn/D)+c*(dn/d);D=dn;rows.push({a,D});counts.sourceSteps++}
 const ephase=(a,d)=>{let x=2*Math.PI*ratio(mod(a,d),d);return [Math.cos(x),Math.sin(x)]},norm=x=>Math.hypot(...x);
 const numer=(x,D)=>{x=mod(x,D);return 6n*x*x-6n*D*x+D*D};
 function pairSorted(X,Y,D){
   let Z=Y.slice().sort((a,b)=>a<b?-1:a>b?1:0),k=BigInt(Z.length),sum=Z.reduce((s,y)=>s+y,0n),sq=Z.reduce((s,y)=>s+y*y,0n),pre=[0n];
   for(const y of Z)pre.push(pre.at(-1)+y);
   let ans=0n;
   for(const x of X){let lo=0,hi=Z.length;while(lo<hi){let mid=(lo+hi)>>1;if(Z[mid]<D-x)lo=mid+1;else hi=mid}
    ans+=k*(6n*x*x-6n*D*x+D*D)+(12n*x-6n*D)*sum+6n*sq;
    ans+=12n*D*(BigInt(Z.length-lo)*(D-x)-(sum-pre[lo]));
   }return ans;
 }
 function greenEcho(P,F,Z,D,B,H,c0){
  let s=1+c0/Math.log(B),weights=Array.from({length:B-1},(_,i)=>(i+1)**(-s)),W=weights.reduce((x,y)=>x+y,0),D6=6n*D*D,bB=BigInt(B),hH=BigInt(H),Gsum=0,psum=0,maxRaw=-1,minRaw=1,echoNumer=0n;
  let out=[];
  for(let d=1;d<H;d++){
   let hd=b**BigInt(d)-1n,PP=P.map(x=>mod(hd*x,D)),FF=F.map(x=>mod(hd*x,D)),ZZ=Z.slice(0,B).map(x=>mod(hd*x,D));
   let raw=ZZ.reduce((s,x)=>s+numer(x,D),0n),pred=0;
   for(let m=1;m<B;m++){
    let X=Array.from({length:m},()=>[]),Y=Array.from({length:m},()=>[]);for(let t=0;t<B;t++){X[t%m].push(PP[t]);Y[t%m].push(FF[t])}
    let nlo=BigInt(Math.floor(B/m)),nhi=nlo+1n,cm=lcm(nlo,nhi),z=0n;
    for(let r=0;r<m;r++){let ps=pairSorted(X[r],Y[r],D);ok(abs(ps)<=BigInt(X[r].length*X[r].length)*D*D,"Green cell kernel bound");counts.greenCellSums++;
     if(B<=32||m===1||m===7){let brute=0n;for(let x of X[r])for(let y of Y[r])brute+=numer(x+y,D);ok(brute===ps,"Green sorted vs pair oracle");counts.bruteGreenCells++}
     z+=ps*(cm/BigInt(X[r].length));
    }
    let den=D6*bB*cm,rn=raw*cm-z;ok(abs(rn)*6n<=den,"residual signed Green bound");counts.greenCrossBounds++;
    pred+=weights[m-1]*ratio(z,den)/W;
   }
   let rawv=ratio(raw,D6*bB),res=rawv-pred;
   let lagWeight=2*(H-d)/(H*H);Gsum+=lagWeight*res;psum+=lagWeight*pred;maxRaw=Math.max(maxRaw,rawv);minRaw=Math.min(minRaw,rawv);
   echoNumer+=2n*BigInt(H-d)*raw;
   out.push({d,raw:rawv,predictable:pred,residual:res})
  }
  let local=0n;for(let t=0;t<B;t++)for(let j=0;j<H;j++)for(let k=0;k<H;k++)local+=numer(Z[t+j]-Z[t+k],D);
  let den=D6*bB*hH*hH,diag=bB*hH*D*D;
  ok(abs(local-diag-echoNumer)*bB<=2n*BigInt(H)*den,"finite lag boundary cost");counts.greenWindowChecks++;
  return {lagGreenResidual:Gsum,lagGreenPredictable:psum,windowGreen:ratio(local,den),lagGreenRaw:Gsum+psum,rawMin:minRaw,rawMax:maxRaw,firstEcho:out[0],lastEcho:out.at(-1)}
 }
 const out=[];
 for(const B of Bs){
  const N=2*B+1,T=rows[N-1],g=gcd(T.a,T.D),a=T.a/g,q=T.D/g;let Q3=1n,Q5=1n,E=q;while(E%3n===0n){Q3*=3n;E/=3n}while(E%5n===0n){Q5*=5n;E/=5n}let Q=Q3*Q5,H=Math.floor(Math.sqrt(B)),c=mod(a*inv(E,Q),Q),u=mod(a*inv(Q,E),E),z=(a-c*E-u*Q)/q,gg3=[],gg5=[],x3=1n,x5=1n,constant=0;
  for(let j=1;j<B;j++){x3=x3*b%Q3;x5=x5*b%Q5;gg3[j]=gcd(Q3,x3-1n);gg5[j]=gcd(Q5,x5-1n)}
  for(let d=1;d<H;d++){
   let v=BigInt(d),h0=b**v-1n;ok(vp(h0,3n)===1+vp(v,3n)&&vp(h0,5n)===1+vp(v,5n),"LTE lag valuations");counts.lagValuations+=2;
   for(let h of [1n,2n,3n,5n,7n,16n,-7n]){
    let g3=gcd(Q3,h*h0),g5=gcd(Q5,h*h0),a3=Q3/g3,a5=Q5/g5;
    ok(g3*g5<=15n*abs(h)*v&&g3===gcd(Q3,h*gg3[d])&&g5===gcd(Q5,h*gg5[d]),"actual echo conductor");counts.echoConductors++;
    let gaps=B<=512?Array.from({length:B-1},(_,i)=>i+1):[...new Set([...Array.from({length:64},(_,i)=>i+1),Math.floor(B/2),B-1,...Array.from({length:10},(_,i)=>3**i).filter(x=>x<B),...Array.from({length:7},(_,i)=>5**i).filter(x=>x<B)])];
    for(const e of gaps){let A=a3/gcd(a3,gg3[e]),C=a5/gcd(a5,gg5[e]);ok(A*C*225n*abs(h)*v*BigInt(e)>=Q3*Q5,"uniform lag driver lower bound");counts.auxiliaryLagBounds++;if(A<=3n&&C<=5n){constant++;counts.finiteConstantDriverCases++}}
   }
  }
  let row={B,H,Q3:Number(Q3),Q5:Number(Q5),finiteConstantCases:constant};
  if(B<=256){
   const M=B+H-1,S=b**BigInt(M),D=Q*S,w=mod(z+c*inv(Q,S),S),wl=mod(c*inv(Q,S),S),P=[],F=[],FL=[],Z=[],ZL=[],X=[];
   let p=c,v=1n;const bi=inv(b,Q);
   for(let t=1;t<=M;t++){v*=b;p=mod(p*bi,Q);P.push(p*S);F.push((w%v)*Q*(S/v));FL.push((wl%v)*Q*(S/v));Z.push(mod((z*Q+c)*(S/v),D));ZL.push(mod(c*(S/v),D));
    ok(mod(P[t-1]+F[t-1],D)===Z[t-1]&&mod(P[t-1]+FL[t-1],D)===ZL[t-1],"terminal CRT");counts.exactCRT++;
    X.push(mod((z*Q*E+c*E+u*Q)*(S/v),D*E))
   }
   for(let d=1;d<H;d++){let hd=b**BigInt(d)-1n;for(let t=d+1;t<=B;t++){ok(mod(hd*Z[t-1]-(Z[t-d-1]-Z[t-1]),D)===0n,"grouped exact echo");counts.exactEchoVertices++;
      let diff=mod(X[t-d-1]-X[t-1]-(Z[t-d-1]-Z[t-1])*E,D*E);
      ok(diff===u*Q*(S/(b**BigInt(t-d))-S/(b**BigInt(t))),"exact retarded echo discrepancy");counts.transportIdentities++;
   }}
   if(B<=128){row.actual=greenEcho(P.slice(0,B),F.slice(0,B),Z,D,B,H,1);row.lock=greenEcho(P.slice(0,B),FL.slice(0,B),ZL,D,B,H,1)}
   let diag=[];
   for(let h of [1n,7n])for(let lock of [false,true]){
    let zz=lock?ZL:Z,ff=lock?FL:F,mean=zz.slice(0,B).map(x=>ephase(h*x,D)).reduce((s,x)=>[s[0]+x[0]/B,s[1]+x[1]/B],[0,0]),lag=0;
    for(let d=1;d<H;d++){let hd=h*(b**BigInt(d)-1n),A=P.slice(0,B).map(x=>ephase(hd*x,D)),Ff=ff.slice(0,B).map(x=>ephase(hd*x,D)),raw=zz.slice(0,B).map(x=>ephase(hd*x,D)).reduce((s,x)=>[s[0]+x[0]/B,s[1]+x[1]/B],[0,0]),pred=[0,0],W=0,s=1+1/Math.log(B);
      for(let m=1;m<B;m++){let a0=new Float64Array(m),a1=new Float64Array(m),f0=new Float64Array(m),f1=new Float64Array(m),ns=new Uint32Array(m);for(let t=0;t<B;t++){let j=t%m;ns[j]++;a0[j]+=A[t][0];a1[j]+=A[t][1];f0[j]+=Ff[t][0];f1[j]+=Ff[t][1]}let x=0,y=0,pa=0,pf=0;for(let j=0;j<m;j++){let q=B*ns[j];x+=(a0[j]*f0[j]-a1[j]*f1[j])/q;y+=(a0[j]*f1[j]+a1[j]*f0[j])/q;pa+=(a0[j]**2+a1[j]**2)/q;pf+=(f0[j]**2+f1[j]**2)/q}
       ok(Math.hypot(x,y)<=Math.sqrt(pa*pf)+1e-9&&Math.hypot(raw[0]-x,raw[1]-y)<=Math.sqrt(Math.max(0,(1-pa)*(1-pf)))+1e-8,"signed Cauchy echo");counts.phaseEchoDecompositions++;
       let w=m**(-s);W+=w;pred[0]+=w*x;pred[1]+=w*y;
      }
      lag+=2*(H-d)/(H*H)*(raw[0]-pred[0]/W);
    }
    diag.push({h:Number(h),lock,meanAbs:norm(mean),signedLagResidual:lag})
   }
   row.singleHarmonic=diag;
  }
  out.push(row)
 }
 return {counts,rows:out,notes:"Exact BigInt lag valuations, conductor bounds, grouped phase/transport identities and rational Green cell/window tests; phase Cauchy checks and zeta-weighted diagnostics are floating. Finite constant-driver cases retained, not deleted."};
})(),null,2));
