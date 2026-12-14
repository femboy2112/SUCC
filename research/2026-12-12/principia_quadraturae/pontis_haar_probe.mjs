// Exact native history Haar and fixed-species covariance checks.
function checkPontisHaar(){
 const ck=(v,m)=>{if(!v)throw Error(m)},abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ck(b!==0n,"denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const z=Q(0),one=Q(1),add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=a[1]*b[0],sum=x=>x.reduce(add,z),pow=(a,n)=>Q(a[0]**BigInt(n),a[1]**BigInt(n));
 const path=(n,J)=>{let x=BigInt(n);while(x%2n===0n)x/=2n;let r=[];for(let j=0;j<J;j++){r.push(x.toString());x=3n*x+1n;while(x%2n===0n)x/=2n}return r};
 const dot=(a,b)=>sum(a.map((x,i)=>mul(x,b[i]))),norm=a=>dot(a,a);
 const vecsub=(a,b)=>a.map((v,i)=>sub(v,b[i]));
 let profiles=0,cells=0,haar=0,energy=0,collision=0,gram=0,mixture=0,signs=0,pulse=0;
 const rows=[];
 for(let J of [6,12,18])for(let rho of [Q(1,2),Q(3,4),Q(9,10)]){
  let w=Array.from({length:J},(_,j)=>div(mul(sub(one,rho),pow(rho,j)),sub(one,pow(rho,J))));
  ck(eq(sum(w),one),"finite clock normalization");
  for(let n of [1,3,5,7,9,11,15,27,-1,-2]){
   let lab=n>0?path(n,J):Array.from({length:J},(_,j)=>String(n===-1?j:j%3));
   let keys=[...new Set(lab)],F=lab.map(t=>keys.map(k=>Q(t===k?1:0)));
   const mean=ids=>{let p=sum(ids.map(j=>w[j]));return {p,v:keys.map((_,k)=>div(sum(ids.map(j=>mul(w[j],F[j][k]))),p))}};
   let all=Array.from({length:J},(_,j)=>j),b=mean(all),q=F.map(v=>vecsub(v,b.v)),D=sub(one,norm(b.v));
   ck(eq(sum(q.map((x,j)=>mul(w[j],norm(x)))),D),"initial momentum energy");
   let prior=norm(b.v),total=z;
   for(let L of [1,2,6,12,36]){
    let parts=Array.from({length:Math.min(L,J)},(_,r)=>all.filter(j=>j%L===r)),mm=parts.map(mean);
    let visible=sum(mm.map(x=>mul(x.p,norm(x.v))));
    let unresolved=sum(parts.map((ids,r)=>sum(ids.map(j=>mul(w[j],norm(vecsub(F[j],mm[r].v)))))));
    let pairs=z;
    for(let r=0;r<parts.length;r++){for(let i of parts[r])for(let j of parts[r])if(lab[i]!==lab[j])pairs=add(pairs,div(mul(w[i],w[j]),mm[r].p));cells++}
    ck(eq(unresolved,sub(one,visible))&&eq(pairs,unresolved),"actual same-history collision");collision++;
    ck(le(prior,visible),"nested Haar energy");total=add(total,sub(visible,prior));prior=visible;haar++;
   }
   ck(eq(total,D)&&eq(prior,one),"complete Haar budget");energy++;
   let r=keys.length;for(let i=0;i<J;i++)for(let j=0;j<J;j++){
    let cov=dot(q[i],q[j]),avg=z;
    for(let a=0;a<r;a++)for(let s of [-1,1]){avg=add(avg,mul(Q(1,2*r),mul(Q(r*s*s),mul(q[i][a],q[j][a]))));mixture++}
    ck(eq(cov,avg),"fixed-species covariance mixture");gram++;
   }
   if(n===-1){
    ck(eq(D,sub(one,sum(w.map(sq)))),"distinct-label exact unresolved energy");
    let bound=mul(Q(4),sum(w.map(sq)));
    let ids=all.slice().sort((a,b)=>{for(let L of [2,6,12,36]){let d=a%L-b%L;if(d)return d}return a-b});
    for(let lo=0;lo<J;lo++)for(let hi=lo;hi<J;hi++){
      let v=keys.map((_,k)=>sum(ids.slice(lo,hi+1).map(i=>mul(w[i],q[i][k]))));
      ck(le(norm(v),bound),"distinct-label primitive bound");pulse++
    }
    if(J===18)rows.push({rho:rho.join("/"),J,finiteEnergyTwice:D.join("/"),clockPurity:sum(w.map(sq)).join("/")});
   }
   profiles++;
  }
 }
 for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++){
  let u=Q(a,3),v=Q(b,5);
  ck(eq(sub(sq(add(u,v)),sq(sub(u,v))),mul(Q(4),mul(u,v))),"bilinear stress polarization");signs++;
  ck(eq(sub(mul(add(u,v),add(u,v)),sq(u)),add(mul(Q(2),mul(u,v)),sq(v))),"coherent shift covariance");
 }
 return {profiles,cells,haar,energy,collision,gram,mixture,signs,pulse,rows,scope:"Exact finite normalized clocks and real covariance. Positive seeds use the actual accelerated odd 3x+1 map; negative fixture labels denote synthetic distinct and period-three histories, not negative Collatz or actual escapes. Mixture is an exact finite label/sign quadrature, not a simulation of HHI or quantum gravity."}
}
console.log(JSON.stringify(checkPontisHaar(),null,2));
