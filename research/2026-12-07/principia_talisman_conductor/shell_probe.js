// Run: node shell_probe.js
function shellProbe(){
 const ck=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b,lc=a=>a.reduce(lcm,1n);
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
 const fmt=a=>a.map(String).join("/"),cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ck(r===1n,"unit");return mod(x,m)}
 const end=1024,sv=new Uint8Array(8*end+1);let D=1n;
 for(let p=3;p<=8*end;p+=2)if(!sv[p]){for(let j=p*p;j<=8*end;j+=2*p)sv[j]=1;let v=p;while(v*p<=8*end)v*=p;D*=BigInt(v)}
 const X=[0n],Y=[0n],A=[0n],C=[0n],G=[1n];let lp=1n,lq=1n,x=0n,y=0n,anchor=0;
 for(let n=1;n<=end;n++){
   const t=BigInt(n),p=[2n*t-1n,4n*t-1n,8n*t-7n,8n*t-3n],q=[2n*t-1n,4n*t-3n,8n*t-5n,8n*t-1n];
   const f=(8n*(D/p[2])-D/p[0]-2n*(D/p[3])-D/p[1])/2n;
   const g=(4n*(D/q[1])+4n*(D/q[2])+D/q[0]-D/q[3])/2n;
   lp=lcm(lp,lc(p));lq=lcm(lq,lc(q));x=mod(16n*x+f,D);y=mod(16n*y+g,D);
   const h=gcd(lp,lq),a=lp/h,b=lq/h,L=lcm(lp,lq),z=(x-y)*L/D;
   ck(z*D===(x-y)*L,"joint exact");const al=mod(z*inv(b,a),a)*(D/lp),co=x-al;
   ck(al>=0n&&al*h<D&&co>=0n&&co%(D/h)===0n,"canonical cofactor");anchor++;
   X.push(x);Y.push(y);A.push(al);C.push(co);G.push(h)
 }
 function blocks(B){let a=[{l:B,p:0}];for(let n=B+1;n<2*B;n++){const ps=[4*n-3,4*n-1].filter(p=>p>4*B&&!sv[p]);if(ps.length)a.push({l:n,p:ps[0]})}for(let i=0;i<a.length;i++)a[i].r=i+1<a.length?a[i+1].l:2*B;return a}
 const bin=(x,m,u)=>Number(BigInt(m)*mod(x*u[1]+u[0]*D,D*u[1])/(D*u[1]));
 const hist=(arr,fn)=>{const z=new Map;for(const a of arr){const k=fn(a);z.set(k,(z.get(k)||0)+1)}return z};
 function dot(a,b){if(a.size>b.size)[a,b]=[b,a];let x=0n;for(const[k,v]of a)x+=BigInt(v)*BigInt(b.get(k)||0);return x}
 const b=16;function tab(words,q){return {all:hist(words,k=>k),av:hist(words,k=>Math.floor(k/b)),vc:hist(words,k=>k%(b*q)),v:hist(words,k=>Math.floor(k%(b*q)/b))}}
 function K(a,z){return 256n*dot(a.all,z.all)-16n*dot(a.av,z.av)-16n*dot(a.vc,z.vc)+dot(a.v,z.v)}
 function branch(words,q){const j=hist(words,k=>k),v=hist(words,k=>k%q);return BigInt(q)*(16n*dot(j,j)-dot(v,v))}
 let ledger=0,pairs=0,goodOrigins=0,badOrigins=0,unionChecks=0,bounds=0;
 const rows=[];
 for(const B of [63,127,259,509]){
   const bs=blocks(B),M=Math.max(...bs.map(a=>a.r-a.l));let qa=1,qm=1;
   while(qa*qa*256*M<=B)qa*=16;while(qm*16*M<=B)qm*=16;
   const kk=Math.floor((B/M)**0.25),qset=[...new Set([qa,qm,16,256])];
   for(const u of [[0n,1n],[1n,7n],[3n,17n]])for(const top of qset){
    let sums=0n,near=0n,diag=0n,far=0n,upper=0n,diagonal=0n,disagree=0,levels=0;
    const xs=[],cs=[];for(let n=B;n<2*B;n++){xs.push(bin(X[n],b*top,u));cs.push(bin(C[n],b*top,u));disagree+=Number(xs.at(-1)!==cs.at(-1));}
    if(disagree)badOrigins++;else goodOrigins++;
    const base=branch(cs.map(k=>Math.floor(k/top)),1),E=branch(cs,top);
    for(let q=1;q<top;q*=16){
      const words=cs.map(k=>Math.floor(k/(top/(b*q)))),all=tab(words,q),ts=bs.map(a=>tab(words.slice(a.l-B,a.r-B),q));
      const total=BigInt(q)*K(all,all),self=BigInt(q)*ts.reduce((z,a)=>z+K(a,a),0n);
      let local=0n;for(let i=0;i<ts.length;i++)for(let j=Math.max(0,i-kk);j<=Math.min(ts.length-1,i+kk);j++)local+=BigInt(q)*K(ts[i],ts[j]);
      ck(total>=0n&&self>=0n,"positive full and within block");ledger++;
      ck(self<=BigInt(q*(b-1)**2)*bs.reduce((s,a)=>s+BigInt(a.r-a.l)**2n,0n),"within block cost");bounds++;
      ck(abs(local)<=BigInt(q*(b-1)**2*(2*kk+1)*M*B),"near block cost");bounds++;
      if(B<=127){
        let z=0n;for(const a of words)for(const d of words){const av=Math.floor(a%(b*q)/b),dv=Math.floor(d%(b*q)/b);if(av===dv)z+=BigInt((b*Number(Math.floor(a/(b*q))===Math.floor(d/(b*q)))-1)*(b*Number(a%b===d%b)-1));pairs++}
        ck(BigInt(q)*z===total,"brute signed innovation");
      }
      ck(branch(words,b*q)-branch(words.map(k=>Math.floor(k/b)),q)===total,"adjacent grade flux");ledger++;
      sums+=total;diag+=self;near+=local;far+=total-local;upper+=BigInt(q*(b-1)**2*(2*kk+1)*M*B);diagonal+=BigInt(q*(b-1)**2*B);levels++;
    }
    ck(E===base+sums&&sums===near+far,"total signed grade ledger");ledger++;
    rows.push({B,blocks:bs.length,M,adjacent:kk,origin:fmt(u),q:top,adaptiveVanishing:top===qa,adaptiveBounded:top===qm,levels,rawCofactorDisagreements:disagree,base:fmt(R(base,B*B)),E:fmt(R(E,B*B)),withinInnovation:fmt(R(diag,B*B)),nearInnovation:fmt(R(near,B*B)),farInnovation:fmt(R(far,B*B)),nearAbsoluteBudget:fmt(R(upper,B*B)),diagonal:fmt(R(diagonal,B*B))});
   }
 }
 const unions=[];
 for(const B of [7,11,19]){
   const m=4096n;let intervals=[],length=0n;
   for(let n=B;n<2*B;n++){let l=m*A[n];ck(l<D,"single cell crossing");length+=l;if(l===0n)continue;const a=mod(-m*X[n],D),z=a+l;if(z<=D)intervals.push([a,z]);else intervals.push([a,D],[0n,z-D])}
   intervals.sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);const merged=[];
   for(const a of intervals){if(!merged.length||a[0]>merged.at(-1)[1])merged.push(a.slice());else if(a[1]>merged.at(-1)[1])merged.at(-1)[1]=a[1]}
   let len=merged.reduce((s,a)=>s+a[1]-a[0],0n);ck(len<=length&&length<=m*BigInt(B)*(D/G[B]),"union-of-seams bound");unionChecks++;
   const checks=[];
   const inputs=[[0n,1n],[1n,7n],[3n,17n]];
   if(merged.length){const v=merged[0];inputs.push([v[0]+v[1],2n*D*m])}
   let prev=0n;for(const v of [...merged,[D,D]]){if(v[0]>prev){inputs.push([v[0]+prev,2n*D*m]);break}prev=v[1]}
   for(const u of inputs){const z=mod(m*u[0],u[1]),inside=merged.some(a=>z*D>=a[0]*u[1]&&z*D<a[1]*u[1]);let nbad=0;for(let n=B;n<2*B;n++)nbad+=Number(bin(X[n],Number(m),u)!==bin(C[n],Number(m),u));ck(inside===(nbad>0),"exact exceptional origin membership");unionChecks++;checks.push({originBits:u[1].toString(2).length,bad:nbad})}
   // Retain only bit lengths for very large exact fractions in the display; exact source reproducible.
   unions.push({B,intervals:merged.length,unionLengthNumeratorBits:len.toString(2).length,denominatorBits:D.toString(2).length,upperBoundApprox:Number(length*10n**18n/D)/1e18,checks})
 }
 // Actual two-birth comparison ensemble on a small source window.
 let gridChecks=0,anchorPreservation=0,lowRegister=0,driftChecks=0,covChecks=0;
 const en=[];
 function counts(words,q){let h=hist(words,k=>k),v=hist(words,k=>k%q),a=Array(b*q).fill(0n);for(let k=0;k<a.length;k++)a[k]=BigInt(b*(h.get(k)||0)-(v.get(k%q)||0));return a}
 const norm=a=>a.reduce((s,v)=>s+v*v,0n);
 const vv=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0n);
 for(const B of [7,11]){
  const bs=blocks(B).filter(x=>x.p);ck(bs.length>=2,"two births");const [a,z]=bs,p=BigInt(a.p),r=BigInt(z.p),q=16,n1=a.r-a.l,n2=z.r-z.l,m=16n;const T=2n**12n;
  let sums1=Array(b*q).fill(0n),vecs=[],all2=0n,mean2=0n;
  function shifted(n,u,v=0n){
    const c1=mod(u*16n**BigInt(n-a.l),p)*(D/p);
    const c2=n<z.l?0n:mod(v*16n**BigInt(n-z.l),r)*(D/r);
    const off=c1+c2;
    ck(mod((X[n]+off)-(Y[n]+off),D)===mod(X[n]-Y[n],D)&&off*G[n]%D===0n,"common phase and tack preserved");anchorPreservation++;
    return mod(C[n]+off,D)
  }
  for(let u=0n;u<p;u++){
    let lift=T*mod(u*inv(T,p),p);ck(lift%T===0n&&mod(lift,p)===u,"charged binary-lift numerator");lowRegister++;
    const xs=[];for(let n=a.l;n<a.r;n++)xs.push(bin(shifted(n,u),b*q,[0n,1n]));const d=counts(xs,q);vecs.push(d);sums1=sums1.map((x,i)=>x+d[i]);
  }
  ck(norm(sums1)<=BigInt(n1*n1*b**3*q),"first grid drift");driftChecks++;
  let co1=0n,co2=0n,actual=0n;
  for(let u=0n;u<p;u++){
    const d1=vecs[Number(u)],M1=d1.map((x,i)=>p*x-sums1[i]),sum2=Array(b*q).fill(0n),vecs2=[];
    for(let v=0n;v<r;v++){
      const xs=[];for(let n=z.l;n<z.r;n++)xs.push(bin(shifted(n,u,v),b*q,[0n,1n]));let d2=counts(xs,q);vecs2.push(d2);for(let i=0;i<d2.length;i++)sum2[i]+=d2[i];
    }
    ck(norm(sum2)<=BigInt(n2*n2*b**3*q),"conditional second grid drift");driftChecks++;
    let cov=0n;
    for(let v=0n;v<r;v++){let d2=vecs2[Number(v)],M2=d2.map((x,i)=>r*x-sum2[i]);cov+=vv(M1,M2);co2+=norm(M2);all2+=norm(d2);gridChecks++}
    ck(cov===0n,"exact centered martingale cross cancellation");covChecks++;co1+=norm(M1);mean2+=norm(sum2);
  }
  en.push({B,firstPrime:String(p),secondPrime:String(r),firstSize:n1,secondSize:n2,firstCenteredNumerator:String(co1),secondCenteredNumerator:String(co2),secondMeanNumerator:String(mean2),allSecondNorms:String(all2)})
 }
 return{anchor,ledger,pairs,goodOrigins,badOrigins,unionChecks,bounds,gridChecks,anchorPreservation,lowRegister,driftChecks,covChecks,rows,unions,ensemble:en};
}
console.log(JSON.stringify(shellProbe(),null,2));
