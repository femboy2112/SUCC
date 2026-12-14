// Exact rational seam, masking, and polyphase transfer controls.
function probe(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const mod=(a,b)=>(a%b+b)%b;
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b===0n)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,Q(-b[0],b[1])),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],cmp=(a,b)=>{let z=a[0]*b[1]-b[0]*a[1];return z<0n?-1:z>0n?1:0},le=(a,b)=>cmp(a,b)<=0,abs=a=>Q(a[0]<0n?-a[0]:a[0],a[1]),sum=a=>a.reduce(add,Q(0)),floor=a=>(a[0]-mod(a[0],a[1]))/a[1],frac=a=>Q(mod(a[0],a[1]),a[1]);
 const B2=t=>add(sub(sq(t),t),Q(1,6));
 // 4 times the rational numerator polynomials of the two source sectors.
 let P=[0,-2,0,-1],M=[4,2,0,-1],num=Array(8).fill(0);
 for(let i=0;i<4;i++){num[i]+=4*(P[i]+M[i]);num[i+4]+=P[i]-M[i];}
 ok(num.join(",")===[16,0,0,-8,-4,-4,0,0].join(","),"kernel polynomial identity");
 let carryCells=0,carryEndpoints=0,carryWidths=0;
 const a=n=>sub(Q(1,8*n-7),Q(1,16*n-8)),c=n=>sub(Q(-1,8*n-3),Q(1,8*n-2));
 for(let n=2;n<=250;n++){
   const A=a(n),C=c(n),r=add(mul(Q(4),A),C);
   ok(cmp(r,Q(0))>0&&cmp(r,Q(1))<0&&cmp(A,Q(0))>0&&cmp(C,Q(0))<0,"source sign");
   let cuts=[Q(0),Q(1)];
   for(let i=1;i<=4;i++)cuts.push(div(sub(Q(i),A),Q(4)));
   for(let i=1;i<=16;i++)cuts.push(div(sub(Q(i),r),Q(16)));
   // Include seams of the second carry with the first digit fixed.
   cuts=cuts.sort(cmp).filter((x,i,arr)=>i===0||!eq(x,arr[i-1]));
   let W=Q(0),V=Q(0),X=Q(0),neg=Q(0);
   function classify(x){
     const y=add(mul(Q(4),x),A),j=floor(y),l=floor(add(mul(Q(4),frac(y)),C)),k=floor(add(mul(Q(16),x),r));
     ok(4n*j+l===k,"two-stage literal carry");
     if(j===4n)ok(l===-1n||l===0n,"compensating carry");
     ok((k===16n)===(j===4n&&l===0n),"hex overflow iff");
     return [j,l,k];
   }
   for(let i=0;i<cuts.length-1;i++){
     const l=cuts[i],u=cuts[i+1],dx=sub(u,l),[j,k,z]=classify(div(add(l,u),Q(2)));
     if(j===4n){W=add(W,dx);if(k===-1n)V=add(V,dx);}
     if(z===16n)X=add(X,dx);
     if(k===-1n)neg=add(neg,dx);
     classify(l);carryEndpoints++;carryCells++;
   }
   ok(eq(W,div(A,Q(4)))&&eq(V,div(abs(C),Q(16)))&&eq(X,div(r,Q(16))),"exact surviving/compensated widths");
   ok(eq(neg,div(abs(C),Q(4))),"negative seam width");
   carryWidths++;
 }
 // Period-two base-4 digit laws with uniform tail: exact CDF and primitive integration.
 let maskingCases=0,maskingCells=0,maskingRatios=[];
 function energy(g,L){let a=Q(0),b=Q(0);
   for(let i=0;i<L;i++){const x=g[i],y=g[i+1];a=add(a,add(x,y));b=add(b,add(add(sq(x),mul(x,y)),sq(y)));}
   return mul(Q(2),sub(div(b,Q(3*L)),sq(div(a,Q(2*L)))));
 }
 for(let den of [8,16,32,64,128])for(let depth=1;depth<=6;depth++){
   const e=Q(1,den),L=4**depth,scale=BigInt(den)**BigInt(depth);
   let w=[1n],v=[1n];
   for(let j=0;j<depth;j++){
     let s=j%2?-1:1;
     w=w.flatMap(x=>[1,-1,0,0].map(c=>x*BigInt(den/4+s*c)));
     v=v.flatMap(x=>[1,-1,0,0].map(c=>x*BigInt(den/4-s*c)));
   }
   let F=[Q(0)],G=[Q(0)],H=[Q(0)],u=0n,t=0n;
   for(let i=0;i<L;i++){
     u+=w[i];t+=v[i];
     F.push(sub(Q(u,scale),Q(i+1,L)));G.push(sub(Q(t,scale),Q(i+1,L)));
     H.push(div(add(F.at(-1),G.at(-1)),Q(2)));
     ok(le(abs(F.at(-1)),mul(Q(2),e))&&le(abs(G.at(-1)),mul(Q(2),e)),"single phase CDF");
     ok(le(abs(H.at(-1)),mul(Q(8,3),sq(e))),"pooled second-order masking");
     maskingCells++;
   }
   ok(u===scale&&t===scale,"normalized cylinder laws");
   let j=energy(F,L),p=energy(H,L);
   ok(le(mul(Q(49,484),sq(e)),j),"first harmonic Green lower bound");
   ok(le(p,mul(Q(128,9),sq(sq(e)))),"pooled Green quartic upper bound");
   if(depth===6)maskingRatios.push({den,individual:Number(j[0])/Number(j[1]),pooled:Number(p[0])/Number(p[1])});
   maskingCases++;
 }
 // Finite polyphase inverse: compare direct empirical kernel means and Jensen,
 // and the exact squared dual Green derivative envelope.
 let inverseCases=0,kernelChecks=0;
 const green=(pts,q)=>{
   let n=BigInt(pts.length),s=0n;
   for(let a of pts)for(let b of pts){let t=mod(a-b,q);s+=6n*t*t-6n*q*t+q*q;}
   return Q(s,6n*q*q*n*n);
 };
 for(let q of [13n,17n,31n,37n,65n])for(let B of [5,9,17])for(let a of [2n,4n,-4n]){
   let p=a===2n?4:2,mu=[],x=3n%q;
   for(let n=0;n<B;n++){mu.push(x);x=mod(16n*x,q);}
   let nu=[];for(let y of mu)for(let j=0;j<p;j++)nu.push(mod(a**BigInt(j)*y,q));
   let J=green(mu,q),Jnu=green(nu,q);
   let scale=sum(Array.from({length:p},(_,j)=>Q((a<0n?-a:a)**BigInt(j))));scale=div(scale,Q(p));
   ok(le(Jnu,mul(sq(scale),J)),"forward Green bound");
   for(let K=1;K<=4;K++){
     const kernel=y=>green(Array.from({length:K},(_,i)=>mod(16n**BigInt(i)*y,q)),q);
     let Mu=div(sum(mu.map(kernel)),Q(B)),Nu=div(sum(nu.map(kernel)),Q(nu.length));
     ok(le(Mu,mul(Q(p),Nu)),"positive pooled domination");
     let mix=mu.flatMap(y=>Array.from({length:K},(_,i)=>mod(16n**BigInt(i)*y,q)));
     ok(le(green(mix,q),Mu),"feature Jensen");
     let S=0n;for(let j=1;j<K;j++)for(let i=0;i<j;i++)S+=16n**BigInt(j)-16n**BigInt(i);
     const d=sub(Nu,Q(1,6*K)),bound=mul(Q(2n*S*S,3n*BigInt(K)**4n),Jnu);
     ok(le(sq(d),bound),"squared Green dual envelope");kernelChecks++;
   }
   inverseCases++;
 }
 return {carryCells,carryEndpoints,carryWidths,maskingCases,maskingCells,maskingRatios,inverseCases,kernelChecks};
}
console.log(JSON.stringify(probe(),null,2));
