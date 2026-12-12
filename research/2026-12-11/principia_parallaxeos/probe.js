// node probe.js — ES2020 BigInt arithmetic; no dependencies.
// Exact residue/loop/Gram-count tests. Marked complex overlaps are floating diagnostics.
'use strict';
let checks=0;
function ck(x,m){if(!x)throw Error(m);checks++}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
const lcm=(a,b)=>a/gcd(a,b)*b;
function F(a,b=1n){if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]}
const add=([a,b],[c,d])=>F(a*d+b*c,b*d),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=([a,b],k)=>F(a*k,b);
const mod=(a,b)=>(a%b+b)%b,frac=([a,b])=>F(mod(a,b),b),floor=([a,b])=>(a-mod(a,b))/b;
const eq=([a,b],[c,d])=>a*d===b*c;
function pow(a,n,p){n=BigInt(n);let r=1n;a=mod(BigInt(a),BigInt(p));p=BigInt(p);while(n){if(n&1n)r=r*a%p;a=a*a%p;n>>=1n}return r}
function inv(a,p){return pow(a,BigInt(p)-2n,p)}
function sieve(N){const a=new Uint8Array(N+1),out=[];for(let p=2;p<=N;p++)if(!a[p]){out.push(p);for(let j=p*p;j<=N;j+=p)a[j]=1}return out}
const primes=sieve(16*4096+8),birth=p=>p%8===1?(p+7)/8:(p+3)/8;
function ord(p){let t=1,v=16%p;while(v!==1){v=v*16%p;t++}return t}
function bank(B,i,old=true){return primes.filter(p=>p>4*B&&p%8===i&&birth(p)<=(old?B:2*B-1))}
function phase(p,n,virt=false){const d=n-birth(p);if(d<0&&!virt)return 0;return Number((p%8===1?4n:BigInt(p-1))*pow(d<0?inv(16,p):16n,Math.abs(d),p)%BigInt(p))}
function res([a,b],p){const P=BigInt(p);if(b%P!==0n)return 0;ck(b%(P*P)!==0n,'simple pole');return Number(mod(a,P)*inv(b/P,p)%P)}
function force(n){n=BigInt(n);return [[4n,8n*n-7n],[-2n,8n*n-4n],[-1n,8n*n-3n],[-1n,8n*n-2n]].reduce(add)}
const N=255,U=[[0n,1n]],A=[[0n,1n]],V=[[0n,1n]],R=[null],Y=[[0n,1n]],D=[[0n,1n]];let H=1n;
for(let n=1;n<=N;n++){
 R[n]=force(n);U[n]=add(mul(U[n-1],16n),R[n]);H=lcm(lcm(H,3n),BigInt(2*n-1));
 const x=frac(U[n]);V[n]=F(floor(mul(x,H)),H);A[n]=sub(x,V[n]);
 ck(eq(frac(sub(U[n],mul(U[n-1],16n))),frac(R[n])),'real phase loop');
 const nr=force(n+1),target=F(-nr[0],15n*nr[1]),two=1n<<BigInt(2*n);
 let three=1n;while(three<two*BigInt(n+1)**4n)three*=3n;
 const step=F(two,three),diff=sub(U[n],target);
 D[n]=mul(step,-floor(F(diff[0]*step[1],diff[1]*step[0])));Y[n]=add(U[n],D[n]);
 ck(eq(sub(sub(Y[n],mul(Y[n-1],16n)),R[n]),sub(D[n],mul(D[n-1],16n))),'shadow loop defect');
}
function counts(os,L){const a=new Uint32Array(L+1);for(const d of os)for(let h=d;h<=L;h+=d)a[h]++;return a}
function maxAt(a){let h=1;for(let i=2;i<a.length;i++)if(a[i]>a[h])h=i;return [h,a[h]]}
function sparse(ps,os,L){let h=Array.from({length:L},(_,j)=>j+1),chosen=[];while(h.length){let j=-1,best=h.length;for(let i=0;i<os.length;i++){let v=0;for(const x of h)if(x%os[i]===0)v++;if(v<best){j=i;best=v}}if(j<0)break;chosen.push(ps[j]);h=h.filter(x=>x%os[j]===0)}return {chosen,remaining:h.length}}
const rows=[],featureBounds=[],marked=[],sheets=[];
const angle=(x,h)=>2*Math.PI*Number((frac(mul(x,BigInt(h)))[0]*1000000000000000n)/frac(mul(x,BigInt(h)))[1])/1e15;
for(const B of [8,16,32,64,128,256,512,1024,2048,4096]){
 const bs={};
 for(const i of [1,5]){
  const ps=bank(B,i),os=ps.map(ord),L=B-1,extended=B<=512?B*B:4*B;
  ck(ps.length>0,'nonempty old bank');
  for(let j=0;j<ps.length;j++){const p=ps[j],d=os[j];ck((p-1)%d===0&&pow(16,d,p)===1n,'order witness');for(let k=1;k<d;k++)if(d%k===0)ck(pow(16,k,p)!==1n,'proper divisor not order')}
  const c=counts(os,L),e=counts(os,extended),[lag,m]=maxAt(c),[elag,em]=maxAt(e),sp=sparse(ps,os,L);
  for(const h of B<=256?Array.from({length:L},(_,k)=>k+1):[1,2,3,lag,L])ck(ps.filter(p=>phase(p,B,true)===phase(p,B+h,true)).length===c[h],'direct phase versus order');
  for(const h of [1,elag,extended])ck(ps.filter(p=>phase(p,B,true)===phase(p,B+h,true)).length===e[h],'extended virtual comparison');
  if(sp.remaining===0)for(let h=1;h<=L;h++)ck(sp.chosen.some(p=>pow(16,h,p)!==1n),'sparse all-lag certificate');
  if(2*B-1<=N)for(let n=B;n<2*B;n++)for(const p of ps){const q=phase(p,n);ck(res(U[n],p)===q&&res(A[n],p)===q&&res(Y[n],p)===q,'raw anchor shadow triple');ck(res(V[n],p)===0,'cofactor absence')}
  if(m<ps.length){const t=Math.floor((ps.length-m-1)/2),n=B+Math.floor(B/2),word=ps.map(p=>phase(p,n));for(let j=0;j<t;j++)word[j]=(word[j]+1)%ps[j];
   const dist=[];for(let a=B;a<2*B;a++)dist.push(ps.reduce((z,p,j)=>z+Number(phase(p,a)!==word[j]),0));
   ck(dist[n-B]===t&&dist.every((v,j)=>j===n-B||v>t),'adversarial nearest decode');
  }
  const row={B,i,primes:ps.length,maxWrong:m,wrongLag:lag,wrongFraction:m/ps.length,extended,extendedMax:em,extendedLag:elag,extendedWrongFraction:em/ps.length,sparse:sp.chosen,sparseRemaining:sp.remaining,rawValidated:2*B-1<=N};rows.push(row);bs[i]={ps,os,c,row};
 }
 const a=bs[1],b=bs[5],den2=BigInt(a.ps.length*b.ps.length),den3=den2*BigInt(a.ps.length);
 let sum2=0n,sum3=0n,sum4=0n;
 for(let h=1;h<B;h++){const x=BigInt(a.c[h]),y=BigInt(b.c[h]);sum2+=x*y;sum3+=x*x*y;sum4+=x*x*y*y}
 const ratio=(n,d)=>Number(n)/Number(d);
 const delta=ratio(2n*sum3,den3);
 featureBounds.push({B,two:ratio(2n*sum2,den2),three:delta,four:ratio(2n*sum4,den2*den2)});
 if(B<=64)for(let n=B;n<2*B;n++){let s=0n;for(let m=B;m<2*B;m++)if(n!==m){const x=BigInt(a.ps.filter(p=>phase(p,n)===phase(p,m)).length),y=BigInt(b.ps.filter(p=>phase(p,n)===phase(p,m)).length);s+=x*x*y}ck(s<=2n*sum3,'direct three-feature Gram row bound')}
 if(2*B-1<=N)for(const [name,tape] of [['BBP',U],['shadow',Y]])for(const h of [1,3,15]){
  let wr=0,wi=0,gr=0,gi=0,n0=0,n1=0;const w=Array.from({length:B},(_,j)=>{const t=angle(tape[B+j],h);return [Math.cos(t),Math.sin(t)]});
  for(let j=0;j<B;j++){wr+=w[j][0]/B;wi+=w[j][1]/B;
   for(let k=0;k<B;k++){const d=Math.abs(j-k),g=d===0?1:(a.c[d]/a.ps.length)**2*(b.c[d]/b.ps.length);
    n0+=g/B;n1+=g*(w[j][0]*w[k][0]+w[j][1]*w[k][1])/B;gr+=g*w[k][0]/B;gi+=g*w[k][1]/B;
   }}
  const err=Math.hypot(gr-wr,gi-wi);ck(err<=delta+1e-10,'marked overlap versus Weyl');ck(Math.abs(n0-1)<=delta+1e-10&&Math.abs(n1-1)<=delta+1e-10,'marked norm bound');
  marked.push({B,name,h,W:[wr,wi],unnormalizedOverlap:[gr,gi],normalizedOverlapMagnitude:Math.hypot(gr,gi)/Math.sqrt(n0*n1),delta,err});
 }
}
for(const B of [16,32,64,128]){
 const p=bank(B,1),q=bank(B,5),key=(n,m)=>p.map(x=>phase(x,n,true)).join(',')+'|'+q.map(x=>phase(x,m,true)).join(',');
 const states=[];for(let r=-3;r<=3;r++)for(let s=-3;s<=3;s++)states.push({r,s,keys:new Set(Array.from({length:B},(_,j)=>key(B+j+r,B+j+s)))});
 const uniq=Array.from({length:B+5},(_,j)=>j+1).every(h=>p.some(x=>pow(16,h,x)!==1n)&&q.some(x=>pow(16,h,x)!==1n));
 if(uniq)for(const x of states)for(const y of states){const k=[...x.keys].filter(v=>y.keys.has(v)).length,dr=y.r-x.r,ds=y.s-x.s;ck(k===(dr===ds?Math.max(0,B-Math.abs(dr)):0),'exact displaced sheet Gram')}
 sheets.push({B,injectiveExtendedWindow:uniq,states:states.length,checked:uniq?states.length**2:0})
}
let nonzeroShadow=0;
for(const B of [16,32,64,128]){
 const ps=bank(B,1,false),qs=bank(B,5,false);
 const view=(n,bank)=>bank.reduce((z,p)=>add(z,F(BigInt(phase(p,n)),BigInt(p))),F(0n));
 for(let n=B;n<2*B-1;n++){
  const u=view(n,ps),v=view(n,qs),u1=view(n+1,ps),v1=view(n+1,qs);
  const i1=ps.filter(p=>birth(p)===n+1).reduce((z,p)=>add(z,F(4n,BigInt(p))),F(0n));
  const i5=qs.filter(p=>birth(p)===n+1).reduce((z,p)=>add(z,F(-1n,BigInt(p))),F(0n));
  ck(eq(frac(sub(u1,mul(u,16n))),frac(i1)),'native first-bank affine loop');
  ck(eq(frac(sub(v1,mul(v,16n))),frac(i5)),'native second-bank affine loop');
  const c=sub(sub(A[n],u),v),c1=sub(sub(A[n+1],u1),v1);
  ck(eq(frac(add(add(i1,i5),sub(c1,mul(c,16n)))),frac(sub(A[n+1],mul(A[n],16n)))),'anchor closure');
  const d=sub(sub(U[n],u),v),d1=sub(sub(U[n+1],u1),v1);
  ck(eq(frac(add(add(i1,i5),sub(d1,mul(d,16n)))),frac(R[n+1])),'real closure');
  if(frac(sub(sub(Y[n+1],mul(Y[n],16n)),R[n+1]))[0]!==0n)nonzeroShadow++;
 }
}
const receipt={assertions:checks,sourceThrough:N,rows,featureBounds,marked,sheets,nonzeroShadowLoops:nonzeroShadow,note:'Exact integer/rational and basis-pair tests, separately floating marked overlaps. Virtual polynomial displacement is homogeneous bank extension, not the actual future BBP state beyond shell. No selected asymptotic inference from tests.'};
console.log(JSON.stringify(receipt,null,2));