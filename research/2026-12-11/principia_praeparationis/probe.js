"use strict";
function probe(){
 const abs=x=>x<0n?-x:x, mod=(x,m)=>(x%m+m)%m;function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const f=(n,d=1n)=>{let g=gcd(n,d);return[n/g,d/g]},add=(a,b)=>f(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),lcm=(a,b)=>a/gcd(a,b)*b;
 let exact=0,num=0;const ck=(c,m)=>{if(!c)throw Error(m);exact++},near=(x,y,t,m)=>{if(!Number.isFinite(x)||Math.abs(x-y)>t)throw Error(m+": "+x+" "+y);num++};
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 function setup(B,kind="actual"){
  let N=2*B-1,mu=1/B,L=Array.from({length:N},()=>Array(N).fill(0)),edges=[];
  function edge(n,m){n--;m--;edges.push([n,m]);L[n][n]++;L[m][m]++;L[n][m]--;L[m][n]--}
  for(let n=1;n<N;n++)edge(n,n+1);for(let n=1;n<=N;n++)for(let d=2;n*d<=N;d++)edge(n,n*d);
  let K=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?1:0));
  for(let [i,j] of edges){K[i][i]+=B;K[j][j]+=B;K[i][j]-=B;K[j][i]-=B}
  for(let i=0;i<N;i++)for(let j=0;j<N;j++)ck(K[i][j]===B*L[i][j]+(i===j?1:0),"scaled port Gram");
  let A=L.map((r,i)=>r.map((x,j)=>x+(i===j?mu:0))),U=f(0n),H=1n,labels=[];
  for(let i=1;i<=N;i++){let n=BigInt(i);U=f(16n*U[0],U[1]);for(let [a,d] of [[4n,8n*n-7n],[-2n,8n*n-4n],[-1n,8n*n-3n],[-1n,8n*n-2n]])U=add(U,f(a,d));H=lcm(lcm(H,3n),2n*n-1n);if(i>=B){let co=H*mod(U[0],U[1])/U[1];labels.push(kind==="lock"?0:Number(16n*co/H))}}
  let b=Array.from({length:16},(_,j)=>Array.from({length:N},(_,i)=>kind==="zero"||i<B-1?0:Math.sqrt(N*mu)/B*((labels[i-B+1]===j?1:0)-1/16)));
  function solve(y){let M=A.map((r,i)=>[...r,y[i]]);for(let i=0;i<N;i++){let d=M[i][i];M[i]=M[i].map(x=>x/d);for(let j=0;j<N;j++)if(i!==j){let c=M[j][i];M[j]=M[j].map((x,k)=>x-c*M[i][k])}}return M.map(r=>r[N])}
  let h=b.map(solve).flat(),bb=b.flat(),D=dot(bb,h),d=16*N;
  function mv(v){let out=Array(d);for(let j=0;j<16;j++)for(let i=0;i<N;i++){let z=0;for(let k=0;k<N;k++)z+=A[i][k]*v[j*N+k];out[j*N+i]=z}return out}
  function normPort(v){let e=0;for(let j=0;j<16;j++){let off=j*N;for(let [a,b] of edges)e+=(v[off+b]-v[off+a])**2;for(let i=0;i<N;i++)e+=mu*v[off+i]**2}return e}
  near(dot(h,mv(h)),D,1e-11,"Green stiffness");near(normPort(h),D,1e-11,"port norm");
  return {N,B,A,mu,d,h,bb,D,mv,normPort,edges,labels,kind};
 }
 function simulate(s,dt,T,P0){
  let {h,bb,d,mv,D,normPort}=s;let zero=Array(d).fill(0),y=[0,P0,...h,...zero,...zero,...zero,0,0];
  const plus=(a,b,c)=>a.map((x,i)=>x+c*b[i]);
  function info(y){let X=y[0],P=y[1],qr=y.slice(2,2+d),qi=y.slice(2+d,2+2*d),pr=y.slice(2+2*d,2+3*d),pi=y.slice(2+3*d,2+4*d),c=Math.cos(X),sn=Math.sin(X),dr=qr.map((x,i)=>x-c*h[i]),di=qi.map((x,i)=>x-sn*h[i]),ar=mv(dr),ai=mv(di),apr=mv(pr),api=mv(pi),v=P/Math.sqrt(1+P*P),force=dot(bb,qi)*c-dot(bb,qr)*sn,power=dot(pr,apr)+dot(pi,api),qflux=dot(qr,api)-dot(qi,apr);
   let E=Math.sqrt(1+P*P)-1+(dot(pr,pr)+dot(pi,pi)+dot(dr,ar)+dot(di,ai))/2,J=P+dot(qr,pi)-dot(qi,pr);
   return {E,J,power,portPower:normPort(pr)+normPort(pi),f:[v,force,...pr,...pi,...ar.map((x,i)=>-x-apr[i]),...ai.map((x,i)=>-x-api[i]),power,qflux],force,qr,qi,pr,pi};
  }
  let e0=info(y).E,j0=info(y).J,maxE=0,maxJ=0,maxPort=0,maxDown=0,prev=0,snap=[],triple=[],q0=info(y),windows=[];
  let steps=Math.round(T/dt),last=q0,lastE=0;
  for(let i=1;i<=steps;i++){
   let a=info(y).f,b=info(plus(y,a,dt/2)).f,c=info(plus(y,b,dt/2)).f,e=info(plus(y,c,dt)).f;
   y=y.map((x,j)=>x+dt*(a[j]+2*b[j]+2*c[j]+e[j])/6);
   let z=info(y),er=y[2+4*d],jr=y[3+4*d];
   maxE=Math.max(maxE,Math.abs(z.E+er-e0));maxJ=Math.max(maxJ,Math.abs(z.J+jr-j0));maxPort=Math.max(maxPort,Math.abs(z.power-z.portPower));maxDown=Math.max(maxDown,prev-er);prev=er;
   if(i>=Math.round(2/dt)-1&&i<=Math.round(2/dt)+1)triple.push({t:i*dt,X:y[0],qR:z.qr,qI:z.qi});
   if(i%Math.round(5/dt)===0){let chord=(normPort(z.qr.map((x,j)=>x-last.qr[j]))+normPort(z.qi.map((x,j)=>x-last.qi[j])))/5;near(Math.max(0,chord-(er-lastE)),0,1e-8,"endpoint energy lower bound");windows.push({t:i*dt,chord,actual:er-lastE});last=z;lastE=er;snap.push({t:i*dt,P:y[1],X:y[0],coreEnergy:z.E,railEnergy:er,coreCharge:z.J,railCharge:jr});}
  }
  near(maxE,0,2e-6,"total energy");near(maxJ,0,2e-6,"total charge");near(maxPort,0,1e-10,"wave flux");near(maxDown,0,1e-12,"outgoing monotone");
  let rec=null;if(D>0&&triple.length===3){let [l,m,r]=triple;function reconstruct(key){let q=m[key],qd=r[key].map((x,i)=>(x-l[key][i])/(2*dt)),qdd=r[key].map((x,i)=>(x-2*q[i]+l[key][i])/(dt*dt)),aq=mv(q),ap=mv(qd);return dot(bb,qdd.map((x,i)=>x+aq[i]+ap[i]))/dot(bb,bb)}
   let real=reconstruct("qR"),imag=reconstruct("qI");rec={real,imag,expectedReal:Math.cos(m.X),expectedImag:Math.sin(m.X),error:Math.hypot(real-Math.cos(m.X),imag-Math.sin(m.X))};near(rec.error,0,2e-4,"radiation replay phase");}
  return {B:s.B,kind:s.kind,D,dt,T,P0,labels:s.labels,finalP:y[1],finalX:y[0],coreEnergy:info(y).E,railEnergy:y[2+4*d],maxEnergyDrift:maxE,maxChargeDrift:maxJ,maxPortError:maxPort,maxRadiationDecrease:maxDown,rec,windows,snap};
 }
 let a=setup(4),l=setup(4,"lock"),z=setup(4,"zero"),a8=setup(8);let runs=[simulate(a,.01,60,1),simulate(a,.005,60,1),simulate(l,.01,60,1),simulate(a,.01,60,-1),simulate(z,.01,60,1),simulate(a,.01,60,0),simulate(a8,.005,30,1)];
 near(runs[0].finalP,runs[1].finalP,1e-5,"refinement");near(runs[0].finalX,runs[1].finalX,1e-5,"position refinement");near(runs[0].finalP,-runs[3].finalP,1e-9,"charge sign");near(runs[4].finalP,1,1e-12,"zero coupling");near(runs[4].railEnergy,0,1e-12,"zero radiation");near(runs[5].railEnergy,0,1e-12,"stationary");near(runs[0].railEnergy,Math.sqrt(2)-1,1e-3,"finite reservoir exhaustion in actual B4 run");
 ck(runs[2].coreEnergy>0,"locked finite residual retained");
 return {exactChecks:exact,numericalChecks:num,runs,scope:"Exact finite incidence Gram check, BigInt source, floating matrix solve/RK4 and finite-difference phase recovery; no rigorous trajectory error, physical stress or asymptotic source claim."}
}
console.log(JSON.stringify(probe(),null,2));
