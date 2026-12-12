// ES2020: node probe.js. Exact BigInt tests except separately counted DFT checks.
'use strict';
let exact=0,numeric=0;
function ck(ok,m){if(!ok)throw Error(m);exact++}
function nk(ok,m){if(!ok)throw Error(m);numeric++}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
function F(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error('zero denominator');if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]}
const add=([a,b],[c,d])=>F(a*d+b*c,b*d),neg=([a,b])=>[-a,b],sub=(a,b)=>add(a,neg(b)),mul=([a,b],[c,d])=>F(a*c,b*d),div=([a,b],[c,d])=>F(a*d,b*c);
const cmp=([a,b],[c,d])=>a*d-b*c,eq=(a,b)=>cmp(a,b)===0n;
const mod=(a,b)=>(a%b+b)%b;
function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}if(r!==1n)throw Error('nonunit');return mod(x,m)}
const T=x=>x%2n===0n?x/2n:(3n*x+1n)/2n;
function word(x,m){let b=[],c=0n,d=1n,s=0;for(let i=0;i<m;i++){const z=Number(mod(x,2n));b.push(z);c=(z?3n:1n)*c+BigInt(z)*d;d*=2n;s+=z;x=T(x)}return {b,c,d,s,x}}
function affine(w){let c=0n,d=1n,s=0;for(const b of w){c=(b?3n:1n)*c+BigInt(b)*d;d*=2n;s+=b}return {c,d,s,g:3n**BigInt(s)}}
const aperture=[];
for(let m=0;m<=8;m++){
 const words=2**m,u=3,seen=new Set();
 for(let x=0n;x<BigInt(words*2**u);x++){
  const a=word(x,m),key=a.b.join('')+':'+mod(a.x,1n<<BigInt(u));
  ck(!seen.has(key),'binary word plus future inverse');seen.add(key);
  const g=3n**BigInt(a.s),M=a.d*(1n<<BigInt(u));
  ck(mod((a.d*a.x-a.c)*inv(g,M),M)===x,'exact binary inverse');
 }
 ck(seen.size===words*2**u,'complete binary branch bijection');
 let ternary=0;
 for(let q=0;q<words;q++){
  const w=Array.from({length:m},(_,j)=>(q>>j)&1),a=affine(w);
  for(let k=1;k<=3;k++){
   const M=3n**BigInt(k),L=M*a.g,seen=new Set(),counts=new Map(),r=Math.min(k,a.s),subgroup=3n**BigInt(r),base=mod(a.c*inv(a.d,L),L);
   for(let y=0n;y<M;y++){
    const z=mod((a.g*y+a.c)*inv(a.d,L),L);
    ck(!seen.has(String(z))&&mod(z-base,a.g)===0n,'purchased ternary output exact fiber');seen.add(String(z));
    ck(mod((a.d*z-a.c)/a.g,M)===y,'ternary inverse after division');
    const j=String(z%M);counts.set(j,(counts.get(j)||0)+1);
   }
   ck(BigInt(counts.size)===M/subgroup&&[...counts.values()].every(v=>BigInt(v)===subgroup),'fixed aperture cylinder entropy');ternary+=Number(M);
  }
  for(let j=0;j+1<m;j++)if(w[j]===0&&w[j+1]===1){
   const v=w.slice();v[j]=1;v[j+1]=0;const b=affine(v),tail=affine(w.slice(j+2));
   ck(a.g===b.g&&a.d===b.d&&eq(F(a.c-b.c,a.d),F(tail.g,4n*tail.d)),'ordered branch swap translation');
  }
 }
 aperture.push({m,binaryStates:seen.size,ternaryInputs:ternary});
}
const fourier=[];
for(let k=1;k<=4;k++){
 const M=3**k;
 for(let r=0;r<=k;r++){
  const step=3**r,size=M/step;
  for(const a of [...new Set([0,Math.max(0,step-1)])]){
   let maxErr=0;for(let h=0;h<M;h++){let re=0,im=0;for(let j=0;j<size;j++){const z=2*Math.PI*h*(a+j*step)/M;re+=Math.cos(z);im+=Math.sin(z)}const p=(re*re+im*im)/(size*M),pred=h%size===0?1/step:0;maxErr=Math.max(maxErr,Math.abs(p-pred));nk(Math.abs(p-pred)<1e-10,'coset DFT probabilities')}
   fourier.push({k,r,a,maxErr});
  }
 }
}
// Direct graph form in ordinary nodal coordinates: Q=sum mu(n) b_n b_n^T.
// This is not the weighted matrix of L; it is its quadratic form.
const TN=n=>Number(T(BigInt(n))),bad=n=>n===3?3:TN(n);
function matrix(R,map){
 const nodes=Array.from({length:R-2},(_,i)=>i+3),Q=nodes.map(()=>nodes.map(()=>F(0)));
 for(let n=1;n<=2*R;n++){
  const y=map(n);if(n===y)continue;const a=n>=3&&n<=R?n-3:-1,b=y>=3&&y<=R?y-3:-1,w=F(1,BigInt(n)**2n);
  if(a>=0)Q[a][a]=add(Q[a][a],w);if(b>=0)Q[b][b]=add(Q[b][b],w);
  if(a>=0&&b>=0){Q[a][b]=sub(Q[a][b],w);Q[b][a]=sub(Q[b][a],w)}
 }
 return Q;
}
function solve(A,b){A=A.map((row,i)=>[...row,b[i]]);const n=A.length;for(let j=0;j<n;j++){
 let k=j;while(k<n&&!A[k][j][0])k++;if(k===n)throw Error('singular');
 [A[k],A[j]]=[A[j],A[k]];const p=A[j][j];for(let l=j;l<=n;l++)A[j][l]=div(A[j][l],p);
 for(let i=0;i<n;i++)if(i!==j&&A[i][j][0]){const q=A[i][j];for(let l=j;l<=n;l++)A[i][l]=sub(A[i][l],mul(q,A[j][l]))}
 }return A.map(r=>r[n])}
