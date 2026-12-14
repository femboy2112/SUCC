// Exact rational weighted action, frame covariance, and coherent register cardinality probes.
function actionProbe(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
 function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]}
 const plus=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>Q(-a[0],a[1]),sub=(a,b)=>plus(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sum=a=>a.reduce(plus,Q(0)),prod=a=>a.reduce(mul,Q(1));
 const evalPath=(x,a,c)=>a.reduce((z,v,j)=>plus(mul(v,z),c[j]),x);
 const fromResidual=(x,a,c,e)=>{let p=[x];a.forEach((v,j)=>p.push(plus(plus(mul(v,p[j]),c[j]),e[j])));return p};
 const action=(a,c,w,p)=>div(sum(a.map((v,j)=>mul(w[j],sq(sub(sub(p[j+1],mul(v,p[j])),c[j]))))),Q(2));
 let cases=0,variations=0,stationarity=0,covariance=0,zeroCases=0;
 for(let n=1;n<=6;n++)for(let b=0;b<(1<<n);b++)for(let mode=0;mode<4;mode++){
   let a=Array.from({length:n},(_,j)=>Q((b>>j)&1?3:1,2)),c=Array.from({length:n},(_,j)=>Q((b>>j)&1,2));
   if(mode===2){a=a.map((x,j)=>Q(16));c=c.map((x,j)=>Q(j%3-1,j+2))}
   if(mode===3){a=a.map((x,j)=>Q(j%2?-2:5,j+2));c=c.map((x,j)=>Q(j-2,3))}
   let w=a.map((_,j)=>Q((j+1)*(mode+1),j%2+1)),x=Q(mode-2,3),y=Q(7-mode,5);
   let K=a.map((_,j)=>prod(a.slice(j+1))),G=sum(K.map((v,j)=>div(sq(v),w[j]))),delta=sub(y,evalPath(x,a,c));
   let e=K.map((v,j)=>div(mul(delta,v),mul(w[j],G))),p=fromResidual(x,a,c,e),S=div(sq(delta),mul(Q(2),G));
   ok(eq(p[n],y)&&eq(action(a,c,w,p),S),"minimizer");
   for(let j=1;j<n;j++){
     ok(eq(mul(w[j-1],e[j-1]),mul(a[j],mul(w[j],e[j]))),"adjoint");stationarity++;
     for(let d of [Q(-3,2),Q(1,5),Q(4)]){
       let pp=p.slice();pp[j]=plus(pp[j],d);let actual=sub(action(a,c,w,pp),S),predict=div(mul(sq(d),plus(w[j-1],mul(w[j],sq(a[j])))),Q(2));
       ok(actual[0]>0n&&eq(actual,predict),"strict variation");variations++;
     }
   }
   let scale=Array.from({length:n+1},(_,j)=>Q(j%2?-j-2:j+2,mode+1)),offset=scale.map((_,j)=>Q(j-4,3));
   let aa=a.map((v,j)=>div(mul(scale[j+1],v),scale[j])),cc=c.map((v,j)=>sub(plus(mul(scale[j+1],v),offset[j+1]),mul(aa[j],offset[j]))),ww=w.map((v,j)=>div(v,sq(scale[j+1]))),pp=p.map((v,j)=>plus(mul(scale[j],v),offset[j]));
   ok(eq(action(aa,cc,ww,pp),S),"frame covariance");covariance++;
   ok(eq(action(a,c,w,fromResidual(x,a,c,a.map(()=>Q(0)))),Q(0)),"native zero");zeroCases++;
   cases++;
 }
 // Exact rank / packing structure of coherent arithmetic channel: each tag maps
 // orthogonal labels, and tracing tags leaves coherent blocks, not arbitrary phase data.
 let channelCases=0,labels=0;
 for(let k=1;k<=6;k++)for(let t=0;t<=k;t++)for(let r=0;r<=12;r++){
   let D=3**k,A=3**(k-t),B=2**r,M=A*B,seen=new Set(),seen2=new Set(),fiber=new Map();
   for(let h=0;h<D;h++){
     let z=h%A+":"+(h%B),tag=Math.floor(h/M),key=z+":"+tag;
     ok(!seen.has(key),"isometry");seen.add(key);seen2.add(tag);
     fiber.set(z,(fiber.get(z)||0)+1);labels++;
   }
   ok(seen.size===D&&fiber.size===Math.min(D,M)&&seen2.size===Math.ceil(D/M),"minimal ancilla");
   let rnk=0;for(let count of fiber.values())rnk+=count;ok(rnk===D,"reference normalization");channelCases++;
 }
 return {cases,variations,stationarity,covariance,zeroCases,channelCases,labels};
}
console.log(JSON.stringify(actionProbe(),null,2));
