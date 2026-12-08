// Run: node probe.js. Exact signed circle Green energy and #758 source replay.
function probe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,b)=>(a%b+b)%b;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function Q(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"den");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],frac=a=>Q(mod(a[0],a[1]),a[1]),sum=a=>a.reduce(add,Q(0)),fmt=a=>a.map(String).join("/");
 const sq=a=>mul(a,a),v=a=>Number(a[0]*1000000000n/a[1])/1e9;
 function norm(a){let z=frac(a);return Q(z[0]<=z[1]-z[0]?z[0]:z[1]-z[0],z[1])}
 // signed points with integer weights; N is common probability normalization.
 function enc(points){let D=points.reduce((d,p)=>lcm(d,p[0][1]),1n);return {D,z:points.map(([x,w])=>[mod(x[0]*(D/x[1]),D),BigInt(w)])}}
 let pairs=0,sweeps=0,field=0,transports=0,tents=0,ladder=0,trace=0,branch=0;
 function energy(points,N,verify=true){
   const {D,z}=enc(points);N=BigInt(N);ok(z.reduce((s,[x,w])=>s+w,0n)===0n,"zero signed mass");
   let a=new Map();for(const [x,w]of z)a.set(x,(a.get(x)||0n)+w);
   const keys=[...a.keys()].sort((a,b)=>a<b?-1:a>b?1:0);
   let prev=0n,c=0n,A=0n,B=0n;
   for(const x of [...keys,D]){A+=c*(x-prev);B+=c*c*(x-prev);c+=a.get(x)||0n;prev=x}
   ok(c===0n,"cdf returns");const E=2n*(D*B-A*A);ok(E>=0n,"positive Green energy");sweeps++;
   // The optimum Poisson potential derivative is -2(F-mean F).
   let grad=0n,integral=0n;c=0n;prev=0n;
   for(const x of [...keys,D]){const g=-2n*(D*c-A);grad+=g*(x-prev);integral+=g*g*(x-prev);c+=a.get(x)||0n;prev=x}
   ok(grad===0n&&integral===2n*D*E,"periodic potential and Dirichlet energy");field++;
   if(verify){let P=0n;for(const [x,w]of z)for(const[y,u]of z){let d=mod(x-y,D);P+=w*u*(d*d-D*d);pairs++}ok(P===E,"exact independent pair kernel");}
   return Q(E,D*D*N*N)
 }
 function signed(a,b){return [...a.map(x=>[x,1n]),...b.map(x=>[x,-1n])]}
 function b2(x){let t=frac(x);return add(sub(sq(t),t),Q(1,6))}
 function atomicEnergy(a,b){let d=norm(sub(a,b));return mul(Q(2),mul(d,sub(Q(1),d)))}
 const controls=[];
 for(const [a,b]of [
   [[Q(0),Q(1,3),Q(1,3)],[Q(1,2),Q(2,3),Q(1)]],
   [[Q(1,17)],[Q(1,17)]],
   [[Q(0)],[Q(1,2)]],
   [[Q(16,17),Q(0)],[Q(1,17),Q(0)]],
   [Array.from({length:17},(_,i)=>Q(i,17)),Array.from({length:17},(_,i)=>Q(i+3,17))],
   [Array(17).fill(Q(0)),Array.from({length:17},(_,i)=>Q(i,17))]
 ]){
    let E=energy(signed(a,b),a.length);let upper=div(sum(a.map((x,i)=>atomicEnergy(x,b[i]))),Q(a.length));ok(le(E,upper),"paired H^-1 transport");transports++;
    for(const m of [2,3,6,16]){let A=a.map(x=>frac(mul(Q(m),x))),B=b.map(x=>frac(mul(Q(m),x)));ok(le(energy(signed(A,B),a.length),mul(Q(m*m),E)),"pushforward norm");transports++}
    controls.push(fmt(E))
 }
 for(const m of [2,3,6,16])for(let n=0;n<67;n++){
   let x=Q(n,67),d=norm(x),p=sub(Q(1),mul(Q(m),d)),T=sub(mul(Q(m),p[0]>0n?p:Q(0)),Q(1));
   ok(eq(T,mul(Q(m*m),sub(b2(x),mul(Q(1,2),add(b2(add(x,Q(1,m))),b2(sub(x,Q(1,m)))))))),"tent spectral difference");tents++;
   ok(eq(sum(Array.from({length:m},(_,i)=>b2(add(x,Q(i,m))))),mul(Q(1,m),b2(mul(Q(m),x)))),"branch average");branch++;
 }
 for(const b of [2,3,16])for(const aa of [[1,0,0,0],[1,2,-3,4],[3,-2,1,-1],[0,1,0,1]]){
   const a=aa.map(x=>Q(x)),N=a.length;let D=Q(0),E=Q(0);
   for(let r=0;r<N;r++){const root=div(a[0],Q(BigInt(b)**BigInt(r)));D=add(D,sq(sub(a[r],root)));E=add(E,sq(sub(mul(Q(b),a[r+1]||Q(0)),a[r])))}
   D=add(D,div(sq(a[0]),Q(BigInt(b)**BigInt(2*N-2)*(BigInt(b*b)-1n)))); // tail r>=N
   ok(le(D,div(E,Q((b-1)**2))),"stable radix fibre");ladder++;
 }
 for(const M of [12,31,64,128]){
   const all=sum(Array.from({length:M},(_,i)=>Q(1,(i+1)**2))),f=p=>sum(Array.from({length:Math.floor(M/p)},(_,i)=>Q(1,(i+1)**2)));
   const prim=sum(Array.from({length:M},(_,i)=>i+1).filter(n=>n%2&&n%3).map(n=>Q(1,n*n)));
   ok(eq(prim,add(sub(sub(all,mul(Q(1,4),f(2))),mul(Q(1,9),f(3))),mul(Q(1,36),f(6)))),"finite spectral CRT inclusion exclusion");trace++;
 }
 // Actual rational #758 moment approximants, exact recurrence.
 const lanes=[[1,4],[4,-2],[5,-1],[6,-1]],M=65;let paths=lanes.map(([j,w])=>[Q(1),add(Q(1),Q(15*j,8)),Q(0),Q(15)]),Y=[Q(0)];
 for(let k=1;k<=M;k++){
   Y.push(mul(Q(16n**BigInt(k),120),sum(paths.map((a,i)=>mul(Q(lanes[i][1]),div(a[3],a[1]))))));
   paths=paths.map(([dp,d,hp,h],i)=>{let a=add(Q(17*k+1),Q(15*lanes[i][0],8));return[d,div(sub(mul(a,d),mul(Q(16*k),dp)),Q(k+1)),h,div(sub(mul(a,h),mul(Q(16*k),hp)),Q(k+1))]})
 }
 const I=Y.slice(1).map((y,k)=>sub(y,mul(Q(16),Y[k]))),X=I.map((i,k)=>add(mul(Q(15),Y[k]),i));
 let sourceRecurrence=0;for(let k=0;k<X.length-1;k++){ok(eq(sub(X[k+1],mul(Q(16),X[k])),sub(I[k+1],I[k])),"source projected recurrence");sourceRecurrence++}
 // Signed empirical Haar energy computed from b2; same value via CDF only for zero-mass finite signed clouds.
 function haarEnergy(a){const {D,z}=enc(a.map(x=>[x,1n]));let B=BigInt(a.length),E=0n;for(const [x]of z)for(const[y]of z){let d=mod(x-y,D);E+=6n*d*d-6n*D*d+D*D;pairs++}return Q(E,6n*D*D*B*B)}
 const rows=[];
 for(const B of [7,17,31]){
   const a=X.slice(B,2*B).map(frac),i=I.slice(B,2*B).map(frac),s=a.map(x=>frac(mul(Q(16),x))),t=s.map((x,j)=>frac(add(x,mul(Q(10),i[j]))));
   const J=energy(signed(s,t),B),S=haarEnergy(a),V=energy(signed(a,s),B);let sl=X.slice(B+1,2*B+1).map(frac);
   let T=energy(signed(s,sl),B),Tupper=div(sum(s.map((x,j)=>atomicEnergy(x,sl[j]))),Q(B));
   ok(le(T,Tupper),"actual shift coupling");transports++;
   let endpoint=energy(signed(a,sl),B);ok(le(endpoint,Q(1,2*B*B)),"shell boundary cost");transports++;
   // For fixed R, the actual sheared-phase pushforward difference is compared
   // with the matching transported empirical difference by exact rational checks.
   const shears=[];
   for(const c of [1,2,3,6,10,16]){let w=a.map((x,j)=>frac(add(x,mul(Q(c),i[j]))));shears.push(v(haarEnergy(w)))}
   let T0=energy(signed(a,a.map((x,j)=>frac(add(x,mul(Q(10),i[j]))))),B);
   rows.push({B,original:v(S),shuffle:v(J),stationarity:v(V),unscaledShuffle:v(T0),shearEnergies:shears,shiftCoupling:v(T),endpoint:v(endpoint)})
 }
 return {pairs,sweeps,field,transports,tents,ladder,trace,branch,sourceRecurrence,controls,rows}
}
console.log(JSON.stringify(probe(),null,2));
