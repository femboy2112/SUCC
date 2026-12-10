"use strict";
function reciprocalProbe(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const modes=[{k:1,c:.8},{k:2,c:.4}],M=2,F=Math.hypot(...modes.map(m=>m.c)),cf=Math.hypot(...modes.map(m=>m.c/m.k)),G=Math.hypot(...modes.map(m=>m.k*m.c)),T=Math.PI/2;
 const norm=a=>Math.hypot(...a);
 function run(N,C,eta,velocity,steps){
  const d=2*(N+1),off=2*d,dim=off+2+4*modes.length,h=T/steps,theta=Math.PI*C/4;
  const s2=Math.sin(2*theta),c2=Math.cos(2*theta),w=Array.from({length:N},(_,j)=>Math.sqrt((j+1)*(N-j)));
  let y=new Float64Array(dim);y[0]=1;y[off+1]=M*velocity;
  function obs(y){const a=2*N,b=a+1;return s2*(y[a]**2+y[d+a]**2-y[b]**2-y[d+b]**2)+2*c2*(y[a]*y[b]+y[d+a]*y[d+b])}
  function info(y){let I=0,dI=0,E=0,L=0;for(let i=0;i<modes.length;i++){let {k,c}=modes[i],j=off+2+4*i,co=Math.cos(k*y[off]),si=Math.sin(k*y[off]),[q,r,p,s]=y.slice(j,j+4);I+=c*(co*q+si*r);dI+=k*c*(-si*q+co*r);E+=(p*p+s*s+k*k*(q*q+r*r))/2;L+=k*(q*s-r*p)}return {I,dI,E,L}}
  function energy(y){let n=0,v=0;for(let i=0;i<d;i++)n+=y[i]**2+y[d+i]**2;for(let j=0;j<N;j++)for(let a=0;a<2;a++){let p=2*j+a,q=p+2;v-=2*w[j]*(y[p]*y[q]+y[d+p]*y[d+q])}let f=info(y);return {norm:n,total:N*n+v+y[off+1]**2/(2*M)+f.E+eta*obs(y)*f.I+eta*eta*cf*cf/2,momentum:y[off+1]+f.L,E:f.E}}
  function rhs(y){let z=new Float64Array(dim),f=info(y),s=obs(y);
   // Remove NI global phase from the Schrödinger evolution; observables unchanged.
   for(let j=0;j<N;j++)for(let a=0;a<2;a++){let p=2*j+a,q=p+2;z[p]-=w[j]*y[d+q];z[q]-=w[j]*y[d+p];z[d+p]+=w[j]*y[q];z[d+q]+=w[j]*y[p]}
   let a=2*N,b=a+1,K=eta*f.I;
   z[a]+=K*(s2*y[d+a]+c2*y[d+b]);z[b]+=K*(c2*y[d+a]-s2*y[d+b]);
   z[d+a]-=K*(s2*y[a]+c2*y[b]);z[d+b]-=K*(c2*y[a]-s2*y[b]);
   z[off]=y[off+1]/M;z[off+1]=-eta*s*f.dI;
   for(let i=0;i<modes.length;i++){let {k,c}=modes[i],j=off+2+4*i,co=Math.cos(k*y[off]),si=Math.sin(k*y[off]);z[j]=y[j+2];z[j+1]=y[j+3];z[j+2]=-k*k*y[j]-eta*s*c*co;z[j+3]=-k*k*y[j+1]-eta*s*c*si}
   return z;
  }
  function plus(y,k,h){return y.map((v,i)=>v+h*k[i])}
  let init=energy(y),maxEnergyDrift=0,maxMomentumDrift=0,maxNormDrift=0;
  for(let i=0;i<steps;i++){let a=rhs(y),b=rhs(plus(y,a,h/2)),c=rhs(plus(y,b,h/2)),d=rhs(plus(y,c,h));y=y.map((v,j)=>v+h*(a[j]+2*b[j]+2*c[j]+d[j])/6);let e=energy(y);maxEnergyDrift=Math.max(maxEnergyDrift,Math.abs(e.total-init.total));maxMomentumDrift=Math.max(maxMomentumDrift,Math.abs(e.momentum-init.momentum));maxNormDrift=Math.max(maxNormDrift,Math.abs(e.norm-1))}
  // Independent Simpson quadrature of first-order field solution using exact free clock envelope.
  let free=[],K=0,Nq=8192,dt=T/Nq;
  for(let {k,c} of modes){let q=0,r=0,p=0,s=0;
   for(let i=0;i<=Nq;i++){let t=i*dt,a=-s2*Math.sin(t)**(2*N)*c*(i===0||i===Nq?1:i%2?4:2)*dt/3,co=Math.cos(k*velocity*t),si=Math.sin(k*velocity*t);q+=a*co*Math.sin(k*(T-t))/k;r+=a*si*Math.sin(k*(T-t))/k;p+=a*co*Math.cos(k*(T-t));s+=a*si*Math.cos(k*(T-t))}
   free.push(q,r,p,s);K+=(k*k*(q*q+r*r)+p*p+s*s)/2
  }
  let error=[],fieldNorm=[];for(let i=0;i<modes.length;i++){let j=off+2+4*i,k=modes[i].k;for(let a=0;a<4;a++){let w=a<2?k:1;error.push(w*(y[j+a]-eta*free[4*i+a]));fieldNorm.push(w*y[j+a])}}
  let clockFail=0;for(let i=0;i<2*N;i++)clockFail+=y[i]**2+y[d+i]**2;
  let scale=Math.abs(s2)*Math.cosh(Math.abs(eta)*Math.sqrt(2*cf*F)*T);let boundZ=eta*eta*cf*F*T*T/2,boundY=Math.abs(eta)**3*(cf*F*F*T**3/3+G*F*F*T**4/(24*M)),end=energy(y);
  assert(norm(fieldNorm)<=Math.abs(eta)*F*T+1e-8,"energy norm bound");
  assert(norm(error)<=boundY+1e-8,"cubic field error");assert(norm(error)<=scale*boundY+1e-10,"relative cubic field error");assert(clockFail<=scale**2*boundZ**2+1e-12,"relative clock failure");
  assert(clockFail<=boundZ**2+1e-8,"clock failure bound");
  assert(Math.abs(y[off]-velocity*T)<=eta*eta*F*F*T**3/(6*M)+1e-8,"path disturbance");
  assert(maxEnergyDrift<2e-8&&maxMomentumDrift<2e-8&&maxNormDrift<2e-8,"conservation");
  return {N,C,eta,velocity,steps,fieldEnergy:end.E,linearEnergy:eta*eta*K,fieldError:norm(error),fieldErrorBound:boundY,relativeFieldErrorBound:scale*boundY,clockFail,clockFailBound:boundZ**2,relativeClockFailBound:scale**2*boundZ**2,recoil:y[off+1]-M*velocity,maxEnergyDrift,maxMomentumDrift,maxNormDrift}
 }
 const rows=[];
 for(let C of [0,1,-.37])for(let eta of [.2,.1,.05])rows.push(run(6,C,eta,.2,4096));
 for(let eta of [.2,.1])rows.push(run(4,.7,eta,0,4096));
 rows.push(run(32,-0.05313110612787944,.1,.2,8192));rows.push(run(6,1e-6,.2,.2,4096));let row=run(6,-.37,.1,.2,8192);rows.push(row);
 const base=rows.find(x=>x.N===6&&x.C===-.37&&x.eta===.1&&x.velocity===.2&&x.steps===4096);
 assert(Math.abs(row.fieldEnergy-base.fieldEnergy)<1e-9,"step refinement");
 return {scope:"Numerical RK4 finite periodic wave-mode analogue; independent Simpson first variation; not continuum PDE or interval certification",rows,modeCount:2,refinementDifference:Math.abs(row.fieldEnergy-base.fieldEnergy),maxEnergyDrift:Math.max(...rows.map(x=>x.maxEnergyDrift)),maxMomentumDrift:Math.max(...rows.map(x=>x.maxMomentumDrift)),maxNormDrift:Math.max(...rows.map(x=>x.maxNormDrift))};
}
console.log(JSON.stringify(reciprocalProbe(),null,2));
