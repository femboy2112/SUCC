// Exact symbolic/rational probe. Run: node tack_probe.js
function tackProbe(){
 const ck=(v,m)=>{if(!v)throw Error(m)};
 const abs=x=>x<0n?-x:x,mod=(a,b)=>((a%b)+b)%b;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ck(b!==0n,"zero denominator");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const p2=k=>k>=0?R(2n**BigInt(k)):R(1n,2n**BigInt(-k));
 const zero=()=>[R(0),R(0),R(0),R(0)],constant=a=>[a,R(0),R(0),R(0)];
 const plus=(a,b)=>a.map((v,i)=>add(v,b[i])),minus=(a,b)=>a.map((v,i)=>sub(v,b[i])),sc=(a,k)=>a.map(v=>mul(v,k)),same=(a,b)=>a.every((v,i)=>eq(v,b[i]));
 const J=k=>k===0?[R(0),R(1),R(0),R(0)]:constant(mul(sub(p2(k),R(1)),R(1,k)));
 const C=(f,k)=>plus(sc(f(k+1),R(1,2)),f(k-1));
 const H=(f,k)=>minus(sc(f(k+1),R(1,2)),f(k-1));
 // Unknowns are the exact integral values B(1), B(2), not fitted decimal coefficients.
 const b=[zero(),[R(0),R(0),R(1),R(0)],[R(0),R(0),R(0),R(1)]];
 b.push(plus(plus(sc(b[2],R(6)),sc(b[1],R(-10))),minus(J(0),sc(J(2),R(1,2)))));
 for(let k=0;k<8*48+8;k++){
   let z=plus(plus(sc(b[k+3],R(6)),sc(b[k+2],R(-12))),plus(sc(b[k+1],R(12)),sc(b[k],R(-4))));
   z=plus(z,minus(J(k+1),sc(J(k+3),R(1,2))));b.push(z);
 }
 const B=k=>k>=0?b[k]:sc(b[-k],neg(p2(k)));
 const M=k=>minus(sc(B(k),R(2)),C(B,k));
 const A=k=>minus(sc(plus(C(J,k),J(k)),R(1,4)),H(M,k));
 const A0=k=>sc(H(M,k),R(-1)); // mutation: delete inhomogeneous uniform term
 const Awrong=k=>plus(sc(plus(C(J,k),J(k)),R(1,4)),H(M,k)); // wrong sign
 const P=k=>sc(plus(A(k),B(k)),R(1,2)),Q=k=>sc(minus(A(k),B(k)),R(1,2));
 let spectral=0;
 for(let k=-12;k<=8*48+1;k++){
  ck(same(minus(C(A,k),A(k)),sc(J(k),R(1,4))),"angular shift");
  ck(same(H(A,k),M(k)),"mixed shift");
  ck(same(minus(sc(minus(C(B,k),B(k)),R(2)),C(j=>minus(C(B,j),B(j)),k)),sc(H(J,k),R(1,4))),"radial shift");
  ck(same(A(-k),sc(A(k),p2(-k))),"even reflection");
  spectral+=4;
 }
 function pmul(a,b){let z=Array.from({length:a.length+b.length-1},()=>R(0));for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]=add(z[i+j],mul(a[i],b[j]));return z}
 function padd(a,b){let z=Array.from({length:Math.max(a.length,b.length)},(_,i)=>add(a[i]||R(0),b[i]||R(0)));while(z.length>1&&z.at(-1)[0]===0n)z.pop();return z}
 const psc=(a,k)=>a.map(v=>mul(v,k));
 const T=[R(2),R(-1)],W=[R(0),R(1)];
 const T2=pmul(T,T),f2=padd([R(2)],T2),f4=padd(padd(T2,psc(T,R(2))),[R(2)]);
 const core=pmul(f2,f4),bp=pmul(pmul(W,[R(-1),R(1)]),core),bq=pmul(pmul(psc(pmul(W,W),R(1,2)),T),core);
 const weightsP=[R(4),R(0),R(0),R(-2),R(-1),R(-1),R(0),R(0)];
 const weightsQ=[R(0),R(4),R(2),R(2),R(0),R(0),R(-1,2),R(0)];
 function polyEval(a,f){let z=zero();for(let i=0;i<a.length;i++)z=plus(z,sc(f(i),a[i]));return z}
 function rat(a){ck(a.slice(1).every(v=>v[0]===0n),"all symbolic debt cancels");return a[0]}
 function force(w,n){return w.reduce((s,v,j)=>add(s,mul(v,R(1,8*(n-1)+j+1))),R(0))}
 let pow=[R(1)],t8=pow;for(let i=0;i<8;i++)t8=pmul(t8,T);
 let u=R(0),v=R(0),L=1n,Lp=1n,Lq=1n,exactForcing=0,states=0,anchors=0;
 function oddpart(m){while(m%2n===0n)m/=2n;return m}
 function inv(a,b){let x=0n,y=1n,r=b,s=mod(a,b);while(s){const q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ck(r===1n,"inverse");return mod(x,b)}
 function anchor(delta,Lp,Lq){
   const G=gcd(Lp,Lq),a=Lp/G,b=Lq/G,l=G*a*b,z=mul(R(l),delta);
   ck(z[1]===1n,"difference quantization");return a===1n?R(0):R(mod(z[0]*inv(b,a),a),Lp);
 }
 function floor(a){return a[0]>=0n?a[0]/a[1]:-((-a[0]+a[1]-1n)/a[1])}
 const rows=[];
 for(let n=1;n<=48;n++){
  let rp=force(weightsP,n),rq=force(weightsQ,n);
  ck(eq(rat(polyEval(pmul(pow,bp),J)),rp)&&eq(rat(polyEval(pmul(pow,bq),J)),rq),"rational dyadic boundary forcing");exactForcing+=2;
  u=add(mul(R(16),u),rp);v=add(mul(R(16),v),rq);pow=pmul(pow,t8);
  for(let j=0;j<8;j++){let m=BigInt(8*(n-1)+j+1);if(weightsP[j][0])Lp=lcm(Lp,oddpart(m));if(weightsQ[j][0])Lq=lcm(Lq,oddpart(m))}
  if(n<=24){
    const y=rat(sc(polyEval(pow,B),R(-1)));
    ck(eq(y,sub(u,v)),"symbolic null state");
    const D=16n**BigInt(n);
    const uu=rat(minus(sc(P(0),R(D)),polyEval(pow,P)));
    const vv=rat(minus(sc(Q(0),R(D)),polyEval(pow,Q)));
    ck(eq(uu,u)&&eq(vv,v),"symbolic two path state");states+=3;
    const a=anchor(y,Lp,Lq),G=gcd(Lp,Lq),f=sub(u,R(floor(u)));
    ck(eq(a,anchor(sub(u,v),Lp,Lq))&&mul(R(G),sub(f,a))[1]===1n,"anchor decoded");
    const k=mul(R(G),sub(f,a))[0];ck(0n<=k&&k<G,"anchor range");anchors++;
    if([1,4,8,16,24].includes(n))rows.push({n,nullState:y.map(String).join("/"),anchor:a.map(String).join("/"),cofactorBits:G.toString(2).length});
  }
 }
 ck(eq(force(weightsP,1),R(47,15))&&eq(force(weightsQ,1),R(65,21)),"tack value");
 ck(!same(minus(C(A0,0),A0(0)),sc(J(0),R(1,4))),"boundary omission rejected");
 ck(!same(H(Awrong,1),M(1)),"orientation mutation rejected");
 return {spectralChecks:spectral,exactForcingComparisons:exactForcing,exactStateComparisons:states,anchorComparisons:anchors,tack:"4/105",mutationRejections:2,rows};
}
console.log(JSON.stringify(tackProbe(),null,2));
