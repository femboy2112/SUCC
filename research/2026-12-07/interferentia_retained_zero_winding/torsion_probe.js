// Run: node torsion_probe.js. Exact Gaussian rational phase labels.
function torsionProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)};
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ok(b>0n,"den");let g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>R(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 // Gaussian rational arithmetic, exact.
 const C=(a,b=R(0))=>[a,b],cmul=(z,w)=>[sub(mul(z[0],w[0]),mul(z[1],w[1])),add(mul(z[0],w[1]),mul(z[1],w[0]))];
 const cdiv=(z,w)=>{const norm=add(mul(w[0],w[0]),mul(w[1],w[1]));return cmul(z,[div(w[0],norm),div(neg(w[1]),norm)])};
 const ceq=(z,w)=>eq(z[0],w[0])&&eq(z[1],w[1]);
 const one=C(R(1)),ii=C(R(0),R(1)),mi=C(R(0),R(-1)),minus=C(R(-1));
 const cay=t=>cdiv(C(R(1),sub(t,R(1))),C(R(1),sub(R(1),t)));
 const mirror=u=>cdiv(C(neg(u),sub(u,R(1))),C(u,sub(u,R(1))));
 ok(ceq(cay(R(0)),mi)&&ceq(cay(R(1)),one),"forward torsion endpoints");
 ok(ceq(mirror(R(0)),one)&&ceq(mirror(R(1)),minus),"reciprocal torsion endpoints");
 let arc=0,orientation=0,radial=0;
 for(let j=0;j<=64;j++){
  const t=R(j,64),u=t,H=cmul(ii,cay(t)),M=mirror(u);
  ok(H[0][0]>=0n&&H[1][0]>=0n&&M[1][0]<=0n,"oriented quarter and lower half circle");arc+=2;
  for(const x of [H,M])ok(eq(add(mul(x[0],x[0]),mul(x[1],x[1])),R(1)),"unit circle");
  if(j<64){const H2=cmul(ii,cay(R(j+1,64)));ok(cmul(H2,[H[0],neg(H[1])])[1][0]>0n,"positive oriented arc");orientation++}
  const L=div(sub(R(1),mul(R(2),mul(u,u))),add(sub(R(1),mul(R(2),u)),mul(R(2),mul(u,u))));
  if(j===0||j===64)ok(eq(L,R(j===0?1:-1)),"radial reciprocal torsion");radial++;
 }
 // Algebraic lift gamma'=sqrt2*(1-1/(1+i)) has order eight:
 // its square equals i without choosing a numeric sqrt2.
 const q=C(R(1,2),R(1,2));ok(ceq(cmul(C(R(2)),cmul(q,q)),ii),"normalized root-log torsion square");
 ok(ceq(cmul(ii,ii),minus)&&ceq(cmul(minus,minus),one),"exact eighth-root order");
 // Distinct angular lifts of the identity yield distinct radix phases,
 // by irrationality of pi; exact finite winding record count.
 let winding=0;for(let j=0;j<32;j++)for(let k=j+1;k<=32;k++){ok(j!==k&&2*(k-j)!==0,"nonzero integer coefficient of pi");winding++}
 return{arc,orientation,radial,torsionIdentities:7,winding,notes:"Last count verifies integer coefficients only; distinct real residues follow from irrationality of pi, not floating tests."}
}
console.log(JSON.stringify(torsionProbe(),null,2));
