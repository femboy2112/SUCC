function vacuiProbe() {
  const mod=(a,m)=>((a%m)+m)%m, abs=x=>x<0n?-x:x;
  const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
  const inv=(a,m)=>{let r=m,s=mod(a,m),x=0n,y=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}if(r!==1n)throw Error("nonunit");return mod(x,m)};
  const assert=(x,s)=>{if(!x)throw Error(s)};
  const radix=t=>1n<<BigInt(4*t);
  const phase=(num,den)=>2*Math.PI*Number((mod(num,den)<<53n)/den)/2**53;
  const round=x=>Math.round(x*1e9)/1e9;
  function source(B){
    const N=2*B+1;let common=1n;
    for(let n=1;n<=N;n++)for(const j of [1,4,5,6]){const d=BigInt(8*n-8+j);common=common/gcd(common,d)*d}
    let num=0n;
    for(let n=1;n<=N;n++){
      let g=0n;
      for(const [j,c] of [[1,60],[4,-30],[5,-15],[6,-15]])g+=BigInt(c)*(common/BigInt(8*n-8+j));
      num=16n*num+g;
    }
    const g=gcd(num,common),a=num/g,q=common/g,S=radix(B);
    assert(q%2n===1n,"odd denominator");
    let rem=q,other=0n,Q=1n,c=0n;
    for(let p=3n;p<=BigInt(8*N)&&rem>1n;p+=2n){
      if(rem%p)continue;
      let pp=1n;
      while(rem%p===0n){rem/=p;pp*=p}
      const cp=mod(a*inv(q/pp,pp),pp);
      if(p===3n){Q=pp;c=cp}else other+=cp*inv(pp,S);
    }
    assert(rem===1n&&Q>1n,"factor support");
    return {Q,c,w:mod(a*inv(q,S)-other,S)};
  }
  const rows=[];let exact=0,mutations=0,locks=0,characterChecks=0;
  for(const B of [32,63,64,81,127,128,255,256,511,512,1000]){
    const {Q,c,w}=source(B),S=radix(B);
    const D=Array.from({length:B+1},(_,t)=>radix(t));
    const I=[1n];const i16=inv(16n,Q);
    for(let t=1;t<=B;t++)I.push(mod(I[t-1]*i16,Q));
    for(const h0 of [1,-2,3,9]){
      const h=BigInt(h0);let a=0,q=Q,hh=abs(h);
      while(q%3n===0n){q/=3n;a++}
      while(hh%3n===0n){hh/=3n;a--}
      if(a<2)continue;
      const L=3**Math.floor((a-1)/2),H=Math.max(2,Math.floor(B**.25)),M=B+2*(H-1)*L;
      const nums=[0n];let re=0,im=0;
      const locked=mod(c*inv(Q,S),S);
      for(let t=1;t<=B;t++){
        const num=mod(h*(c*I[t]*D[t]+w*Q),Q*D[t]);nums.push(num);
        const p=phase(num,Q*D[t]);re+=Math.cos(p);im+=Math.sin(p);
        assert(mod(h*(c*I[t]*D[t]+locked*Q-c),Q*D[t])===0n,"same-port lock");locks++;
      }
      const mean=Math.hypot(re,im)/B;
      if(L>1){
        const d=L/3;
        assert(mod(h*c*(I[1+2*d]-2n*I[1+d]+I[1]),Q)!==0n,"wrong-stride mutation");
        mutations++;
      }
      let rect=0,checks=0;
      for(let j=1;j<H;j++)for(let k=1;k<H;k++){
        const d=j*L,e=k*L,mult=h*(D[d]-1n)*(D[e]-1n);
        assert((mult&-mult)===(h&-h),"binary valuation");
        let sum=0;
        for(let t=1;t+d+e<=B;t++){
          const u=t+d+e,den=D[u]*Q;
          const left=nums[u]-nums[t+d]*D[e]-nums[t+e]*D[d]+nums[t]*D[d+e];
          const right=mod(mult*w,D[u]);
          assert(mod(left-right*Q,den)===0n,"rectangle identity");
          sum+=Math.cos(phase(right,D[u]));checks++;
        }
        rect+=4*(H-j)*(H-k)/H**4*sum/B;
      }
      const upper=(M/B)**3*(2/H-1/H**2+rect);
      let diag=1/H**2;
      for(let j=1;j<H;j++)diag+=2/H*2*(H-j)/H**2*Math.max(0,1-j*L/B);
      const sharp=(M/B)**3*(diag+rect);
      assert(mean**4<=sharp+1e-12,"finite signed CS bound");
      exact+=checks;
      rows.push({B,h:h0,a,L,H,M,checks,mean:round(mean),rect:round(rect),upper:round(upper),sharp:round(sharp)});
    }
  }
  const chars=[[1,1,1,1],[1,-1,1,-1],[1,-1,-1,1],[1,1,-1,-1]];
  for(let i=0;i<4;i++){assert(chars.reduce((z,row,j)=>z+row[i]*[3,3,5,5][j],0)===[16,0,-4,0][i],"signed character decomposition");characterChecks++}
  assert(rows.length===44&&exact===107732,"independent Python exact counts");
  assert(Math.max(...rows.map(r=>Math.abs(r.rect)))===0.042171081,"independent Python rectangle replay");
  assert(rows.at(-1).mean===0.060529413&&rows.at(-1).rect===0.008335041,"independent Python final held-out replay");
  return {schema:1,exact,mutations,locks,characterChecks,rows,notes:"Exact integer identities and mutation/lock assertions; floating means, rectangles and bounds are diagnostics, not interval certificates. Independent Python Fraction replay: 44 cases, 107732 exact rectangles; final held-out row and max absolute rectangle matched at 9 decimal places."};
}
console.log(JSON.stringify(vacuiProbe(), null, 2));
