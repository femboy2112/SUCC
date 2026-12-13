"use strict";
function probe(){
 let checks=0;const ck=(v,m)=>{if(!v)throw Error(m);checks++};
 const abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const F=(a,b=1n)=>{if(b===0n)throw Error("zero");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]},add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],fr=a=>F(mod(a[0],a[1]),a[1]),str=a=>a.join("/"),num=a=>Number(a[0])/Number(a[1]),lcm=(a,b)=>a/gcd(a,b)*b,zero=F(0n),one=F(1n);
 const dist=x=>{let t=fr(x);return le(t,F(1n,2n))?t:sub(one,t)};
 const G=x=>{let t=fr(x);return add(sub(mul(t,t),t),F(1n,6n))};
 const hCorr=x=>sub(one,mul(F(4n),dist(x)));
 const tent=x=>{let t=sub(one,mul(F(16n),dist(x)));return sub(t[0]>0n?t:zero,F(1n,16n))};
 function pair(v,w,K){let s=zero;for(let i=0;i<v.length;i++)for(let j=0;j<v.length;j++)s=add(s,mul(mul(w[i],w[j]),K(sub(v[i],v[j]))));return s}
 function stepIntegral(v,w){let points=[zero,one,...v.flatMap(x=>[fr(x),fr(add(x,F(1n,2n)))])];points=[...new Map(points.map(x=>[str(x),x])).values()].sort((a,b)=>le(a,b)?eq(a,b)?0:-1:1);let s=zero;for(let i=0;i+1<points.length;i++){let mid=mul(add(points[i],points[i+1]),F(1n,2n)),a=zero;for(let k=0;k<v.length;k++)a=add(a,le(fr(sub(mid,v[k])),F(1n,2n))?w[k]:neg(w[k]));s=add(s,mul(sub(points[i+1],points[i]),mul(a,a)))}return s}
 let U=zero,H=1n,V=[zero],raw=[zero];for(let n=1n;n<=63n;n++){U=mul(U,F(16n));for(let [a,d] of [[4n,8n*n-7n],[-2n,8n*n-4n],[-1n,8n*n-3n],[-1n,8n*n-2n]])U=add(U,F(a,d));H=lcm(lcm(H,3n),2n*n-1n);raw.push(fr(U));V.push(F(H*mod(U[0],U[1])/U[1],H))}
 for(let d=1n;d<=63n;d++)for(let i=0n;i<d;i++){let x=F(i,d);ck(eq(sub(G(x),mul(F(1n,4n),G(mul(F(2n),x)))),mul(F(1n,8n),hCorr(x))),"kernel identity")}
 const rows=[];
 function analyse(name,v,w){let E=pair(v,w,G),S=zero,gs=[];for(let j=0;j<8;j++){let q=v.map(x=>fr(mul(F(2n**BigInt(j)),x))),e=pair(q,w,hCorr);ck(eq(e,stepIntegral(q,w)),"independent step integral");ck(e[0]>=0n,"positivity");S=add(S,mul(F(1n,8n*4n**BigInt(j)),e));let r=v.map(x=>fr(mul(F(2n**BigInt(j+1)),x))),tail=mul(F(1n,4n**BigInt(j+1)),pair(r,w,G));ck(eq(E,add(S,tail)),"exact finite decomposition");gs.push(e);if(j===3){let p=pair(v,w,tent);ck(eq(S,sub(E,mul(F(1n,256n),pair(r,w,G)))),"primitive");ck(p[0]>=0n&&le(p,mul(F(32n),S)),"primitive upper");ck(le(S,p),"weaker rational lower");rows.push({name,N:v.length,J:str(E),primitive:str(S),p:str(p),grades:gs.map(str),Japprox:num(E),pApprox:num(p)})}}}
 for(let B of [2,4,8,16,32])analyse("selected B="+B,V.slice(B,2*B),Array(B).fill(F(1n,BigInt(B))));
 analyse("lock",[zero],[one]);analyse("uniform grid",Array.from({length:16},(_,i)=>F(BigInt(i),16n)),Array(16).fill(F(1n,16n)));analyse("signed",[F(1n,7n),F(2n,9n),F(4n,15n)],[F(1n),F(-2n),F(1n)]);
 const A=[0,1,4],B=[0,10,22],q=101;const X=A.flatMap(a=>B.map(b=>(a+b+q)%q)).sort((a,b)=>a-b),Y=A.flatMap(a=>B.map(b=>(a-b+q)%q)).sort((a,b)=>a-b);
 function counts(a){let c=Array(q).fill(0);for(let x of a)for(let y of a)c[(x-y+q)%q]++;return c}
 ck(counts(X).every((n,i)=>n===counts(Y)[i]),"homometric");for(let s=0;s<q;s++)for(let sign of [-1,1])ck(X.map(a=>(sign*a+s+q)%q).sort((a,b)=>a-b).join()!=Y.join(),"not congruent");
 const fibers=[];
 for(let Q of [15,17,255,765,4095,4369]){let m=BigInt(Q),minus=new Set,plus=new Set,joint=new Set;for(let i=0n;i<m;i++){let a=mod(15n*i,m),b=mod(17n*i,m);minus.add(a.toString());plus.add(b.toString());joint.add(a+","+b);ck(mod(8n*b-9n*a,m)===i,"Bezout decoder");ck(mod(2n*i,m)===mod(b-a,m),"signed difference")}
 ck(joint.size===Q,"joint injective");ck(minus.size===Number(m/gcd(m,15n))&&plus.size===Number(m/gcd(m,17n)),"fiber count");fibers.push({Q,minus:minus.size,plus:plus.size,joint:joint.size})}
 let D=[],fact=1n;for(let n=1n;n<=3n;n++){fact*=n;for(let a=0n;a<fact*fact;a++)D.push(F(1n,fact))}
 for(let i=0;i<D.length;i++)for(let j=0;j<D.length;j++){let mir=div(D[j],D[i]);ck(eq(mul(D[i],mir),D[j]),"EPR mirror amplitude");ck(eq(mul(mir,div(D[i],D[j])),one),"double mirror");let half=div(D[i],D[j]);ck(eq(mul(half,D[j]),D[i]),"Tomita amplitude");ck(eq(mul(mul(half,half),mul(mir,mir)),one),"reciprocal modular eigenvalue")}
 // Complete the interrupted ATLANTIS all-sheet primitive spectral inversion. Exact formal phase polynomials, not trigonometric rounding.
 const pow=n=>16n**BigInt(n);
 function accum(D,z,c){let k=str(fr(z));D.set(k,add(D.get(k)||zero,c));if(D.get(k)[0]===0n)D.delete(k)}
 const same=(D,E)=>D.size===E.size&&[...D].every(([k,v])=>E.has(k)&&eq(v,E.get(k)));
 let tomography=[];
 for(let [kind,v] of [["actual",raw],["lock",raw.map(()=>zero)],["dyadic alias",raw.map((x,n)=>fr(add(x,F(pow(n),pow(21)))))]]){
  let modes=0;
  for(let B of [4,8,16]){
   for(let m=B;m<2*B-1;m++)for(let r=1;r<2*B-m;r++){
    let k=pow(m)*(pow(r)-1n),D=new Map(),E=new Map();
    for(let i=B;i<2*B;i++)for(let j=i+1;j<2*B;j++){let d=pow(j)-pow(i);if(k%d)continue;let h=k/d;if(h%16n===0n)continue;ck(h%16n===1n,"primitive multiplier");accum(D,mul(F(h),sub(v[j],v[i])),F(1n,h*h))}
    let w=zero;
    for(let s=1;s<=r;s++)if(r%s===0){let h=(pow(r)-1n)/(pow(s)-1n);accum(E,mul(F(h),sub(v[m+s],v[m])),F(1n,h*h));if(s<r)w=add(w,F(1n,h))}
    ck(same(D,E),"exact all-sheet coefficient");ck(le(w,F(1n,15n)),"uniform inverse recursion contraction");
    for(let s=1;s<r;s++)if(r%s===0){let h=(pow(r)-1n)/(pow(s)-1n);accum(D,mul(F(h),sub(v[m+s],v[m])),F(-1n,h*h))}
    let Z=new Map();accum(Z,sub(v[m+r],v[m]),one);ck(same(D,Z),"triangular recovery");modes++;
   }
  }
  tomography.push({kind,modes})
 }
 return{checks,rows,fibers,homometry:{Q:q,X,Y},gammaDimension:D.length,tomography,scope:"Exact rational kernel, seam integration, finite odd-label arithmetic, Gamma coefficient checks and formal phase-polynomial tomography. No physical simulation or asymptotic cancellation."}
}
console.log(JSON.stringify(probe(),null,2));
