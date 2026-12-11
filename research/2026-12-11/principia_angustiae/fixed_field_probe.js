"use strict";
function probe(){
 let checks=0,triples=0,pairs=0;const ok=(x,s)=>{if(!x)throw Error(s);checks++};
 const mod=(x,m)=>((x%m)+m)%m,gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a),equal=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
 const braidRows=[];
 for(const m of [3,5,7,9,15,17,21,31]){
  const A=16%m;let Ai=0;while(mod(A*Ai,m)!==1)Ai++;
  const T=(x,y)=>mod(A*x+(1-A)*y,m),R=(x,y)=>[y,T(x,y)],inv=(x,y)=>[mod(Ai*(y-(1-A)*x),m),x];
  const R12=([x,y,z])=>[...R(x,y),z],R23=([x,y,z])=>[x,...R(y,z)];
  let ambiguity=0,noninvolutive=0;
  for(let x=0;x<m;x++){
   ok(equal(R(x,x),[x,x]),"diagonal");
   if(T(0,x)===T(0,0))ambiguity++;
   for(let y=0;y<m;y++){
    const [u,v]=R(x,y);
    ok(equal(inv(u,v),[x,y])&&equal(R(...inv(x,y)),[x,y]),"inverse");
    ok(mod(u-v,m)===mod(-A*(x-y),m),"relative displacement");
    ok(mod(A*u+v,m)===mod(A*x+y,m),"pair invariant");
    const [s,t]=R(u,v);ok(mod(s-t,m)===mod(A*A*(x-y),m),"pure braid");
    if(s!==x||t!==y)noninvolutive++;
    for(const c of [0,1,m-1]){
      ok(equal(R(mod(x+c,m),mod(y+c,m)),[mod(u+c,m),mod(v+c,m)]),"translation naturality");
      const f=a=>mod(A*a+c,m);ok(equal(R(f(x),f(y)),[f(u),f(v)]),"affine naturality");
    }
    ok((T(0,x)===T(0,y))===(mod((A-1)*(x-y),m)===0),"center ambiguity");
    for(let z=0;z<m;z++){
      ok(equal(R12(R23(R12([x,y,z]))),R23(R12(R23([x,y,z])))),"Yang-Baxter");
      ok(T(T(x,y),z)===T(T(x,z),T(y,z)),"right distributivity");triples++;
    }pairs++;
   }
  }ok(ambiguity===gcd(m,15),"center count");
  braidRows.push({oddOrder:m,indistinguishableCenters:ambiguity,noninvolutivePairs:noninvolutive});
 }
 const prod=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,v,k)=>s+v*b[k][j],0)));
 const R12=[[0,1,0],[16,-15,0],[0,0,1]],R23=[[1,0,0],[0,0,1],[0,16,-15]];
 const left=prod(prod(R12,R23),R12),right=prod(prod(R23,R12),R23);
 ok(equal(left.flat(),right.flat()),"integer braid matrices");
 const images=new Set();for(let u=0;u<16;u++)for(let v=0;v<16;v++)images.add(JSON.stringify([v,mod(16*u-15*v,16)]));
 ok(images.size===16,"noninvertible coarse circle control");
 // Finite-field computation independent of cyclic exponent counting.
 // Find irreducible polynomials by testing polynomial divisibility by every
 // monic polynomial of degrees 1..floor(d/2). Arithmetic is GF(2).
 const deg=n=>31-Math.clz32(n);
 const rem=(a,b)=>{while(a&&deg(a)>=deg(b))a^=b<<(deg(a)-deg(b));return a};
 function irreducible(d){
  for(let p=(1<<d)|1;p<(1<<(d+1));p+=2){
   let yes=true;for(let e=1;e<=Math.floor(d/2)&&yes;e++)for(let q=1<<e;q<1<<(e+1);q++)if(rem(p,q)===0){yes=false;break;}
   if(yes)return p;
  }throw Error("no polynomial");
 }
 const fields=[];let fieldCases=0;
 for(const [d,k] of [[4,1],[8,1],[12,1],[8,2],[12,3]]){
  const size=1<<d,q=16**k,p=irreducible(d),M=size-1;
  function mul(a,b){let x=0;while(b){if(b&1)x^=a;b>>=1;a<<=1;if(a&size)a^=p;}return x;}
  function pow(a,n){let x=1;while(n){if(n&1)x=mul(x,a);n>>=1;a=mul(a,a);}return x;}
  const counts=new Map(),normOne=new Set(),fixed=new Set();const normExp=M/(q-1);
  for(let a=1;a<size;a++){
   const z=pow(a,q-1),N=pow(a,normExp);
   ok(pow(a,M)===1&&pow(N,q)===N,"finite field and norm");
   ok(pow(z,normExp)===1,"coboundary norm");
   ok(mul(z,a)===pow(a,q),"Frobenius ratio");
   counts.set(z,(counts.get(z)||0)+1);
   if(N===1)normOne.add(a);
   if(pow(a,q)===a)fixed.add(a);
   fieldCases++;
  }
  ok(fixed.size===q-1&&counts.size===normExp&&normOne.size===normExp,"kernel and image sizes");
  for(const [z,count] of counts)ok(count===q-1&&normOne.has(z),"Hilbert90 exact fibers");
  fields.push({fieldSize:size,hiddenResolution:q,polynomial:"0x"+p.toString(16),fiber:q-1,normOneSize:normExp});
 }
 // Exact integer periodic subgroup tests, not finite quotients of solenoid.
 const BigGcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 let periodicCases=0;
 for(let k=1;k<=14;k++)for(let l=1;l<=14;l++){
  const a=16n**BigInt(k)-1n,b=16n**BigInt(l)-1n;
  ok(BigGcd(a,b)===16n**BigInt(gcd(k,l))-1n,"intersection periodic kernels");
  ok(BigGcd(a,15n)===15n&&BigGcd(a,1n)===1n,"persistent base and binary resolution");periodicCases++;
 }
 // Exhaustive single-rail history collision in a larger finite odd subgroup.
 const m=255*17, q=16,L=x=>mod(15*x,m);let historyCases=0;
 for(let g=0;g<m;g+=13)for(let h=0;h<15;h++){
  let a=g,b=mod(g+h*m/15,m);
  for(let t=0;t<8;t++){ok(L(a)===L(b),"all-clock blind cosets");a=mod(q*a,m);b=mod(q*b,m);historyCases++;}
 }
 // Native BBP odd-denominator source: compatible cyclic exponent coding of
 // the multiplicative torsion group, including integer and phase aliases.
 const abs=x=>x<0n?-x:x,G=(a,b)=>BigGcd(abs(a),abs(b)),F=(n,d=1n)=>{const g=G(n,d);return[n/g,d/g]},
 add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),eq=(a,b)=>a[0]*b[1]===b[0]*a[1],modB=(x,m)=>((x%m)+m)%m;
 let U=F(0n),V=F(1n,16n),P=F(0n),Q=1n;const rows=[];
 for(let n=1;n<=48;n++){
  const t=BigInt(8*n-7),r=[F(4n,t),F(-2n,t+3n),F(-1n,t+4n),F(-1n,t+5n)].reduce(add,F(0n)),b=16n**BigInt(n),old=U;
  U=add(mul(F(16n),U),r);V=add(mul(F(16n),V),r);P=add(P,mul(r,F(1n,b)));
  ok(U[1]%2n===1n&&r[1]%2n===1n,"actual odd torsion");
  Q=Q/G(Q,r[1])*r[1];const code=a=>modB(a[0]*(Q/a[1]),Q);
  ok(Q%U[1]===0n&&Q%old[1]===0n&&code(U)===modB(16n*code(old)+code(r),Q),"Frobenius exponent source recurrence");
  ok(eq(sub(mul(U,F(1n,b)),P),F(0n))&&eq(sub(mul(V,F(1n,b)),P),F(1n,16n)),"root certificate");
  ok(sub(V,U)[1]===1n,"integer alias");
  if([1,4,16,48].includes(n))rows.push({n,conductorBits:Q.toString(2).length});
 }
 return {exactAssertions:checks,braidTriples:triples,braidPairs:pairs,braidRows,integerBraidMatrix:left,coarseCircleImages:images.size,fieldCases,fields,periodicCases,historyCases,sourceRows:rows,notes:"All tests exact integer/bit-polynomial/BigInt arithmetic. Finite odd-order test groups are torsion subgroups/models, not finite continuous quotients of the connected solenoid. No physical braid, native readout, or normality estimate."};
}
console.log(JSON.stringify(probe(),null,2));
