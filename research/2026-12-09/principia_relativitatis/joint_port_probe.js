function jointPortProbe(){
  const assert=(v,s)=>{if(!v)throw Error(s)};
  const mod=(a,m)=>((a%m)+m)%m;
  const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
  const inv=(a,m)=>{let r=m,s=mod(a,m),x=0n,y=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}assert(r===1n,"inverse");return mod(x,m)};
  const vp=(x,p)=>{x=Math.abs(x);let e=0;assert(x>0,"valuation");while(x%p===0){e++;x/=p}return e};
  const phase=(a,m)=>2*Math.PI*Number(mod(a,m))/Number(m);
  const round=x=>Math.round(x*1e9)/1e9;
  const Bs=[64,127,256,511,1024,2048,8192],end=2*Bs.at(-1)+1,selected=new Set(Bs.map(B=>2*B+1));
  let depth=0,orientation=0,complete=0,derivatives=0,resonanceChecks=0,pairChecks=0,vdChecks=0;
  const records={};
  for(const p of [3,5]){
    const P=BigInt(p);let Q=1n;while(Q*P<=BigInt(8*end))Q*=P;
    let a=0n;
    for(let n=1;n<=end;n++){
      let g=0n;
      for(const [j,w] of [[1,60],[4,-30],[5,-15],[6,-15]]){
        let d=BigInt(8*n-8+j),q=1n;while(d%P===0n){d/=P;q*=P}
        g+=BigInt(w)*(Q/q)*inv(d,Q);
      }
      a=mod(16n*a+g,Q);
      let q=Q,c=a;while(q>1n&&c%P===0n){q/=P;c/=P}
      if(p===5){
        let max=1n;while(max*P<=BigInt(8*n))max*=P;
        assert(q===max/P,"selected 5 depth");depth++;
        if(q>1n){assert(c%P===(BigInt(8*n)/max===4n?3n:2n),"selected 5 orientation");orientation++}
      }
      if(selected.has(n)){records[n]??={};records[n][p]={q,c:mod(c,q)}}
    }
  }
  for(const p of [3,5])for(let e=2;e<=5;e++)for(const c0 of [1,p-1]){
    const Q=p**e,T=Q/p,L=T/p,q=BigInt(Q),c=BigInt(c0),u=inv(16n,q),r=[];
    let x=c;for(let t=0;t<T;t++){r.push(Number(x));x=mod(x*u,q)}
    assert(x===c&&new Set(r).size===T&&r.every(y=>y%p===c0),"complete orbit");
    for(let d=0;d<T;d++){
      const counts=new Int32Array(Q);
      for(let t=0;t<T;t++)counts[(r[(t+d)%T]-r[t]+Q)%Q]++;
      if(d%L===0){
        const expected=(r[d]-r[0]+Q)%Q;
        assert(counts[expected]===T,"resonant phase");
        assert(expected%T===0,"resonant root");
        assert(expected/T===((-(15/p)*c0*(d/L))%p+p)%p,"signed orientation");
      }else{
        // Phi_{p^e}(X)=sum_{j=0}^{p-1} X^{jT}; exact polynomial reduction.
        for(let j=0;j<T;j++)for(let k=1;k<p;k++)assert(counts[j+k*T]===counts[j],"zero complete correlation");
      }
      complete++;
    }
  }
  const rows=[];
  for(const B of Bs){
    const n=2*B+1,bank=records[n];
    for(const hs of [[1,1],[1,-2],[3,5],[9,-25]]){
      const f=[];
      for(let i=0;i<2;i++){
        const p=[3,5][i],h=hs[i],q0=bank[p].q,c0=bank[p].c,g=gcd(BigInt(h),q0),q=q0/g,c=mod(BigInt(h)/g*c0,q);
        let x=c,ip=1n;const u=q>1n?inv(16n,q):0n,r=[],pows=[1n];
        for(let t=0;t<B;t++){x=mod(x*u,q);r.push(x);ip=mod(ip*16n,q);pows.push(ip)}
        f.push({p,q,c,r,pows});
      }
      const [a,b]=f;
      if(a.q<=3n||b.q<=5n)continue;
      const val=t=>phase(a.r[t],a.q)+phase(b.r[t],b.q);
      const re=Array.from({length:B},(_,t)=>Math.cos(val(t))),im=Array.from({length:B},(_,t)=>Math.sin(val(t)));
      const M=Number(a.q)/9*Number(b.q)/25;
      const lagset=[...new Set([1,2,3,5,6,15,16,27,64,Math.floor(B/4),Math.floor(B/2),B-1])].filter(d=>d<B);
      for(const d of lagset){
        let bothConstant=true;
        for(const z of f){
          const e=vp(Number(z.q),z.p),rem=BigInt(z.p)**BigInt(Math.max(0,e-1-vp(d,z.p)));
          if(rem>BigInt(z.p))bothConstant=false;
          for(let t=0;t+d<B;t++){
            const diff=mod(z.r[t+d]-z.r[t],z.q);
            assert(diff===mod(z.r[t+d]*(1n-z.pows[d]),z.q),"exact derivative");
            assert(z.q/gcd(diff,z.q)===rem,"exact reduced conductor");
            derivatives++;
          }
        }
        assert(bothConstant===(d%M===0),"joint resonance");resonanceChecks++;
      }
      const norm=Math.hypot(re.reduce((x,y)=>x+y,0),im.reduce((x,y)=>x+y,0))/B;
      let L=1;while(L*3<=B**(2/3))L*=3;const H=Math.max(2,Math.floor(B**(1/3)));
      for(const [start,len] of [[0,B],[Math.floor(B/5),Math.floor(B/2)],[B-11,11]]){
        let r=0,i=0;for(let t=start;t<start+len;t++){r+=re[t];i+=im[t]}
        let diag=len/H;
        for(let j=1;j<H;j++){
          const d=j*L;let s=0;for(let t=start;t+d<start+len;t++)s+=re[t+d]*re[t]+im[t+d]*im[t];
          diag+=2*(H-j)/H**2*s;
        }
        assert(r*r+i*i<=(len+(H-1)*L)*diag+1e-6,"finite signed vdC");vdChecks++;
      }
      for(const J of [1,2,3,5,6,15,16,27,64].filter(J=>J<=B/2)){
        const cell=Array.from({length:J},()=>[0,0,0]);
        for(let t=0;t<B;t++){const z=cell[t%J];z[0]+=re[t];z[1]+=im[t];z[2]++}
        const D=cell.reduce((s,[r,i,n])=>s+(r*r+i*i)/(B*n),0);
        if(B<=256){
          let rhs=B;
          for(let d=J;d<B;d+=J){let r=0;for(let t=0;t+d<B;t++)r+=re[t+d]*re[t]+im[t+d]*im[t];rhs+=2*r}
          const direct=cell.reduce((s,[r,i])=>s+r*r+i*i,0);
          assert(Math.abs(rhs-direct)<1e-7,"same-label pair grouping");pairChecks++;
        }
        if([1,15,16,64].includes(J))rows.push({B,hs,Q3:Number(a.q),Q5:Number(b.q),J,mean:round(norm),conditionalPower:round(D),constantLagPeriod:M,hasConstantLags:M<B});
      }
    }
  }
  return {schema:1,counts:{depth,orientation,complete,derivatives,resonanceChecks,pairChecks,vdChecks},rows,notes:"Depth, charge, complete cyclotomic correlations and lag conductors use exact integers. Incomplete mean and finite CS/pair identities use floating diagnostics, not intervals or numerical certificates of the asymptotic."};
}
console.log(JSON.stringify(jointPortProbe(),null,2));
