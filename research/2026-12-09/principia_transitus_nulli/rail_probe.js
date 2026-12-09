"use strict";
function railProbe(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a||1n};
 const q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
 const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>{const c=sub(a,b)[0];return c<0n?-1:c>0n?1:0},assert=(c,m)=>{if(!c)throw Error(m)},eq=(a,b,m)=>assert(cmp(a,b)===0,m),z=q(0),o=q(1),h=q(1,2);
 const I=[[o,z],[z,o]],zero=[[z,z],[z,z]],mat=(a,b,c,d)=>[[a,b],[c,d]],A=(a,b)=>a.map((r,i)=>r.map((x,j)=>add(x,b[i][j]))),M=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,x,i)=>add(s,mul(x,b[i][j])),z))),sc=(a,s)=>a.map(r=>r.map(x=>mul(x,s))),tr=a=>a[0].map((_,j)=>a.map(r=>r[j])),det=a=>sub(mul(a[0][0],a[1][1]),mul(a[0][1],a[1][0])),inv=a=>sc(mat(a[1][1],neg(a[0][1]),neg(a[1][0]),a[0][0]),div(o,det(a))),meq=(a,b,m)=>a.forEach((r,i)=>r.forEach((x,j)=>eq(x,b[i][j],m))),v=(a,b)=>[[a],[b]];
 let frame=0,boost=0,rail=0,geo=0,connection=0,source=0;
 for(const F of [q(-3),q(-1,8),z,q(1,9),q(1),q(7,2)]) {
 const g=mat(neg(F),o,o,z),H=mat(o,z,F,neg(o)),K=v(o,z),R=v(z,o),W=M(H,K),L=v(o,mul(h,F)),n=v(z,neg(o));
 eq(det(g),q(-1),"metric regular");meq(M(H,H),I,"split involution");meq(M(M(tr(H),g),H),sc(g,q(-1)),"anti-isometry H");meq(M(tr(K),M(g,W)),[[z]],"static orthogonal");meq(M(tr(W),M(g,W)),[[F]],"static norm");meq(A(W,sc(K,q(-1))),sc(R,F),"oriented null");meq(M(H,L),L,"outgoing eigenrail");meq(M(H,n),sc(n,q(-1)),"ingoing eigenrail");frame+=8;
 const N=mat(neg(mul(h,F)),o,z,mul(h,F));meq(M(N,N),sc(I,mul(mul(h,F),mul(h,F))),"trace-free rank-one square");meq(M(tr(N),g),M(g,N),"self-adjoint rail");rail+=2;
 if(cmp(F,z)===0){meq(M(N,N),zero,"nilpotent");meq(M(N,R),K,"transverse to rail");meq(M(N,K),v(z,z),"rail killed");for(const s of [q(-2),q(1,3),q(2)]){const C=M(A(I,sc(N,s)),inv(A(I,sc(N,neg(s)))));meq(C,A(I,sc(N,mul(q(2),s))),"unipotent Cayley");rail++}rail+=3}
 for(const s of [q(-3,4),q(-1,7),z,q(1,3),q(9,10)]){const C=M(A(I,sc(H,s)),inv(A(I,sc(H,neg(s)))));meq(M(M(tr(C),g),C),g,"Lorentz Cayley");eq(det(C),o,"det");meq(M(C,L),sc(L,div(add(o,s),sub(o,s))),"outgoing boost");meq(M(C,n),sc(n,div(sub(o,s),add(o,s))),"ingoing boost");boost+=4}
 meq(M(A(I,H),L),sc(L,q(2)),"projective rail");meq(M(A(I,H),n),v(z,z),"projection kills complement");boost+=2;
 for(const kappa of [q(1),q(3),q(7),q(31)]){const GV=mat(kappa,z,mul(F,kappa),neg(kappa)),GX=mat(z,z,neg(kappa),z),dRL=v(z,kappa);
 meq(M(GV,L),sc(L,kappa),"null frame connection V");meq(A(dRL,M(GX,L)),v(z,z),"null frame connection x");meq(M(GV,n),sc(n,neg(kappa)),"ingoing connection");connection+=3;}
 }
 for(const E of [q(1,3),q(1),q(3,2),q(4)])for(const p of [div(E,q(2)),E,mul(E,q(2))]){const F=sub(mul(E,E),mul(p,p)),dv=div(o,add(E,p)),dx=neg(p),g=mat(neg(F),o,o,z),u=v(dv,dx);
 meq(M(tr(u),M(g,u)),[[q(-1)]],"infall norm");eq(sub(mul(F,dv),dx),E,"energy");if(cmp(F,z)===0){eq(dv,div(o,mul(q(2),E)),"horizon V speed");eq(div(dx,dv),neg(mul(q(2),mul(E,E))),"crossing slope");geo+=2}geo+=2}
 const c=x=>[div(sub(o,mul(x,x)),add(o,mul(x,x))),div(mul(q(2),x),add(o,mul(x,x)))],cm=(a,b)=>[sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0]))],con=a=>[a[0],neg(a[1])],ceq=(a,b,m)=>a.forEach((x,i)=>eq(x,b[i],m)),pow=(a,n)=>{let t=o;for(let j=0;j<n;j++)t=mul(t,a);return t};
 for(const t of [z,q(1,7),q(1,2),q(6,7),o])for(const tH of [q(1,3),q(1,2),q(9,10),o]){
 const a=sub(t,o),b=sub(tH,o),d=div(sub(a,b),add(o,mul(a,b))),C=cm(c(a),con(c(b)));ceq(C,c(d),"relative Cayley");assert(cmp(C[1],z)===cmp(t,tH),"relative phase orientation");source+=2;
 const P=sub(sub(sub(q(4),mul(q(2),pow(t,3))),pow(t,4)),pow(t,5)),D=sub(q(16),pow(t,8));
 const logR=sub(div(neg(mul(q(2),t)),sub(q(2),mul(t,t))),div(sub(mul(q(2),t),q(2)),add(sub(mul(t,t),mul(q(2),t)),q(2))));
 eq(div(P,D),div(add(div(q(2),add(o,mul(a,a))),logR),q(8)),"literal BBP radial angular source identity");source++;
 }
 const limits=[];for(const r of [2,3,7,16])for(const N of [64,256,1024,4096]){const k=2*r-1,yH=k/2,tH=Math.exp(-yH/N),t=Math.exp(-(yH+0.02)/N),d=(t-tH)/(1+(t-1)*(tH-1)),im=2*d/(1+d*d),deriv=-2*k*tH/(N*(1+(tH-1)**2));assert(im<0&&deriv<0,"phase diagnostic");limits.push({r,N,scaled_horizon_derivative:N*deriv,target:-2*k,relative_phase_im:im})}
 return {exact:{frame,boost,rail,geo,connection,source},floating_horizon_cayley:limits,scope:"Exact rational matrix and source identities; exponential/chart evaluations floating diagnostics."};
}
console.log(JSON.stringify(railProbe(),null,2));
