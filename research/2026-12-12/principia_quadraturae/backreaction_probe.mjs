// Exact signed-sheet interaction, reversible conditional geometry and autonomous pointer controls.
import {readFileSync} from 'node:fs';
function backreactionProbe(source){
 const ck=(x,m)=>{if(!x)throw Error(m)},abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ck(b!==0n,"den");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const z=Q(0),o=Q(1),a=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),neg=x=>[-x[0],x[1]],s=(x,y)=>a(x,neg(y)),p=(x,y)=>Q(x[0]*y[0],x[1]*y[1]),d=(x,y)=>Q(x[0]*y[1],x[1]*y[0]),e=(x,y)=>x[0]===y[0]&&x[1]===y[1],le=(x,y)=>x[0]*y[1]<=y[0]*x[1],sum=x=>x.reduce(a,z),sq=x=>p(x,x);
 const fact=[1n];for(let n=1;n<=24;n++)fact.push(BigInt(n)*fact[n-1]);
 const C=(n,k)=>k<0||k>n?0n:fact[n]/(fact[k]*fact[n-k]);
 const cm=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]];
 function cp(x,n){let y=[1n,0n];for(let j=0;j<n;j++)y=cm(y,x);return y}
 function make(kind,m){return Array.from({length:m+1},(_,k)=>C(m,k)*(kind===0?cm(cp([4n,3n],k),cp([4n,-3n],m-k))[0]:kind===1?2n*4n**BigInt(m-k)-4n**BigInt(k):kind===2?(-1n)**BigInt(k)*3n**BigInt(m-k)+3n**BigInt(k)*(-1n)**BigInt(m-k):2n**BigInt(k)*3n**BigInt(m-k)))}
 let models=0,levels=0,gram=0,form=0,tower=0,edges=0,markov=0,overlap=0,osc=0,sourceCells=0;
 let rows=[];
 function run(v,tag){
  const m=v.length-1,net=v.reduce((x,y)=>x+y,0n),C0=v.reduce((x,y)=>x+abs(y),0n);ck(net>0n,"signed mass");
  const P=v.map(x=>Q(abs(x),C0)),sg=v.map(x=>x<0n?Q(-1):o),fs=[sg,v.map((_,i)=>Q(i*i-2*i)),v.map((_,i)=>Q((i%3)-1))];
  let prev=null,success=o;
  for(let l=0;l<=m;l++){
   const J=Array.from({length:l+1},(_,j)=>P.map((x,k)=>p(x,Q(C(k,j)*C(m-k,l-j),C(m,l)))));
   const r=J.map(sum),bias=J.map((row,j)=>r[j][0]?d(sum(row.map((x,k)=>p(x,sg[k]))),r[j]):z),W=r.map((x,j)=>p(x,bias[j]));
   ck(e(sum(r),o)&&e(sum(W),Q(net,C0)),"mass conservation");
   const R=sum(W.map(x=>Q(abs(x[0]),x[1]))),B=sum(r.map((x,j)=>p(x,sq(bias[j])))),E=s(o,B);
   ck(le(s(o,R),E)&&le(E,s(o,sq(R))),"hidden sign variance bounds");
   // Exact Gram decomposition: success residual |W| and orthogonal discarded components.
   for(let j=0;j<=l;j++){
    let u=Q(abs(W[j][0]),W[j][1]),loss=s(r[j],u);
    ck(le(z,loss)&&e(a(u,loss),r[j]),"positive failure norm");
    ck(e(p(u,W[j][0]<0n?Q(-1):o),W[j]),"signed success cross term");gram++;
   }
   ck(e(p(R,d(Q(net,C0),R)),Q(net,C0)),"success overlap factorization");overlap++;
   // T*T edge weights, including diagonal; verify row mass, reversibility and Dirichlet energy.
   let K=Array.from({length:m+1},()=>Array(m+1).fill(z));
   for(let j=0;j<=l;j++)if(r[j][0])for(let k=0;k<=m;k++)if(J[j][k][0])for(let i=0;i<=m;i++)if(J[j][i][0]){
    K[k][i]=a(K[k][i],d(p(J[j][k],J[j][i]),r[j]));edges++;
   }
   for(let k=0;k<=m;k++){ck(e(sum(K[k]),P[k]),"reversible row marginal");for(let i=0;i<=m;i++)ck(e(K[k][i],K[i][k])&&le(z,K[k][i]),"symmetric conductance");markov++}
   for(const f of fs){
    const mean=J.map((row,j)=>r[j][0]?d(sum(row.map((x,k)=>p(x,f[k]))),r[j]):z);
    const norm=sum(P.map((x,k)=>p(x,sq(f[k])))),visible=sum(r.map((x,j)=>p(x,sq(mean[j])))),loss=s(norm,visible);
    const edge=sum(K.map((row,k)=>sum(row.slice(k+1).map((x,i)=>p(x,sq(s(f[k],f[k+i+1])))))));
    ck(e(loss,edge)&&le(z,loss)&&le(loss,norm),"Dirichlet identity");form++;
    if(f===sg)ck(e(loss,E),"sign energy");
   }
   if(prev){
    // Coarse l-1 readout is obtained by deleting a random item from l.
    const rback=prev.r.map((_,j)=>a(p(r[j],Q(l-j,l)),p(r[j+1],Q(j+1,l))));
    const wback=prev.W.map((_,j)=>a(p(W[j],Q(l-j,l)),p(W[j+1],Q(j+1,l))));
    ck(rback.every((x,j)=>e(x,prev.r[j]))&&wback.every((x,j)=>e(x,prev.W[j])),"native hypergeometric tower");
    let inc=z;
    for(let j=0;j<l;j++)for(let h of [j,j+1]){
     inc=a(inc,p(p(r[h],Q(h===j?l-j:j+1,l)),sq(s(bias[h],prev.bias[j]))));tower++;
    }
    ck(e(s(B,prev.B),inc)&&le(z,inc),"orthogonal energy flux");
    success=p(success,d(prev.R,R));
   }
   prev={r,W,bias,B,R};
   if(m===12&&[0,3,6,9,12].includes(l)&&tag.startsWith("model"))rows.push({tag,m,l,ratio:R.join("/"),energy:E.join("/")});
   levels++;
  }
  ck(e(success,Q(net,C0)),"telescoping extraction");
  // Exact two-level interaction gap squared / J^2 = 4(1-f^2).
  const pos=v.filter(x=>x>0n).reduce((x,y)=>x+y,0n),minus=C0-pos;
  ck(e(Q(4n*pos*minus,C0*C0),s(o,sq(Q(net,C0)))),"sign-qubit trace distance");
  // Conditional harmonic-pointer orbit: alpha=g/omega*(cos theta-1+i sin theta), hbar=1.
  for(let t=-3;t<=3;t++)for(let g of [Q(1,3),Q(2),Q(7,5)]){
    let c=Q(1-t*t,1+t*t),si=Q(2*t,1+t*t),omega=Q(3,2),alphaR=p(d(g,omega),s(c,o)),alphaI=p(d(g,omega),si),number=a(sq(alphaR),sq(alphaI));
    ck(e(a(sq(c),sq(si)),o)&&e(a(p(omega,number),p(Q(2),p(g,alphaR))),z),"autonomous pointer energy conservation");
    ck(le(number,p(Q(4),sq(d(g,omega)))),"bounded pointer displacement");osc++;
  }
  models++;
 }
 for(let m=0;m<=14;m++)for(let kind=0;kind<4;kind++)run(make(kind,m),`model${kind}`);
 for(let m=1;m<=9;m++)for(let seed=0;seed<3;seed++){
  let v=Array.from({length:m+1},(_,k)=>BigInt((k*k+7*k+seed*13)%19-9));let net=v.reduce((x,y)=>x+y,0n);if(net<=0n)v[0]+=1n-net;run(v,`general${seed}`);
 }
 for(const entry of source.sheets){ck(BigInt(entry.interval[0])>0n,"prior actual source certificate");sourceCells++}
 return {models,levels,gram,form,tower,edges,markov,overlap,osc,sourceCells,rows,scope:"Exact rational tests of synthetic finite signed sheets and explicit prior genuine-source interval readback; no negative actual source entry assumed. Pointer tests use rational circle phases and analytic energy identity, not numerical QFT simulations."};
}
console.log(JSON.stringify(backreactionProbe(JSON.parse(readFileSync(new URL('./carry_eta_receipt.json',import.meta.url),'utf8'))),null,2));
