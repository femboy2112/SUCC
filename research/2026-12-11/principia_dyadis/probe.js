"use strict";
function probe(){
 let checks=0,num=0;const ck=(x,m)=>{if(!x)throw Error(m);checks++},ok=(x,m)=>{if(!x)throw Error(m);num++};
 for(let p=2n;p<=17n;p++)for(let a=1n;a<=11n;a++)for(let c=-8n;c<=8n;c++)for(let s=-5n;s<=5n;s++){
   const S=(g,z)=>[g[0],g[1]+z],V=(g,z)=>[z*g[0],z*g[1]],g=[a,c],L=V(S(g,s),p),R=S(V(g,p),p*s);
   ck(L[0]===R[0]&&L[1]===R[1],"affine braid");ck(s-p*s===-(p-1n)*s,"oriented connection loop");
 }
 const abs=x=>x<0n?-x:x;function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const F=(a,b=1n)=>{if(!b)throw Error("zero denom");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]},add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],str=a=>a.join("/");
 let U=[F(0n)],r=[F(0n)],phase=[];
 for(let n=1n;n<=24n;n++){let z=F(0n);for(let [a,d] of [[4n,8n*n-7n],[-2n,8n*n-4n],[-1n,8n*n-3n],[-1n,8n*n-2n]])z=add(z,F(a,d));r.push(z);U.push(add(mul(F(16n),U.at(-1)),z))}
 for(let n=0;n<24;n++)for(let m=n+1;m<=24;m++){let f=F(0n),z=F(0n);for(let j=n+1;j<=m;j++){f=add(mul(F(16n),f),r[j]);z=add(z,r[j])}ck(eq(U[m],add(mul(F(16n**BigInt(m-n)),U[n]),f)),"source endpoint");if(m===n+1)ck(eq(f,z),"single tick");else ck(sub(f,z)[0]>0n,"positive shortcut holonomy");if(n===1&&m<=5)phase.push({n,m,compressed:str(f),fine:str(z),difference:str(sub(f,z))})}
 function solve(N,p,t,beta=1){
  const h=1/N,d=N+1,idx=(i,j)=>i*d+j, a=p/Math.sqrt(2),b=t/Math.sqrt(2);
  const phi=Array.from({length:d*d},()=>[0,0,0]),sig=new Float64Array(d*d),rad=new Float64Array(d*d);
  function geo(u,v){let A=Math.cos(a*u)**2+Math.cos(b*v)**2-1;if(A<=0)throw Error("nonpositive area");let r=Math.sqrt(A);return[r,-a*Math.sin(2*a*u)/(2*r),-b*Math.sin(2*b*v)/(2*r)]}
  for(let i=0;i<=N;i++){phi[idx(i,0)]=[p*i*h,0,-beta*p*i*h];phi[idx(0,i)]=[0,t*i*h,0];for(let j=0;j<=N;j++)rad[idx(i,j)]=geo(i*h,j*h)[0]}
  let iterMax=0,maxCell=0;
  const dotH=(l,x,y)=>{let a=Math.exp(l);return a*a*x[0]*y[0]+x[1]*y[1]+(x[2]+beta*a*x[0])*(y[2]+beta*a*y[0])};
  function accel(l,u,v,r,ru,rv){let a=Math.exp(l),B=beta,uv=(i,j)=>u[i]*v[j]+u[j]*v[i];let out=[-(1+B*B/2)*uv(0,1)-B/(2*a)*uv(1,2),(1+B*B)*a*a*u[0]*v[0]+B*a/2*uv(0,2),B*(1+B*B)*a/2*uv(0,1)+B*B/2*uv(1,2)];return out.map((x,i)=>x-(ru*v[i]+rv*u[i])/r)}
  function deriv(z0,zU,zV,z){return [z.map((x,i)=>(x+z0[i]+zU[i]+zV[i])/4),z.map((x,i)=>(zU[i]+x-z0[i]-zV[i])/(2*h)),z.map((x,i)=>(zV[i]+x-z0[i]-zU[i])/(2*h))]}
  for(let i=1;i<=N;i++)for(let j=1;j<=N;j++){
   let k=idx(i,j),o=idx(i-1,j-1),ku=idx(i,j-1),kv=idx(i-1,j),[R,Ru,Rv]=geo((i-.5)*h,(j-.5)*h);
   let base=phi[ku].map((x,i)=>x+phi[kv][i]-phi[o][i]),z=base.slice();
   for(let it=1;it<=80;it++){let [m,u,v]=deriv(phi[o],phi[ku],phi[kv],z),f=accel(m[1],u,v,R,Ru,Rv),next=base.map((x,i)=>x+h*h*f[i]),e=Math.max(...z.map((x,i)=>Math.abs(x-next[i])));z=next;if(e<1e-14){maxCell=Math.max(maxCell,e);iterMax=Math.max(iterMax,it);break}if(it===80)throw Error("cell iteration")}
   phi[k]=z;let [m,u,v]=deriv(phi[o],phi[ku],phi[kv],z);sig[k]=sig[ku]+sig[kv]-sig[o]+h*h*(Ru*Rv/R**2-.5*dotH(m[1],u,v));
  }
  let maxConstraint=0,maxEta=0;
  for(let i=1;i<N;i++)for(let j=1;j<N;j++){let k=idx(i,j);for(let s of [d,1]){let deriv=A=>(A[k+s]-A[k-s])/(2*h),dd=(rad[k+s]-2*rad[k]+rad[k-s])/(h*h),q=phi[k+s].map((x,i)=>(x-phi[k-s][i])/(2*h)),eta=q[2]+beta*Math.exp(phi[k][1])*q[0];maxEta=Math.max(maxEta,Math.abs(eta));maxConstraint=Math.max(maxConstraint,Math.abs(dd-2*deriv(sig)*deriv(rad)+rad[k]/2*dotH(phi[k][1],q,q)))}}
  let mix=phi[idx(1,1)].map((x,i)=>(x-phi[idx(1,0)][i]-phi[idx(0,1)][i])/(h*h));
  return {N,p,t,beta,cornerMixed:mix,expected:[-p*t,0,beta*p*t/2],terminal:phi[idx(N,N)],r:rad[idx(N,N)],sigma:sig[idx(N,N)],maxConstraint,maxEta,iterMax,maxCell};
 }
 const refinement=[16,32,64,128].map(n=>solve(n,.2,.2));for(let i=1;i<refinement.length;i++){ok(refinement[i].maxConstraint<refinement[i-1].maxConstraint,"constraint refinement");ok(Math.abs(refinement[i].cornerMixed[2]-.02)<Math.abs(refinement[i-1].cornerMixed[2]-.02),"mixed refinement")}
 const controls={left:solve(64,.2,0),right:solve(64,0,.2),flatPhase:solve(64,.2,.2,0),reversed:solve(64,.2,-.2)};
 for(let x of [controls.left,controls.right,controls.flatPhase])ok(x.maxEta<1e-10,"null phase control");
 ok(controls.reversed.cornerMixed[2]<0&&refinement[2].cornerMixed[2]>0,"sign control");ok(refinement[3].maxEta>.005,"forced phase port");
 return {exactChecks:checks,numericalChecks:num,refinement,controls,phase,scope:"BigInt exact affine/source identities; finite implicit midpoint characteristic integration, central-difference Einstein constraints; not validated PDE error bounds or global solution."}
}
console.log(JSON.stringify(probe(),null,2));
