function relativitatisProbe(){
  const assert=(v,msg)=>{if(!v)throw Error(msg)};
  const mod=(a,m)=>((a%m)+m)%m;
  const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
  const inv=(a,m)=>{let r=m,s=mod(a,m),x=0n,y=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}assert(r===1n,"nonunit");return mod(x,m)};
  const vp=(n,p)=>{n=Math.abs(n);assert(n>0,"valuation zero");let a=0;while(n%p===0){n/=p;a++}return a};
  const pow=(p,a)=>BigInt(p)**BigInt(a);
  const sum=a=>a.reduce((x,y)=>x+y,0);
  const round=x=>Math.round(x*1e9)/1e9;
  let spans=0,weighted=0,lifts=0,reads=0,boosts=0,leakage=0,joint=0,brute=0,lte=0;
  for(const J of [1,2,3,6,9,10])for(let k=1;k<=5;k++)for(let a=1;a<=12;a++){
    const R=Math.max(0,a-k*(1+vp(J,3))),q=Math.floor(R/k),s=R%k;
    function dp(weights){
      let cost=Array(R+1).fill(Infinity);cost[0]=0;
      for(const w of weights){const next=Array(R+1).fill(Infinity);for(let i=0;i<=R;i++)for(let j=0;j<=i;j++)next[i]=Math.min(next[i],cost[i-j]+J*w*3**j);cost=next}
      return cost[R];
    }
    assert(dp(Array(k).fill(1))===J*3**q*(k+2*s),"span");spans++;
    for(const weights of [Array.from({length:k},(_,i)=>i+1),Array.from({length:k},(_,i)=>2**i)]){
      const rs=Array(k).fill(0);
      for(let j=0;j<R;j++){let i=0;for(let l=1;l<k;l++)if(weights[l]*3**rs[l]<weights[i]*3**rs[i])i=l;rs[i]++}
      assert(dp(weights)===J*sum(rs.map((r,i)=>weights[i]*3**r)),"weighted span");weighted++;
    }
  }
  for(let d=1;d<=256;d++){
    const C=pow(16,d)-1n, v3=1+vp(d,3),v5=1+vp(d,5);
    assert(C%pow(3,v3)===0n&&C%pow(3,v3+1)!==0n,"3 LTE");
    assert(C%pow(5,v5)===0n&&C%pow(5,v5+1)!==0n,"5 LTE");lte+=2;
    assert(C/pow(3,v3)>=pow(5,d),"exterior lower");
    assert((C/pow(3,v3)===pow(5,d))===(d===1),"exterior equality");leakage++;
  }
  for(const J of [1,2,3,5,6,15])for(let a=0;a<=9;a++)for(let b=0;b<=8;b++){
    const R=Math.max(0,a-2*(1+vp(J,3))),S=Math.max(0,b-2*(1+vp(J,5)));
    let best=Infinity,bb=null;
    for(let r=0;r<=R;r++)for(let s=0;s<=S;s++){
      const d=3**r*5**s,e=3**(R-r)*5**(S-s);
      if(d+e<best){best=d+e;bb=[d,e]}
    }
    assert(bb[0]*bb[1]===3**R*5**S,"gap mass");
    assert((bb[0]+bb[1])**2-(bb[0]-bb[1])**2===4*3**R*5**S,"Minkowski invariant");
    assert(2*(1+vp(J,3))+vp(bb[0],3)+vp(bb[1],3)>=a,"3 erasure");
    assert(2*(1+vp(J,5))+vp(bb[0],5)+vp(bb[1],5)>=b,"5 erasure");joint++;
    if(best<=100){
      for(let d=1;d<best;d++)for(let e=1;e<best-d;e++){
        assert(2*(1+vp(J,3))+vp(d,3)+vp(e,3)<a||2*(1+vp(J,5))+vp(d,5)+vp(e,5)<b,"shorter gap pair");brute++;
      }
    }
  }
  const Q=z=>z[0]*z[2]-z[1]*z[1];
  const N=(c,z)=>[z[0],z[1]+c*z[0],z[2]+2n*c*z[1]+c*c*z[0]];
  const M=(a,z)=>[z[0],a*z[1],a*a*z[2]];
  const eq=(x,y)=>x.every((v,i)=>v===y[i]);
  for(const b of [4n,8n,16n,25n,32n])for(const a of [2n,3n,5n,7n,15n])
    for(const y of [-2n,0n,5n])for(const i of [-3n,0n,7n])for(const v of [-1n,2n]){
      const X=(b-1n)*y+i,z=[i,X,v];
      const S=x=>M(b,x),A=x=>N(1n-a,M(a,x));
      const sa=S(A(z)),as=A(S(z));
      assert(eq(as,N((b-1n)*(a-1n),sa)),"relative rotation");
      assert(Q(sa)===(a*b)**2n*Q(z)&&Q(as)===Q(sa),"Lorentz similarity");lifts++;
      // D_a = M_a/a: multiply both sides of Q preservation by a^2.
      assert(Q(M(a,z))===a*a*Q(z),"normalized boost");boosts++;
      const read=x=>x[1]+b*(a-1n)*x[0];
      assert(read(sa)===a*b*X&&read(as)===a*b*X+(a-1n)*(b-1n)*i,"scalar readout");reads++;
    }
  function primary(B,p){
    const n=2*B+1, P=BigInt(p);
    let Q=1n;while(Q*P<=BigInt(8*n))Q*=P;
    const Qmax=Q;let r=0n;
    for(let k=1;k<=n;k++){
      let g=0n;
      for(const [j,w] of [[1,60],[4,-30],[5,-15],[6,-15]]){
        let d=BigInt(8*k-8+j),q=1n;while(d%P===0n){d/=P;q*=P}
        g+=BigInt(w)*(Qmax/q)*inv(d,Qmax);
      }
      r=mod(16n*r+g,Qmax);
    }
    while(Q>1n&&r%P===0n){r/=P;Q/=P}
    return {Q,c:mod(r,Q)};
  }
  function full(B){
    const n=2*B+1,S=pow(16,B);let d=1n;
    for(let k=1;k<=n;k++)for(const j of [1,4,5,6]){
      const p=BigInt(8*k-8+j);d=d/gcd(d,p)*p;
    }
    let a=0n;
    for(let k=1;k<=n;k++){
      let g=0n;for(const [j,w] of [[1,60],[4,-30],[5,-15],[6,-15]])g+=BigInt(w)*(d/BigInt(8*k-8+j));
      a=16n*a+g;
    }
    const g=gcd(a,d);a/=g;d/=g;assert(d%2n===1n,"odd");
    let rem=d,ports={},other=0n;
    for(let p=3n;p<=BigInt(8*n)&&rem>1n;p+=2n){
      if(rem%p)continue;let Q=1n;while(rem%p===0n){rem/=p;Q*=p}
      const c=mod(a*inv(d/Q,Q),Q);ports[String(p)]={Q,c};
      if(p!==3n)other+=c*inv(Q,S);
    }
    assert(rem===1n,"factor envelope");
    return {ports,w:mod(a*inv(d,S)-other,S)};
  }
  const phase=(n,d)=>2*Math.PI*Number((mod(n,d)<<52n)/d)/2**52;
  const chirps=[];let primaryChecks=0,maxChecks=0,adaptiveChecks=0,fitChecks=0;
  for(const B of [64,127,256,511,1024,2048,8192,32768]){
    const p3=primary(B,3),p5=primary(B,5),F=B<=1024?full(B):null;
    if(F)for(const [p,z] of [["3",p3],["5",p5]]){
      const src=F.ports[p]||{Q:1n,c:0n};assert(src.Q===z.Q&&src.c===z.c,"independent exact primary");primaryChecks++;
    }
    for(const h of [1,-2,3,9]){
      if(p3.Q<=3n**BigInt(vp(h,3)+1))continue;
      const Qh=Number(p3.Q/3n**BigInt(vp(h,3))),u=inv(16n,p3.Q);
      const ar=[],ai=[],fr=[],fi=[],clock=[];let r=p3.c;
      for(let t=1;t<=B;t++){
        r=mod(r*u,p3.Q);const a=phase(BigInt(h)*r,p3.Q);
        ar.push(Math.cos(a));ai.push(Math.sin(a));clock.push((B/(2*B+1-t))**3);
        if(F){const f=phase(BigInt(h)*F.w,pow(16,t));fr.push(Math.cos(f));fi.push(Math.sin(f))}
      }
      for(const J of [...new Set([1,2,3,6,9,16,27,64,Math.max(1,Math.floor(Math.sqrt(B)))])].filter(J=>J<=B/2)){
        const sr=Array(J).fill(0),si=Array(J).fill(0),mx=Array(J).fill(0);
        for(let t=0;t<B;t++){const j=t%J;sr[j]+=ar[t];si[j]+=ai[t];mx[j]=Math.max(mx[j],Math.hypot(sr[j],si[j]))}
        const maximal=sum(mx)/B;let best=Infinity,bestMacro=Infinity;
        for(const K of [1,2,4,8,16,32].filter(x=>x<=B)){
          const cell=Array.from({length:K*J},()=>[0,0,0]);
          for(let t=0;t<B;t++){const j=Math.floor(t*K/B)*J+t%J;cell[j][0]+=ar[t];cell[j][1]+=ai[t];cell[j][2]++}
          let D=0,m=0;for(const [r,i,n] of cell)if(n){D+=(r*r+i*i)/(B*n);m+=Math.hypot(r,i)/B}
          const u3=3**vp(J,3),upper=2*J*K/B+4*K*Math.sqrt(Qh/u3)*(1+Math.log(Qh))/B+36*u3/Qh;
          assert(D<=upper+1e-10,"macro DA-H");
          assert(maximal<=m+1/K+2*J/B+1e-10,"maximal decomposition");
          assert(m<=Math.sqrt(D)+1e-10,"Cauchy");
          best=Math.min(best,Math.sqrt(upper)+1/K+2*J/B);
          bestMacro=Math.min(bestMacro,Math.sqrt(D)+1/K+2*J/B);
          maxChecks++;
        }
        // Select a separate bounded-variation Oily phase in each residue,
        // and orient each cell to align its own complex sum.
        const lambdas=[-1,0,1,3],scores=lambdas.map(()=>Array.from({length:J},()=>[0,0]));
        for(let t=0;t<B;t++)for(let l=0;l<lambdas.length;l++){
          const f=2*Math.PI*lambdas[l]*clock[t],c=Math.cos(f),s=Math.sin(f),z=scores[l][t%J];
          z[0]+=ar[t]*c-ai[t]*s;z[1]+=ar[t]*s+ai[t]*c;
        }
        const adapted=sum(Array.from({length:J},(_,j)=>Math.max(...scores.map(v=>Math.hypot(...v[j])))))/B;
        assert(adapted<=(1+6*Math.PI)*maximal+1e-10,"adaptive Abel bound");adaptiveChecks++;
        if(F&&[1,16,Math.max(1,Math.floor(Math.sqrt(B)))].includes(J)){
          // Fit only a diagnostic dictionary; not a holdout or certificate.
          const fit=lambdas.map(()=>Array.from({length:J},()=>[0,0,0]));
          for(let t=0;t<B;t++)for(let l=0;l<lambdas.length;l++){
            const f=2*Math.PI*lambdas[l]*clock[t],c=Math.cos(f),s=Math.sin(f),z=fit[l][t%J];
            z[0]+=fr[t]*c+fi[t]*s;z[1]+=fi[t]*c-fr[t]*s;z[2]++;
          }
          const choices=Array.from({length:J},(_,j)=>{
            const z=fit.map((v,l)=>({l,r:v[j][0]/v[j][2],i:v[j][1]/v[j][2]}));
            return z.reduce((a,b)=>Math.hypot(a.r,a.i)>=Math.hypot(b.r,b.i)?a:b);
          });
          let wr=0,wi=0,pr=0,pi=0,err=0;
          for(let t=0;t<B;t++){
            const z=choices[t%J],f=2*Math.PI*lambdas[z.l]*clock[t],c=Math.cos(f),s=Math.sin(f);
            const gr=z.r*c-z.i*s,gi=z.r*s+z.i*c;
            wr+=ar[t]*fr[t]-ai[t]*fi[t];wi+=ar[t]*fi[t]+ai[t]*fr[t];
            pr+=ar[t]*gr-ai[t]*gi;pi+=ar[t]*gi+ai[t]*gr;
            err+=Math.hypot(fr[t]-gr,fi[t]-gi);
          }
          const W=Math.hypot(wr,wi)/B,P=Math.hypot(pr,pi)/B,E=err/B;
          assert(W<=P+E+1e-10&&P<=(1+6*Math.PI)*maximal+1e-10,"dictionary control");fitChecks++;
          chirps.push({B,h,J,Q3:Number(p3.Q),Q5:Number(p5.Q),maximal:round(maximal),macro:round(bestMacro),analytic:round(Math.min(1,best)),adapted:round(adapted),selected:round(W),fitContribution:round(P),fitL1:round(E)});
        }else if(!F&&h===1&&[1,16,Math.max(1,Math.floor(Math.sqrt(B)))].includes(J)){
          chirps.push({B,h,J,Q3:Number(p3.Q),Q5:Number(p5.Q),maximal:round(maximal),macro:round(bestMacro),analytic:round(Math.min(1,best)),adapted:round(adapted)});
        }
      }
    }
  }
  const oily=[];let oilyChecks=0;
  const fact=n=>{let f=1;for(let j=2;j<=n;j++)f*=j;return f};
  for(const lags of [[],[1],[1,3]]){
    const r=lags.length+2,D=(7+8*sum(lags))/2,ga=Array.from({length:6001},(_,i)=>{
      const y=i/100;return y**(r-1)*Math.exp(-y)/fact(r-1)*(i===0||i===6000?1:i%2?4:2)/300;
    });
    function weight(y,N){
      const v=y/N,t=Math.exp(-v);
      const f=x=>x===0?1:-Math.expm1(-x)/x;
      return t*f(v)/(4*(1-t+t*t/2)*(1-t*t/2))*lags.reduce((z,a)=>z*f(8*a*v),1);
    }
    for(const B of [64,127,256,1024,4096])for(const l of [0.5,2,3]){
      const n=8*B,A=ga.map((g,i)=>weight(i/100,n)),C=ga.map((g,i)=>weight(i/100,l*n));
      const za=sum(A.map((v,i)=>v*ga[i])),zc=sum(C.map((v,i)=>v*ga[i]));
      let tv=0,hd=0;
      for(let i=0;i<ga.length;i++){const a=A[i]/za,c=C[i]/zc;tv+=ga[i]*Math.abs(a-c)/2;hd+=ga[i]*(Math.sqrt(a)-Math.sqrt(c))**2/2}
      const tvlim=D*Math.abs(1-1/l)*r**r*Math.exp(-r)/fact(r-1);
      const hlim=r*D*D*(1-1/l)**2/8;
      const upper=D*r/(n-D*r)+D*r/(l*n-D*r);
      assert(tv<=upper+1e-8,"Oily TV diagnostic bound");
      if(B===4096){assert(Math.abs(n*tv/tvlim-1)<0.015,"Oily TV leading diagnostic");assert(Math.abs(n*n*hd/hlim-1)<0.02,"Oily Hellinger leading diagnostic")}
      oilyChecks++;oily.push({lags,B,lambda:l,tv:round(tv),tvScaledRatio:round(n*tv/tvlim),hellingerScaledRatio:round(n*n*hd/hlim)});
    }
  }
  return {schema:1,counts:{spans,weighted,lifts,reads,boosts,leakage,lte,joint,brute,primaryChecks,maxChecks,adaptiveChecks,fitChecks,oilyChecks},chirps,oily,notes:"Exact BigInt and integer allocation/lift assertions; chirp sums, fitted dictionary, and Oily quadrature are floating diagnostics only. No numerical result certifies a limit. The fitted dictionary uses the measured shell, not a blind predictor. Python oracle separately replays span and lift calculations."};
}
console.log(JSON.stringify(relativitatisProbe(),null,2));
