"use strict";
function railProbe(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const rows=[],profiles=[{name:"linear",f:x=>x},{name:"cosine",f:x=>Math.cos(Math.PI*x)},{name:"offset",f:x=>3+x},{name:"quadratic",f:x=>x*x}];
 // Stable DtN form using sum/difference channels: z coth(z/2) and z tanh(z/2).
 function kernel(s,l,a,b){let z=s*l;if(z===0)return (a-b)**2;return .5*z*(Math.tanh(z/2)*(a+b)**2+(a-b)**2/Math.tanh(z/2))}
 const simpson=(f,N=16384)=>{let v=f(0)+f(1);for(let i=1;i<N;i++)v+=(i%2?4:2)*f(i/N);return v/(3*N)};
 let inequality=0;
 for(let N of [64,256,1024,4096,16384,65536]){
   const fs=profiles.map(p=>Float64Array.from({length:N+1},(_,i)=>p.f(i/N)));
   let ss=[0,.5,2,8],acc=profiles.map(()=>ss.map(()=>0));
   for(let d=2;d<=N;d++)for(let j=1;j*d<=N;j++){let m=d*j,l=(m-j)/N;
    for(let p=0;p<fs.length;p++){let a=fs[p][j],b=fs[p][m],E0=(a-b)**2;
     for(let z=0;z<ss.length;z++){let s=ss[z],v=kernel(s,l,a,b);acc[p][z]+=v;
      // Independent affine upper bound for exact string minimizer.
      ck(v+1e-10>=E0&&v<=E0+s*s*l*l*(a*a+b*b+a*b)/3+1e-10,"affine sandwich");inequality++;
     }
    }
   }
   for(let p=0;p<fs.length;p++)for(let z=0;z<ss.length;z++){
    let s=ss[z],ref=simpson(x=>kernel(s,x,profiles[p].f(0),profiles[p].f(x))),val=acc[p][z]/(N*Math.log(N));
    rows.push({N,profile:profiles[p].name,s,value:val,reference:ref,absError:Math.abs(val-ref)});
   }
 }
 // Independent small finite string elliptic solve with endpoint data, via tridiagonal FEM/lumped mass.
 let solve=[],maxMinError=0;
 for(let s of [.5,2,8])for(let l of [.125,.5,1])for(let [a,b] of [[0,1],[1,1],[-1,2]]){
  const N=1024,dx=l/N,off=-1/dx,diag=2/dx+s*s*dx,aa=new Float64Array(N-1),rhs=new Float64Array(N-1);
  rhs[0]=a/dx;rhs[N-2]+=b/dx;aa[0]=diag;for(let i=1;i<N-1;i++){let k=off/aa[i-1];aa[i]=diag-k*off;rhs[i]-=k*rhs[i-1]}
  let f=new Float64Array(N+1);f[0]=a;f[N]=b;f[N-1]=rhs[N-2]/aa[N-2];for(let i=N-2;i>=1;i--)f[i]=(rhs[i-1]-off*f[i+1])/aa[i-1];
  let E=0;for(let i=0;i<N;i++)E+=l*((f[i+1]-f[i])**2/dx+s*s*dx*(f[i]*f[i]+f[i+1]*f[i+1])/2);
  let exact=kernel(s,l,a,b),err=Math.abs(E-exact);maxMinError=Math.max(maxMinError,err);ck(err<.001,"string solve");solve.push({s,l,a,b,E,exact,err});
 }
 // Actual delayed wave scattering on arithmetic metric graph; incoming amplitudes are characteristic velocities.
 function scattering(N){
  const edges=[],adj=Array.from({length:N+1},()=>[]);
  function add(i,j,k,T,type){let e={i,j,k,T,type,ab:new Float64Array(k),ba:new Float64Array(k),head:0};edges.push(e);adj[i].push([e,0]);adj[j].push([e,1]);}
  for(let i=1;i<N;i++)add(i,i+1,1,1,"SUCC");
  for(let d=2;d<=N;d++)for(let j=1;j*d<=N;j++){let m=j*d;add(j,m,m-j,(m-j)/N/(N*Math.log(N)),"FUCC")}
  // Launch one characteristic packet at node 1 at t=0 with energy one.
  // We inject it into outgoing trunk and cables with a single externally prepared outgoing port vector.
  let seed=edges[0];seed.ab[0]=1;
  let E=()=>edges.reduce((z,e)=>z+e.T*(e.ab.reduce((s,v)=>s+v*v,0)+e.ba.reduce((s,v)=>s+v*v,0)),0);
  let maxDrift=0,maxLocal=0,early=0,arrival=Array(N+1).fill(null);arrival[1]=0;let far=0,delayed=0;
  for(let tick=1;tick<=4*N;tick++){
   let outputs=edges.map(()=>[0,0]);
   // Read all arriving bins BEFORE overwriting; node scattering outgoing in both directions.
   for(let v=1;v<=N;v++){
    let incoming=adj[v].map(([e,side])=>side===0?e.ba[e.head]:e.ab[e.head]);
    let A=0,W=0,ein=0;for(let i=0;i<incoming.length;i++){let T=adj[v][i][0].T;A+=T*incoming[i];W+=T;ein+=T*incoming[i]**2}
    if(ein>1e-26&&arrival[v]===null)arrival[v]=tick;
    if(tick<v-1&&ein>1e-26)early++;
    let eout=0;for(let i=0;i<incoming.length;i++){let [e,side]=adj[v][i],out=2*A/W-incoming[i];outputs[edges.indexOf(e)][side]=out;eout+=e.T*out*out}
    maxLocal=Math.max(maxLocal,Math.abs(ein-eout));if(v===N&&tick===N-1)far=ein;
   }
   for(let i=0;i<edges.length;i++){let e=edges[i];e.ab[e.head]=outputs[i][0];e.ba[e.head]=outputs[i][1];e.head=(e.head+1)%e.k}
   maxDrift=Math.max(maxDrift,Math.abs(E()-1));
  }
  ck(early===0&&maxDrift<1e-10&&far>0,"finite speed and energy");
  // Instantaneous static model: the original vertex 1 is incident to far vertex via V_N^*,
  // so a unit graph Euler step can populate the far vertex at the first tick.
  let direct=edges.filter(e=>e.i===1&&e.j===N&&e.type==="FUCC").length;
  ck(direct===1&&arrival[N]===N-1,"delayed edge");
  return {N,edges:edges.length,maxDrift,maxLocal,early,farArrival:arrival[N],farEnergyAtArrival:far,instantaneousMutationEdge:direct};
 }
 let waves=[8,16,32,64].map(scattering);
 return {scope:"floating arithmetic fan admittance, independent string discretization, actual finite characteristic delay packets; exact inequalities proved separately",rows,inequality,solve,maxMinError,waves};
}
console.log(JSON.stringify(railProbe(),null,2));
