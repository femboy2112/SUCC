"use strict";
function probe(){
 let exact=0,numeric=0,maxErr=0;
 function chk(c,msg){if(!c)throw Error(msg);exact++}
 function near(a,b,t,msg){let e=Math.abs(a-b);if(e>t||!Number.isFinite(e))throw Error(msg+": "+e);maxErr=Math.max(maxErr,e);numeric++}
 for(let g=1n;g<=8n;g++)for(let J=0n;J<=12n;J++)for(let y=-6n;y<=6n;y++)for(let m=-4n;m<=4n;m++)for(let s=-3n;s<=3n;s++){
  let A=g*g,lhs=2n*A*(y*y-2n*g*y*m-2n*J*s);
  let rhs=2n*A*(y-g*m)**2n+2n*(A*s-J)**2n-2n*A*A-2n*J*J-2n*A*A*(m*m+s*s-1n);
  chk(lhs===rhs,"complete square");
 }
 function params(J,g=1,k=1,K=1,Lambda=.3){let A=g*g/k,C=J>=A?J:(A+J*J/A)/2;return {J,g,k,K,Lambda,A,C}}
 function pot(z,p){let [x,t,l]=z,{g,J,k,K,C}=p;return k*x*x/2-g*x*Math.cos(t)-J*Math.sin(t)+C+K*(Math.cosh(l)-1)}
 function info(z,p){let [x,t,l,X,T,L]=z,E=pot(z,p)+(X*X+T*T+L*L)/2;let H=Math.sqrt((p.Lambda+E)/3),R=Math.tanh(l/2)**2,m=Math.cos(t);return {E,H,reflect:R,left:(1-R)*(1+m)/2,right:(1-R)*(1-m)/2,m,chi:x,theta:t,ell:l}}
 function rhs(z,p){let [x,t,l,X,T,L]=z,{g,J,k,K}=p,{H}=info(z,p);return [X,T,L,-3*H*X-k*x+g*Math.cos(t),-3*H*T-g*x*Math.sin(t)+J*Math.cos(t),-3*H*L-K*Math.sinh(l),H]}
 function step(z,p,h){const add=(a,b,c)=>a.map((x,i)=>x+c*b[i]);let a=rhs(z,p),b=rhs(add(z,a,h/2),p),c=rhs(add(z,b,h/2),p),d=rhs(add(z,c,h),p);return z.map((x,i)=>x+h*(a[i]+2*b[i]+2*c[i]+d[i])/6)}
 function solve(J,init,h=.02,duration=100){let p=params(J),z=[...init,0],initial=info(z,p),last=initial.E,maxRise=0,snap=[];for(let i=0;i<Math.round(duration/h);i++){z=step(z,p,h);let a=info(z,p);maxRise=Math.max(maxRise,a.E-last);last=a.E;if((i+1)%(Math.round(10/h))===0)snap.push({t:(i+1)*h,m:a.m,R:a.reflect,E:a.E})}let final=info(z,p);near(final.left+final.right+final.reflect,1,1e-13,"ledger");if(maxRise>1e-9)throw Error("energy rose");numeric++;return {J,h,initial,final,logScale:z[6],maxRise,snap}}
 const plus=solve(.3,[.2,Math.PI/2-.2,.4,0,0,0]),minus=solve(.3,[-.2,Math.PI/2+.2,.4,0,0,0]),symmetric=solve(.3,[0,Math.PI/2,.4,0,0,0]),mixed=solve(1.4,[.2,.8,.4,0,0,0]),pure=solve(0,[.2,1,.4,0,0,0]);
 near(plus.final.m,Math.sqrt(1-.09),1e-7,"broken plus");near(minus.final.m,-Math.sqrt(1-.09),1e-7,"broken minus");near(symmetric.final.m,0,1e-5,"symmetry control");near(mixed.final.m,0,1e-7,"unbroken");near(pure.final.m,1,1e-7,"pure J zero");
 near(plus.final.reflect,0,1e-12,"matched");let finer=solve(.3,[.2,Math.PI/2-.2,.4,0,0,0],.01);near(plus.final.left,finer.final.left,1e-7,"step refinement");
 const b=16, B=64, tags=Array.from({length:B},(_,i)=>i%b);
 function Q(x){let sums=Array(b).fill(0),total=x.reduce((a,v)=>a+v,0);for(let i=0;i<B;i++)sums[tags[i]]+=x[i];return x.map((_,i)=>(sums[tags[i]]-total/b)/B)}
 let flat=Array(B).fill(1/Math.sqrt(B)), mode=tags.map(j=>j===0?Math.sqrt(2/B*b/4):j===1?-Math.sqrt(2/B*b/4):0);
 let norm=mode.reduce((a,x)=>a+x*x,0);mode=mode.map(x=>x/Math.sqrt(norm));
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 let flatP=dot(flat,Q(flat)),modeP=dot(mode,Q(mode));near(flatP,0,1e-13,"balanced chronology");near(modeP,1/b,1e-13,"optimized bright mode");
 const interference=[0,Math.PI/2,Math.PI].map(theta=>({theta,p:(1+Math.cos(theta))/2,marked:0.5}));
 return {exactAssertions:exact,numericalAssertions:numeric,maxNumericalComparisonError:maxErr,parameters:{k:1,g:1,K:1,Lambda:.3,kappa:1},plus,minus,symmetric,mixed,pure,finer,chronology:{flatP,modeP},interference,scope:"BigInt square identity finite controls; RK4 finite homogeneous Einstein-scalar example, not validated PDE/global stability evidence; analytic proofs separate."}
}
function hybrid(){
 function solve(J,gamma,m0,dt=.02,duration=1000){
  let C=J>=1?J:(1+J*J)/2, state=[m0,0,Math.sqrt(1-m0*m0),0,m0],maxNorm=0,maxIncrease=0;
  function energy(s){return .5*(s[0]**2+s[1]**2)-s[0]*s[4]-J*s[2]+C}
  function f(s){let [chi,p,x,y,z]=s;return [p,-gamma*p-chi+z,2*chi*y,-2*(chi*x-J*z),-2*J*y]}
  const add=(a,b,c)=>a.map((x,i)=>x+c*b[i]);
  let start=energy(state),prev=start;
  for(let i=0;i<Math.round(duration/dt);i++){
   let a=f(state),b=f(add(state,a,dt/2)),c=f(add(state,b,dt/2)),d=f(add(state,c,dt));
   state=state.map((x,i)=>x+dt*(a[i]+2*b[i]+2*c[i]+d[i])/6);
   maxNorm=Math.max(maxNorm,Math.abs(state.slice(2).reduce((sum,x)=>sum+x*x,0)-1));let e=energy(state);maxIncrease=Math.max(maxIncrease,e-prev);prev=e;
  }
  return {J,gamma,m0,dt,duration,start,final:energy(state),m:state[4],chi:state[0],maxNorm,maxIncrease};
 }
 let r=[solve(.3,.8,.2),solve(.3,.8,-.2),solve(.3,0,.2),solve(0,.8,.2),solve(.3,.8,.2,.01)];
 if(Math.abs(r[0].m-Math.sqrt(.91))>1e-4||Math.abs(r[1].m+Math.sqrt(.91))>1e-4||Math.abs(r[3].m-.2)>1e-12||Math.abs(r[2].start-r[2].final)>1e-6||Math.abs(r[4].m-r[0].m)>1e-5)throw Error("hybrid controls");
 return r
}
console.log(JSON.stringify({base:'129234acb83f00ba3f25647b67b89bcedcc143a2',...probe(),hybrid:hybrid()},null,2));
