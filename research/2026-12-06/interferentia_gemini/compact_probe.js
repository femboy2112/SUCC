// Run: node compact_probe.js. Compact support [1/4,1/2], exact rational certificates.
function compactProbe(){
  const ck=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x;
  const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
  const R=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ck(b!==0n,"den");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
  const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]);
  const cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0,eq=(a,b)=>cmp(a,b)===0,ar=a=>R(abs(a[0]),a[1]),floor=a=>a[0]>=0n?a[0]/a[1]:(a[0]-a[1]+1n)/a[1],ceil=a=>-floor(neg(a));
  const pow=(a,n)=>a**BigInt(n),sgn=n=>n%2?-1n:1n;
  function bin(n,k){if(k<0||k>n)return 0n;let z=1n;for(let j=1;j<=k;j++)z=z*BigInt(n-j+1)/BigInt(j);return z}
  function fac(n){let z=1n;for(let j=2;j<=n;j++)z*=BigInt(j);return z}
  const beta=(a,b)=>R(fac(a-1)*fac(b-1),fac(a+b-1));
  function poly(L,K){const p=Array(L+2*K+1).fill(0n);for(let j=0;j<=L+K;j++)p[K+j]=sgn(j)*bin(L+K,j)*bin(L+K+j,L);return p}
  const momT=(p,j)=>p.reduce((s,a,k)=>add(s,R(a,BigInt(j+k+1))),R(0));
  const norm=p=>p.reduce((s,a)=>s+abs(a),0n);
  function momU(p,j){let z=R(0);for(let k=0;k<=j;k++)z=add(z,mul(R(bin(j,k)),sub(mul(R(3),momT(p,k)),momT(p,k+1))));return mul(z,R(1,pow(4n,j+2)))}
  function jb(L,K,T=48){
    let v=mul(R(15n,pow(63n,L+1)),beta(L+K+1,L+K+1)),z=R(0);
    for(let j=0;j<=T;j++){z=add(z,v);v=mul(v,R(BigInt(L+j+1)*BigInt(L+K+j+1),63n*BigInt(j+1)*BigInt(2*L+2*K+j+2)))}
    ck(T>=L,"tail geometric");const b=add(z,mul(v,R(63,61)));return sgn(L+1)>0n?[z,b]:[neg(b),neg(z)]
  }
  function direct(p,T=80){let z=R(0);for(let j=0;j<=T;j++)z=add(z,mul(R(-15,pow(63n,j+1)),momT(p,j)));let e=R(15n*norm(p),62n*pow(63n,T+1));return [sub(z,e),add(z,e)]}
  let cases=0,momentChecks=0,endpointChecks=0;const results=[];
  for(const K of [2,3,4])for(let L=2;L<=11;L++){
    const p=poly(L,K),mass=beta(L+K+1,L+K+1);
    for(let j=0;j<L;j++){ck(eq(momT(p,j),R(0)),"orthogonality");momentChecks++}
    for(let j=0;j<L-1;j++){ck(eq(momU(p,j),R(0)),"matched source history");momentChecks++}
    const m=momU(p,L-1);ck(eq(m,mul(R(sgn(L+1),pow(4n,L+1)),mass)),"first new moment");
    for(let k=0;k<K;k++){
      let f=0n;for(let j=k;j<p.length;j++)f+=p[j]*bin(j,k);ck(p[k]===0n&&f===0n,"compact endpoint jets");endpointChecks+=2
    }
    const a=jb(L,K,48),b=direct(p,80);ck(cmp(a[0],b[1])<=0&&cmp(b[0],a[1])<=0,"independent J integral");
    ck(cmp(ar(a[0]),R(0))>0&&cmp(ar(a[1]),R(0))>0,"nonzero endpoint");
    results.push({L,K,degree:p.length-1,firstMoment:m.map(String),J:a.map(x=>x.map(String)),norm:String(norm(p))});cases++
  }
  const M=192,P=M+8,D=pow(16n,P);let xl=0n;
  function r(n){let t=BigInt(n),a=8n*t-7n,b=8n*t-4n,c=8n*t-3n,d=8n*t-2n;return R(4n*b*c*d-2n*a*c*d-a*b*d-a*b*c,a*b*c*d)}
  for(let n=1;n<=M;n++)xl+=floor(mul(r(n),R(pow(16n,P-n))));
  const xh=xl+BigInt(M)+ceil(mul(r(M+1),R(pow(16n,P-M),15))),X=[R(xl,D),R(xh,D)];
  const L0=3,K=3;
  function term(L){const p=poly(L,K),a=R(1n,pow(2n,L-L0+6)*(1n+norm(p))),b=mul(a,mul(R(15,pow(63n,L+1)),beta(L+K+1,L+K+1)));return {L,p,a,b,J:jb(L,K,72)}}
  const ts=Array.from({length:9},(_,j)=>term(L0+j));let T=0,d=1n,prefix=0n;
  for(T=1;T<=100;T++){d*=16n;prefix=ceil(mul(X[0],R(d)));if(cmp(R(prefix,d),sub(X[1],mul(ts[0].b,R(1,2))))>0&&cmp(R(prefix+1n,d),add(X[0],mul(ts[0].b,R(1,2))))<0)break}
  ck(T<=100,"common target cylinder");
  function suffix(kind,k){if(kind==="normal"){let s="";for(let j=1;s.length<k;j++)s+=j.toString(16);return s.slice(0,k)}return Array.from({length:k},(_,j)=>Number.isInteger(Math.sqrt(j+1))?"1":"0").join("")}
  const isub=(a,b)=>[sub(a[0],b[1]),sub(a[1],b[0])];
  function scale(a,k){const b=a.map(x=>mul(x,k));return cmp(b[0],b[1])<=0?b:[b[1],b[0]]}
  const ladder=[];
  for(const kind of ["normal","sparse_nonnormal"]){
    const z=suffix(kind,150),n=prefix*pow(16n,z.length)+BigInt("0x"+z),den=pow(16n,T+z.length),Y=[R(n,den),R(n+1n,den)];let e=isub(Y,X);const steps=[];
    for(let i=0;i<ts.length-1;i++){
      const t=ts[i],next=ts[i+1];ck(e.every(x=>cmp(ar(x),mul(t.b,R(1,2)))<0),"input aperture");
      const x=div(add(e[0],e[1]),add(t.J[0],t.J[1]));let q=1n,lam;
      while(true){lam=R(floor(add(mul(x,R(q)),R(1,2))),q);if(cmp(ar(lam),t.a)<=0){let v=isub(e,scale(t.J,lam));if(v.every(x=>cmp(ar(x),mul(next.b,R(1,2)))<0)){e=v;break}}q*=2n;ck(q.toString(2).length<600,"finite precision");}
      steps.push({L:t.L,lambda:lam.map(String),residual:e.map(x=>x.map(String)),nextAperture:next.b.map(String)});
    }
    let prev=[];
    for(let j=0;j<steps.length;j++){
      const now=Array.from({length:12},(_,k)=>{let a=r(k+1);for(let i=0;i<=j;i++)a=add(a,mul(steps[i].lambda.map(BigInt),momU(ts[i].p,k)));return a});
      for(let k=0;k<L0-1;k++)ck(eq(now[k],r(k+1)),"original prefix");
      if(j)for(let k=0;k<ts[j].L-1;k++)ck(eq(prev[k],now[k]),"stabilized rational history");prev=now
    }
    ladder.push({kind,prefix:prefix.toString(16).padStart(T,"0"),steps});
  }
  return {cases,momentChecks,endpointChecks,results,ladder,bbpTerms:M};
}
console.log(JSON.stringify(compactProbe(),null,2));
