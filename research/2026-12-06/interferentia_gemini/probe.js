// Run: node probe.js. Exact rational arithmetic, no digit file.
function geminiProbe(){
  const ck=(a,s)=>{if(!a)throw Error(s)};
  const abs=x=>x<0n?-x:x;
  const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
  const R=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ck(b!==0n,"nonzero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
  const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
  const neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b));
  const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]);
  const cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
  const eq=(a,b)=>cmp(a,b)===0, ar=a=>R(abs(a[0]),a[1]);
  const floor=a=>a[0]>=0n?a[0]/a[1]:(a[0]-a[1]+1n)/a[1],ceil=a=>-floor(neg(a));
  const pow=(a,n)=>a**BigInt(n),fac=n=>{let z=1n;for(let j=2;j<=n;j++)z*=BigInt(j);return z};
  const bin=(n,k)=>{if(k<0||k>n)return 0n;let c=1n;for(let j=1;j<=k;j++)c=c*BigInt(n-j+1)/BigInt(j);return c};
  const beta=(a,b)=>R(fac(a-1)*fac(b-1),fac(a+b-1));
  const sgn=n=>n%2?-1n:1n;
  const conv=(a,b)=>{const z=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]+=a[i]*b[j];return z};
  const oneMinus=k=>Array.from({length:k+1},(_,j)=>sgn(j)*bin(k,j));
  function poly(L,K){
    const p=oneMinus(L+K-1).map((v,j)=>v*bin(L+j,L)); // differentiate u^L (1-u)^(L+K-1), /L!
    const h=Array(L+1).fill(0n);
    for(let j=0;j<=L;j++){
      const c=sgn(L-j)*bin(L,j)*bin(L+K-1,L-j);
      for(let i=0;i<=j;i++)h[L-j+i]+=c*sgn(i)*bin(j,i);
    }
    const p2=conv(h,oneMinus(K-1));ck(p.every((v,i)=>v===p2[i])&&p.length===p2.length,"two polynomial routes");
    return {h,p,g:conv(h,oneMinus(K))};
  }
  function moment(g,j){return g.reduce((s,a,k)=>add(s,R(a,BigInt(j+k+1))),R(0))}
  function evalDerivative(g,k){let z=0n;for(let i=k;i<g.length;i++)z+=g[i]*bin(i,k)*fac(k);return z}
  function norm(g,r){return g.reduce((s,v,i)=>s+abs(v)*pow(BigInt(r),i),0n)}
  function signedBounds(lo,hi,sign){return sign>0n?[lo,hi]:[neg(hi),neg(lo)]}
  function jb(L,K,T=40){
    const mass=beta(L+1,L+K),sign=sgn(L+1);
    let sum=R(0),v=mul(R(15n,pow(16n,L+1)),mass);
    for(let j=0;j<=T;j++){
      sum=add(sum,v);
      v=mul(v,R(BigInt(L+j+1)**2n,16n*BigInt(j+1)*BigInt(2*L+K+j+1)));
    }
    ck(T>=L,"geometric tail condition");
    return signedBounds(sum,add(sum,mul(v,R(8,7))),sign);
  }
  function momentJ(g,T=100){let a=R(0);for(let j=0;j<=T;j++)a=add(a,mul(moment(g,j),R(1,pow(16n,j+1))));let e=R(norm(g,1),15n*pow(16n,T+1));return [sub(a,e),add(a,e)]}
  const out=[];let moments=0,negativeChecks=0,rank=0;
  for(const K of [3,4,5,6])for(let L=2;L<=13;L++){
    const {g,p,h}=poly(L,K);
    for(let j=0;j<L-1;j++){ck(eq(moment(g,j),R(0)),"matched forcing");moments++}
    ck(eq(moment(p,0),R(0)),"matched unweighted sum");
    const m=moment(g,L-1),a=mul(R(sgn(L+1)),beta(L+1,L+K));ck(eq(m,a)&&m[0]!==0n,"first separating moment");
    for(let j=0;j<K;j++){ck(evalDerivative(g,j)===0n,"endpoint jets");negativeChecks++}
    ck(evalDerivative(g,K)!==0n,"first nonzero endpoint jet");
    function special(q){let s=0n;for(let j=0;j<g.length;j++){let z=0n;for(let i=1;i<=j;i++)z+=pow(BigInt(i),q);s+=g[j]*z}return -pow(8n,q+1)*s}
    for(let q=0;q<=K-2;q++){ck(special(q)===0n,"matched continued negative integers");negativeChecks++}
    ck(special(K-1)*BigInt(K)===-pow(8n,K)*evalDerivative(g,K),"sharp next spectral separator");
    // Independent exact finite clock evaluation, not a continuation test.
    for(const n of [1,2,17])for(let q=0;q<K;q++){ck(g.reduce((s,v,j)=>s+v*pow(BigInt(n+j),q),0n)===0n,"finite negative clocks");negativeChecks++}
    const j1=jb(L,K,40+L),j2=momentJ(g,100);
    ck(cmp(j1[0],j2[1])<=0&&cmp(j2[0],j1[1])<=0,"independent J enclosures");
    const lo=mul(ar(m),R(15n,pow(16n,L+1))),hi=mul(ar(m),R(15n,pow(15n,L+1)));
    ck(cmp(ar(j1[0]),lo)>0&&cmp(ar(j1[0]),hi)<0&&cmp(ar(j1[1]),lo)>0&&cmp(ar(j1[1]),hi)<0,"J/m ratio aperture");
    // Gram matrix for the minimal polynomial direction: exact rational elimination.
    const mat=Array.from({length:L},(_,i)=>Array.from({length:L+1},(_,j)=>beta(i+j+1,K)));
    let piv=0;for(let c=0;c<L;c++){let z=c;while(z<L&&mat[z][c][0]===0n)z++;ck(z<L,"positive Gram pivot");[mat[z],mat[c]]=[mat[c],mat[z]];
      for(let t=c+1;t<L;t++){let f=div(mat[t][c],mat[c][c]);for(let j=c;j<=L;j++)mat[t][j]=sub(mat[t][j],mul(f,mat[c][j]))}piv++}
    ck(piv===L&&h.length===L+1&&h.at(-1)!==0n,"minimal one-dimensional null");rank++;
    out.push({L,K,degree:g.length-1,firstMoment:m.map(String),J:j1.map(x=>x.map(String)),nextSpectral:String(special(K-1)),hNorm2:String(norm(h,2))});
  }
  // A finite, exact execution of the rational coefficient selection ladder for both
  // known base-16 truth labels. Inputs are certified finite prefix intervals, not an
  // alleged run of an infinite algorithm or proof of actual pi normality.
  const M=160,P=M+8,D=pow(16n,P);let xlo=0n;
  function r(n){let t=BigInt(n),a=8n*t-7n,b=8n*t-4n,c=8n*t-3n,d=8n*t-2n;return R(4n*b*c*d-2n*a*c*d-a*b*d-a*b*c,a*b*c*d)}
  for(let n=1;n<=M;n++)xlo+=floor(mul(r(n),R(pow(16n,P-n))));
  const xhi=xlo+BigInt(M)+ceil(mul(r(M+1),R(pow(16n,P-M),15)));
  const X=[R(xlo,D),R(xhi,D)];
  const L0=3,K=3;
  function term(L){const {h,g}=poly(L,K);const a=R(1n,pow(2n,L-L0+6)*(1n+norm(h,2)));const b=mul(a,mul(beta(L+1,L+K),R(15n,pow(16n,L+1))));return {L,a,b,J:jb(L,K,70),g}}
  const ts=Array.from({length:9},(_,i)=>term(L0+i)),initial=ts[0];
  let prefix=0n,T=0,den=1n;
  for(T=1;T<90;T++){den*=16n;prefix=ceil(mul(X[0],R(den)));const l=R(prefix,den),h=R(prefix+1n,den);
    if(cmp(l,sub(X[1],mul(initial.b,R(1,2))))>0&&cmp(h,add(X[0],mul(initial.b,R(1,2))))<0)break;
  }
  ck(T<90,"shared target cylinder");
  function suffix(kind,l){if(kind==="normal"){let z="";for(let i=1;z.length<l;i++)z+=i.toString(16);return z.slice(0,l)}let z="";for(let i=1;i<=l;i++)z+=Number.isInteger(Math.sqrt(i))?"1":"0";return z}
  function scaleInt(interval,k){const v=interval.map(x=>mul(x,k));return cmp(v[0],v[1])<=0?v:[v[1],v[0]]}
  function isub(a,b){return [sub(a[0],b[1]),sub(a[1],b[0])]}
  const ladder=[];
  for(const kind of ["normal","sparse_nonnormal"]){
    const tail=suffix(kind,130),n=prefix*pow(16n,tail.length)+BigInt("0x"+tail),td=pow(16n,T+tail.length),Y=[R(n,td),R(n+1n,td)];
    let e=isub(Y,X),steps=[];
    for(let i=0;i<ts.length-1;i++){
      const t=ts[i],next=ts[i+1];
      ck(cmp(ar(e[0]),mul(t.b,R(1,2)))<0&&cmp(ar(e[1]),mul(t.b,R(1,2)))<0,"ladder input aperture");
      const mid=mul(add(e[0],e[1]),R(1,2)),jm=mul(add(t.J[0],t.J[1]),R(1,2)),z=div(mid,jm);
      let q=1n,lambda;
      while(true){
        lambda=R(floor(add(mul(z,R(q)),R(1,2))),q);
        if(cmp(ar(lambda),t.a)<=0){const en=isub(e,scaleInt(t.J,lambda));if(cmp(ar(en[0]),mul(next.b,R(1,2)))<0&&cmp(ar(en[1]),mul(next.b,R(1,2)))<0){e=en;break}}
        q*=2n;ck(q.toString(2).length<512,"finite precision ladder");
      }
      steps.push({L:t.L,lambda:lambda.map(String),allowed:t.a.map(String),residual:e.map(x=>x.map(String)),nextAperture:next.b.map(String)})
    }
    // Rational moments at finite stages, with earlier values literally stabilized.
    let prev=[];
    for(let i=0;i<steps.length;i++){
      const now=Array.from({length:ts.length+2},(_,j)=>{let v=r(j+1);for(let h=0;h<=i;h++){let lam=steps[h].lambda.map(BigInt);v=add(v,mul(lam,moment(ts[h].g,j)))}return v});
      for(let j=0;j<L0-1;j++)ck(eq(now[j],r(j+1)),"original prefix preserved");
      if(i)for(let j=0;j<ts[i].L-1;j++)ck(eq(prev[j],now[j]),"rational moment stabilization");
      prev=now;
    }
    ladder.push({kind,endpointPrefixHex:prefix.toString(16).padStart(T,"0"),prefixLength:T,steps})
  }
  return {polynomialCases:out.length,matchedMomentChecks:moments,negativeAndJetChecks:negativeChecks,rankChecks:rank,polynomialRows:out,ladder,bbpTerms:M};
}
console.log(JSON.stringify(geminiProbe(),null,2));