function capD(R,x,map=TN){
 const Q=matrix(R,map),j=x-3,ids=Q.map((_,i)=>i).filter(i=>i!==j),b=ids.map(i=>neg(Q[i][j])),v=solve(ids.map(i=>ids.map(k=>Q[i][k])),b);
 const f=Q.map(()=>F(0));f[j]=F(1);ids.forEach((i,k)=>f[i]=v[k]);
 let e=F(0);for(let i=0;i<Q.length;i++){
  const flux=Q[i].reduce((a,q,k)=>add(a,mul(q,f[k])),F(0));
  ck(i===j||flux[0]===0n,'harmonic reciprocal current');ck(cmp(f[i],F(0))>=0n&&cmp(f[i],F(1))<=0n,'maximum principle');e=add(e,mul(f[i],flux));
 }
 let direct=F(0);const at=n=>n>=3&&n<=R?f[n-3]:F(0);
 for(let n=1;n<=2*R;n++){const d=sub(at(n),at(map(n)));direct=add(direct,div(mul(d,d),F(BigInt(n)**2n)))}
 ck(eq(e,direct)&&e[0]>0n,'independent edge energy');return e;
}
function path(x,map=TN){let n=x,R=0n,seen=new Set(),top=n,steps=0;while(n>2&&!seen.has(n)&&steps<100000){seen.add(n);R+=BigInt(n)**2n;n=map(n);top=Math.max(top,n);steps++}return {hit:n<=2,R,top,steps}}
function neumann(R,x,map=TN){
 const adj=Array.from({length:R+1},()=>[]);for(let n=3;n<=R;n++){const y=map(n);if(y<=R&&y!==n){adj[n].push([y,BigInt(n)**2n]);adj[y].push([n,BigInt(n)**2n])}}
 const q=[x],dist=new Map([[x,0n]]);for(let j=0;j<q.length;j++){const n=q[j];if(n<=2)return F(1,dist.get(n));for(const [y,r] of adj[n])if(!dist.has(y)){dist.set(y,dist.get(n)+r);q.push(y)}}
 return F(0);
}
const capRows=[],last=new Map();
const py=new Map([['8:3','183709/7763220'],['16:3','1731865/142784964'],['16:7','3619601/401361156'],['24:7','5359122407/1285064894428'],['32:27','5/2916']]);
for(const R of [4,8,12,16,24,32]){
 for(const x of [...new Set([3,Math.min(R,7),Math.min(R,27),R])]){
  const p=path(x);ck(p.hit,'finite trajectory known');const c=F(1,p.R),d=capD(R,x),n=neumann(R,x),tail=F(1,Math.floor(R/2));
  ck(cmp(d,c)>=0n&&cmp(d,add(c,tail))<=0n,'Dirichlet aperture brackets');
  ck(eq(n,p.top<=R?c:F(0)),'undirected Neumann versus directed path');
  if(last.has(x))ck(cmp(d,last.get(x))<=0n,'Dirichlet monotonicity');last.set(x,d);
  if(py.has(R+':'+x))ck(d.map(String).join('/')===py.get(R+':'+x),'independent SymPy receipt');
  capRows.push({R,x,dirichlet:d.map(String),capacity:c.map(String),neumann:n.map(String),maxOrbit:p.top,steps:p.steps});
 }
}
const mutations=[];
for(const R of [4,8,16,32]){
 const c=capD(R,3,bad),n=neumann(R,3,bad);ck(n[0]===0n&&cmp(c,F(1,Math.floor(R/2)))<=0n,'disconnected mutation leakage');
 mutations.push({R,dirichlet:c.map(String),neumann:n.map(String)});
}
const rail=[];
for(let j=2;j<=128;j++){
 const a=(4n**BigInt(j)-1n)/3n;let x=a,res=0n,steps=0;while(x>2n){res+=x*x;x=T(x);steps++}
 const expected=a*a+(4n**BigInt(2*j)-16n)/3n;
 ck(res===expected&&steps===2*j-1,'literal variance rail resistance');
 ck(eq(F(res,a*a),add(F(4),sub(F(2,a),F(5,a*a)))),'rail normalized Green formula');
 if(j<=8)rail.push({j,x:String(a),G:F(res,a*a).map(String)});
}
const oddRuns=[];
for(const m of [2,4,6,8,10]){
 const x=2**m-1,y=3**m-1,R=2*y,p=path(x);ck(p.hit,'finite odd run control terminates');
 let z=x;for(let i=0;i<m;i++){ck(z%2===1,'odd run');z=TN(z)}ck(z===y&&path(y).hit,'exact endpoint');
 const A=new Set([y]),q=[y];for(let j=0;j<q.length;j++){const a=q[j],pred=[2*a];if((2*a-1)%3===0)pred.push((2*a-1)/3);for(const n of pred)if(n<=R&&n>0&&!A.has(n)&&TN(n)===a){A.add(n);q.push(n)}}
 ck(A.has(x)&&!A.has(1)&&!A.has(2),'ancestor set');
 let boundary=[];for(let n=3;n<=R;n++){const b=TN(n);if(b<=R&&A.has(n)!==A.has(b))boundary.push(n)}
 ck(boundary.length===1&&boundary[0]===y,'Neumann single-edge Rayleigh witness');
 ck(p.R>=BigInt(y)**2n,'unbounded Green lower bound');
 oddRuns.push({m,x,y,finiteAncestorCount:A.size,rayleighUpper:F(BigInt(x)**2n,BigInt(y)**2n).map(String),G:F(p.R,BigInt(x)**2n).map(String)});
}
const receipt={exact,numeric,aperture,fourier,capRows,mutations,rail,oddRuns,independentSymPy:{matrixCases:5,stressDivergenceComponents:2},note:'Exact finite graph and parity checks; DFT is floating. Independent SymPy was executed separately. No universal Collatz conclusion.'};
console.log(JSON.stringify(receipt,null,2));