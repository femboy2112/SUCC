// Exact quantum phase code, clock covariance and original BBP witness.
function pontisPhaseCodeProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)},abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ck(b!==0n,"den");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const z=Q(0),o=Q(1),add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],sum=a=>a.reduce(add,z),sq=x=>mul(x,x);
 const ca=(a,b)=>[a[0]+b[0],a[1]+b[1]],cm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],cc=a=>[a[0],-a[1]],ce=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const phases=[[5n,0n],[3n,4n],[-5n,0n],[0n,-5n],[4n,-3n]];
 let profiles=0,quadratic=0,quartic=0,contrast=0,projection=0;
 for(let d=2;d<=8;d++)for(let seed=0;seed<5;seed++){
  const c=Array.from({length:d},(_,i)=>cm([BigInt(i+1+seed),0n],phases[(i+seed)%5])),a=c.map((_,i)=>[5n*BigInt(i+1+seed),0n]),den=c.reduce((s,x)=>s+cm(cc(x),x)[0],0n);
  const states=v=>v.map((c,i)=>{const n=Array(2*d).fill(0);n[i]=n[d+i]=1;return{n,c}});
  function expect(v,ops){
   const b=states(v);let t=[0n,0n];
   for(let x of b){let n=x.n.slice(),coef=1n;for(let [i,create] of ops.slice().reverse()){if(!create){coef*=BigInt(n[i]);n[i]--}else n[i]++;if(!coef)break}
    if(!coef)continue;for(let y of b)if(n.every((v,i)=>v===y.n[i]))t=ca(t,cm(cc(y.c),cm(x.c,[coef,0n])));
   }return t;
  }
  // Unnormalized polynomial-Fock basis: creation raises, annihilation multiplies by n.
  // All input and output basis kets in the paired one-particle-per-side space have norm one.
  for(let i=0;i<2*d;i++)for(let j=0;j<2*d;j++)for(let u of [false,true])for(let v of [false,true]){
   ck(ce(expect(c,[[i,u],[j,v]]),expect(a,[[i,u],[j,v]])),"all quadratic moments agree");quadratic++;
  }
  for(let i=0;i<d;i++)for(let j=0;j<d;j++){
   ck(ce(expect(c,[[i,true],[j,false],[d+i,true],[d+j,false]]),cm(cc(c[i]),c[j])),"complex pair phase");quartic++;
  }
  // Real symmetric witness on each wing mixing first two modes.
  const M=expect(c,[[0,true],[1,false],[d,true],[d+1,false]]);
  const N=expect(c,[[1,true],[0,false],[d+1,true],[d,false]]);
  ck(ce(ca(M,N),[2n*cm(cc(c[0]),c[1])[0],0n]),"real seam contrast");contrast++;
  profiles++;
 }
 // Exact symplectic projection on a finite Cauchy-data discretization.
 // Real 3/5,4/5 rotations provide compact-mode orthogonal toy bases.
 const inner=(a,b)=>sum(a.map((v,i)=>mul(v,b[i])));
 const sym=(a,b)=>sub(inner(a.slice(0,a.length/2),b.slice(b.length/2)),inner(a.slice(a.length/2),b.slice(0,b.length/2)));
 for(let d=2;d<=12;d++){
  const n=2*d,us=Array.from({length:d},(_,j)=>Array.from({length:n},(_,i)=>i===2*j?Q(3,5):i===2*j+1?Q(4,5):z));
  const modes=us.map(u=>[u.concat(Array(n).fill(z)),Array(n).fill(z).concat(u)]);
  const project=v=>{let a=Array(2*n).fill(z);for(let [q,p] of modes){let x=sym(v,p),y=sym(q,v);a=a.map((w,i)=>add(w,add(mul(x,q[i]),mul(y,p[i]))))}return a};
  for(let seed=0;seed<8;seed++){
   const v=Array.from({length:2*n},(_,i)=>Q((i*i+seed*i)%17-8,3)),p=project(v),w=v.map((u,i)=>sub(u,p[i])),pp=project(p);
   ck(p.every((u,i)=>eq(u,pp[i])),"idempotent projection");for(let [a,b]of modes){ck(eq(sym(w,a),z)&&eq(sym(w,b),z),"symplectic complement");projection++}
  }
 }
 // Source-labelled clock covariance: exact bound by max atomic weight.
 let haar=0,grams=0;
 for(let J of [7,12,21,40])for(let rho of [Q(1,2),Q(3,4),Q(9,10)]){
  let weights=[],v=o;for(let j=0;j<J;j++){weights.push(v);v=mul(v,rho)}let tot=sum(weights);weights=weights.map(x=>div(x,tot));
  for(let L of [1,2,3,5,8,13]){
   let tr=z,tr2=z;
   for(let r=0;r<Math.min(L,J);r++){
    let ids=[];for(let j=r;j<J;j+=L)ids.push(j);const P=sum(ids.map(j=>weights[j]));
    for(let j of ids)for(let k of ids){const g=sub(j===k?weights[j]:z,div(mul(weights[j],weights[k]),P));if(j===k)tr=add(tr,g);tr2=add(tr2,sq(g));grams++}
   }
   ck(le(tr2,mul(weights[0],tr))&&le(z,tr)&&le(tr,o),"classical covariance jitter envelope");haar++;
  }
 }
 // Genuine BBP raw recurrence, no zero-position data.
 const frac=x=>Q((x[0]%x[1]+x[1])%x[1],x[1]);let U=z,tape=[],forcing=[];
 for(let n=1;n<=128;n++){let a=8n*BigInt(n)-7n;let f=sub(sub(sub(Q(4,a),Q(2,a+3n)),Q(1,a+4n)),Q(1,a+5n));U=frac(add(mul(Q(16),U),f));tape.push(U);forcing.push(f)}
 const delta=frac(sub(tape[1],tape[0]));ck(eq(tape[0],Q(2,15))&&eq(delta,forcing[1])&&le(Q(1,10),delta)&&le(delta,Q(1,4)),"actual BBP phase witness");
 const contrastLower=mul(Q(8),sq(delta));
 // Source weights of NEXUUM: exact unnormalized harmonic cost bound.
 let weightCost=0;for(let N of [1,2,8,32,128,512,1024]){
  let lhs=z,rhs=z;for(let n=1;n<=N;n++){lhs=add(lhs,Q(n,(2*n-1)**2));rhs=add(rhs,Q(1,4*n))}
  ck(le(rhs,lhs),"radial rank-weight harmonic lower bound");weightCost++;
 }
 return {profiles,quadratic,quartic,contrast,projection,haar,grams,weightCost,bbpClocks:tape.length,actualBBPDelta:delta.join("/"),actualContrastLower:contrastLower.join("/"),scope:"Exact finite quantum polynomial-Fock algebra, rational symplectic and clock covariance controls; actual raw zero-seeded BBP source. No HHI evaluation, gravitational simulation, or zeta zero positions."};
}
console.log(JSON.stringify(pontisPhaseCodeProbe(),null,2));
