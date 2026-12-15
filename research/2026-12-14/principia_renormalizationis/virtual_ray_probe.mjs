// Run: node virtual_ray_probe.mjs
function run(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const F=(a,b=1n)=>{if(b<0n){a=-a;b=-b}let d=gcd(a,b);return [a/d,b/d]};
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const sub=(a,b)=>add(a,[-b[0],b[1]]);
 const mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]);
 const div=(a,b)=>F(a[0]*b[1],a[1]*b[0]);
 const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
 const sq=a=>mul(a,a);
 const rec=(a,t)=>div(F(1n),add(a,F(BigInt(t))));
 const diff=(a,b,t)=>sub(rec(b,t),rec(a,t));
 const E=(a,b,N)=>{let z=F(0n);for(let t=0;t<N;t++)z=add(z,sq(diff(a,b,t)));return z};
 const prod=(a,b,N)=>{let z=F(1n);for(let t=0;t<N;t++)z=mul(z,div(add(b,F(BigInt(t))),add(a,F(BigInt(t)))));return z};
 let pairs=[[F(1n,96n),F(5n,537n)],[F(1n),F(2n)],[F(2n,7n),F(1n,3n)],[F(3n,2n),F(3n,2n)],[F(13n,9n),F(7n,2n)]];
 let out={raySplits:0,productSplits:0,coordinateChecks:0,refinementAssociativity:0,atomBounds:0,fixture:[]};
 for(let [a,b] of pairs)for(let L of [2,3,4,6,9,12])for(let N of [1,3,7]){
   let en=F(0n),pr=F(1n),l=F(BigInt(L));
   for(let j=0;j<L;j++){
     let aa=div(add(a,F(BigInt(j))),l),bb=div(add(b,F(BigInt(j))),l);
     en=add(en,div(E(aa,bb,N),sq(l)));pr=mul(pr,prod(aa,bb,N));
     for(let t=0;t<N;t++){ck(eq(diff(a,b,j+L*t),div(diff(aa,bb,t),l)),"coherent amplitude");out.coordinateChecks++}
   }
   ck(eq(en,E(a,b,L*N)),"energy partition");ck(eq(pr,prod(a,b,L*N)),"product partition");out.raySplits++;out.productSplits++;
   for(let m of [2,3])for(let j=0;j<L;j++)for(let k=0;k<m;k++){
     let aa=div(add(div(add(a,F(BigInt(j))),l),F(BigInt(k))),F(BigInt(m)));
     let flat=div(add(a,F(BigInt(j+L*k))),F(BigInt(L*m)));
     ck(eq(aa,flat),"refinement order");out.refinementAssociativity++;
   }
   let aa=div(a,l),bb=div(b,l),part=div(E(aa,bb,N),sq(l)),atom=sq(diff(a,b,0));
   // sum_{k>=1} k^-4 <= 1+integral_1^infty t^-4 = 4/3
   let bound=div(mul(F(4n,3n),sq(sub(a,b))),sq(sq(l)));
   ck(le(atom,part)&&le(part,add(atom,bound)),"atom concentration");out.atomBounds++;
 }
 for(let L of [1,2,4,8,16,32,64]){
   let [a,b]=pairs[0],l=F(BigInt(L)),aa=div(a,l),bb=div(b,l);
   let atom=sq(diff(a,b,0)),bound=div(mul(F(4n,3n),sq(sub(a,b))),sq(sq(l)));
   out.fixture.push({L,normalizedAtom:atom.map(String),hiddenTailBound:bound.map(String),rawFirstCoordinate:mul(sq(l),atom).map(String)});
 }
 return out;
}
console.log(JSON.stringify(run(),null,2));
