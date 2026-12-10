"use strict";
function localRailProbe(){
 const ck=(x,m)=>{if(!x)throw Error(m)};
 const N=8,edges=[];for(let d=2;d<=N;d++)for(let j=1;j*d<=N;j++)edges.push([j/N,j*d/N]);
 const smooth=t=>t<=0?0:t>=1?1:t*t*(3-2*t);
 const profiles=[{name:"linear",f:x=>x},{name:"offset",f:x=>1+x*x},{name:"cosine",f:x=>Math.cos(Math.PI*x)}];
 function K(s,l,a,b){let z=s*l;return z===0?(a-b)**2:.5*z*(Math.tanh(z/2)*(a+b)**2+(a-b)**2/Math.tanh(z/2))}
 function calc(s,delta,M,profile){
  const dx=1/M,f=Float64Array.from({length:M+1},(_,i)=>profile.f(i*dx));let total=0,ref=0,pen=0,trace=0,eqerr=0,minCoeff=Infinity;
  for(let [a,b] of edges){
   let l=b-a,T=l/(N*Math.log(N)),W=x=>x>=a&&x<=b?1:delta*delta+(1-delta*delta)*smooth(1-(x<a?a-x:x-b)/delta);
   const wi=Float64Array.from({length:M+1},(_,i)=>T*W(i*dx)),we=Float64Array.from({length:M},(_,i)=>T*W((i+.5)*dx));
   const bump=x=>{let u=(x-a)/delta,v=(b-x)/delta;const B=y=>y>0&&y<1?30*y*y*(1-y)*(1-y):0;return B(u)+B(v)};
   let ww=Float64Array.from({length:M+1},(_,i)=>bump(i*dx));let tot=ww.reduce((a,b)=>a+b,0)*dx;ck(tot>0,"pin");
   // Two bumps of integral one; normalize their combined quadrature to two.
   ww=ww.map(x=>2*x/(tot*delta));let diag=new Float64Array(M+1),rhs=new Float64Array(M+1),off=new Float64Array(M);
   for(let i=0;i<=M;i++){let mass=dx*(i===0||i===M?.5:1);diag[i]=mass*(s*s*wi[i]+ww[i])+(i?we[i-1]/dx:0)+(i<M?we[i]/dx:0);rhs[i]=mass*ww[i]*f[i];if(i<M)off[i]=-we[i]/dx;minCoeff=Math.min(minCoeff,wi[i])}
   let c=diag.slice(),q=rhs.slice();for(let i=1;i<=M;i++){let k=off[i-1]/c[i-1];c[i]-=k*off[i-1];q[i]-=k*q[i-1]}
   let u=new Float64Array(M+1);u[M]=q[M]/c[M];for(let i=M-1;i>=0;i--)u[i]=(q[i]-off[i]*u[i+1])/c[i];
   for(let i=0;i<=M;i++){let mass=dx*(i===0||i===M?.5:1),d=u[i]-f[i];total+=mass*(s*s*wi[i]*u[i]**2+ww[i]*d*d);pen+=mass*ww[i]*d*d;
    if(i<M)total+=we[i]*(u[i+1]-u[i])**2/dx;
    let residual=diag[i]*u[i]+(i?off[i-1]*u[i-1]:0)+(i<M?off[i]*u[i+1]:0)-rhs[i];eqerr=Math.max(eqerr,Math.abs(residual));
   }
   trace=Math.max(trace,Math.abs(u[Math.round(a*M)]-profile.f(a)),Math.abs(u[Math.round(b*M)]-profile.f(b)));ref+=T/l*K(s,l,profile.f(a),profile.f(b));
  }
  ck(Number.isFinite(total)&&eqerr<1e-7&&minCoeff>0,"positive solve");return {N,s,delta,M,profile:profile.name,value:total,graphReference:ref,error:Math.abs(total-ref),pinEnergy:pen,traceError:trace,linearResidual:eqerr,minKinetic:minCoeff};
 }
 let rows=[];for(let delta of [1/32,1/64,1/128,1/256])for(let s of [.5,2,8])for(let profile of profiles)rows.push(calc(s,delta,Math.round(32/delta),profile));
 let improved=0;for(let s of [.5,2,8])for(let p of profiles){let a=rows.filter(r=>r.s===s&&r.profile===p.name);if(a.at(-1).error<a[0].error)improved++}ck(improved===9,"convergence diagnostic");
 // Independent exact rational junction and positivity identities using scaled integer local data.
 let ward=0,dec=0;
 for(let a=1;a<=12;a++)for(let b=-5;b<=5;b++)for(let c=-5;c<=5;c++){
  // At a point pin potential lambda (u-f)^2/2, derivatives exchange; Y derivative is retained.
  let lambda=a*a+1,delta=b-c,df=-lambda*delta,du=lambda*delta;ck(df+du===0&&df*b+du*c===-lambda*delta*delta,"pin reciprocity");ward++;
  let e=a*(b*b+c*c),flux=2*a*b*c;ck(e>=Math.abs(flux),"positive kinetic cone");dec++;
 }
 return {scope:"floating fixed-native-optical-chart regularized local-field boundary minimizers (discrete tridiagonal), analytic metric-rail comparator; elementary exact pin/flux algebra, not nonlinear GR PDE",rows,improved,ward,dec};
}
console.log(JSON.stringify(localRailProbe(),null,2));
