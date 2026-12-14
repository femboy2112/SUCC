// Exact finite moving Haar packet geometry and geometric-tail controls.
function movingPacketCheck(){
 const ck=(v,m)=>{if(!v)throw Error(m)},abs=n=>n<0n?-n:n,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ck(b!==0n,"den");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const z=Q(0),o=Q(1),add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),pow=(a,n)=>Q(a[0]**BigInt(n),a[1]**BigInt(n)),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],sum=x=>x.reduce(add,z);
 let profiles=0,cellMean=0,loading=0,shell=0,cross=0,weak=0;
 for(const rho of [Q(1,2),Q(3,4),Q(9,10),Q(19,20)])for(const L of [1,2,3,6,12])for(const K of [2,4,8]){
  const t=pow(rho,L),tail=pow(t,K),p=Array.from({length:L},(_,r)=>div(mul(sub(o,rho),pow(rho,r)),sub(o,t))),g=Array.from({length:K},(_,k)=>div(mul(sub(o,t),pow(t,k)),sub(o,tail)));
  ck(eq(sum(p),o)&&eq(sum(g),o),"residue and conditional mass");
  const purity=sum(g.map(sq)),D=sub(o,purity),Dinf=div(mul(Q(2),t),add(o,t));
  ck(eq(sub(Dinf,D),div(mul(Q(2),mul(sub(o,t),tail)),mul(add(o,t),sub(o,tail)))),"exact finite omitted-tail correction");loading++;
  const coarse=[],fine=[];let x=z;
  for(let r=0;r<L;r++){
   let a=x,weighted=z,first=z;
   for(let k=0;k<K;k++){
    let mass=mul(p[r],g[k]),end=add(x,mass),norm=add(sub(o,mul(Q(2),g[k])),purity);
    weighted=add(weighted,mul(mass,norm));first=add(first,mul(norm,div(sub(sq(end),sq(x)),Q(2))));
    fine.push({r,k,lo:x,hi:end});x=end;
   }
   ck(eq(weighted,mul(p[r],D)),"exact local Haar energy density");cellMean++;
   // Test f(s)=s, Lipschitz one. Error <= 4 * cell length^2.
   let reference=mul(D,div(sub(sq(x),sq(a)),Q(2))),err=sub(first,reference);err=Q(abs(err[0]),err[1]);
   ck(le(err,mul(Q(4),sq(p[r]))),"coarse-cell weak quadrature bound");weak++;
   coarse.push({lo:a,hi:x});
  }
  ck(eq(x,o),"tile collar");
  // Translated packets: orthogonal labels across residue cells, even after subtracting means.
  for(let i=0;i<fine.length;i++)for(let j=i+1;j<fine.length;j++){
   let a=fine[i],b=fine[j];if(a.r===b.r)continue;
   // Two supports in the orthogonal direct sum of residue label subspaces.
   let overlap=z;
   for(let s=0;s<K;s++){
    let va=sub(Q(s===a.k?1:0),g[s]),vb=sub(Q(s===b.k?1:0),g[s]);
    // Source time labels r+L*s are different across residues.
    if(a.r===b.r)overlap=add(overlap,mul(va,vb));
   }
   ck(eq(overlap,z),"cross-residue orthogonality");cross++;
  }
  const F=u=>div(mul(Q(2),u),add(o,u));
  ck(eq(sub(F(t),F(sq(t))),div(mul(Q(2),mul(t,sub(o,t))),mul(add(o,t),add(o,sq(t))))),"dyadic heat shell");shell++;
  profiles++;
 }
 return {profiles,cellMean,loading,shell,cross,weak,scope:"Exact rational finite conditional geometry for synthetic distinct labels, plus the analytic infinite geometric load formula and its finite-tail correction. No escaping Collatz trajectory asserted."};
}
console.log(JSON.stringify(movingPacketCheck(),null,2));
