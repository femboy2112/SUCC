// Exact local null-derivative calibration and original BBP Green field checks.
function seamCalibrationProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)},abs=n=>n<0n?-n:n;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ck(b!==0n,"zero denom");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const z=Q(0),o=Q(1),add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],sum=a=>a.reduce(add,z),str=a=>a.join("/");
 const choose=(n,k)=>{if(k<0||k>n)return 0n;let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n-i+1)/BigInt(i);return r};
 let profiles=0,products=0,energy=0,charge=0,coarse=0,flux=0,wordChecks=0,primitive=0;
 for(let m=0;m<=9;m++)for(let seed=0;seed<5;seed++){
  let W=Array.from({length:m+1},(_,k)=>BigInt((k*k+7*k+13*seed)%19-9));let net=W.reduce((a,x)=>a+x,0n);if(net<=0n)W[0]+=1n-net;net=W.reduce((a,x)=>a+x,0n);
  let C=W.reduce((a,x)=>a+abs(x),0n),p=W.map(x=>Q(abs(x),C)),sg=W.map(x=>x<0n?Q(-1):o);
  // Scale all field values by sqrt(C/net); do all exact computations in unscaled rational coordinates.
  const scale2=Q(C,net);
  for(let mutant=0;mutant<5;mutant++){
    let f=W.map((_,k)=>mutant===0?o:Q(1+((k+mutant)%5),3)),g=f.map((v,k)=>div(sg[k],v));
    let mf=sum(p.map((w,k)=>mul(w,f[k]))),mg=sum(p.map((w,k)=>mul(w,g[k])));
    let dx=f.map(v=>sub(v,mf)),dy=g.map(v=>sub(v,mg));
    ck(eq(sum(p.map((v,k)=>mul(v,dx[k]))),z)&&eq(sum(p.map((v,k)=>mul(v,dy[k]))),z),"periodic primitives");
    ck(eq(mul(mf,sum(p.map((v,k)=>mul(v,dx[k])))),z)&&eq(mul(mg,sum(p.map((v,k)=>mul(v,dy[k])))),z),"zero integrated momentum");
    let Ef=mul(Q(1,2),add(sq(mf),sum(p.map((v,k)=>mul(v,sq(dx[k]))))));
    let Eg=mul(Q(1,2),add(sq(mg),sum(p.map((v,k)=>mul(v,sq(dy[k]))))));
    let E=mul(scale2,add(Ef,Eg));
    ck(le(scale2,E),"calibrated minimum");if(mutant===0)ck(eq(scale2,E),"sharp minimum");energy++;
    for(let k=0;k<=m;k++){ck(eq(mul(scale2,mul(p[k],mul(add(mf,dx[k]),add(mg,dy[k])))),Q(W[k],net)),"literal signed cell");products++}
    // Piecewise linear primitives have exact periodic value and derivative energy.
    let x=z,u=z,v=z;for(let k=0;k<=m;k++){u=add(u,mul(p[k],dx[k]));v=add(v,mul(p[k],dy[k]));x=add(x,p[k]);primitive++}
    ck(eq(x,o)&&eq(u,z)&&eq(v,z),"closed interval primitive");
  }
  // Marked word interval chart, ordered by chronological prefix.
  let cells=[];for(let b=0;b<2**m;b++){let k=b.toString(2).replace(/0/g,"").length;if(m===0)k=0;let w=div(p[k],Q(choose(m,k)));if(w[0])cells.push({b,k,w,s:sg[k]});wordChecks++}
  ck(eq(sum(cells.map(c=>c.w)),o),"word chart mass");
  let prior=z;
  for(let l=0;l<=m;l++){
    let G=new Map();for(let cell of cells){let j=cell.b>>(m-l),old=G.get(j)||[z,z];G.set(j,[add(old[0],cell.w),add(old[1],mul(cell.w,cell.s))])}
    let B=sum([...G.values()].map(([p,w])=>div(sq(w),p))),r=Array(l+1).fill(z),w=Array(l+1).fill(z);
    for(let [b,[p0,w0]] of G){let j=b.toString(2).replace(/0/g,"").length;if(!l)j=0;r[j]=add(r[j],p0);w[j]=add(w[j],w0)}
    let direct=z;for(let j=0;j<=l;j++){
     let h=sum(p.map((p0,k)=>mul(p0,Q(choose(k,j)*choose(m-k,l-j),choose(m,l)))));
     let u=sum(p.map((p0,k)=>mul(mul(p0,sg[k]),Q(choose(k,j)*choose(m-k,l-j),choose(m,l)))));
     ck(eq(h,r[j])&&eq(u,w[j]),"native count/word disintegration");if(h[0])direct=add(direct,div(sq(u),h));coarse++;
    }
    ck(eq(B,direct)&&le(prior,B),"conditional energy exact");if(l>0){let inc=z;let parent=new Map();for(let [b,[p0,w0]] of G){let j=b>>1,c=parent.get(j)||[z,z];parent.set(j,[add(c[0],p0),add(c[1],w0)])}for(let [b,[p0,w0]] of G){let [pp,ww]=parent.get(b>>1);inc=add(inc,mul(p0,sq(sub(div(w0,p0),div(ww,pp)))))}ck(eq(inc,sub(B,prior)),"orthogonal Haar increments");flux++}
    if(l===0)ck(eq(B,sq(Q(net,C))),"zero aperture energy");prior=B;
  }
  ck(eq(prior,o),"full sign access");
  ck(eq(mul(Q(1,2),mul(scale2,sub(o,sq(Q(net,C))))),mul(Q(1,2),sub(scale2,div(o,scale2)))),"sinh debt energy");charge++;profiles++;
 }
 // Original BBP zero-seeded rational forcing. Use actual phases in six finite prefix/shell Green computations.
 const frac=x=>Q((x[0]%x[1]+x[1])%x[1],x[1]);
 const B2=x=>add(sub(sq(x),x),Q(1,6));let U=z,tape=[];
 for(let n=1;n<=128;n++){let a=8n*BigInt(n)-7n,r=sub(sub(sub(Q(4,a),Q(2,a+3n)),Q(1,a+4n)),Q(1,a+5n));U=frac(add(mul(Q(16),U),r));tape.push(U)}
 const cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 let bbpCases=0,bbpPairs=0,bbpIntervals=0,bbpRows=[];
 for(let B of [4,8,16,32,64])for(let start of [0,B]){
  let a=tape.slice(start,start+B).sort(cmp),w=Q(1,B);ck(a.length===B,"literal BBP cells");
  // CDF(x)-x, include atom at zero. Its centered primitive derivative of mu-Haar has L2 norm J/2.
  let left=z,count=0,first=z,second=z,segments=[];
  for(let k=0;k<=B;k++){
    let right=k===B?o:a[k],ell=sub(right,left);
    if(ell[0]){let c=sub(Q(count,B),left),mid=sub(c,mul(Q(1,2),ell));first=add(first,mul(ell,mid));second=add(second,mul(ell,add(sq(mid),div(sq(ell),Q(12)))));segments.push([ell,mid]);bbpIntervals++}
    left=right;count++;
  }
  let G=sub(second,sq(first)),J=mul(Q(2),G),pair=z;
  for(let x of a)for(let y of a){pair=add(pair,B2(frac(sub(x,y))));bbpPairs++}
  pair=div(pair,Q(B*B));ck(eq(pair,J),"BBP primitive vs independent Bernoulli pair");
  ck(le(Q(1,6*B*B),J),"finite support Green floor");
  let H=mul(Q(1,2),G);ck(eq(H,div(J,Q(4))),"local field energy");
  bbpRows.push({B,start:1+start,Japprox:Number(J[0]*10n**14n/J[1])/1e14});bbpCases++;
 }
 return {profiles,products,energy,charge,coarse,flux,wordChecks,primitive,bbpCases,bbpPairs,bbpIntervals,bbpRows,scope:"Exact BigInt rational synthetic signed sheets and original zero-seeded rational BBP phases through clock128; no selected asymptotic, no zero locations, no physical experiment."};
}
console.log(JSON.stringify(seamCalibrationProbe(),null,2));
