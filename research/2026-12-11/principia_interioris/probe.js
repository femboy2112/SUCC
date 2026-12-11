"use strict";
function probe(){
 const abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m;function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const F=(a,b=1n)=>{if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]},add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],fr=a=>F(mod(a[0],a[1]),a[1]),str=a=>a.join("/"),num=a=>Number(a[0])/Number(a[1]),lcm=(a,b)=>a/gcd(a,b)*b;
 const z=F(0n),one=F(1n),b=16n,sq=x=>mul(x,x),cube=x=>mul(sq(x),x),sum=a=>a.reduce(add,z),sort=a=>[...new Map(a.map(x=>[str(x),x])).values()].sort((a,b)=>eq(a,b)?0:le(a,b)?-1:1);
 let exact=0,numeric=0,maxResidual=0;
 function ck(x,m){if(!x)throw Error(m);exact++}
 function near(x,y,t,m){let e=Math.abs(x-y);if(!Number.isFinite(e)||e>t)throw Error(m+": "+e+" ("+x+","+y+")");numeric++;maxResidual=Math.max(maxResidual,e)}
 function G(x){let t=fr(x);return add(sub(sq(t),t),F(1n,6n))}
 function charge(v,w){let m=new Map;for(let i=0;i<v.length;i++){let k=str(fr(v[i]));m.set(k,add(m.get(k)||z,w[i]))}return [...m].filter(([,w])=>w[0]!==0n).map(([k,w])=>({x:k.split("/").map(BigInt),w})).sort((a,b)=>eq(a.x,b.x)?0:le(a.x,b.x)?-1:1)}
 function J(v){let s=z;for(let a of v)for(let c of v)s=add(s,mul(mul(a.w,c.w),G(sub(a.x,c.x))));return s}
 function project(v,mesh){let w=mesh.map(()=>z),end=[...mesh,one];for(let a of v){let i=mesh.length-1;for(let j=0;j<mesh.length;j++)if(le(a.x,end[j+1])){i=j;break}let t=div(sub(a.x,end[i]),sub(end[i+1],end[i]));w[i]=add(w[i],mul(a.w,sub(one,t)));let j=(i+1)%mesh.length;w[j]=add(w[j],mul(a.w,t))}
 return charge(mesh,w)}
 function meshHaar(mesh){let end=[...mesh,one],w=mesh.map((x,i)=>{let prev=i===0?sub(mesh.at(-1),one):mesh[i-1];return mul(F(1n,2n),sub(end[i+1],prev))});return charge(mesh,w)}
 function difference(v,w){return charge([...v.map(a=>a.x),...w.map(a=>a.x)],[...v.map(a=>a.w),...w.map(a=>neg(a.w))])}
 function split(mesh,v){let p=project(v,mesh),l=meshHaar(mesh),ext=J(difference(p,l)),total=J(v),end=[...mesh,one],res=z,unif=z,atomicRes=z;
 for(let i=0;i<mesh.length;i++){let a=end[i],h=sub(end[i+1],a),pts=v.filter(t=>!le(t.x,a)&&!le(end[i+1],t.x)).map(t=>({x:sub(t.x,a),w:t.w}));let at=z;
 for(let s of pts)for(let t of pts)at=add(at,mul(mul(s.w,t.w),mul(F(2n),sub(le(s.x,t.x)?s.x:t.x,div(mul(s.x,t.x),h)))));
 let cross=sum(pts.map(t=>mul(t.w,mul(t.x,sub(h,t.x)))));
 res=add(res,add(sub(at,mul(F(2n),cross)),mul(F(1n,6n),cube(h))));unif=add(unif,mul(F(1n,6n),cube(h)));atomicRes=add(atomicRes,at);
 }
 ck(eq(total,add(ext,res)),"mesh orthogonal split");ck(le(z,res),"positive residual");ck(le(ext,total),"projection monotonic");
 ck(eq(J(l),unif),"mesh Haar bubble");ck(eq(J(difference(v,p)),atomicRes),"atomic projection error");ck(eq(total,add(ext,res))&&le(z,atomicRes),"positive atomic remainder");
 return {J:str(total),exterior:str(ext),interior:str(res),meshHaar:str(unif),projectionError:str(atomicRes)}
 }
 let U=z,H=1n,V=[z];for(let n=1n;n<=63n;n++){U=mul(U,F(b));for(let [a,d] of [[4n,8n*n-7n],[-2n,8n*n-4n],[-1n,8n*n-3n],[-1n,8n*n-2n]])U=add(U,F(a,d));H=lcm(lcm(H,3n),2n*n-1n);V.push(F(H*mod(U[0],U[1])/U[1],H))}
 const rows=[],cases=[];
 for(let B of [2,4,8,16,32])cases.push({label:"BBP "+B,v:charge(V.slice(B,2*B),Array(B).fill(F(1n,BigInt(B))))});
 cases.push({label:"lock",v:charge([z],[one])},{label:"odd grid 17",v:charge(Array.from({length:17},(_,i)=>F(BigInt(i),17n)),Array(17).fill(F(1n,17n)))},{label:"odd cluster",v:charge(Array.from({length:16},(_,i)=>F(BigInt(i),257n)),Array(16).fill(F(1n,16n)))});
 for(let {label,v} of cases){for(let q of [3,5,9,17]){let mesh=Array.from({length:q},(_,i)=>F(BigInt(i),BigInt(q)));let r=split(mesh,v);rows.push({label,q,...r})}let mesh=sort([z,...v.map(t=>t.x)]);let r=split(mesh,v);ck(eq(r.interior.split("/").map(BigInt),r.meshHaar.split("/").map(BigInt)),"exact nodal interior");rows.push({label,q:"all nodes",...r})}
 function primitive(v){return charge([...v.map(a=>a.x),...v.flatMap(a=>Array.from({length:16},(_,j)=>add(a.x,F(BigInt(j),b))))],[...v.map(a=>a.w),...v.flatMap(a=>Array(16).fill(mul(a.w,F(-1n,b))))])}
 function stepDeltaIntegral(v,h){
  let events=sort([z,one,...v.flatMap(a=>[a.x,fr(sub(a.x,h))])]);let s=z,map=new Map;for(let a of v){for(let [x,w] of [[a.x,neg(a.w)],[fr(sub(a.x,h)),a.w]]){let k=str(x);map.set(k,add(map.get(k)||z,w))}}
  let mid=mul(F(1n,2n),add(events[0],events[1])),inc=z;for(let a of v){let d=fr(sub(a.x,mid));if(d[0]>0n&&le(d,h))inc=add(inc,a.w)}
  for(let i=0;i+1<events.length;i++){if(i)inc=add(inc,map.get(str(events[i]))||z);s=add(s,mul(sub(events[i+1],events[i]),sq(inc)))}return s
 }
 const contacts=[];
 for(let {label,v} of cases){let q=primitive(v),d=sum(v.map(a=>sq(a.w))),slope=mul(F(15n,16n),d);ck(eq(sum(q.map(a=>a.w)),z),"primitive mass");ck(eq(sum(q.map(a=>sq(a.w))),slope),"primitive contact diagonal");let gaps=q.map((a,i)=>sub(i+1===q.length?add(q[0].x,one):q[i+1].x,a.x)),min=gaps.reduce((a,c)=>le(a,c)?a:c);
 for(let f of [F(1n,3n),F(1n,2n),one]){let h=mul(min,f);ck(eq(stepDeltaIntegral(q,h),mul(h,slope)),"exact jump increment")}
 let mesh=sort([z,...q.map(a=>a.x)]),proj=project(q,mesh);ck(proj.length===q.length&&q.every((a,i)=>eq(a.x,proj[i].x)&&eq(a.w,proj[i].w)),"primitive nodal exact");
 let T=charge(v.map(a=>mul(F(b),a.x)),v.map(a=>a.w)),jp=sub(J(v),mul(F(1n,256n),J(T)));ck(jp[0]>0n,"primitive positive");if(q.length<=64)ck(eq(J(q),jp),"primitive pair identity");
 contacts.push({label,atoms:v.length,primitiveAtoms:q.length,slope:str(slope),gap:str(min),Jprim:str(jp),Japprox:num(jp)})
 }
 function power(v,k){let R=0,I=0;for(let a of v){let t=2*Math.PI*num(fr(mul(F(BigInt(k)),a.x)));R+=num(a.w)*Math.cos(t);I+=num(a.w)*Math.sin(t)}return R*R+I*I}
 const logsin=t=>Math.log(2*Math.abs(Math.sin(Math.PI*t)));
 const Rpart=t=>-logsin(t)+logsin(16*t)/16;
 function fp(v){let s=0;for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++)s+=2*num(v[i].w)*num(v[j].w)*Rpart(num(fr(sub(v[i].x,v[j].x))));return s}
 let spectral=[],packets=[];
 for(let {label,v} of cases){
  let d=num(sum(v.map(a=>sq(a.w)))),finite=fp(v),q=v.reduce((s,a)=>lcm(s,a.x[1]),1n);
  if(q<=10000n){
   let powers=Array.from({length:Number(q)},(_,i)=>power(v,i));
   for(let L of [1024,8192,32768]){let S=0,D=0;for(let k=1;k<=L;k++)if(k%16){S+=powers[k%powers.length]/k;D+=1/k}let err=Math.abs(S-d*D-finite);near(Math.max(0,err-Number(q)/L),0,1e-10,"hard cutoff bound");spectral.push({label,L,hard:S-d*D,finite,err,bound:Number(q)/L})}
   if(label==="odd grid 17")near(finite,-15/16*Math.log(17)/17,1e-12,"grid finite part");
   for(let eps of [.001,.0001]){let ren=0;for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++){let t=num(fr(sub(v[i].x,v[j].x))),corr=-.5*Math.log1p((Math.sinh(eps/2)/Math.sin(Math.PI*t))**2)+Math.log1p((Math.sinh(8*eps)/Math.sin(16*Math.PI*t))**2)/32;ren+=2*num(v[i].w)*num(v[j].w)*(Rpart(t)+corr)}
    let bd=Number(q)**2/8*(Math.sinh(eps/2)**2+Math.sinh(8*eps)**2/16);near(Math.max(0,Math.abs(ren-finite)-bd),0,1e-12,"Abel bound");
    let actual=0;for(let k=1;k<=Math.ceil(40/eps);k++)if(k%16)actual+=Math.exp(-eps*k)*(powers[k%powers.length]-d)/k;near(actual,ren,2e-10,"independent Abel spectral sum");
    spectral.push({label,eps,abel:ren,finite,err:Math.abs(ren-finite),bound:bd})}
  }
  let M=num(contacts.find(x=>x.label===label).Jprim.split("/").map(BigInt))/2,L=2048,M_L=0,beta=0,S0=0;
  for(let k=1;k<=L;k++)if(k%16){let w=power(v,k)/(2*Math.PI**2*k**4);S0+=w;beta+=k*w;M_L+=k*k*w}
  let tail=1/(2*Math.PI**2*L);near(Math.max(0,M_L-M,M-M_L-tail),0,1e-10,"positive second-moment cutoff bracket");
  let VS=M_L+S0/160-beta*beta,VF=48*M_L+.75*S0;
  near(Math.max(0,11*M_L/12-VS,VS-161*M_L/160,48*M_L-VF,VF-48.75*M_L),0,1e-12,"packet covariance bounds");
  near(Math.max(0,beta*beta/4-VS*VF),0,1e-12,"causal area");
  packets.push({label,L,M,M_L,beta,S0,VS,VF,tail})
 }
 const delta=F(1n,4n),C2=div(F(3n,2n),delta);
 const moment0=mul(mul(F(2n),C2),mul(delta,F(1n,3n)));
 const moment2=mul(mul(F(2n),C2),mul(cube(delta),F(1n,30n)));
 const deriv0=div(mul(F(2n),C2),delta),deriv2=mul(mul(F(2n),C2),mul(delta,F(1n,3n)));
 ck(eq(moment0,one)&&eq(moment2,F(1n,160n)),"bump moments");ck(eq(deriv0,F(48n))&&eq(deriv2,one),"bump derivative moments");
 return {exactAssertions:exact,numericalComparisons:numeric,maxResidual,rows,contacts,spectral,packets,scope:"Exact rational nodal and primitive contact checks, original BBP through 63; finite floating spectral sums and regularized packet moments; no physical apparatus or asymptotic cancellation."};
}
console.log(JSON.stringify(probe(),null,2));
