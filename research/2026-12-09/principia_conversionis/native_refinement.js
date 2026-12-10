"use strict";
function nativeRefinement(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const results=[],bridge=[],gammaSwap=[];
 const simpson=(f,a,b,N=32768)=>{let h=(b-a)/N,s=f(a)+f(b);for(let i=1;i<N;i++)s+=(i%2?4:2)*f(a+i*h);return s*h/3};
 for(let grade of [2,3,5]){
   const h=grade-.5,c=grade*(grade-1),beta=1/(16*c*h*h+3),tmax=1.5;
   const r2=t=>beta*(h+t*t);
   const dl=t=>Math.SQRT2*Math.sqrt((h+t*t)**2-c)/(h+t*t);
   const du=t=>dl(t)/r2(t),dm=t=>dl(t)*r2(t);
   const allU=simpson(s=>{if(s===1)return Math.SQRT2/beta;let t=s/(1-s);return du(t)/(1-s)**2},0,1);
   const lo=Math.PI/(2*beta*h*Math.sqrt(2*h)),hi=Math.PI/(beta*Math.sqrt(2*h));
   ck(allU>=lo&&allU<=hi,"global resistance bounds");
   const M=32768,dt=tmax/M,ut=new Float64Array(M+1),lt=new Float64Array(M+1),mt=new Float64Array(M+1);
   const advance=(f,t)=>dt*(f(t)+4*f(t+dt/2)+f(t+dt))/6;
   for(let i=0;i<M;i++){let t=i*dt;ut[i+1]=ut[i]+advance(du,t);lt[i+1]=lt[i]+advance(dl,t);mt[i+1]=mt[i]+advance(dm,t)}
   const U=ut[M],find=(u,arr)=>{let sign=Math.sign(u);u=Math.abs(u);if(u>=U)return sign*arr[M];let a=0,b=M;while(b-a>1){let m=(a+b)>>1;if(ut[m]<=u)a=m;else b=m}return sign*(arr[a]+(arr[b]-arr[a])*(u-ut[a])/(ut[b]-ut[a]))};
   function findU(t){let s=Math.sign(t),x=Math.abs(t)/dt,j=Math.min(M-1,Math.floor(x));return s*(ut[j]+(x-j)*(ut[j+1]-ut[j]))}
   bridge.push({grade,beta,h,halfU:allU,globalRadialResistance:2*allU/(4*Math.PI),lower:2*lo/(4*Math.PI),upper:2*hi/(4*Math.PI),compactU:U,throatArea:4*Math.PI*beta*h});
   const modes=[{name:"radial",l:0,Y:(t,p)=>1},{name:"l1-z",l:1,Y:(t,p)=>Math.cos(t)},{name:"l1-x",l:1,Y:(t,p)=>Math.sin(t)*Math.cos(p)},{name:"l2-z",l:2,Y:(t,p)=>(3*Math.cos(t)**2-1)/2}];
   for(let profile of ["boundary-slope","Neumann-compatible"]){
    const A=s=>profile==="boundary-slope"?1+.3*s+.2*s*s:1+.2*(1-s*s)**2+.1*(s-s**3/3);
    const Aprime=s=>profile==="boundary-slope"?.3+.4*s:-.8*s*(1-s*s)+.1*(1-s*s);
    const radial=u=>A(u/U),dr=u=>Aprime(u/U)/U;
    const R1=simpson(t=>dr(findU(t))**2*du(t),-tmax,tmax);
    const R2=simpson(t=>radial(findU(t))**2*dl(t),-tmax,tmax);
    const R3=simpson(t=>radial(findU(t))**2*dm(t),-tmax,tmax);
    for(let N of [8,16,32,64,128]){
      let du0=2*U/N,th=Math.PI/N,dp=2*Math.PI/(2*N),a=Array.from({length:N},(_,i)=>radial(-U+(i+.5)*du0)),A=0,B=0,C=0;
      for(let i=0;i<N;i++){let u=-U+i*du0,v=u+du0;B+=a[i]**2*(find(v,lt)-find(u,lt));C+=a[i]**2*(find(v,mt)-find(u,mt));if(i+1<N)A+=(a[i+1]-a[i])**2/du0}
      for(let mode of modes){let y=Array.from({length:N},(_,i)=>Array.from({length:2*N},(_,j)=>mode.Y((i+.5)*th,(j+.5)*dp))),a0=0,eang=0;
       for(let i=0;i<N;i++)for(let j=0;j<2*N;j++){
        a0+=y[i][j]**2*(Math.cos(i*th)-Math.cos((i+1)*th))*dp;
        if(i+1<N)eang+=Math.sin((i+1)*th)*dp/th*(y[i+1][j]-y[i][j])**2;
        eang+=th/(Math.sin((i+.5)*th)*dp)*(y[i][(j+1)%(2*N)]-y[i][j])**2;
       }
       const ang=4*Math.PI/(2*mode.l+1),eExact=ang*(R1+mode.l*(mode.l+1)*R2),mExact=ang*R3,E=A*a0+B*eang,mass=C*a0;
       ck(Number.isFinite(E)&&mass>0,"positive graph");
       results.push({grade,profile,N,mode:mode.name,energy:E,referenceEnergy:eExact,relativeEnergyError:Math.abs(E-eExact)/eExact,mass,referenceMass:mExact,relativeMassError:Math.abs(mass-mExact)/mExact});
      }
    }
   }
 }
 let maxSwapError=0,maxSchurError=0;
 for(let p of [2,3,5,7,11])for(let delta of [.01,.1,1,3])for(let omega of [.25,1,2]){
  let C=Math.pow(1+omega*omega,-delta/2),cf=Math.pow(1+omega*omega,-delta/(2*p));
  let prob=[1,0];for(let i=0;i<p;i++){let a=(1+cf)/2,b=(1-cf)/2;prob=[prob[0]*a+prob[1]*b,prob[0]*b+prob[1]*a]}
  let err=Math.abs(prob[0]-prob[1]-C),scale=Math.pow(1+omega*omega,delta/p)*p/delta,g=scale*cf*cf,e=Math.abs((p/g)**(-1)-1/delta);
  ck(err<1e-12&&e<1e-10,"swap and Schur");maxSwapError=Math.max(maxSwapError,err);maxSchurError=Math.max(maxSchurError,e);gammaSwap.push({p,delta,omega,C,cf,coarse:prob[0]-prob[1],fineConductance:g});
 }
 const orders=[];
 for(let grade of [2,3,5])for(let profile of ["boundary-slope","Neumann-compatible"])for(let mode of ["radial","l1-z","l1-x","l2-z"]){let a=results.filter(x=>x.grade===grade&&x.profile===profile&&x.mode===mode);ck(a.at(-1).relativeEnergyError<a[0].relativeEnergyError,"refinement diagnostic");orders.push({grade,profile,mode,coarse:a[0].relativeEnergyError,fine:a.at(-1).relativeEnergyError,rate:Math.log2(a.at(-2).relativeEnergyError/a.at(-1).relativeEnergyError)})}
 return {scope:"floating numerical native spatial metric and independent mode integrals, not interval/Mosco proof; Gamma bond convolution and graph normalization diagnostics",results,bridge,gammaSwap,maxSwapError,maxSchurError,orders};
}
console.log(JSON.stringify(nativeRefinement(),null,2));
