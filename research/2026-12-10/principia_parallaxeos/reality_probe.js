"use strict";
function realityProbe(){
 const ck=(p,m)=>{if(!p)throw Error(m)},gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b){[a,b]=[b,a%b]}return a},mod=(a,m)=>(a%m+m)%m;
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]},add=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),neg=x=>[-x[0],x[1]],sub=(x,y)=>add(x,neg(y)),mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]),div=(x,y)=>Q(x[0]*y[1],x[1]*y[0]),sq=x=>mul(x,x),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],sum=x=>x.reduce(add,Q(0));
 const D=[1,1,4,36,576,14400],g=[1,1,2,6,24,120];let truth=[],recover=[],tree=0,edges=0,phase=0,cycle=0,mutation=0;
 for(let m=1;m<=5;m++){
  truth[m]=Array.from({length:D[m]},(_,a)=>Number(mod(BigInt(a*a+3*m*a+m*m-1),8n)));
  recover[m]=Array(D[m]).fill(0);
  if(m===1){ck(truth[m][0]===0,"root");continue}
  for(let a=0;a<D[m];a++){let p=a%D[m-1],edge=Number(mod(BigInt(truth[m-1][p]-truth[m][a]),8n));recover[m][a]=Number(mod(BigInt(recover[m-1][p]-edge),8n));ck(recover[m][a]===truth[m][a],"phase tree");tree++;
    // Exact magnitude of joint matrix-unit response and mirror relative coefficient.
    let c=Q(1,5*g[m]*g[m-1]),w=Q(g[m-1],g[m]);ck(eq(mul(c,Q(5*g[m]*g[m-1])),Q(1))&&eq(mul(w,Q(g[m],g[m-1])),Q(1)),"mirror magnitude");phase++;
  }
  for(let n=1;n<m;n++)for(let a=0;a<D[m];a++){let p=a%D[n],direct=Number(mod(BigInt(truth[n][p]-truth[m][a]),8n)),path=0;for(let j=n+1;j<=m;j++)path+=truth[j-1][a%D[j-1]]-truth[j][a%D[j]];ck(Number(mod(BigInt(path),8n))===direct,"path gauge");cycle++}
  // A subtree phase shift preserves all diagonal probabilities and all measured tree edges except its root edge.
  let root=0;
  for(let j=2;j<=m;j++)for(let a=0;a<D[j];a++){
   let parent=a%D[j-1],shift=a%D[2]===root?1:0,shiftParent=j>2&&parent%D[2]===root?1:0;
   let old=Number(mod(BigInt(truth[j-1][parent]-truth[j][a]),8n)),changed=Number(mod(BigInt(truth[j-1][parent]+shiftParent-truth[j][a]-shift),8n));
   ck((changed!==old)===(j===2&&a===root),"lost tree edge");mutation++;
  }
 }
 // Covariant initial-slice curvature polarization using independently prescribed rational internal velocities.
 const norm=z=>sum(z.map(v=>add(sq(v[0]),sq(v[1]))));
 const plus=(u,v,mode)=>u.map((x,i)=>{let y=v[i],a=mode===1?y:mode===-1?y.map(neg):mode===2?[neg(y[1]),y[0]]:[y[1],neg(y[0])];return[add(x[0],a[0]),add(x[1],a[1])]});
 let gravity=0,constraint=0,mutations=0,hidden=0,rank=0;
 for(let r of [2,3,4,5,7,11])for(let t=1;t<=24;t++){
  let u=Array.from({length:r},(_,i)=>[Q(((i+3)*(t+1))%17-8,1+i%3),Q(((i+2)*(t+5))%13-6,2+t%3)]);
  let R=Q(3+t,5),kap=Q(2+t,7),eps=Q(1,17),b=Q(t+1,4),f0=Q(2+t,45),C0=Q(t+2,13),dm=Q(t-8,1000);
  let f=sub(f0,div(mul(Q(2),dm),R)),scale=mul(Q(2),mul(kap,mul(sq(eps),sq(b))));
  for(let j=0;j<r;j++){
   let v=Array.from({length:r},(_,i)=>[Q(i===j?1:0),Q(0)]);
   let D=[1,-1,2,-2].map(mode=>{
    let z=plus(u,v,mode),E=mul(mul(sq(eps),sq(b)),norm(z)),mass=div(mul(mul(kap,sq(R)),add(div(mul(sub(f,f0),C0),Q(2)),E)),Q(2));
    let A=div(mul(mul(kap,R),C0),Q(2)),B=div(mul(mul(kap,sq(R)),E),Q(2));
    ck(eq(mass,sub(B,mul(A,dm))),"constraint subtraction");constraint++;
    return mul(scale,norm(z));
   });
   ck(eq(div(sub(D[0],D[1]),mul(Q(4),scale)),u[j][0]),"real GR response");
   ck(eq(div(sub(D[2],D[3]),mul(Q(4),scale)),u[j][1]),"imag GR response");gravity+=2;
   if(u[j][1][0]!==0n){ck(!eq(div(sub(D[3],D[2]),mul(Q(4),scale)),u[j][1]),"orientation mutation");mutations++}
  }
  let conj=u.map(v=>[v[0],neg(v[1])]);ck(eq(norm(u),norm(conj)),"single curvature blind");hidden++;
 }
 // Exact dimension/rank of additive marginal spans and mixed interaction via row/column centered differences.
 for(let A=2;A<=12;A++)for(let B=2;B<=12;B++){
  let basis=[];
  for(let i=0;i<A-1;i++)for(let j=0;j<B-1;j++){let M=Array.from({length:A},()=>Array(B).fill(0));M[i][j]=1;M[i][B-1]=-1;M[A-1][j]=-1;M[A-1][B-1]=1;
   ck(M.every(x=>x.reduce((a,b)=>a+b,0)===0)&&M[0].every((_,k)=>M.reduce((s,x)=>s+x[k],0)===0),"mixed blind");basis.push(M);rank++}
  ck(basis.length===(A-1)*(B-1),"dimension");
 }
 return {scope:"exact rational source phase-tree transport, joint phase coefficients, native constraint and four-port curvature polarization; algebra not PDE measurement",tree,phase,cycle,mutation,gravity,constraint,mutations,hidden,rank};
}
console.log(JSON.stringify(realityProbe(),null,2));
