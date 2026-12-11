"use strict";
function probe(){
 let exact=0;const ck=(c,m)=>{if(!c)throw Error(m);exact++};
 const abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const F=(n,d=1n)=>{if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}let g=gcd(n,d);return[n/g,d/g]},plus=(a,b)=>F(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>plus(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],str=a=>a.join("/"),lcm=(a,b)=>a/gcd(a,b)*b,fr=a=>F(mod(a[0],a[1]),a[1]),sum=a=>a.reduce(plus,F(0n));
 const O=F(0n),I=F(1n),sq=a=>mul(a,a),cube=a=>mul(sq(a),a);
 const s=n=>F(n-1n,n+1n),u=x=>div(plus(I,x),sub(I,x));
 const chord=(a,b,l)=>div(plus(a,b),plus(I,mul(sq(l),mul(a,b))));
 function point(s,l){let t=sub(I,mul(sq(l),sq(s)));return [mul(s,t),t,cube(s)]}
 function det(a,b,c){return sum([mul(a[0],sub(mul(b[1],c[2]),mul(b[2],c[1]))),mul(a[1],sub(mul(b[2],c[0]),mul(b[0],c[2]))),mul(a[2],sub(mul(b[0],c[1]),mul(b[1],c[0])))])}
 for(let a=1n;a<=32n;a++)for(let b=1n;b<=32n;b++){
   let x=s(a),y=s(b),prod=chord(x,y,I);
   ck(eq(prod,s(a*b)),"nodal multiplication");ck(eq(u(prod),F(a*b)),"inverse chart");
   let add=div(sub(plus(plus(I,x),y),mul(F(3n),mul(x,y))),sub(sub(sub(F(3n),x),y),mul(x,y)));
   ck(eq(add,s(a+b)),"same chart addition");
   for(let [p,q,l] of [[x,y,I],[F(a),F(b),O],[F(a,100n),F(b,100n),F(2n)]]){
    let r=neg(chord(p,q,l)),pts=[p,q,r].map(t=>point(t,l));
    for(let [X,Y,Z] of pts)ck(eq(mul(sq(Y),Z),plus(cube(X),mul(sq(l),mul(sq(X),Z)))),"cubic point");
    ck(eq(det(...pts),O),"collinearity");
    if(eq(p,q)){let d=[sub(I,mul(F(3n),mul(sq(l),sq(p)))),neg(mul(F(2n),mul(sq(l),p))),mul(F(3n),sq(p))];ck(eq(det(pts[0],d,pts[2]),O),"tangent")}
   }
   let slope=a+b,intercept=-a*b;
   for(let t of [a,b])ck(t*t===slope*t+intercept,"parabola secant");
   ck(slope*slope+4n*intercept===(a-b)**2n,"discriminant");
 }
 for(let n=1n;n<=64n;n++)for(let d=2n;d<=16n;d++){
   const S=x=>div(plus(I,x),sub(F(3n),x)),V=x=>chord(x,s(d),I);
   let a=V(S(s(n))),b=V(s(n));for(let k=0n;k<d;k++)b=S(b);
   ck(eq(a,b)&&eq(a,s(d*(n+1n))),"braid");
 }
 function mm(a,b){return a.map((r,i)=>b[0].map((_,j)=>r.reduce((z,x,k)=>z+x*b[k][j],0n)))}
 function M(a,c){return [[1n,0n,0n],[c,a,0n],[c*c,2n*a*c,a*a]]}
 for(let a=1n;a<=8n;a++)for(let b=1n;b<=8n;b++)for(let c=-4n;c<=4n;c++)for(let d=-4n;d<=4n;d++){
  ck(JSON.stringify(mm(M(a,c),M(b,d)),(_,v)=>typeof v==="bigint"?String(v):v)===JSON.stringify(M(a*b,a*d+c),(_,v)=>typeof v==="bigint"?String(v):v),"Sym2 affine composition")
 }
 const tau=n=>{let z=0n;for(let j=1;j<=n;j++)if(n%j===0)z++;return z};
 const N=18;let U=O,H=1n,V=[O],fac=[1n];for(let j=1;j<=N;j++){let n=BigInt(j);U=mul(U,F(16n));for(let [a,b] of [[4n,8n*n-7n],[-2n,8n*n-4n],[-1n,8n*n-3n],[-1n,8n*n-2n]])U=plus(U,F(a,b));H=lcm(lcm(H,3n),2n*n-1n);V.push(F(H*mod(U[0],U[1])/U[1],H));fac.push(fac[j-1]*n)}
 function K(a,b){let d=fr(sub(a,b));if(!le(d,F(1n,2n)))d=sub(I,d);let r=sub(I,mul(F(16n),d));return sub(r[0]>0n?r:O,F(1n,16n))}
 function block(v,a,b,w){let W=0n,Q=O;for(let j=a+1;j<=b;j++){W+=w(j);for(let k=a+1;k<=b;k++)Q=plus(Q,mul(F(w(j)*w(k)),K(v[j],v[k])))}return{W,C:div(Q,F(W)),V:sub(F(15n*W,16n),div(Q,F(W)))}}
 function hist(v,a,b,w){let H=1n;for(let i=a+1;i<=b;i++)H=lcm(H,v[i][1]);let k=v.slice(a+1,b+1).map(x=>x[0]*(H/x[1])),ev=[0n,H,...k.map(x=>mod(-16n*x,H))];ev=[...new Set(ev)].sort((a,b)=>a<b?-1:a>b?1:0);let W=0n,C=O;for(let i=a+1;i<=b;i++)W+=w(i);for(let t=0;t<ev.length-1;t++){let counts=Array(16).fill(0n);for(let i=0;i<k.length;i++)counts[Number(mod((16n*k[i]+ev[t])/H,16n))]+=w(a+1+i);let v=F(counts.reduce((s,x)=>s+x*x,0n),W);C=plus(C,mul(F(ev[t+1]-ev[t],H),sub(v,F(W,16n))))}return C}
 const datasets=[["BBP",V],["lock",Array(N+1).fill(O)]],rows=[];
 for(let [name,v] of datasets)for(let [weight,w] of [["unit",()=>1n],["fan",tau]]){
  const cache=new Map;for(let a=1;a<N;a++)for(let b=a+1;b<=N;b++){let r=block(v,a,b,w);ck(eq(r.C,hist(v,a,b,w)),"independent shared-origin histogram");cache.set(a+":"+b,r)}
  for(let a=1;a<N;a++)for(let k=a+1;k<N;k++)for(let b=k+1;b<=N;b++){let x=cache.get(a+":"+k),y=cache.get(k+":"+b),z=cache.get(a+":"+b);ck(le(plus(x.V,y.V),z.V),"coarsening")}
  for(let path of [[1,2,3,4,5,6],[1,2,6],[1,3,6],[1,6]]){
   let hidden=O,W=0n,C=O,area=0n,fanArea=0n;for(let i=1;i<path.length;i++){let a=path[i-1],b=path[i],r=cache.get(a+":"+b);hidden=plus(hidden,r.V);C=plus(C,r.C);W+=r.W;for(let k=a+1;k<b;k++){area+=BigInt((k-a)*(b-k));fanArea+=tau(k)*BigInt((k-a)*(b-k))}}
   ck(eq(plus(C,hidden),F(W*15n,16n)),"ledger");rows.push({name,weight,path,coherent:str(C),virtual:str(hidden),geometricGap:String(area),fanGap:String(fanArea)})
  }
 }
 for(let a=1;a<=N;a++)for(let b=a+1;b<=N;b++){let d=BigInt(b-a),z=0n;for(let k=a+1;k<b;k++)z+=BigInt((k-a)*(b-k));ck(z===(d*d*d-d)/6n,"chord residual");for(let k=a+1;k<b;k++){let x=BigInt(k-a),y=BigInt(b-k);ck((d*d*d-d)-(x*x*x-x)-(y*y*y-y)===3n*x*y*d,"gap splitting")}}
 const X=[0n,0n,3n,3n].map(n=>F(n,49n)),Y=[0n,1n,1n,4n].map(n=>F(n,49n));ck(eq(sum(X),sum(Y))&&eq(sum(X.map(sq)),sum(Y.map(sq))),"same two moments");const p=v=>div(sum(v.flatMap(a=>v.map(b=>K(a,b)))),F(BigInt(v.length*v.length)));ck(eq(p(X),F(351n,784n))&&eq(p(Y),F(381n,784n)),"different primitive tent");
 for(let n=1;n<=4;n++)for(let d=2;d<=3;d++)for(let e=2;e<=3;e++){if(n*d*e>N)continue;let W=(n,d)=>fac[n*d]**2n/(fac[n]**BigInt(2*d));ck(W(n,d*e)===W(n,d)**BigInt(e)*W(n*d,e),"Gamma replication cocycle")}
 // Discrete cumulative authentication cost: a fixed transported depth mark yields positive lower bound.
 // Exact half-phase controls (sin² pi/2 = 1); zero is dark, 2-adic alias is phase-only dark.
 function pk(x,z,k){let M=16n**BigInt(k);return fr(div(sub(x,F(mod(z,M))),F(M)))}
 let seeds=[["zero",O,0n],["real half",F(1n,2n),0n],["stable alias",O,8n],["deep stable alias",O,8n*16n**3n]];
 const marks=seeds.map(([name,x,z])=>{let a=[];for(let k=0;k<=7;k++)a.push(str(pk(x,z,k)));let first=a.findIndex(x=>x==="1/2");if(name==="zero")ck(a.every(x=>x==="0/1"),"zero marks");else ck(first>=0,"half-phase witness");return{name,marks:a,firstHalf:first}});
 return {exactAssertions:exact,rows,momentControl:{first:str(sum(X)),second:str(sum(X.map(sq))),pX:str(p(X)),pY:str(p(Y))},marks,scope:"Exact rational and BigInt identities only; no physical trajectory or asymptotic arithmetic calculation."}
}
console.log(JSON.stringify(probe(),null,2));
