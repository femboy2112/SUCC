"use strict";
function probe(){
 let exact=0,numerical=0,maxError=0;
 const check=(v,m)=>{if(!v)throw Error(m);exact++};
 const num=(v,m)=>{if(!v)throw Error(m);numerical++};
 const near=(a,b,t,m)=>{let e=Math.abs(a-b);if(!(e<=t))throw Error(m+": "+e);maxError=Math.max(maxError,e);numerical++};
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a<0n?-a:a};
 const F=(a,b)=>{let d=gcd(a,b);return[a/d,b/d]};
 const plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const eq=(a,b)=>a[0]*b[1]===a[1]*b[0];
 const mom=(cut,amp,k)=>F(amp[0]*cut**BigInt(k+1),amp[1]*BigInt(k+1));
 const intMon=(k)=>k%2===0?F(2n,BigInt(k+1)):[0n,1n];
 function intPoly(poly,shift=0){return poly.reduce((a,c,k)=>plus(a,F(c*intMon(k+shift)[0],intMon(k+shift)[1])),[0n,1n])}
 const graph=[];
 for(let a=1n;a<=12n;a++)for(let b=1n;b<=15n;b++)for(let w=0n;w<=9n;w++){
  let s=a+b+w,R=(2n*a-s)**2n,T=4n*a*b,L=4n*a*w;
  check(R+T+L===s*s,"scattering energy");
  check(T*(a+w)<=a*s*s,"fixed lateral load optimality");
  check(a*s*s-T*(a+w)===a*(b-a-w)**2n,"optimality square");
  if(T===s*s)check(w===0n&&a===b,"pure path necessity");
  let bstar=a+w,ss=a+bstar+w;
  check(4n*a*bstar*(a+w)===a*ss*ss,"attainment");
  const t=[a,b,w],M=t.map((_,i)=>t.map((v,j)=>2n*v-(i===j?s:0n)));
  for(let i=0;i<3;i++)for(let j=0;j<3;j++)
   check(t.reduce((sum,tk,k)=>sum+tk*M[k][i]*M[k][j],0n)===(i===j?s*s*t[i]:0n),"weighted scattering orthogonality");
 }
 for(let w of [0,0.25,1,2,4]){let a=1,b=a+w,s=a+b+w;graph.push({lateral:w,receiver:b,eta:4*a*b/s**2,reflection:(2*a/s-1)**2,leak:4*a*w/s**2})}
 const energy1=mom(1n,[1n,1n],3),energy2=mom(2n,[1n,16n],3),number1=mom(1n,[1n,1n],2),number2=mom(2n,[1n,16n],2);
 check(eq(energy1,energy2),"equal radiation energy");check(!eq(number1,number2),"different particle number");
 const P=[3n,0n,-30n,0n,35n],P2=Array(9).fill(0n);
 for(let i=0;i<P.length;i++)for(let j=0;j<P.length;j++)P2[i+j]+=P[i]*P[j];
 for(let k=0;k<=2;k++)check(eq(intPoly(P,k),[0n,1n]),"P4 orthogonality");
 const norm=intPoly(P2);check(eq(F(norm[0],64n*norm[1]),[2n,9n]),"P4 norm");
 function simpson(f,L,N){let h=L/N,s=f(0)+f(L);for(let i=1;i<N;i++)s+=(i%2?4:2)*f(i*h);return s*h/3}
 near(simpson(x=>x**3,1,128),simpson(x=>x**3/16,2,128),1e-14,"equal radiation energy");
 near(simpson(x=>x**2,1,128),1/3,1e-14,"number1");near(simpson(x=>x**2/16,2,128),1/6,1e-14,"number2");
 let t=.6,N=64,p=Array.from({length:N},(_,n)=>(1-t)*t**n/(1-t**N));
 let avg=p.reduce((s,x,n)=>s+n*x,0),cov=p.reduce((s,x,n)=>s+x*n*n,0)-avg**2;
 near(p.reduce((a,b)=>a+b,0),1,1e-14,"thermal sum");near(avg,t/(1-t),1e-11,"thermal mean");near(cov,t/(1-t)**2,1e-10,"paired variance");
 function solve(n,epsA,epsB,beta=1){
  let h=1/n,side=n+1,idx=(i,j)=>i*side+j;
  let chi=new Float64Array(side**2),q=new Float64Array(side**2),s=new Float64Array(side**2),r=new Float64Array(side**2);
  const a=epsA/Math.sqrt(2),b=epsB/Math.sqrt(2);
  function geom(u,v){let A=Math.cos(a*u)**2+Math.cos(b*v)**2-1;if(A<=0)throw Error("r² nonpositive");let R=Math.sqrt(A),Au=-a*Math.sin(2*a*u),Av=-b*Math.sin(2*b*v);return [R,Au/(2*R),Av/(2*R)]}
  for(let i=0;i<=n;i++)for(let j=0;j<=n;j++)r[idx(i,j)]=geom(i*h,j*h)[0];
  for(let i=0;i<=n;i++){q[idx(i,0)]=epsA*i*h;q[idx(0,i)]=epsB*i*h}
  let residual=0,iterMax=0;
  for(let i=1;i<=n;i++)for(let j=1;j<=n;j++){
   let k=idx(i,j),k0=idx(i-1,j-1),ku=idx(i,j-1),kv=idx(i-1,j);
   let [R,Ru,Rv]=geom((i-.5)*h,(j-.5)*h);
   let c=chi[ku]+chi[kv]-chi[k0],z=q[ku]+q[kv]-q[k0],cc=c,zz=z;
   function deriv(A,x){return [(A[k0]+A[ku]+A[kv]+x)/4,(A[ku]+x-A[k0]-A[kv])/(2*h),(A[kv]+x-A[k0]-A[ku])/(2*h)]}
   for(let it=0;it<60;it++){let [C,Cu,Cv]=deriv(chi,cc),[,Qu,Qv]=deriv(q,zz),f=Math.exp(2*beta*C);
    let c1=c+h*h*(beta*f*Qu*Qv-(Ru*Cv+Rv*Cu)/R),z1=z+h*h*(-beta*(Cu*Qv+Cv*Qu)-(Ru*Qv+Rv*Qu)/R);
    let err=Math.max(Math.abs(c1-cc),Math.abs(z1-zz));cc=c1;zz=z1;
    if(err<1e-14){iterMax=Math.max(iterMax,it+1);break}if(it===59)throw Error("cell solve");
   }
   chi[k]=cc;q[k]=zz;let [C,Cu,Cv]=deriv(chi,cc),[,Qu,Qv]=deriv(q,zz);s[k]=s[ku]+s[kv]-s[k0]+h*h*(Ru*Rv/R**2-.5*(Cu*Cv+Math.exp(2*beta*C)*Qu*Qv));
  }
  for(let i=1;i<n;i++)for(let j=1;j<n;j++){
   let k=idx(i,j),f=Math.exp(2*beta*chi[k]);
   for(let d of [side,1]){
    let D=A=>(A[k+d]-A[k-d])/(2*h),DD=A=>(A[k+d]-2*A[k]+A[k-d])/(h*h);
    let E=DD(r)-2*D(s)*D(r)+r[k]/2*(D(chi)**2+f*D(q)**2);
    residual=Math.max(residual,Math.abs(E))
   }
  }
  return {n,epsA,epsB,beta,chi:chi[idx(n,n)],q:q[idx(n,n)],logOmega:s[idx(n,n)],r:r[idx(n,n)],constraintMax:residual,iterMax};
 }
 let refinement=[16,32,64,128].map(n=>solve(n,.2,.2));for(let i=1;i<refinement.length;i++){num(refinement[i].constraintMax<refinement[i-1].constraintMax,"constraint refinement");num(refinement[i-1].constraintMax/refinement[i].constraintMax>3.5,"second order control")}
 let small=[.2,.1,.05,.025].map(e=>solve(64,e,e));for(let x of small)x.activationRatio=x.chi/(x.epsA*x.epsB);
 for(let i=1;i<small.length;i++)num(Math.abs(small[i].activationRatio-1)<Math.abs(small[i-1].activationRatio-1),"perturbative scaling");
 let left=solve(64,.2,0),right=solve(64,0,.2),uncoupled=solve(64,.2,.2,0),reverse=solve(64,.2,-.2);
 near(left.chi,0,1e-13,"single left null control");near(right.chi,0,1e-13,"single right null control");near(uncoupled.chi,0,1e-13,"beta zero");num(reverse.chi<0,"signed collision control");num(Math.abs(reverse.chi/(-.04)-1)<.01,"opposite-signed weak interaction");
 return {exactAssertions:exact,numericalAssertions:numerical,maxNumericalComparisonError:maxError,graph,thermal:{mean:avg,pairedCovariance:cov},radiation:{energy1:energy1.join("/"),energy2:energy2.join("/"),number1:number1.join("/"),number2:number2.join("/"),angularMean:"epsilon/9"},refinement,small,controls:{left,right,uncoupled,reverse},scope:"Exact BigInt graph identities and polynomial/moment checks; finite quadrature, truncated squeezed model and characteristic midpoint numerical consistency. Not rigorous PDE error bounds or source cancellation."}
}
console.log(JSON.stringify(probe(), null, 2));
