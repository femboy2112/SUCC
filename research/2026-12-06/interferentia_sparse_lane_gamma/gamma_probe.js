// Standalone exact arithmetic and formal power-series probe: node gamma_probe.js
function geometryProbe(){
  const ok=(x,m)=>{if(!x)throw Error(m)};
  const abs=x=>x<0n?-x:x;
  function gcd(a,b){a=abs(a);b=abs(b);while(b){let c=a%b;a=b;b=c;}return a;}
  function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"nonzero denominator");if(b<0n){a=-a;b=-b;}let g=gcd(a,b);return[a/g,b/g];}
  const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
  const neg=a=>[-a[0],a[1]];
  const sub=(a,b)=>add(a,neg(b));
  const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]);
  const div=(a,b)=>R(a[0]*b[1],a[1]*b[0]);
  const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
  const C=(a,b=0)=>[R(a),R(b)];
  const cadd=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])];
  const cscale=(a,b)=>[mul(a[0],b),mul(a[1],b)];
  const cmul=(a,b)=>[sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0]))];
  const ceq=(a,b)=>eq(a[0],b[0])&&eq(a[1],b[1]);
  function cay(x){const [a,b]=x,d=a*a+b*b;return[R(b*b-a*a,d),R(2n*a*b,d)];}
  let geometry=0,composition=0,sourceIdentity=0;
  for(let den=1;den<=12;den++)for(let num=-den;num<=den;num++){
    const x=R(num,den),c=cay(x);
    ok(eq(add(mul(c[0],c[0]),mul(c[1],c[1])),R(1)),"unit circle");
    ok(ceq(cmul(c,[R(1),neg(x)]),[R(1),x]),"rational Cayley ratio");
    ok(ceq(cay(neg(x)),[c[0],neg(c[1])]),"opposite orientation");geometry+=3;
    for(const y of [R(-1),R(-1,2),R(0),R(1,2),R(1)]){
      const n=add(x,y),d=sub(R(1),mul(x,y));
      const expected=d[0]===0n?C(-1):cay(div(n,d));
      ok(ceq(cmul(c,cay(y)),expected),"Cayley composition");composition++;
    }
    const t=div(add(x,R(1)),R(2)),u=sub(t,R(1));
    const t2=mul(t,t),t3=mul(t2,t),t4=mul(t2,t2),t5=mul(t4,t),t8=mul(t4,t4);
    const P=sub(sub(sub(R(4),mul(R(2),t3)),t4),t5),D=sub(R(16),t8);
    const f1=sub(R(2),t2),f3=add(R(1),mul(u,u));
    const ang=div(R(1,4),f3);
    const radial=mul(R(1,8),sub(div(mul(R(-2),t),f1),div(mul(R(2),u),f3)));
    ok(eq(div(P,D),add(ang,radial)),"BBP differential recovered");sourceIdentity++;
  }
  ok(ceq(cay(R(-1)),C(0,-1))&&ceq(cay(R(0)),C(1))&&ceq(cay(R(1)),C(0,1)),"quarter-turn endpoints");
  const K=16;
  function seriesMul(a,b){let z=Array.from({length:K+1},()=>C(0));for(let i=0;i<=K;i++)for(let j=0;i+j<=K;j++)z[i+j]=cadd(z[i+j],cmul(a[i],b[j]));return z;}
  function monomialI(k,sign){let z=C(1);for(let j=0;j<k;j++)z=cmul(z,C(0,sign));return z;}
  let gammaShiftFormal=0,mixedJet=0;
  for(const s of [-3,-2,-1,0,1,2,3]){
    const base=Array.from({length:K+1},(_,k)=>k===0?C(1):cscale(monomialI(k,s<0?-1:1),R(2)));
    let a=Array.from({length:K+1},(_,k)=>C(k===0?1:0));
    for(let j=0;j<Math.abs(s);j++)a=seriesMul(a,base);
    let b=[C(1)];
    for(let n=0;n<K;n++){
      let z=cmul(C(0,2*s),b[n]);
      if(n>=1)z=cadd(z,cscale(b[n-1],R(1-n)));
      b.push(cscale(z,R(1,n+1)));
    }
    for(let k=0;k<=K;k++){ok(ceq(a[k],b[k]),"formal Cayley-power ODE versus direct expansion");gammaShiftFormal++;}
  }
  let b=[C(0),C(0,2)];
  for(let n=1;n<K;n++)b.push(cscale(b[n-1],R(1-n,n+1)));
  for(let k=1;k<=K;k++){
    let expected=k%2?cscale(monomialI(k,1),R(2,k)):C(0);
    ok(ceq(b[k],expected),"mixed zero jet versus log series");mixedJet++;
  }
  const j=[1,4,5,6],w=[4,-2,-1,-1];let r0=R(0),rminus1=R(0);
  for(let k=0;k<4;k++){const a=R(j[k],8),B2=add(sub(mul(a,a),a),R(1,6));r0=add(r0,mul(R(w[k]),sub(R(1,2),a)));rminus1=add(rminus1,mul(R(-4*w[k]),B2));}
  ok(eq(r0,R(15,8))&&eq(rminus1,R(-31,16)),"independent Bernoulli source values");
  const pos=cscale(b[1],r0),negative=cscale(b[1],neg(r0));
  ok(ceq(pos,[R(0),R(15,4)])&&!ceq(pos,negative),"orientation mutation at retained zero");
  return {geometry,composition,sourceIdentity,gammaShiftFormal,mixedJet,r0:r0.map(String),rminus1:rminus1.map(String),sourceMixedJet:pos.map(v=>v.map(String)),orientationMutationRejected:true};
}
console.log(JSON.stringify(geometryProbe(),null,2));
