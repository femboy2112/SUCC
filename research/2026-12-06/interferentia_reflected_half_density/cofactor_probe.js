// Focused exact three-chart cofactor replay. Run: node cofactor_probe.js
function cofactorProbe(){
  const ok=(x,m)=>{if(!x)throw Error(m)};
  const abs=x=>x<0n?-x:x,mod=(x,n)=>((x%n)+n)%n;
  function gcd(a,b){a=abs(a);b=abs(b);while(b){let z=a%b;a=b;b=z;}return a;}
  const lcm=(a,b)=>a/gcd(a,b)*b;
  function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"nonzero denominator");if(b<0n){a=-a;b=-b;}let g=gcd(a,b);return[a/g,b/g];}
  const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
  const neg=a=>[-a[0],a[1]];
  const sub=(a,b)=>add(a,neg(b));
  const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]);
  const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
  const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b);
  const frac=a=>sub(a,R(floor(a)));
  function inv(a,b){let x=0n,y=1n,r=b,s=mod(a,b);while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y];}ok(r===1n,"inverse");return mod(x,b);}
  function anchor(Lp,Lq,delta){
    const G=gcd(Lp,Lq),A=Lp/G,B=Lq/G,L=G*A*B;
    const z=mul(R(L),delta);ok(z[1]===1n,"compatible difference");
    return A===1n?R(0):R(mod(z[0]*inv(B,A),A),Lp);
  }
  function oddpart(n){while(n%2n===0n)n/=2n;return n;}
  function oddL(n){let a=1n;for(let i=1n;i<=BigInt(n);i+=2n)a=lcm(a,i);return a;}
  const P=[R(4),R(0),R(0),R(-2),R(-1),R(-1),R(0),R(0)];
  const Q=[R(0),R(4),R(2),R(2),R(0),R(0),R(-1,2),R(0)];
  const A=P.map((v,i)=>add(v,Q[i]));
  let U=R(0),V=R(0),E=R(0),lp=1n,lq=1n,lastG=1n,lastAnchor=R(0),lastK=0n,checks=0;
  const rows=[];
  for(let n=1;n<=32;n++){
    let rP=R(0),rQ=R(0),r3=R(0),n16=16n**BigInt(n);
    for(let j=1;j<=8;j++){
      let m=BigInt(8*(n-1)+j);
      rP=add(rP,mul(P[j-1],R(1,m)));
      rQ=add(rQ,mul(Q[j-1],R(1,m)));
      if(m%3n===0n)r3=add(r3,mul(A[j-1],R(1,m)));
      if(P[j-1][0])lp=lcm(lp,oddpart(m));
      if(Q[j-1][0])lq=lcm(lq,oddpart(m));
    }
    U=add(mul(R(16),U),rP);V=add(mul(R(16),V),rQ);E=add(mul(R(16),E),r3);
    let J=1;while(239n**BigInt(2*J+1)<n16)J++;
    let beta=R(0);
    for(let k=0;k<J;k++)beta=add(beta,R(k%2?-1:1,BigInt(2*k+1)*239n**BigInt(2*k+1)));
    const W=sub(mul(R(6),E),mul(R(n16,4),beta));
    const gPQ=gcd(lp,lq),L3=oddL(Math.floor(8*n/3)),Lh=L3*239n**BigInt(2*J-1),g=gcd(gPQ,Lh);
    ok(lp%U[1]===0n&&lq%V[1]===0n&&Lh%W[1]===0n,"envelopes");
    ok(gPQ===oddL(4*n-1)&&g%L3===0n&&gPQ%g===0n,"triple envelope");
    let extra=g/L3;while(extra%239n===0n)extra/=239n;ok(extra===1n,"only 239 extra");
    const a=anchor(lp,lq,sub(U,V)),b=anchor(gPQ,Lh,sub(sub(U,W),a));
    const c=add(a,b),alpha=sub(c,R(floor(mul(R(g),c)),g));
    const kk=mul(R(g),sub(frac(U),alpha));
    ok(kk[1]===1n&&kk[0]>=0n&&kk[0]<g,"selected cofactor");
    ok(eq(frac(add(alpha,R(kk[0],g))),frac(U)),"exact selected phase");
    ok(mul(R(lq),sub(add(alpha,R(kk[0],g)),sub(U,V)))[1]===1n,"Q compatibility");
    ok(mul(R(Lh),sub(add(alpha,R(kk[0],g)),sub(U,W)))[1]===1n,"hybrid compatibility");
    ok(g%lastG===0n,"nested shared clock");
    const inj=mul(R(g),sub(add(mul(R(16),lastAnchor),rP),alpha));
    ok(inj[1]===1n&&mod(16n*(g/lastG)*lastK+inj[0],g)===kk[0],"selected affine recurrence");
    lastG=g;lastAnchor=alpha;lastK=kk[0];checks++;
    if([1,4,8,16,32].includes(n))rows.push({n,J,originalEnvelopeBits:lp.toString(2).length,pairEnvelopeBits:gPQ.toString(2).length,hybridEnvelopeBits:Lh.toString(2).length,tripleEnvelopeBits:g.toString(2).length,actualPBits:U[1].toString(2).length,actualHybridBits:W[1].toString(2).length});
  }
  return {clocks:checks,rows};
}
console.log(JSON.stringify(cofactorProbe(),null,2));
