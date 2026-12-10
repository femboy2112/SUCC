// Run node team_probe.js
console.log(JSON.stringify((function teamProbe(){
 const ok=(c,s)=>{if(!c)throw Error(s)},b=16n,abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m,gcd=(x,y)=>{x=abs(x);y=abs(y);while(y)[x,y]=[y,x%y];return x},lcm=(x,y)=>x/gcd(x,y)*y;
 function inv(x,m){if(m===1n)return 0n;let r=m,s=mod(x,m),t=0n,u=1n;while(s){let k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}ok(r===1n,"unit");return mod(t,m)}
 const counts={sourceSteps:0,primarySubwords:0,complementSubwords:0,carryIdentities:0,entropyChecks:0,decoderChecks:0,birthMaskBits:0,sharedOnceControls:0};
 const Bs=[64,256,1024,4096],rows=[{a:0n,D:1n}],terms=[[1,60],[4,-30],[5,-15],[6,-15]],birth=[0];let a=0n,D=1n;
 for(let n=1;n<=2*Bs.at(-1)+1;n++){let d=1n;for(let [j] of terms)d=lcm(d,BigInt(8*n-8+j));let c=0n;for(let [j,w] of terms)c+=BigInt(w)*(d/BigInt(8*n-8+j));let g=gcd(c,d);c/=g;d/=g;let nd=lcm(D,d);birth.push(Number(nd>D));a=b*a*(nd/D)+c*(nd/d);D=nd;rows.push({a,D});counts.sourceSteps++}
 const ent=(list)=>{let M=new Map();for(let x of list){let key=JSON.stringify(x);M.set(key,(M.get(key)||0)+1)}let H=0;for(let z of M.values()){let p=z/list.length;H-=p*Math.log(p)}return H};
 const ce=(A,L)=>ent(A.map((x,i)=>[x,L[i]]))-ent(L);
 const cmi=(A,F,L)=>ce(A,L)+ce(F,L)-ce(A.map((x,i)=>[x,F[i]]),L);
 const hb=p=>p===0||p===1?0:-p*Math.log(p)-(1-p)*Math.log1p(-p);
 const ephase=(x,m)=>{let a=2*Math.PI*Number((mod(x,m)<<52n)/m)/2**52;return [Math.cos(a),Math.sin(a)]};
 const mag=V=>Math.hypot(V.reduce((s,x)=>s+x[0],0)/V.length,V.reduce((s,x)=>s+x[1],0)/V.length);
 const out=[];
 for(let B of Bs){
  let N=2*B+1,T=rows[N],g=gcd(T.a,T.D),a=T.a/g,q=T.D/g,Q=1n,E=q;for(let p of [3n,5n])while(E%p===0n){Q*=p;E/=p}let c=mod(a*inv(E,Q),Q),u=mod(a*inv(Q,E),E),z=(a-c*E-u*Q)/q,S=b**BigInt(B),w=mod(z+c*inv(Q,S),S),wl=mod(c*inv(Q,S),S),PP=[0n],BB=[1n],x=c,r=1n,bi=inv(b,Q);
  for(let t=1;t<=B;t++){x=x*bi%Q;r*=b;PP.push(x);BB.push(r)}
  for(let [L,offsets,J] of [[1,[0,2],1],[1,[0,1,3],3],[2,[0,3],2]]){
   const span=offsets.at(-1)+L,M=b**BigInt(L),samples=B-span+1,K=offsets.length,wordSize=Number(M),KL=K*L;
   // Only modest finite settings: the asymptotic joint TV aperture is not claimed for these small B.
   for(let lock of [false,true]){
    const W=lock?wl:w,AA=[],FF=[],ZZ=[],CC=[],labels=[],masks=[],digits=[],phase=[];
    for(let t=span;t<=B;t++){
     let aa=[],ff=[],zz=[],cc=[],digs=[],aLong=(b**BigInt(span)*PP[t])/Q,mask=[];
     for(let j=0;j<span;j++){mask.push(birth[N-t+j]);counts.birthMaskBits++}
     for(let off of offsets){
      let j=t-off,bj=BB[j],p=PP[j],f=W%bj,raw=p*bj+f*Q,den=Q*bj,A=M*p/Q,F=M*f/bj,Z=M*mod(raw,den)/den,C=((M*p)%Q*bj+(M*f)%bj*Q)/den;
      ok(A===(aLong/(b**BigInt(span-off-L)))%M,"primary word from one common long word");counts.primarySubwords++;
      ok(F===(W/(b**BigInt(j-L)))%M,"complement from common terminal word");counts.complementSubwords++;
      ok((C===0n||C===1n)&&mod(A+F+C,M)===Z&&mod(Z-F-C,M)===A,"carry vertex");counts.carryIdentities++;
      aa.push(Number(A));ff.push(Number(F));zz.push(Number(Z));cc.push(Number(C));
      for(let k=L-1;k>=0;k--)digs.push(Number(F/(b**BigInt(k))%b))
     }
     AA.push(aa);FF.push(ff);ZZ.push(zz);CC.push(cc);digits.push(digs);labels.push(t%J);masks.push(mask);
     let bj=BB[t];phase.push(ephase(PP[t]*bj+(W%bj)*Q,Q*bj));
    }
    const HA=ce(AA,labels),HF=ce(FF,labels),HZ=ce(ZZ,labels),I=cmi(AA,FF,labels),HC=ce(CC,labels);
    ok(I+1e-9>=HA-HZ-HC&&HC<=K*Math.log(2)+1e-9,"collective entropy carry");counts.entropyChecks++;
    const cells=new Map();for(let i=0;i<samples;i++){let lab=labels[i],key=JSON.stringify(AA[i]);let v=cells.get(lab)||{n:0,map:new Map()};v.n++;v.map.set(key,(v.map.get(key)||0)+1);cells.set(lab,v)}
    const words=wordSize**K;let tau=0;for(let v of cells.values()){let e=(words-v.map.size)/words;for(let n of v.map.values())e+=Math.abs(n/v.n-1/words);tau+=v.n/samples*e/2}
    ok(HA+1e-9>=KL*Math.log(16)-tau*Math.log(words-1)-hb(tau),"primary conditional TV entropy");counts.entropyChecks++;
    // A shared transcript containing the birth flags plus the first observer's word.
    // Private messages are deliberately absent; residual digits must be predicted, with paid error.
    let shared=FF.map((x,i)=>[masks[i],x[0]]);
    let by=new Map();
    for(let i=0;i<samples;i++){let key=JSON.stringify([labels[i],shared[i]]),arr=by.get(key)||Array.from({length:KL},()=>Array(16).fill(0));for(let j=0;j<KL;j++)arr[j][digits[i][j]]++;by.set(key,arr)}
    let mistakes=0;for(let i=0;i<samples;i++){let arr=by.get(JSON.stringify([labels[i],shared[i]]));for(let j=0;j<KL;j++){let max=0;for(let d=1;d<16;d++)if(arr[j][d]>arr[j][max])max=d;if(max!==digits[i][j])mistakes++;counts.decoderChecks++}}
    const err=mistakes/(samples*KL),MI=cmi(AA,shared,labels),HS=ce(shared,labels),cost=KL*(hb(err)+err*Math.log(15)),HB=ce(masks,labels);
    ok(I<=MI+cost+1e-9&&MI<=HS+1e-9,"shared transcript data processing and Fano");counts.entropyChecks+=2;
    const repeated=shared.map(x=>[x,x,x]);ok(Math.abs(ce(repeated,labels)-HS)<1e-10,"broadcast charged once");counts.sharedOnceControls++;
    let birthBound=0;for(let j=0;j<span;j++)birthBound+=hb(masks.reduce((s,x)=>s+x[j],0)/samples);ok(HB<=birthBound+1e-9,"birth mask entropy subadditivity");counts.entropyChecks++;
    out.push({B,L,offsets,J,lock,samples,primaryTV:tau,primaryEntropyPerDigit:HA/KL,outputEntropyPerDigit:HZ/KL,primaryComplementMIperDigit:I/KL,birthMaskEntropy:HB,birthMaskSubadditivityBound:birthBound,sharedEntropy:HS,sharedPrimaryMI:MI,decoderDigitError:err,groupedH1Mean:mag(phase)})
   }
  }
 }
 return {counts,rows:out,notes:"Integer primary/complement subwords and carry vertices exact. Entropies, conditional TV and phase magnitudes are floating finite diagnostics. Decoder fitted to the finite sample, not a held-out or small-cost actual predictor; high-dimensional cells may saturate. Shared message is counted once."};
})(),null,2));
