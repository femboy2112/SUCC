// Exact conditional arithmetic energy and free characteristic/linear focusing controls.
function thermalFluxProbe(){
 const ck=(v,m)=>{if(!v)throw Error(m)},abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ck(b!==0n,"zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const z=Q(0),o=Q(1),a=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),n=x=>[-x[0],x[1]],s=(x,y)=>a(x,n(y)),p=(x,y)=>Q(x[0]*y[0],x[1]*y[1]),d=(x,y)=>Q(x[0]*y[1],x[1]*y[0]),sq=x=>p(x,x),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],le=(x,y)=>x[0]*y[1]<=y[0]*x[1],sum=x=>x.reduce(a,z),max=(x,y)=>le(x,y)?y:x;
 function path(x,J){x=BigInt(x);while(!(x&1n))x/=2n;let r=[];for(let j=0;j<J;j++){r.push(String(x));x=3n*x+1n;while(!(x&1n))x/=2n}return r}
 const key=(j,rad)=>rad.map(b=>{let t=j%b;j=Math.floor(j/b);return t});
 let profiles=0,weighted=0,cells=0,coarse=0,freeFlux=0,cut=0,weak=0,actualSteps=0;
 for(let J of [8,15,25,48])for(let rho of [Q(1,2),Q(3,4),Q(9,10)]){
  let w=[],v=o;for(let j=0;j<J;j++){w.push(v);v=p(v,rho)}let tot=sum(w);w=w.map(x=>d(x,tot));
  const rad=[2,3,2,2,2,2],order=Array.from({length:J},(_,j)=>j).sort((x,y)=>{let a=key(x,rad),b=key(y,rad);for(let i=0;i<rad.length;i++)if(a[i]!==b[i])return a[i]-b[i];return 0});
  let bounds=Array(J),start=z;for(let j of order){bounds[j]=[start,a(start,w[j])];start=bounds[j][1]}ck(eq(start,o),"full chart");
  const sources=Array.from({length:16},(_,i)=>path(i+1,J)),weights=sources.map((_,i)=>Q(1,(2*i+1)**2)),W=sum(weights);actualSteps+=16*J;
  for(let distinct of [false,true]){
   let paths=distinct?[Array.from({length:J},(_,j)=>String(j))]:sources,sw=distinct?[o]:weights.map(x=>d(x,W));
   for(let L of [1,2,6,12,24,48]){
    let norm=Array(J).fill(z),D=z,largest=z;
    for(let r=0;r<Math.min(J,L);r++){
     let ids=[];for(let j=r;j<J;j+=L)ids.push(j);let mass=sum(ids.map(j=>w[j]));largest=max(largest,mass);let cell=z;
     for(let k=0;k<paths.length;k++){
      let counts=new Map();for(let j of ids)counts.set(paths[k][j],a(counts.get(paths[k][j])||z,w[j]));
      let purity=d(sum([...counts.values()].map(sq)),sq(mass));cell=a(cell,p(sw[k],p(mass,s(o,purity))));
      for(let j of ids){
       let m=d(counts.get(paths[k][j]),mass),e=s(a(o,purity),p(Q(2),m));
       ck(le(z,e)&&le(e,Q(4)),"pointwise residual norm");norm[j]=a(norm[j],p(sw[k],e));weighted++;
      }
     }
     ck(eq(cell,sum(ids.map(j=>p(w[j],norm[j])))),"conditional Haar energy");D=a(D,cell);
     if(distinct){
      const expected=s(o,d(sum(ids.map(j=>sq(w[j]))),sq(mass)));
      ck(eq(cell,p(mass,expected)),"distinct clock collision");coarse++;
      // Weak weighted average over the whole contiguous parent cell.
      let center=p(Q(1,2),a(bounds[ids[0]][0],bounds[ids[ids.length-1]][1]));
      // Children are contiguous in the declared order; compute first-moment bound directly.
      let mm=sum(ids.map(j=>p(norm[j],p(Q(1,2),s(sq(bounds[j][1]),sq(bounds[j][0]))))));
      let diff=s(mm,p(center,cell));ck(le(Q(abs(diff[0]),diff[1]),p(mass,mass)),"Lipschitz weighted residual bound");weak++;
     }
     cells++;
    }
    ck(eq(D,sum(norm.map((v,j)=>p(v,w[j])))),"total Haar norm");
    // Free-wave exact transport on X in [0,1], q(0,X)=0 outside, with q^2=norm.
    // Initial right boost weight X; right future horizon derivative is q(V)/2.
    let heat=z,initial=z;
    for(let j of order){
     let [l,r]=bounds[j];let moment=p(Q(1,2),s(sq(r),sq(l)));
     initial=a(initial,p(Q(1,2),p(norm[j],moment)));
     heat=a(heat,p(Q(1,4),p(norm[j],moment)));
     freeFlux++;
    }
    ck(eq(initial,p(Q(2),heat)),"half flux in zero displacement free control");
    // Terminal-zero linear focusing with piecewise constant forcing B.
    let theta=z,area=z;
    for(let j of order.slice().reverse()){
     let [l,r]=bounds[j],dx=s(r,l);area=s(area,a(p(theta,dx),p(Q(1,2),p(norm[j],sq(dx)))));theta=a(theta,p(norm[j],dx));cut++;
    }
    ck(eq(n(area),p(Q(4),heat)),"area affine moment");
    profiles++;
   }
  }
 }
 // Explicit weighted orthogonality failure: h1=+1 on first half, -1 on second,
 // h2=+1 on first quarter, -1 on second quarter, 0 elsewhere.
 const unweighted=s(Q(1,4),Q(1,4));
 const weightedCross=s(Q(1,32),Q(3,32));
 ck(eq(unweighted,z)&&eq(weightedCross,Q(-1,16)),"distinct energy measures");
 return {profiles,actualSteps,weightedResidualComparisons:weighted,coarseCells:cells,distinctCollisionChecks:coarse,freeWaveCells:freeFlux,linearFocusingCells:cut,weakWeightedBounds:weak,weightedCross:weightedCross.join("/"),scope:"Finite conditional source weights and geometric clocks, actual positive Collatz prefixes plus explicit synthetic distinct labels. Flat free wave and linear focusing controls are not numerical PONTIS evolution; curved theorem proved separately."};
}
console.log(JSON.stringify(thermalFluxProbe(),null,2));
