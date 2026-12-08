// Run: node twin_probe.js. Exact rational normalization and place-sensitive certificates.
function twinProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ok(b>0n,"denominator");const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const sum=xs=>xs.reduce(add,R(0)),prod=xs=>xs.reduce(mul,R(1)),pow=(a,k)=>R(a[0]**BigInt(k),a[1]**BigInt(k));
 const W=[R(4),R(-2),R(-1),R(-1)],A=[7n,4n,3n,2n],V=[R(4),R(2),R(2),R(-1,2)],C=[6n,5n,4n,1n],b=16n;
 const banks=[{name:"P",a:A,w:W},{name:"Q",a:C,w:V}];
 function r(n,a=A,w=W){return sum(a.map((x,i)=>div(w[i],R(8n*BigInt(n)-x))))}
 function v(x,p){if(x[0]===0n)return Infinity;let a=abs(x[0]),b=x[1],v=0;while(a%p===0n){a/=p;v++}while(b%p===0n){b/=p;v--}return v}
 function choose(n,k){if(k>n)return 0n;let z=1n;for(let j=1;j<=k;j++)z=z*BigInt(n-j+1)/BigInt(j);return z}
 function det(M){const N=M.length;M=M.map(row=>row.slice());let ans=R(1);
  for(let k=0;k<N;k++){let i=k;while(i<N&&M[i][k][0]===0n)i++;if(i===N)return R(0);if(i!==k){[M[i],M[k]]=[M[k],M[i]];ans=mul(ans,R(-1))}
    const p=M[k][k];ans=mul(ans,p);for(let i=k+1;i<N;i++){const f=div(M[i][k],p);for(let j=k+1;j<N;j++)M[i][j]=sub(M[i][j],mul(f,M[k][j]));M[i][k]=R(0)}
  }return ans
 }
 function subsets(n,k){const out=[];function go(a,s){if(a.length===k){out.push(a);return}for(let i=s;i<=n-(k-a.length);i++)go(a.concat(i),i+1)}go([],0);return out}
 let gauge=0,readout=0,mutation=0,displacement=0,crossRatio=0,schur=0,detChecks=0,snfMinors=0,momentRecurrence=0,newton=0,jet=0,dual=0,local=0,block=0;
 const smith=[],binomial=[],blocks=[];
 for(const bank of banks)for(const seed of [[R(0),R(0),R(0),R(0)],[R(1,3),R(-2,5),R(4,7),R(1,11)]]){
  let l=seed.slice(),z=l.map((x,i)=>mul(R(-bank.a[i]),x)),flat=z.slice();
  for(let n=1;n<=64;n++){
   const x=8n*BigInt(n),old=z;
   l=l.map((y,i)=>add(mul(R(b),y),R(1,x-bank.a[i])));
   z=z.map((y,i)=>add(mul(R(b*(x-bank.a[i]),x-8n-bank.a[i]),y),R(1)));
   flat=flat.map(y=>add(mul(R(b),y),R(1)));
   for(let i=0;i<4;i++){
    const di=R(x-bank.a[i]),prev=R(x-8n-bank.a[i]);
    ok(eq(z[i],mul(di,l[i]))&&eq(z[i],add(add(mul(R(b),old[i]),R(1)),div(mul(R(8n*b),old[i]),prev))),"gauge reinjection");gauge++;
    if(!eq(flat[i],z[i]))mutation++;
   }
   ok(eq(sum(l.map((y,i)=>mul(y,bank.w[i]))),sum(z.map((y,i)=>div(mul(y,bank.w[i]),R(x-bank.a[i]))))),"weighted readout");readout++;
  }
 }
 const union=Array.from({length:7},(_,i)=>BigInt(i+1));
 for(const a of [A,C,union])for(const B of [1,17,65,257]){
  const N=a.length,x=a.map((_,i)=>8n*BigInt(B+i)),M=x.map(t=>a.map(u=>R(1,t-u))),D=det(M);
  let num=1n,den=1n;
  for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)num*=(x[j]-x[i])*(a[i]-a[j]);
  for(const t of x)for(const u of a)den*=t-u;
  ok(eq(D,R(num,den))&&D[0]!==0n,"Cauchy determinant");detChecks++;
  const G=M.map((row,i)=>row.map((y,j)=>div(mul(y,M[0][0]),mul(M[i][0],M[0][j]))));
  const S=G.slice(1).map(row=>row.slice(1).map(y=>sub(y,R(1))));
  ok(det(S)[0]!==0n&&eq(det(G),det(S)),"rank-preserving anchor and Schur");schur++;
  for(let i=0;i<N;i++)for(let j=0;j<N;j++){
   ok(eq(mul(R(x[i]-a[j]),M[i][j]),R(1)),"rank-one displacement");displacement++;
   ok(eq(sub(G[i][j],R(1)),R((a[0]-a[j])*(x[i]-x[0]),(x[i]-a[j])*(x[0]-a[0]))),"cross ratio");crossRatio++;
  }
 }
 for(const bank of banks){
  const M=Array.from({length:4},(_,k)=>bank.a.map(a=>R(a**BigInt(k))));
  const divs=[1n];for(let k=1;k<=4;k++){
   let g=0n;for(const I of subsets(4,k))for(const J of subsets(4,k)){
    const z=det(I.map(i=>J.map(j=>M[i][j])));ok(z[1]===1n,"integer minor");g=gcd(g,z[0]);snfMinors++;
   }divs.push(g);
  }
  const d=divs.slice(1).map((v,i)=>v/divs[i]);ok(d.join(",")==="1,1,2,60","four-lane Smith factors");smith.push({chart:bank.name,divisors:divs.map(String),factors:d.map(String)});
 }
 const M=Array.from({length:7},(_,k)=>union.map(a=>R(choose(Number(a-1n),k))));ok(eq(det(M),R(1)),"integer binomial basis");
 for(const bank of banks){
  const coeff=union.map(a=>{const i=bank.a.indexOf(a);return i<0?R(0):bank.w[i]});
  const beta=M.map(row=>sum(row.map((v,j)=>mul(v,coeff[j]))));
  for(let j=0;j<7;j++){
   const y=sum(beta.slice(j).map((v,k)=>mul(v,R((k%2?-1n:1n)*choose(j+k,j)))));
   ok(eq(y,coeff[j]),"unimodular binomial inverse");
  }
  for(let n=1;n<=64;n++){
   const x=8n*BigInt(n);let fac=1n,p=1n;const terms=[];
   for(let k=0;k<7;k++){p*=x-BigInt(k+1);if(k)fac*=BigInt(k);terms.push(mul(beta[k],R(fac,p)))}
   ok(eq(sum(terms),r(n,bank.a,bank.w)),"union Newton basis reinjection");newton++;
  }
  binomial.push({chart:bank.name,coefficients:beta.map(v=>v.map(String).join("/"))});
 }
 const mu=Array.from({length:32},(_,k)=>sum(A.map((a,i)=>mul(W[i],R(a**BigInt(k)))))[0]);
 ok(mu.slice(0,4).join(",")==="0,15,151,1209","actual moments");
 for(let k=0;k<28;k++){ok(mu[k+4]===16n*mu[k+3]-89n*mu[k+2]+206n*mu[k+1]-168n*mu[k],"degree-four weight ledger recurrence");momentRecurrence++}
 function jets(n,K){const x=8n*BigInt(n),m=x-1n;
  const c=sum(Array.from({length:K},(_,k)=>R(mu[k+1],x**BigInt(k+2))));
  const base=sub(R(3,m),mul(R(1,2),add(R(1,2n*BigInt(n)-1n),R(1,4n*BigInt(n)-1n))));
  const u=add(base,sum(Array.from({length:K},(_,k)=>R(4n*6n**BigInt(k+1)-2n**BigInt(k+1),m**BigInt(k+2)))));
  return{c,u}
 }
 function remainder(n,K,kind){
  const x=8n*BigInt(n),m=x-1n;
  return kind==="common"?sum(A.map((a,i)=>mul(div(W[i],R(x-a)),R(a**BigInt(K+1),x**BigInt(K+1))))):sub(R(4n*6n**BigInt(K+1),(m-6n)*m**BigInt(K+1)),R(2n**BigInt(K+1),(m-2n)*m**BigInt(K+1)));
 }
 for(let n=1;n<=64;n++){
  const x=8n*BigInt(n),a=x-7n;
  const d=[R(15,a*(a+3n)),R(-14,a*(a+3n)*(a+4n)),R(10,a*(a+3n)*(a+4n)*(a+5n))];
  ok(eq(sum(d),r(n)),"four-node exact divided differences");newton++;
  for(const K of [0,1,2,4,8,16]){
   const {c,u}=jets(n,K),E=sub(r(n),c),F=sub(r(n),u),m=x-1n;
   ok(eq(E,remainder(n,K,"common"))&&E[0]>0n,"real scalar jet remainder");
   const q=R(7,x),low=mul(R(12n,7n*x),pow(q,K+1)),high=div(mul(R(4,x),pow(q,K+1)),sub(R(1),q));
   ok(cmp(E,low)>=0&&cmp(E,high)<=0,"positive two-sided remainder");
   if(K>0)ok(v(c,2n)===-(K+1)*(3+v(R(n),2n)),"sharp common-center binary divergence");
   jet++;
   ok(eq(F,remainder(n,K,"dual"))&&F[0]>0n&&v(F,2n)===K+1&&v(u,2n)>=0,"dual remainder and exact binary precision");dual++;
   for(let p=11n;p<=x;p+=2n){
    let prime=true;for(let i=2n;i*i<=p;i++)if(p%i===0n){prime=false;break}if(!prime)continue;
    if((x-7n)%p===0n||(x-3n)%p===0n){ok(v(r(n),p)<0&&v(u,p)>=0&&v(F,p)===v(r(n),p),"odd-anchor lost pole");local++}
   }
  }
 }
 for(const B of [1,17,65])for(const H of [1,4,16])for(const K of [0,1,4,16])for(const kind of ["common","dual"]){
  let E=R(0),U=R(0),V=R(0);
  for(let n=B;n<B+H;n++){
   const j=jets(n,K),q=kind==="common"?j.c:j.u;
   U=add(mul(R(b),U),r(n));V=add(mul(R(b),V),q);E=add(mul(R(b),E),remainder(n,K,kind));
  }
  const first=remainder(B,K,kind);
  ok(eq(E,sub(U,V))&&cmp(E,mul(R(b**BigInt(H-1)),first))>=0&&cmp(E,mul(R(b**BigInt(H)-1n,b-1n),first))<=0,"block amplification");
  if(kind==="dual")ok(v(E,2n)===K+1,"binary block error");block++;
  if(B===65&&H===16)blocks.push({B,H,K,kind,realErrorLog2Upper:E[0].toString(2).length-E[1].toString(2).length+1,v2:kind==="dual"?v(E,2n):null});
 }
 ok(mutation>0&&local>0,"adversarial coverage");
 return{gauge,readout,mutation,displacement,crossRatio,schur,detChecks,snfMinors,momentRecurrence,newton,jet,dual,local,block,smith,binomial,blocks}
}
console.log(JSON.stringify(twinProbe(),null,2));
