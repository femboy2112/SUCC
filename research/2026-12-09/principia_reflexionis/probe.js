"use strict";
// Standalone exact finite probe. No external dependencies.
function probe(){
  const require=(b,m)=>{if(!b)throw Error(m)};
  const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a};
  const mod=(a,b)=>(a%b+b)%b;
  function inv(a,b){let r=b,s=a,u=0n,v=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}require(r===1n,"inverse");return mod(u,b)}
  function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true}
  const M=256,L=[1n,1n],j=[];
  for(let n=2;n<=M;n++){const a=BigInt(n);L[n]=L[n-1]/gcd(L[n-1],a)*a;}
  const marks=new Map();
  for(let p=2;p<=M;p++)if(prime(p)){for(let v=p,k=1;v<=M;v*=p,k++)marks.set(v,[p,k]);}
  for(let n=2;n<=M;n++){const p=marks.get(n)?.[0]??1;require(L[n]/L[n-1]===BigInt(p),"birth mismatch");if(p!==1)j.push([n,...marks.get(n)]);}
  for(let n=1;n<=M/2;n++){require(L[2*n]%(2n*L[n])===0n,"double tower");require((L[2*n]/2n)%L[n]===0n,"half fixed projection");}
  let lifts=0;
  for(const a of [0n,1n,-3n,11n]){let last=0n;for(let n=2;n<=64;n++){const m=L[n];let depth=mod(-a,m);if(depth<=last)depth+=((last-depth)/m+1n)*m;if(depth<BigInt(n))depth+=((BigInt(n)-depth+m-1n)/m)*m;require(mod(-depth,m)===mod(a,m),"anchor");if(n>2)require(mod(-depth,L[n-1])===mod(a,L[n-1]),"compatibility");last=depth;lifts++;}}
  let idempotent=0n, last=0n;
  for(let n=2;n<=64;n++){const m=L[n];let two=1n,odd=m;while(odd%2n===0n){two*=2n;odd/=2n;}
    const a=odd===1n?0n:two*inv(two,odd);
    if(n>2)require(mod(a,L[n-1])===idempotent,"noninteger compatibility");
    require(mod(a*a-a,m)===0n,"idempotent");idempotent=a;let depth=mod(-a,m);if(depth<=last)depth+=((last-depth)/m+1n)*m;if(depth<BigInt(n))depth+=((BigInt(n)-depth+m-1n)/m)*m;require(mod(-depth,m)===a,"noninteger lift");last=depth;lifts++;
  }
  const S=10n**1400n, N=128, s=513;
  function ceil(a,b){return (a+b-1n)/b}
  function term(n,k,s,scale){let d=BigInt(k)*BigInt(n)**BigInt(s);return [scale/d,ceil(scale,d)]}
  function interval(s,scale,tape){let lo=0n,hi=0n;for(const [n,k] of tape){const [a,b]=term(n,k,s,scale);lo+=a;hi+=b;}hi+=ceil(scale,BigInt(s-1)*BigInt(N)**BigInt(s-1));return [lo,hi];}
  function peel(tape,scale,limit){
    let x=interval(s,scale,tape),y=interval(s+2,scale,tape),out=[];
    for(let step=0;step<limit;step++){
      let candidates=[];for(let q=2;q<=N;q++){let a=BigInt(q)**2n,b=BigInt(q+1)**2n;if(a*y[1]<x[0]&&b*y[0]>x[1])candidates.push(q);}
      if(candidates.length!==1)break;
      const q=candidates[0];const mark=tape.find(z=>z[0]===q);require(!!mark,"false clock decoded");
      const z=BigInt(q)**BigInt(s), tailDen=BigInt(q+1)**BigInt(s)*BigInt(s-1);
      const tailNum=z*BigInt(s+q);
      const possible=[];
      for(let k=1;k<=8;k++){const K=BigInt(k);
        if(x[1]*z*K>=scale && (x[0]*z*K-scale)*tailDen<=scale*K*tailNum)possible.push(k);
      }
      require(possible.length===1&&possible[0]===mark[1],"weight not uniquely decoded");
      const k=possible[0];out.push([q,k]);const a=term(q,k,s,scale),b=term(q,k,s+2,scale);
      x=[x[0]-a[1],x[1]-a[0]];y=[y[0]-b[1],y[1]-b[0]];
    }
    return out;
  }
  const tape=j.filter(z=>z[0]<=N).map(z=>[z[0],z[2]]);
  const expected=tape.filter(z=>z[0]<=64),decoded=peel(tape,S,expected.length);
  require(JSON.stringify(decoded)===JSON.stringify(expected),"authentic decoding");
  const fake=[...tape,[6,1]].sort((a,b)=>a[0]-b[0]),fakeRead=peel(fake,S,6);
  require(fakeRead.some(z=>z[0]===6),"composite mutation not seen");
  const missing=tape.filter(z=>z[0]!==9),missingRead=peel(missing,S,8);
  require(!missingRead.some(z=>z[0]===9)&&missingRead.some(z=>z[0]===11),"deleted birth not seen");
  require(peel(tape,1000n,1).length===0,"precision null failed");
  return {status:"PASS",method:"exact BigInt arithmetic, directed integer intervals for log Euler moments",lcm_clock_checks:M-1,prime_power_events:j.length,reflection_projection_checks:M/2,coherent_backward_subsequence_checks:lifts,source_exponent:s,paired_exponent:s+2,cutoff:N,decimal_scale_digits:1400,decoded,mutation_added_6:fakeRead,mutation_deleted_9:missingRead,insufficient_precision:"no certified clock",limits:"finite forward-moment oracle, not a numerical evaluation of negative zeta derivatives; no full repo gates, no RH or normality proof"};
}
console.log(JSON.stringify(probe(),null,2));
