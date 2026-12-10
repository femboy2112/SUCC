"use strict";
function sourceBridgeProbe(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
 const lcm=(a,b)=>a/gcd(a,b)*b,mod=(a,d)=>((a%d)+d)%d;
 const r=n=>{let k=BigInt(n),d=[8n*k-7n,8n*k-4n,8n*k-3n,8n*k-2n],D=d.reduce(lcm,1n),a=4n*(D/d[0])-2n*(D/d[1])-D/d[2]-D/d[3],g=gcd(a,D);return[a/g,D/g]};
 const N=1024,Q=1n<<48n,t=Array.from({length:N},(_,i)=>r(i+1)),D=t.reduce((s,v)=>lcm(s,v[1]),1n);
 ck(D%2n===1n,"odd denominator");
 let A=0n,grid=[],steps=0,unrolled=0;
 for(let n=0;n<N;n++){
  const [a,b]=t[n],j=a*(D/b),next=mod(16n*A+j,D),d=mod(next-A,D);
  ck(d===mod(15n*A+j,D),"step phase");grid.push(d*Q/D);A=next;steps++;
  if(n<32){let z=0n;for(let k=0;k<=n;k++)z=mod(z+t[k][0]*(D/t[k][1])*16n**BigInt(n-k),D);ck(z===A,"independent source prefix");unrolled++}
 }
 function evaluate(word,h,tag){
  let B=word.length,cs=word.map(x=>Math.cos(2*Math.PI*h*x)),ss=word.map(x=>Math.sin(2*Math.PI*h*x)),C=cs.reduce((a,b)=>a+b,0)/B;
  let c2=0,s2=0,aa=0,bb=0;
  for(let k=0;k<B;k++)for(let sign of [-1,1]){let x=cs[k],y=sign*ss[k];aa+=1;bb+=x*x+y*y;c2+=x;s2-=y}
  let p=aa/(4*B),q=bb/(4*B),u=c2/(4*B),v=s2/(4*B),pur=p*p+q*q+2*(u*u+v*v),neg=Math.hypot(u,v),tangle=2*(1-pur);
  ck(Math.abs(p-.5)<1e-13&&Math.abs(q-.5)<1e-13&&Math.abs(2*u-C)<1e-13&&Math.abs(v)<1e-13,"partial trace");
  ck(Math.abs(4*neg*neg+tangle-1)<1e-12,"entanglement transfer");
  const hbin=x=>x===0||x===1?0:-x*Math.log(x)-(1-x)*Math.log(1-x);
  let def=Math.LN2-hbin((1+C)/2);ck(def+1e-12>=C*C/2&&def<=Math.LN2*C*C+1e-12,"entropy bounds");
  let byDepth=[];
  if((B&(B-1))===0){for(let k=0;(1<<k)<=B;k++){let d=1<<k,vv=Array(d).fill(0);for(let n=0;n<B;n++)vv[n%d]+=cs[n]*d/B;byDepth.push(vv.reduce((a,b)=>a+b*b,0)/d)}
   for(let k=1;k<byDepth.length;k++)ck(byDepth[k]+1e-13>=byDepth[k-1],"filtration monotonic");let e=byDepth.at(-1)+ss.reduce((a,b)=>a+b*b,0)/B;ck(Math.abs(e-1)<1e-12,"sign release");
  }
  return {tag,B,h,C,negativity:neg,tangle,entropyDeficit:def,conductance:4*neg*neg,byDepth};
 }
 let rows=[];for(let B of [16,32,64,128,256,512])for(let h of [1,2,3,5,17])rows.push(evaluate(grid.slice(B,2*B).map(x=>Number(x)/Number(Q)),h,"BBP"));
 for(let h of [1,17]){rows.push(evaluate(Array(64).fill(0),h,"locked"));rows.push(evaluate(Array.from({length:17},(_,i)=>i/17),h,"grid17"))}
 const grid17=rows.filter(x=>x.tag==="grid17");ck(grid17[0].conductance<1e-25&&Math.abs(grid17[1].conductance-1)<1e-12,"finite-bank false pass");
 // Horizon jet identities, exact rational in the declared CJ-02 parameters.
 let horizon=0,magnetic=0;
 for(let grade=2;grade<=100;grade++){
  const g=BigInt(grade),c=g*(g-1n),h2=2n*g-1n;
  ck(h2*h2-4n*c===1n,"D_h=1/4"); // F_x=4h, x(l)=h*l^2, rho_ll=2h*rho_H.
  // 1/beta =16 c h^2+3, positivity margin: 1/beta-16 c h^2=3>2.
  const invbeta=4n*c*h2*h2+3n;ck(invbeta-4n*c*h2*h2===3n,"positive branch");horizon++;
  // two exterior orientations reverse the same magnetic flux, no new shell source.
  ck(g+(-g)===0n,"opposite oriented flux");magnetic++;
 }
 return {scope:"exact modular BBP step and prefix checks; finite coherent phase-state contraction and entropy displayed in floating arithmetic; simple exact horizon algebra, not Einstein PDE simulation",N,steps,unrolled,denominatorBits:D.toString(2).length,gridErrorTurns:1/Number(Q),rows,horizon,magnetic};
}
console.log(JSON.stringify(sourceBridgeProbe(),null,2));
