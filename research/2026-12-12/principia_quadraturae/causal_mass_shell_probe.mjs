// Exact rational causal-square transport and radix-four spectral shell.
function causalMassProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
 const q=(a,b=1n)=>{if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b));
 const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]);
 const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sum=a=>a.reduce(add,q(0n)),sq=a=>mul(a,a);
 const one=q(1n),zero=q(0n),two=q(2n),half=q(1n,2n);
 const compose=(v,u)=>[mul(v[0],u[0]),add(mul(v[0],u[1]),v[1])];
 const inverse=u=>[div(one,u[0]),div(neg(u[1]),u[0])];
 const act=(u,n)=>add(mul(u[0],n),u[1]);
 const eqmap=(u,v)=>eq(u[0],v[0])&&eq(u[1],v[1]);
 function push(u,g){let [a,b]=u,[x,y,z]=g;return [add(add(mul(a,x),mul(two,mul(b,y))),div(mul(sq(b),z),a)),add(y,div(mul(b,z),a)),div(z,a)]}
 const det=g=>sub(mul(g[0],g[2]),sq(g[1]));
 const ep=g=>[mul(half,add(g[0],g[2])),mul(half,sub(g[0],g[2])),g[1]];
 const eqg=(u,v)=>u.every((a,i)=>eq(a,v[i]));
 const gram=(x,y)=>[add(sq(x),sq(y)),add(x,y),two];
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 function word(n,m){let x=n,X=1n,G=1n,B=0n,bits=[];for(let i=0;i<m;i++){
   let e=x%2n;bits.push(Number(e));B=(e?3n:1n)*B+e*X;G*=e?3n:1n;X*=2n;x=T(x)}
   return {x,X,G,B,bits,map:[q(G,X),q(B,X)]}
 }
 let words=0,gramChecks=0,cospans=0,balanced=0,composition=0,cycleControls=0,swapChecks=0,operatorChecks=0,adjointChecks=0,diracChecks=0;
 for(let m=0;m<=12;m++){
  const X=2n**BigInt(m), groups=new Map();
  for(let n=X;n<2n*X;n++){
   const u=word(n,m),v=word(n+X,m);
   ck(u.bits.join("")===v.bits.join("")&&v.x-u.x===u.G,"source cylinder");
   const g=gram(q(n),q(n+X)),h=push(u.map,g),direct=gram(q(u.x),q(v.x)).map(x=>div(x,u.map[0]));
   ck(eqg(h,direct)&&eq(det(g),q(X*X))&&eq(det(h),det(g)),"actual two-source Gram");
   const [E,P,Q]=ep(h);ck(eq(sub(sub(sq(E),sq(P)),sq(Q)),det(g)),"mass shell");
   const reset=gram(q(u.x),q(v.x));ck(eq(det(reset),mul(sq(u.map[0]),det(g))),"renormalized determinant");
   const split=Math.floor(m/2),a=word(n,split),b=word(a.x,m-split);
   ck(eqmap(compose(b.map,a.map),u.map)&&eqg(push(b.map,push(a.map,g)),h),"chronological composition");
   let key=u.x+":"+u.G,prev=groups.get(key);
   if(prev){const vmap=compose(inverse(prev.u.map),u.map);
    ck(eq(vmap[0],one)&&eq(act(vmap,q(n)),q(prev.n)),"balanced shear");
    ck(eq(vmap[1],q(u.B-prev.u.B,u.G)),"carry momentum");balanced++;
   }else groups.set(key,{n,u});
   words++;gramChecks+=3;composition++;
  }
 }
 const reports=Array.from({length:64},(_,i)=>Array.from({length:20},(_,j)=>word(BigInt(i+1),j)));
 for(let i=0;i<64;i++)for(let j=0;j<64;j++){
  let edges=[];
  for(let a=0;a<7;a++)for(let b=0;b<7;b++)if(reports[i][a].x===reports[j][b].x){
   const u=reports[i][a],v=reports[j][b],h=compose(inverse(v.map),u.map);
   ck(eq(act(h,q(BigInt(i+1))),q(BigInt(j+1))),"exact actual cospan");
   for(let d of [1,3]){
    const uu=reports[i][a+d],vv=reports[j][b+d];
    ck(uu.x===vv.x&&eqmap(h,compose(inverse(vv.map),uu.map)),"suffix gauge cancellation");
   }
   edges.push({a,b,h});cospans++;
  }
  if(edges.length>1){let h=compose(edges[1].h,inverse(edges[0].h));ck(eq(act(h,q(BigInt(j+1))),q(BigInt(j+1))),"loop fixes anchor");cycleControls++}
 }
 for(let i=0;i<32;i++)for(let j=0;j<32;j++)for(let k=0;k<12;k++){
  let a=reports[i][k],hits=[];
  for(let b=0;b<7;b++)if(reports[j][b].x===a.x)hits.push(b);
  if(!hits.length)continue;
  let b=hits[0];
  for(let c=0;c<7;c++)for(let l=0;l<12;l++)if(reports[j][c].x===reports[l][0].x){
   const h=compose(inverse(reports[j][b].map),a.map),h2=reports[j][c].map;
   const A=k+Math.max(0,c-b),B=Math.max(0,b-c);
   ck(reports[i][A].x===reports[l][B].x,"glue endpoints");
   ck(eqmap(compose(h2,h),compose(inverse(reports[l][B].map),reports[i][A].map)),"glue holonomy");composition++;
  }
 }
 const ev=[q(1n,2n),zero],od=[q(3n,2n),q(1n,2n)];
 const uv=compose(ev,od),vu=compose(od,ev);
 ck(eq(uv[0],vu[0])&&eq(sub(uv[1],vu[1]),q(-1n,4n)),"swap carry");
 ck(eqmap(compose(uv,inverse(vu)),[one,q(-1n,4n)]),"commutator");
 for(let n=1n;n<=256n;n++){
  const u=word(n,2);ck(eq(act(u.map,q(n)),q(u.x)),"actual branch order");swapChecks++;
 }
 const loop=word(1n,2).map;
 ck(eqmap(loop,[q(3n,4n),q(1n,4n)])&&!eqmap(loop,[one,zero])&&eq(act(loop,one),one),"trivial cycle holonomy");
 for(let m=0;m<=5;m++){
  const N=3**m,R=t=>(4*t+1)%N;
  let rinv=Array(N);for(let t=0;t<N;t++)rinv[R(t)]=t;
  const U=f=>f.map((_,t)=>f[R(t)]),Ut=f=>f.map((_,t)=>f[rinv[t]]);
  const norm=f=>sum(f.map(sq)),minus=(f,g)=>f.map((v,t)=>sub(v,g[t]));
  const dot=(f,g)=>sum(f.map((v,t)=>mul(v,g[t])));
  const scal=(c,f)=>f.map(v=>mul(c,v));
  const B=f=>{let b=Array(3*N).fill(zero);for(let t=0;t<N;t++){b[3*t+1]=f[t];b[(2*(3*t+1))%(3*N)]=mul(two,f[t])}return b};
  const Bt=g=>Array.from({length:N},(_,t)=>mul(q(1n,3n),add(g[3*t+1],mul(two,g[(2*(3*t+1))%(3*N)]))));
  for(let j=0;j<8;j++){
   const g=Array.from({length:N},(_,t)=>q(BigInt((t*t+7*t+11*j)%31-15),BigInt(j+1)));
   const f=minus(scal(q(4n,3n),Ut(g)),scal(q(1n,3n),g));
   const P=scal(q(2n,3n),minus(U(g),g));
   ck(eq(norm(f),add(norm(g),norm(P))),"exact operator mass shell");
   ck(eq(mul(q(1n,3n),norm(B(g))),mul(q(5n,3n),norm(g))),"species gain");
   ck(eq(sub(mul(q(1n,3n),norm(B(g))),norm(f)),sub(mul(q(2n,3n),norm(g)),norm(P))),"pressure identity");
   const test=Array.from({length:3*N},(_,t)=>q(BigInt((13*t+5*j)%17-8)));
   ck(eq(mul(q(1n,3n),dot(B(g),test)),dot(g,Bt(test))),"B normalized adjoint");
   ck(Bt(B(g)).every((v,t)=>eq(v,mul(q(5n,3n),g[t]))),"exact Bdag B");
   const Dt=h=>scal(q(2n,3n),minus(Ut(h),h));
   const h=g.map((_,t)=>q(BigInt((3*t+7*j)%23-11))),D=u=>scal(q(2n,3n),minus(U(u),u));
   const Dh=D(g),Dth=Dt(h),v1=g.map((v,t)=>add(v,Dth[t])),v2=Dh.map((v,t)=>sub(v,h[t]));
   const Dt2=Dt(v2),D1=D(v1),dd=Dt(Dh),ee=D(Dth);
   ck(v1.every((v,t)=>eq(add(v,Dt2[t]),add(g[t],dd[t])))&&v2.every((v,t)=>eq(sub(D1[t],v),add(h[t],ee[t]))),"Dirac square");
   operatorChecks++;adjointChecks+=2;diracChecks++;
  }
 }
 return {words,gramChecks,cospans,balanced,composition,cycleControls,swapChecks,operatorChecks,adjointChecks,diracChecks};
}
console.log(JSON.stringify(causalMassProbe(),null,2));
