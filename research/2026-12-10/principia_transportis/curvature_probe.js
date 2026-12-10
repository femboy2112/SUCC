"use strict";
function covariantProbe(){
const check=(p,m)=>{if(!p)throw Error(m)};
const N=4,J=8,m=J,kap=1,beta=.01,c=2,h=1.5,q=1,Lam=0,eps=.012,T=Math.PI/(2*J),L=1.2;
const d=4*(N+1),nvar=5+d,iz=4,iw=4+d;
const a=(R)=>Math.exp(-(((R-.29)/.025)**4));
const ap=(R)=>a(R)*(-4*((R-.29)/.025)**3/.025);
const f0=R=>{let Y=R*R/beta;return beta*Y*(Y-h)/(2*(Y*Y-c))};
function law(Y,R){let D=Y*Y-c,K=(Y*Y+c)/(2*kap*Y*Y*D),Kp=K*(2*Y/(Y*Y+c)-2/Y-2*Y/D);
 let Z=(beta*Y-beta*beta*c*h*Y*Y/(D*D))/(kap*q*q);
 let Zp=(beta-beta*beta*c*h*(2*Y/(D*D)-4*Y**3/D**3))/(kap*q*q);
 let V=(1/(2*beta*Y)-c*h/(2*D*D)-Y*(Y*Y-2*c)/(D*D)-Lam)/kap;
 let Vp=(-1/(2*beta*Y*Y)+2*c*h*Y/D**3-(3*Y*Y-2*c)/D**2+4*Y**2*(Y*Y-2*c)/D**3)/kap;
 return {K,Kp,V,Vp,e:Z*q*q/(2*R**4),ep:Zp*q*q/(2*R**4)};
}
const od=Array.from({length:N},(_,i)=>-J*Math.sqrt((i+1)*(N-i))),diag=m+N*J;
const om2_00=diag*diag+od[0]*od[0];
const om=(z,out)=>{for(let j=0;j<=N;j++)for(let a=0;a<4;a++){let i=4*j+a;out[i]=diag*z[i]+(j?od[j-1]*z[i-4]:0)+(j<N?od[j]*z[i+4]:0)}};
const mod=(a,m)=>(a%m+m)%m;
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
function rational(n){let x=BigInt(n),dd=[8n*x-7n,8n*x-4n,8n*x-3n,8n*x-2n],D=dd.reduce((x,y)=>x/gcd(x,y)*y,1n);let A=4n*(D/dd[0])-2n*(D/dd[1])-D/dd[2]-D/dd[3],g=gcd(A,D);return [A/g,D/g]}
const ts=Array.from({length:2*N},(_,i)=>rational(i+1)),D=ts.reduce((x,t)=>x/gcd(x,t[1])*t[1],1n);
let A=0n,C=0,phaseGrid=[],Q=1n<<48n;for(let i=0;i<ts.length;i++){let j=ts[i][0]*(D/ts[i][1]),next=mod(16n*A+j,D),p=mod(next-A,D);check(p===mod(15n*A+j,D),"source");if(i>=N){let k=p*Q/D;phaseGrid.push(k.toString());C+=Math.cos(2*Math.PI*Number(k)/Number(Q))/N}A=next}
function initial(nx){
 const dx=L/(nx-1),y=new Float64Array(2*nvar*nx),row=(i)=>i*2*nvar;let R=.25,dm=0;
 function rhs(R,dm){let F=f0(R)-2*dm/R,Y=R*R/beta,K=law(Y,R).K,C0=K*(2*R/beta)**2,Ca=2*eps*eps*ap(R)**2,B=kap*R*R/2*eps*eps*(f0(R)*ap(R)**2+2*a(R)**2*om2_00),dr=Math.sqrt(F);check(F>0,"initial f");return [dr,dr*(B-kap*R*(C0+Ca)*dm/2)]}
 for(let i=0;i<nx;i++){let k=row(i),Y=R*R/beta;y[k]=R;y[k+2]=Y;y[k+iz]=eps*a(R);y[k+nvar+iz+1]=-diag*eps*a(R);y[k+nvar+iz+5]=-od[0]*eps*a(R);
  if(i+1<nx){let a=rhs(R,dm),b=rhs(R+dx*a[0]/2,dm+dx*a[1]/2),c=rhs(R+dx*b[0]/2,dm+dx*b[1]/2),d=rhs(R+dx*c[0],dm+dx*c[1]);R+=dx*(a[0]+2*b[0]+2*c[0]+d[0])/6;dm+=dx*(a[1]+2*b[1]+2*c[1]+d[1])/6;}
 }
 return {y,dx,outerMassShift:dm};
}
function run(nx,eta,theta){
 const {y:ini,dx,outerMassShift}=initial(nx),stride=2*nvar,stepCount=Math.ceil(T/(dx*.18)),dt=T/stepCount;
 let y=ini.slice(),s2=Math.sin(2*theta),c2=Math.cos(2*theta),term=4*N;const z1=new Float64Array(d),z2=new Float64Array(d),der=new Float64Array(nvar),lap=new Float64Array(nvar);
 function spatial(y,i,out,lap){let k=i*stride;for(let j=0;j<nvar;j++){out[j]=(y[k+stride+j]-y[k-stride+j])/(2*dx);lap[j]=(y[k+stride+j]-2*y[k+j]+y[k-stride+j])/(dx*dx)}}
 function point(y,i,acc){let k=i*stride,p=k+nvar,r=y[k],sig=y[k+1],Y=y[k+2],chi=y[k+3],rt=y[p],st=y[p+1],Yt=y[p+2],ct=y[p+3],rx=der[0],sx=der[1],Yx=der[2],cx=der[3],E=Math.exp(2*sig),b=law(Y,r),zz=y.subarray(k+iz,k+iz+d);om(zz,z1);om(z1,z2);
  let mass=0,norm=0,ztd=0,zxd=0;
  for(let j=0;j<d;j++){mass+=z1[j]*z1[j];norm+=zz[j]*zz[j];ztd+=y[p+iz+j]**2;zxd+=der[iz+j]**2}
  let A=zz[term]**2+zz[term+1]**2,B=zz[term+2]**2+zz[term+3]**2,pol=s2*(A-B)+2*c2*(zz[term]*zz[term+2]+zz[term+1]*zz[term+3]);
  let V=b.V+mass+eta*chi*pol+eta*eta*chi*chi*norm/(2*m*m), e=b.e;
  let Rsrc=-(rt*rt-rx*rx)/r+E/r*(r*r*(Lam+kap*(V+e))-1);
  acc[0]=lap[0]+Rsrc;
  acc[1]=lap[1]-Rsrc/r-kap/2*(b.K*(Yt*Yt-Yx*Yx)+ct*ct-cx*cx+2*(ztd-zxd))+E*(Lam+kap*(V-e));
  acc[2]=lap[2]-2*(rt*Yt-rx*Yx)/r-b.Kp/(2*b.K)*(Yt*Yt-Yx*Yx)-E*(b.Vp+b.ep)/b.K;
  acc[3]=lap[3]-2*(rt*ct-rx*cx)/r-E*(eta*pol+eta*eta*chi*norm/(m*m));
  for(let j=0;j<d;j++){let op=0;if(j>=term){let k=j-term;op=k<2?s2*zz[j]+c2*zz[j+2]:c2*zz[j-2]-s2*zz[j]}
   acc[iz+j]=lap[iz+j]-2*(rt*y[p+iz+j]-rx*der[iz+j])/r-E*(z2[j]+eta*chi*op+eta*eta*chi*chi/(2*m*m)*zz[j]);}
  acc[iw]=lap[iw]-2*(rt*y[p+iw]-rx*der[iw])/r-E*(A+B);
  return {r,rt,rx,st,sx,Yt,Yx,ct,cx,b,norm,A,B,zz};
 }
 function rhs(y){let v=new Float64Array(y.length),acc=new Float64Array(nvar);for(let i=1;i<nx-1;i++){let k=i*stride;spatial(y,i,der,lap);point(y,i,acc);for(let j=0;j<nvar;j++){v[k+j]=y[k+nvar+j];v[k+nvar+j]=acc[j]}}return v}
 const plus=(y,v,h)=>y.map((x,i)=>x+h*v[i]);
 for(let s=0;s<stepCount;s++){let a=rhs(y),b=rhs(plus(y,a,dt/2)),c=rhs(plus(y,b,dt/2)),d=rhs(plus(y,c,dt));y=y.map((x,i)=>x+dt*(a[i]+2*b[i]+2*c[i]+d[i])/6)}
 let sumChi=0,sumW=0,sumClock=0,sumAll=0,sumConstraint=0,maxConstraint=0,num=0,points=[],sumPiChi=0,sumPiW=0;
 let sumD=0,sumRefD=0,sumRawD=0;let acc=new Float64Array(nvar);
 for(let i=2;i<nx-2;i++){let x=i*dx;if(x<.45-1e-12||x>.75+1e-12)continue;let k=i*stride,p=k+nvar;spatial(y,i,der,lap);let u=point(y,i,acc);let {r,rt,rx,st,sx,Yt,Yx,ct,cx,b,norm,A,B}=u;
 let rtx=(y[p+stride]-y[p-stride])/(2*dx);
 for(let sign of [-1,1]){let z=0;for(let j=0;j<d;j++)z+=(y[p+iz+j]+sign*der[iz+j])**2;
 let res=acc[0]+lap[0]+sign*2*rtx-2*(st+sign*sx)*(rt+sign*rx)+kap*r/2*(b.K*(Yt+sign*Yx)**2+(ct+sign*cx)**2+2*z);
 sumConstraint+=res*res;maxConstraint=Math.max(maxConstraint,Math.abs(res));let weight=dx*((Math.abs(x-.45)<1e-10||Math.abs(x-.75)<1e-10)?.5:1);sumRawD+=weight*Math.exp(-4*y[k+1])*(-r*(acc[0]+lap[0]+sign*2*rtx-2*(st+sign*sx)*(rt+sign*rx))-kap*r*r/2*(b.K*(Yt+sign*Yx)**2+2*z));}
 let E=Math.exp(-2*y[k+1]),vol=4*Math.PI*r*r*Math.exp(y[k+1])*dx*((Math.abs(x-.45)<1e-10||Math.abs(x-.75)<1e-10)?.5:1);
 let weight=dx*((Math.abs(x-.45)<1e-10||Math.abs(x-.75)<1e-10)?.5:1);sumD+=weight*kap*r*r*E*E*(ct*ct+cx*cx);sumRefD+=weight*kap*r*r*E*E*(y[p+iw]**2+der[iw]**2);sumChi+=.5*E*(ct*ct+cx*cx)*vol;sumW+=.5*E*(y[p+iw]**2+der[iw]**2)*vol;
 sumClock+=(A+B)*vol;sumAll+=norm*vol;sumPiChi+=ct;sumPiW+=y[p+iw];num++;
 points.push([x,y[k],y[k+1],y[k+2],y[k+3],ct,cx,y[k+iw],y[p+iw],der[iw]]);
 }
 return {nx,eta,theta,T,steps:stepCount,outerMassShift,centerClockFraction:sumClock/sumAll,chiEnergy:sumChi,unitCalibrationEnergy:sumW,chiPiMean:sumPiChi/num,unitPiMean:sumPiW/num,constraintRMS:Math.sqrt(sumConstraint/(2*num)),maxConstraint,sumD,sumRefD,sumRawD,points};
}

const fixture={"B":2048,"h":1,"re":0.011831042052752823,"im":-0.03369481501013304,"lockRe":1,"lockIm":1.1413166793019694e-11};
const inputs=[{tag:"negative",q:-1},{tag:"imag",q:fixture.im},{tag:"zero",q:0},{tag:"real",q:fixture.re},{tag:"positive",q:1}];
const results=[];
for(let nx of [81,161,321]){
 let base=run(nx,0,0);
 for(let eta of [12,1200]){
  let rows=[];
  for(let {tag,q} of inputs){
   let a=.5+q/4,theta=.5*Math.asin(a),r=run(nx,eta,theta);
   let normalized=r.sumD/(eta*eta*base.sumRefD),linearInverse=4*(Math.sqrt(normalized)-.5);
   check(normalized>0,"biased nonzero");
   rows.push({tag,q,a,nx,eta,normalized,linearInverse,inverseError:linearInverse-q,fieldSideD:r.sumD,rawGeometricD:r.sumRawD,rawMinusField:r.sumRawD-r.sumD,baselineQ:base.sumRefD,terminal:r.centerClockFraction,constraintRMS:r.constraintRMS});
  }
  check(rows.every((x,i)=>i===0||x.normalized>rows[i-1].normalized),"biased monotonic");
  results.push(...rows);
 }
}
return {scope:"floating coupled spherical finite stencil of biased curvature receiver; field-side residual from stress, raw geometric diagnostic NOT resolved; selected coefficient from independent 4096-clock receipt",fixture,params:{N,J,m,beta,c,h,eps,T,L},results};
}
console.log(JSON.stringify(covariantProbe(),null,2));
