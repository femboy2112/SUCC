"use strict";
function sourceAndMetricProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)},gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sum=a=>a.reduce(add,Q(0));
 const Z=(r,i=Q(0))=>[r,i],zc=a=>[a[0],neg(a[1])],za=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],zm=(a,b)=>[sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0]))],zs=(a,b)=>[sub(a[0],b[0]),sub(a[1],b[1])],zd=(a,b)=>[div(a[0],b),div(a[1],b)],inner=(a,b)=>a.map((x,i)=>zm(zc(x),b[i])).reduce(za,Z(Q(0)));
 let metric=0,berry=0;
 for(let den=1;den<=7;den++)for(let x=-5;x<=5;x++)for(let y=-5;y<=5;y++){
  let a=Q(x,den),b=Q(y,den),v=[Z(Q(1)),Z(a,b)],d=[ [Z(Q(0)),Z(Q(1))],[Z(Q(0)),Z(Q(0),Q(1))] ];
  let W=add(Q(1),add(sq(a),sq(b)));
  for(let i=0;i<2;i++)for(let j=0;j<2;j++){
    let q=zs(zd(inner(d[i],d[j]),W),zd(zm(inner(d[i],v),inner(v,d[j])),sq(W)));
    ck(eq(q[0],i===j?div(Q(1),sq(W)):Q(0)),"FS metric");metric++;
    ck(eq(mul(Q(2),q[1]),i===j?Q(0):div(Q(i===0?2:-2),sq(W))),"Berry");berry++;
  }
 }
 const N=1024,fac=[1n];for(let i=1;i<=N;i++)fac.push(fac[i-1]*BigInt(i));
 let activationWeights=0,filterChecks=0,recurrence=0,tailChecks=0,CPChecks=0;
 const k=m=>m===1?0:1+Array.from({length:m-1},(_,i)=>i+1).filter(j=>m%j===0).length;
 for(let M=2;M<=48;M++){
  let ws=Array.from({length:M},(_,i)=>(fac[M]/fac[i+1])**2n),Z0=ws.reduce((a,b)=>a+b,0n),T=ws.reduce((a,b,i)=>a+b*BigInt(1+k(i+1)),0n),maxK=Math.max(...ws.map((_,i)=>1+k(i+1)));
  ck(T<=BigInt(maxK)*Z0,"contraction");CPChecks++;
  for(let i=1;i<=M;i++){ck((fac[i]/fac[i-1])===BigInt(i),"mirror recurrence");recurrence++;
    if(i>1)ck(ws[i-2]===ws[i-1]*BigInt(i*i),"Gamma probabilities");
    let z=Q(ws[i-1]*BigInt(1+k(i)),T);ck(z[0]>0n&&z[0]<=z[1],"birth curvature fraction");activationWeights++;
  }
  for(let B=1;B<=M;B++){
    let filter=Q(BigInt(M-B+1),Z0);
    let success=Q(0);for(let m=B;m<=M;m++){let f2=Q(1,ws[m-1]);ck(f2[0]<=f2[1],"filter contraction");success=add(success,mul(Q(ws[m-1],Z0),f2));filterChecks++}
    ck(eq(success,filter),"uniform success");
    let actual=ws.slice(B-1).reduce((a,b)=>a+b,0n);
    let bd=Q(ws[B-1]*BigInt((B+1)**2),BigInt((B+1)**2-1));
    ck(actual*bd[1]<=bd[0],"tail");tailChecks++;
  }
 }
 const mod=(a,m)=>(a%m+m)%m,lcm=(a,b)=>a/gcd(a,b)*b;
 function r(n){let x=BigInt(n),d=[8n*x-7n,8n*x-4n,8n*x-3n,8n*x-2n],D=d.reduce(lcm,1n);return Q(4n*(D/d[0])-2n*(D/d[1])-D/d[2]-D/d[3],D)}
 const ts=Array.from({length:N},(_,i)=>r(i+1)),D=ts.reduce((a,b)=>lcm(a,b[1]),1n),R=16n**BigInt(N),L=D*R,grid=1n<<48n;
 let sum0=0n;for(let i=0;i<N;i++)sum0=16n*sum0+ts[i][0]*(D/ts[i][1]);
 let A=0n,lock=mod(-sum0,L),selected=[],locked=[],sourceChecks=0;
 for(let n=0;n<N;n++){
   let j=ts[n][0]*(D/ts[n][1])*R,an=mod(16n*A+j,L),ln=mod(16n*lock+j,L);
   let aa=mod(an-A,L),ll=mod(ln-lock,L);ck(aa===mod(15n*A+j,L)&&ll===mod(15n*lock+j,L),"actual step");
   selected.push(Number(aa*grid/L)/Number(grid));locked.push(Number(ll*grid/L)/Number(grid));A=an;lock=ln;sourceChecks++;
 }
 ck(lock===0n,"finite counterseed terminal");
 const rows=[],logs=[0];for(let i=1;i<=N;i++)logs[i]=logs[i-1]+Math.log10(i);
 const Zinf=Array.from({length:16},(_,i)=>1/Number(fac[i+1])**2).reduce((a,b)=>a+b,0);
 for(let B of [8,16,32,64,128,256,512])for(let h of [1,2,3,17]){
   const vals=selected.slice(B,2*B).map(x=>Math.cos(2*Math.PI*h*x)),lockVals=locked.slice(B,2*B).map(x=>Math.cos(2*Math.PI*h*x));
   let w=1,ws=0,weighted=0,avg=0,lavg=0;
   for(let i=0;i<B;i++){weighted+=w*vals[i];ws+=w;w/=(B+i+2)**2;avg+=vals[i]/B;lavg+=lockVals[i]/B}
   rows.push({B,h,C:avg,lockedC:lavg,conditionalGammaC:weighted/ws,conductance:avg*avg,log10FilterSuccess:Math.log10(B)-2*logs[2*B]-Math.log10(Zinf)});
 }
 return{scope:"exact rational projective tangent/activation filter algebra and original source with finite changed-seed control; floating harmonic and log diagnostics only",metric,berry,activationWeights,filterChecks,recurrence,tailChecks,CPChecks,sourceChecks,denominatorBits:L.toString(2).length,rows};
}
console.log(JSON.stringify(sourceAndMetricProbe(),null,2));
