// Exact positive non-Euler Dirichlet controls with common artificial conductor 36.
function rectangleCounterProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ck(b!==0n,"division");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const poly=(a,x)=>add(add(Q(1),mul(Q(a),x)),mul(Q(6),mul(x,x)));
 ck(poly(6,Q(-1,6))[0]>0n&&poly(6,Q(-1,3))[0]<0n&&poly(6,Q(-1))[0]>0n,"bad root brackets");
 ck(2n*2n-24n<0n,"good conjugate pair");
 let reciprocal=0,carry=0,normalization=0,nonmultiplicative=0,firstLog=0;
 for(let a of [2,6]){
  const scale=Q(6,7+a);ck(eq(mul(scale,poly(a,Q(1,6))),Q(1)),"same uncompleted pole residue");normalization++;
  const A=n=>1n+(n%6n===0n?BigInt(a):0n)+(n%36n===0n?6n:0n);
  ck(A(2n)*A(3n)!==A(6n),"nonmultiplicative positive coefficients");nonmultiplicative++;
  // Coefficient of x in -d_s log A(6^-s) in units log6 is a.
  const q=[0n];for(let k=1;k<=16;k++)q.push((k===1?BigInt(a):k===2?12n:0n)-BigInt(a)*q[k-1]-(k>=2?6n*q[k-2]:0n));
  ck(q[1]===BigInt(a),"fake composite log weight");firstLog++;
  for(let n=1;n<=360;n++){
   let x=Q(n,17),y=div(Q(1),mul(Q(6),x));
   ck(eq(poly(a,y),div(poly(a,x),mul(Q(6),mul(x,x)))),"reflection multiplier");
   reciprocal++;
   for(let b of [2,3,5]){
    let C=(t)=>t[0]/t[1]-BigInt(b)*(t[0]/(BigInt(b)*t[1]));
    let v=C(x)+BigInt(a)*C(div(x,Q(6)))+6n*C(div(x,Q(36)));
    ck(v>=0n&&v<=BigInt((b-1)*(7+a)),"positive geometric carry of modified source");carry++;
   }
  }
 }
 return {reciprocal,carry,normalization,nonmultiplicative,firstLog};
}
console.log(JSON.stringify(rectangleCounterProbe(),null,2));
