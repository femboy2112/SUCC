function growingBankProbe(){
  const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
  const mod=(a,m)=>((a%m)+m)%m;
  const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
  const lcm=(a,b)=>a/gcd(a,b)*b;
  const inv=(a,m)=>{if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}assert(r===1n,"inverse");return mod(x,m)};
  const pow=(a,n,m)=>{let v=1n%m;a=mod(a,m);while(n){if(n&1n)v=v*a%m;n>>=1n;a=a*a%m}return v};
  const val=(a,p)=>{if(a<0n)a=-a;assert(a>0n,"zero valuation");let v=0;while(a%p===0n){a/=p;v++}return v};
  const power=(p,e)=>p**BigInt(e);
  const order=p=>{let x=16n%p,i=1;while(x!==1n){x=x*16n%p;i++;assert(i<=Number(p),"order")}return BigInt(i)};
  const root=(x,k)=>{let lo=0n,hi=1n<<BigInt(Math.ceil(x.toString(2).length/k)+1);while(hi-lo>1n){let m=(lo+hi)/2n;if(m**BigInt(k)<=x)lo=m;else hi=m}return lo};
  const maxPower=(p,x)=>{let q=1n;while(q*p<=x)q*=p;return q};
  const phase=(n,d)=>2*Math.PI*Number((mod(n,d)<<52n)/d)/2**52;
  const round=x=>Math.round(x*1e9)/1e9;
  const primes=[3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n,41n,43n,47n,53n];
  function schedule(bank,driver,k){
    let D=1n;for(const z of bank)if(z.p!==driver&&z.q>1n)D=lcm(D,order(z.p));
    let L=D;
    for(const z of bank)if(z.p!==driver&&z.q>1n){
      const a=val(z.q,z.p);
      const o=order(z.p);
      const a0=val(16n**o-1n,z.p)+val(D/o,z.p);
      const extra=Math.max(0,Math.ceil(a/k)-a0);
      L*=power(z.p,extra);
    }
    return {D,L};
  }
  let budgetCases=0,budgetPass=0;
  const budgets=[];
  for(const bits of [128,256,512,1024,2048,4096,8192]){
    const B=1n<<BigInt(bits);
    const m=Math.max(2,Math.floor(.8*Math.log2(bits*Math.LN2)));
    const H=root(B,4*m);
    for(const driver of [3n,5n]){
      const bank=primes.slice(0,m).map(p=>({p,q:maxPower(p,p===driver?root(B,2):B)}));
      const {D,L}=schedule(bank,driver,m);
      const q=bank.find(z=>z.p===driver).q;
      const span=BigInt(m)*(H-1n)*L;
      const loss=power(driver,m*(1+val(D,driver)))*H**BigInt(m);
      const survives=q>=driver*driver*loss;
      const fits=span<B;
      budgetCases++;if(survives&&fits)budgetPass++;
      budgets.push({bits,m,driver:Number(driver),spanBits:span.toString(2).length,Hbits:H.toString(2).length,survives,fits});
    }
  }
  assert(budgets.slice(-6).every(z=>z.survives&&z.fits),"large synthetic budgets");
  // A local principal-part oracle, using only the genuine source injections.
  function primary(B,p){
    const N=2*B+1,Q=maxPower(p,BigInt(8*N));let a=0n;
    for(let n=1;n<=N;n++){
      let g=0n;
      for(const [j,c] of [[1,60],[4,-30],[5,-15],[6,-15]]){
        let d=BigInt(8*n-8+j),q=1n;while(d%p===0n){q*=p;d/=p}
        g+=BigInt(c)*(Q/q)*inv(d,Q);
      }
      a=mod(16n*a+g,Q);
    }
    let q=Q;
    while(q>1n&&a%p===0n){a/=p;q/=p}
    return {p,q,c:mod(a,q)};
  }
  function full(B){
    const N=2*B+1,S=16n**BigInt(B);let D=1n;
    for(let n=1;n<=N;n++)for(const j of [1,4,5,6])D=lcm(D,BigInt(8*n-8+j));
    let a=0n;
    for(let n=1;n<=N;n++){
      let g=0n;for(const [j,c] of [[1,60],[4,-30],[5,-15],[6,-15]])g+=BigInt(c)*(D/BigInt(8*n-8+j));
      a=16n*a+g;
    }
    const g=gcd(a,D);a/=g;const q=D/g;assert(q%2n===1n,"odd terminal");
    let rem=q,sum=0n;const ports=[];
    for(let p=3n;p<=BigInt(8*N)&&rem>1n;p+=2n){
      if(rem%p)continue;let Q=1n;while(rem%p===0n){rem/=p;Q*=p}
      const c=mod(a*inv(q/Q,Q),Q);
      sum+=c*inv(Q,S);
      ports.push({p,q:Q,c});
    }
    assert(rem===1n,"factor terminal");
    return {a,q,S,ports,v:mod(a*inv(q,S)-sum,S)};
  }
  function reduce(z,h){
    const g=gcd(BigInt(h),z.q),q=z.q/g;
    return {p:z.p,q,c:mod((BigInt(h)/g)*z.c,q)};
  }
  function lag(z,d){
    const C=1n-pow(16n,BigInt(d),z.q);
    // Use the exact integer valuation of the modular representative, including zero.
    const g=gcd(C,z.q),q=z.q/g;
    return {p:z.p,q,c:mod(z.c*(C/g)*inv(pow(16n,BigInt(d),q),q),q)};
  }
  function series(z,B){
    let x=z.c;const i=inv(16n,z.q),a=[];
    for(let t=1;t<=B;t++){x=mod(x*i,z.q);a.push(x)}
    return a;
  }
  let primaryChecks=0,driverChecks=0,lagChecks=0,scheduleChecks=0,cubeChecks=0,polyChecks=0,driverLossChecks=0,finiteSurvives=0,outside=0,transportChecks=0,groupChecks=0,frameChecks=0;
  const rows=[];
  for(const B of [64,127,256,511,1024,2048,8192,32768]){
    const raw=primes.slice(0,5).map(p=>primary(B,p));
    const F=B<=1024?full(B):null;
    if(F)for(const z of raw){
      const x=F.ports.find(a=>a.p===z.p)||{q:1n,c:0n};
      assert(x.q===z.q&&x.c===z.c,"independent actual charge");primaryChecks++;
    }
    for(const [h3,h5] of [[1,1],[3,-5],[9,25]]){
      const bank=raw.map((z,i)=>reduce(z,i===0?h3:i===1?h5:i%2===0?1:-2));
      const [a,b]=bank;
      for(let d=1;d<B;d++){
        const aa=lag(a,d),bb=lag(b,d);
        assert(aa.q*bb.q*15n*BigInt(d)>=a.q*b.q,"joint conductor product");
        const den3=power(3n,Math.max(0,val(a.q,3n)-1-val(BigInt(d),3n)));
        const den5=power(5n,Math.max(0,val(b.q,5n)-1-val(BigInt(d),5n)));
        assert(aa.q===den3&&bb.q===den5,"driver exact reduced lag");
        driverChecks++;lagChecks+=2;
      }
      if(B<=2048){
        const lags=[...new Set([1,2,3,5,15,16,27,Math.floor(B/3),B-1])].filter(d=>d<B);
        for(const d of lags){
          const lb=bank.map(z=>lag(z,d));
          const driver=lb[0].q>=lb[1].q?3n:5n;
          for(const m of [2,3,4,5]){
            const zbank=lb.slice(0,m),k=m;
            const {D,L}=schedule(zbank,driver,k);
            // The same planned stride handles any positive j_i. Here use a heterogeneous fixture.
            const gaps=Array.from({length:k},(_,i)=>BigInt(1+i%2)*L),span=gaps.reduce((s,x)=>s+x,0n);
            const zdriver=zbank.find(z=>z.p===driver);
            for(const z of zbank){
              let C=1n;for(const gap of gaps)C=mod(C*(1n-pow(16n,gap,z.q)),z.q);
              const newq=z.q/gcd(z.q,C);
              if(z.p!==driver)assert(newq===1n,"nuisance annihilated");
              else{
                const H=3n,loss=power(driver,k*(1+val(D,driver)))*H**BigInt(k);
                assert(newq*loss>=z.q,"driver valuation budget");
                driverLossChecks++;
                if(newq>=driver*driver)finiteSurvives++;
              }
              scheduleChecks++;
              if(span>=BigInt(B)){outside++;continue;}
              const ts=[1n,BigInt(Math.max(1,Math.floor((B-Number(span))/2)))];
              for(const t of ts){
                let acc=0n;
                for(let mask=0;mask<(1<<k);mask++){
                  let u=t,nb=0;
                  for(let j=0;j<k;j++)if(mask>>j&1){u+=gaps[j];nb++}
                  const sg=(k-nb)%2?-1n:1n;
                  acc+=sg*z.c*inv(pow(16n,u,z.q),z.q);
                }
                const rhs=z.c*C*inv(pow(16n,t+span,z.q),z.q);
                assert(mod(acc-rhs,z.q)===0n,"cube phase exact");
                cubeChecks++;
              }
            }
            const poly=t=>{let s=0n;for(let j=0;j<=k;j++)s+=BigInt(2*j+3)*t**BigInt(j);return s};
            let factorial=1n;for(let j=2;j<=k;j++)factorial*=BigInt(j);
            const expected=BigInt(2*k+3)*factorial*gaps.reduce((s,x)=>s*x,1n);
            for(const t of [0n,1n,BigInt(B)]){
              let acc=0n;
              for(let mask=0;mask<(1<<k);mask++){
                let u=t,nb=0;for(let j=0;j<k;j++)if(mask>>j&1){u+=gaps[j];nb++}
                acc+=((k-nb)%2?-1n:1n)*poly(u);
              }
              assert(acc===expected,"polynomial difference constant");polyChecks++;
            }
          }
        }
      }
      if(h3!==1||h5!==1)continue;
      for(const m of [2,3,5]){
        const zbank=bank.slice(0,m),terms=zbank.map(z=>series(z,B));
        let wr=0,wi=0;
        const rr=[],ii=[],plainR=[],plainI=[];
        // A deliberately fast polynomial twist, evaluated exactly modulo 1009.
        for(let t=1;t<=B;t++){
          let phi=0;
          for(let j=0;j<m;j++)phi+=phase(terms[j][t-1],zbank[j].q);
          plainR.push(Math.cos(phi));plainI.push(Math.sin(phi));
          const u=BigInt(t);let poly=0n;
          for(let j=0;j<=m;j++)poly+=BigInt(19*j+11+B)*pow(u,BigInt(j),1009n);
          const a=phi+phase(poly,1009n);
          const r=Math.cos(a),i=Math.sin(a);rr.push(r);ii.push(i);wr+=r;wi+=i;
        }
        const row={B,m,Q3:Number(bank[0].q),Q5:Number(bank[1].q),twistedMean:round(Math.hypot(wr,wi)/B),conditionals:[]};
        for(const J of [...new Set([1,3,5,15,16,Math.floor(Math.sqrt(B))])].filter(J=>J<=B/2)){
          const cells=Array.from({length:J},()=>[0,0,0]);
          for(let t=0;t<B;t++){const z=cells[t%J];z[0]+=rr[t];z[1]+=ii[t];z[2]++}
          const D=cells.reduce((s,z)=>s+(z[0]**2+z[1]**2)/(B*z[2]),0);
          assert(D>=0&&D<=1+1e-10,"conditional power");frameChecks++;
          if(B<=511){
            let C=B;
            for(let d=J;d<B;d+=J)for(let t=0;t+d<B;t++)C+=2*(rr[t+d]*rr[t]+ii[t+d]*ii[t]);
            const E=cells.reduce((s,z)=>s+z[0]**2+z[1]**2,0);
            assert(Math.abs(C-E)<=1e-7*Math.max(1,E),"grouped autocorrelation");groupChecks++;
          }
          row.conditionals.push({J,power:round(D)});
        }
        if(F){
          const P=new Set(zbank.map(z=>String(z.p)));
          const w=mod(F.v+F.ports.filter(z=>P.has(String(z.p))).reduce((s,z)=>s+z.c*inv(z.q,F.S),0n),F.S);
          let remain=0n;
          for(const z of F.ports)if(!P.has(String(z.p)))remain+=(F.q/z.q)*z.c;
          let r=0,i=0,gr=0,gi=0;
          const sourcePorts=F.ports.filter(z=>P.has(String(z.p)));
          for(let t=1;t<=B;t++){
            const D=16n**BigInt(t);
            let n=F.q*w,part=0;
            for(const z of sourcePorts){
              const c=mod(z.c*inv(D,z.q),z.q);
              n+=D*(F.q/z.q)*c;part+=phase(c,z.q);
            }
            assert(mod(F.a-n-remain,F.q*D)===0n,"exact retained charge / binary winding vertex");
            transportChecks++;
            const a=part+phase(w,D);
            r+=Math.cos(a);i+=Math.sin(a);
            const y=phase(F.a,F.q*D);
            gr+=Math.cos(y);gi+=Math.sin(y);
          }
          row.sameHarmonicPair=round(Math.hypot(r,i)/B);
          row.terminalSuffixMean=round(Math.hypot(gr,gi)/B);
        }
        // DFT on the B-clock window (only small shells): calibrated conjugate measurement.
        if(B<=256){
          let best=0,collision=0;
          for(let k=0;k<B;k++){
            let r=0,i=0;for(let t=0;t<B;t++){
              const a=-2*Math.PI*k*t/B,c=Math.cos(a),s=Math.sin(a);
              r+=plainR[t]*c-plainI[t]*s;i+=plainI[t]*c+plainR[t]*s;
            }
            const p=(r*r+i*i)/(B*B);best=Math.max(best,p);collision+=p*p;
          }
          row.maxFourierProbability=round(best);row.fourierCollision=round(collision);
        }
        rows.push(row);
      }
    }
  }
  return {schema:1,counts:{budgetCases,budgetPass,primaryChecks,driverChecks,lagChecks,scheduleChecks,cubeChecks,polyChecks,driverLossChecks,finiteSurvives,outside,transportChecks,groupChecks,frameChecks},budgets,rows,notes:"Exact integer driver, conductor, schedule, cube, polynomial and CRT assertions. Large budget fixtures are synthetic, not actual selected source. Small-shell schedules can fail the asymptotic horizon or driver-depth budget; counts preserved, not deleted. Conditional powers, Fourier measurements and selected means are floating diagnostics only. The twisted bank uses mixed nuisance harmonics; sameHarmonicPair uses the original h=1 at every extracted port."};
}
console.log(JSON.stringify(growingBankProbe(),null,2));
