// Standalone exact arithmetic probe: node lane_probe.js
function probe(){
  const ok=(v,s)=>{if(!v)throw Error(s)};
  const abs=x=>x<0n?-x:x;
  const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){const t=a%b;a=b;b=t;}return a;};
  const R=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ok(b!==0n,"zero denominator");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return [a/g,b/g];};
  const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
  const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]);
  const neg=a=>[-a[0],a[1]];
  const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
  const p2=e=>e>=0?R(2n**BigInt(e)):R(1,2n**BigInt(-e));
  const j=m=>1+(m-1)%8;
  const P=[R(4),R(0),R(0),R(-2),R(-1),R(-1),R(0),R(0)];
  const Q=[R(0),R(4),R(2),R(2),R(0),R(0),R(-1,2),R(0)];
  const A=P.map((x,i)=>add(x,Q[i]));
  const Z=P.map((x,i)=>add(x,neg(Q[i])));
  const V=w=>w.map((x,i)=>mul(x,p2(Math.floor((i+1)/2))));
  const chi2=a=>[1,7].includes(a%8)?1:-1;
  const chi4=a=>a%4===1?1:-1;
  const chim8=a=>chi2(a)*chi4(a);
  const S=(w,a)=>w.map((_,i)=>{const l=i+1,h=j(a*l);return mul(mul(w[h-1],p2((h-l)/2)),R(chi2(a)**l));});
  const vp=V(P),vq=V(Q),va=V(A),vz=V(Z);
  let gaps=0,unit=0,composition=0,grade=0,spectral=0;
  const clock=k=>8*Math.floor(k/4)+[1,4,5,6][k%4];
  for(let k=0;k<256;k++){ok(clock(k+1)-clock(k)===[3,1,1,3][k%4],"gaps");gaps++;}
  for(const a of [1,3,5,7,9,11,13,15,21,27,63]){
    for(let m=1;m<=128;m++){
      const k=j(m)-1,h=j(a*m)-1,sg=chi2(a)**m,c=chi4(a);
      ok(eq(vp[h],mul(R(sg*c),(c<0?vq:vp)[k])),"P unit");
      ok(eq(vq[h],mul(R(sg*c),(c<0?vp:vq)[k])),"Q unit");
      ok(eq(va[h],mul(R(sg*c),va[k])),"A unit");
      ok(eq(vz[h],mul(R(sg),vz[k])),"Z unit");
      unit+=4;
    }
    for(const b of [1,3,5,7])for(const w of [P,Q,A,Z]){
      const x=S(S(w,a),b),y=S(w,a*b);
      ok(x.every((v,i)=>eq(v,y[i])),"group action");
      composition++;
    }
  }
  for(let n=1;n<=512;n++){
    let m=n,e=0;while(m%2===0){m/=2;e++;}
    const c4=chi4(m),c8=chi2(m),cm8=chim8(m);
    const a=e===0?R(4*cm8):e===1?R(8*c4):R(0);
    const z=e===0?R(4*c8):e===1?R(-8):e===2?R(-16):R(0);
    ok(eq(va[j(n)-1],a)&&eq(vz[j(n)-1],z),"normalized valuation grades");grade+=2;
    const p=e===0?R(3+3*c4+5*c8+5*cm8,4):e===1?R(-1+c4,2):e===2?R(-2):R(0);
    const q=e===0?R(3-3*c4-5*c8+5*cm8,8):e===1?R(2+2*c4):e===2?R(2):R(0);
    ok(eq(p,P[j(n)-1])&&eq(q,Q[j(n)-1]),"unweighted character");spectral+=2;
  }
  const invpow=(b,e)=>R(1,b**BigInt(e));
  function prefix(w,N,q){
    let z=R(0);
    for(let m=q;m<=8*N;m+=q)z=add(z,mul(mul(w[j(m)-1],invpow(16n,Math.ceil(m/8))),R(1,m)));
    return z;
  }
  function transformed(w,N,q,options={}){
    let z=R(0),K=Math.floor(8*N/q);
    if(options.truncate)K=8*Math.floor(K/8);
    const v=S(w,q),base=16n**BigInt(q);
    for(let m=1;m<=K;m++){
      const l=j(m),sg=options.noParity?1:chi2(q)**l;
      const tw=mul(mul(v[l-1],p2(-(q-1)*l/2)),R(sg));
      const term=mul(mul(tw,invpow(base,Math.ceil(m/8)-1)),R(1,16*q*m));
      z=add(z,term);
    }
    return z;
  }
  let decimation=0,valuations=0;
  for(const N of [1,2,5,9,17,32,41])for(const q of [1,3,5,7,9,11,15,27])for(const w of [P,Q]){
    ok(eq(prefix(w,N,q),transformed(w,N,q)),"weighted decimation");
    decimation++;
  }
  for(const N of [5,9,17,32,41])for(const w of [P,Q]){
    let total=R(0),q=1;
    while(q<=8*N){
      total=add(total,add(transformed(w,N,q),neg(transformed(w,N,3*q))));
      q*=3;valuations++;
    }
    ok(eq(total,prefix(w,N,1)),"3-adic grade telescoping");
  }
  const actual=prefix(P,5,3);
  ok(!eq(actual,transformed(P,5,3,{noParity:true})),"missing parity mutation");
  ok(!eq(actual,transformed(P,5,3,{truncate:true})),"missing partial block mutation");
  return {gaps,unit,composition,grade,spectral,decimation,valuationTelescopingTerms:valuations,mutationRejections:2};
}
console.log(JSON.stringify(probe(),null,2));
