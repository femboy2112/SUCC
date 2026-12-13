"use strict";
function probe(){
 const abs=x=>x<0n?-x:x,mod=(a,m)=>(a%m+m)%m;function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const F=(a,b=1n)=>{if(b<0n){a=-a;b=-b}if(!b)throw Error("denominator");let g=gcd(a,b);return[a/g,b/g]},add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],fr=a=>F(mod(a[0],a[1]),a[1]),num=a=>Number(a[0])/Number(a[1]),str=a=>a.join("/"),lcm=(a,b)=>a/gcd(a,b)*b;
 const zero=F(0n),one=F(1n),sq=a=>mul(a,a);let exact=0,numeric=0,maxResidual=0;
 const ck=(v,m)=>{if(!v)throw Error(m);exact++},near=(a,b,t,m)=>{let e=Math.abs(a-b);if(!Number.isFinite(e)||e>t)throw Error(m+" "+e+" "+a+" "+b);numeric++;maxResidual=Math.max(maxResidual,e)};
 function G(x){let t=fr(x);return add(sub(sq(t),t),F(1n,6n))}
 function K(x){return sub(G(x),mul(F(1n,256n),G(mul(F(16n),x))))}
 function charge(v,w){let m=new Map;for(let i=0;i<v.length;i++){let x=fr(v[i]),k=str(x);m.set(k,add(m.get(k)||zero,w[i]))}return [...m].filter(x=>x[1][0]!==0n).map(([k,w])=>({x:k.split("/").map(BigInt),w}))}
 function energy(v){let s=zero;for(let a of v)for(let b of v)s=add(s,mul(mul(a.w,b.w),K(sub(a.x,b.x))));return mul(F(1n,2n),s)}
 function diff(a,b){return charge([...a.map(x=>x.x),...b.map(x=>x.x)],[...a.map(x=>x.w),...b.map(x=>neg(x.w))])}
 function mesh(n){let q=16n;while(q<16n*BigInt(n*n))q*=4n;return q}
 function project(v,Q){let x=[],w=[];for(let a of v){let z=mul(F(Q),a.x),j=z[0]/z[1],t=sub(z,F(j));x.push(F(j,Q),F(j+1n,Q));w.push(mul(a.w,sub(one,t)),mul(a.w,t))}return charge(x,w)}
 function law(v){return charge(v,v.map(()=>F(1n,BigInt(v.length))))}
 let U=zero,H=1n,src=[zero];for(let n=1n;n<=101n;n++){U=mul(U,F(16n));for(let [a,d] of [[4n,8n*n-7n],[-2n,8n*n-4n],[-1n,8n*n-3n],[-1n,8n*n-2n]])U=add(U,F(a,d));H=lcm(lcm(H,3n),2n*n-1n);src.push(F(H*mod(U[0],U[1])/U[1],H))}
 let meshRows=[];
 for(let B of [1,2,4,8,16])for(let kind of ["actual","lock","cluster"]){let v=law(kind==="actual"?src.slice(B,2*B):kind==="lock"?Array(B).fill(zero):Array.from({length:B},(_,j)=>F(BigInt(j),257n))),Q=mesh(B),p=project(v,Q),c=project(v,Q*2n),M=energy(v),P=energy(p),C=energy(c),r=energy(diff(v,p)),d=energy(diff(c,p));
 ck(eq(M,add(P,r)),"mesh Pythagoras");ck(eq(C,add(P,d)),"nested Pythagoras");ck(le(zero,r)&&le(r,F(1n,Q)),"residual bound");ck(le(P,C)&&le(C,M),"monotone mesh");meshRows.push({B,kind,Q:String(Q),M:str(M),P:str(P),res:str(r),detail:str(d)});
 }
 for(let l=1n;l<=12n;l++)for(let a=-5n;a<=5n;a++){let L=F(l,17n),d=F(a,13n),sl=div(mul(F(2n),d),L);ck(eq(mul(F(1n,2n),mul(L,sq(sl))),div(mul(F(2n),sq(d)),L)),"midpoint energy")}
 const L=48,ks=Array.from({length:L},(_,i)=>i+1).filter(k=>k%16),dim=2*ks.length,zeros=()=>Array(dim).fill(0),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 function feat(v){let out=[];for(let k of ks){let re=0,im=0;for(let a of v){let t=-2*Math.PI*num(fr(mul(F(BigInt(k)),a.x)));re+=num(a.w)*Math.cos(t);im+=num(a.w)*Math.sin(t)}out.push(re/(Math.sqrt(2)*Math.PI*k),im/(Math.sqrt(2)*Math.PI*k))}return out}
 function setup(kind){let seq=kind==="lock"?src.map(()=>zero):src,pre=[zeros()],aud=new Map;
 for(let n=1;n<=101;n++)pre.push(feat(project(law(seq.slice(1,n+1)),mesh(n))));
 for(let B=1;2*B<=101;B*=2){let a=feat(project(law(seq.slice(B,2*B)),mesh(B))),M=dot(a,a),s0=0;for(let i=0;i<ks.length;i++)s0+=(a[2*i]**2+a[2*i+1]**2)/ks[i]**2;aud.set(2*B,48*M+.75*s0)}
 return {pre,aud}
 }
 const setups={actual:setup("actual"),lock:setup("lock")};
 const s=t=>t*t*(3-2*t),ds=t=>6*t*(1-t),dl=t=>8*t*(1-t)*(1-2*t);
 const Aint=t=>64*(t**3/3-1.5*t**4+13*t**5/5-2*t**6+4*t**7/7);
 near(Aint(1),32/105,1e-13,"audit loop integral");
 for(let t of [.1,.3,.5,.8])near(64*(t*t-6*t**3+13*t**4-12*t**5+4*t**6),dl(t)**2,1e-13,"audit polynomial");
 function simulate(kind,audit,dt,T,P0){
 let {pre,aud}=setups[kind],y=[1,P0,...zeros(),0,0,0],E0=Math.sqrt(1+P0*P0)-1;
 const Aenv=(3/2*(2*Math.sqrt(85/1024)+.75))**2*Math.PI**2/6;
 function fields(x){let n=Math.max(1,Math.floor(x)),t=x-n,aa=pre[n-1],bb=pre[n];if(!aa||!bb)throw Error("source aperture");let f=aa.map((a,i)=>a+s(t)*(bb[i]-a)),df=aa.map((a,i)=>ds(t)*(bb[i]-a)),g=audit?(aud.get(n)||0)*dl(t)**2:0;return{f,df,g}}
 function A(x){let n=Math.floor(x),ans=0;if(audit)for(let [j,c] of aud)if(j<n)ans+=c*Aint(1);else if(j===n)ans+=c*Aint(x-n);return ans}
 function calc(y){let x=y[0],P=y[1],q=y.slice(2,2+dim),{f,df,g}=fields(x),v=P/Math.sqrt(1+P*P),qd=f.map((a,i)=>a-q[i]),rec=-dot(qd,df),E=Math.sqrt(1+P*P)-1+dot(qd,qd)/2;
 return {f:[v,rec-g*v,...qd,dot(qd,qd)+g*v*v,rec,Math.abs(rec)],E,qd}}
 let maxE=0,maxI=0,minP=P0,steps=Math.round(T/dt),snap=[];
 const plus=(a,b,c)=>a.map((x,i)=>x+c*b[i]);
 for(let j=1;j<=steps;j++){let a=calc(y).f,b=calc(plus(y,a,dt/2)).f,c=calc(plus(y,b,dt/2)).f,d=calc(plus(y,c,dt)).f;y=y.map((z,i)=>z+dt*(a[i]+2*b[i]+2*c[i]+d[i])/6);
 let z=calc(y);maxE=Math.max(maxE,Math.abs(z.E+y[2+dim]-E0));maxI=Math.max(maxI,Math.abs(y[1]+A(y[0])-y[3+dim]-P0));minP=Math.min(minP,y[1]);if(j%Math.round(20/dt)===0)snap.push({t:j*dt,X:y[0],P:y[1],Eout:y[2+dim],lag:Math.sqrt(dot(z.qd,z.qd))})}
 near(maxE,0,2e-6,"energy ledger");near(maxI,0,2e-6,"impulse ledger");near(Math.max(0,y[4+dim]-Aenv),0,1e-10,"envelope");ck(minP>=-1e-7,"forward probe scope");
 return {kind,audit,dt,T,P0,X:y[0],P:y[1],Eout:y[2+dim],auditImpulse:A(y[0]),recImpulse:y[3+dim],recAbs:y[4+dim],Aenv,maxE,maxI,minP,snap}}
 let runs=[simulate("actual",true,.01,80,3),simulate("actual",true,.005,80,3),simulate("actual",true,.0025,80,3),simulate("lock",true,.01,80,3),simulate("lock",false,.01,80,3),simulate("actual",false,.01,80,3)];
 near(runs[1].X,runs[2].X,1e-4,"finer refinement X");near(runs[1].P,runs[2].P,1e-5,"finer refinement P");ck(Math.abs(runs[1].X-runs[2].X)<Math.abs(runs[0].X-runs[1].X),"refinement improves");ck(runs[3].X<runs[4].X,"lock audit separation");ck(runs[4].X>40,"lock reconstruction continues");
 const plusc=(a,b)=>[a[0]+b[0],a[1]+b[1]],scale=(a,t)=>[a[0]*t,a[1]*t],ic=a=>[-a[1],a[0]],inner=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]-a[1]*b[0]],cn=a=>inner(a,a)[0];
 let geometry=[];
 for(let j=0;j<5;j++){
  let k=[1,2,5],c=k.map((k,i)=>[.05*(i+1),.03*Math.sin(j+i)]),d=k.map((k,i)=>[.02*Math.cos(j+i),.04*(i+1)]),e=k.map((k,i)=>[-.01*(i+1),.03*Math.cos(j+2*i)]),a={d,s:.7-j*.1,f:.2+j*.1,t:.3},b={d:e,s:-.4,f:.5,t:-.2},s0=c.reduce((z,x)=>z+cn(x),0),vac=Math.sqrt(1-s0),M=c.reduce((z,x,i)=>z+k[i]**2*cn(x),0),beta=c.reduce((z,x,i)=>z+k[i]*cn(x),0),VS=M+s0/160-beta**2,VF=48*M+.75*s0;
  function pre(v){let z=v.d.reduce((z,x,i)=>plusc(z,inner(c[i],x)),[0,0]);return {dv:-z[0]/vac,mean:z[1],g:v.d.reduce((z,x)=>z+cn(x),0)+z[0]**2/(1-s0)-z[1]**2,db:2*v.d.reduce((z,x,i)=>z+k[i]*inner(c[i],x)[0],0)}}
  let pa=pre(a),pb=pre(b),N=2048;
  function quadr(v,w,sgn,theta=true){let pv=pre(v),pw=pre(w),dv=[pv.dv,sgn*(theta?v.t:0)*vac],dw=[pw.dv,sgn*(theta?w.t:0)*vac],ip=inner(dv,dw),iv=scale(dv,vac),iw=scale(dw,vac);
   for(let i=0;i<k.length;i++)for(let n=0;n<N;n++){let t=-.25+.5*(n+.5)/N,p=k[i]+t,g=Math.sqrt(6)*(1-4*Math.abs(t)),gp=-4*Math.sqrt(6)*Math.sign(t),weight=.5/N,psi=scale(c[i],g);
    function deriv(v){return plusc(plusc(scale(v.d[i],g),scale(c[i],-v.f*(p*gp+g/2))),scale(ic(psi),sgn*(p*v.s+(theta?v.t:0))))}
    let x=deriv(v),y=deriv(w);ip=plusc(ip,scale(inner(x,y),weight));iv=plusc(iv,scale(inner(psi,x),weight));iw=plusc(iw,scale(inner(psi,y),weight))}
   return {ip,iv,iw,Q:plusc(ip,scale(inner(iv,iw),-1))}}
  let x=quadr(a,a,1),y=quadr(a,a,-1),mean=scale(plusc(x.iv,y.iv),.5),actual=(x.ip[0]+y.ip[0])/2-cn(mean),want=pa.g+VS*a.s*a.s+VF*a.f*a.f+(a.t+beta*a.s)**2;near(actual,want,2e-6,"varying metric");
  let xp=quadr(a,b,1,false),xm=quadr(a,b,-1,false),curv=xp.Q[1]-xm.Q[1],expected=pa.db*b.s-pb.db*a.s+beta*(a.f*b.s-b.f*a.s);
  near(curv,expected,2e-6,"varying curvature");geometry.push({case:j,metric:actual,expectedMetric:want,curvature:curv,expectedCurvature:expected})
 }
 return{exact,numeric,maxResidual,meshRows,runs,geometry,scope:"Exact finite rational mesh/hat replay; floating finite Fourier, reduced RK4, and direct varying-packet quadrature only; actual source through 101; no asymptotic cancellation."}
}
console.log(JSON.stringify(probe(),null,2));
