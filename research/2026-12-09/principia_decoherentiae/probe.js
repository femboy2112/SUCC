"use strict";
function run(){
 const ok=(v,m)=>{if(!v)throw Error(m)},abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m;
 function gcd(x,y){x=abs(x);y=abs(y);while(y)[x,y]=[y,x%y];return x}
 function inv(x,m){if(m===1n)return 0n;let a=m,b=mod(x,m),u=0n,v=1n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}ok(a===1n,"nonunit");return mod(u,m)}
 function f(a,b=1n){if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]}
 const plus=(x,y)=>f(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),scale=(x,k)=>f(x[0]*k,x[1]),minus=(x,y)=>plus(x,scale(y,-1n)),div=(x,k)=>f(x[0],x[1]*k),fr=x=>f(mod(x[0],x[1]),x[1]),res=(x,m)=>mod(x[0]*inv(x[1],m),m),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
 function g(n){let t=BigInt(n);return scale(plus(plus(f(4n,8n*t-7n),f(-2n,8n*t-4n)),plus(f(-1n,8n*t-3n),f(-1n,8n*t-2n))),15n)}
 function gg(n){let t=BigInt(n);return scale(plus(plus(f(4n,8n*t-7n),f(-1n,8n*t-3n)),f(1n-3n*t,(2n*t-1n)*(4n*t-1n))),15n)}
 function clk(n,m){let x=0n;for(let b=1n,j=0;b<m;b*=16n,j++)x=mod(x+b*res(gg(n-j),m),m);return x}
 const N=256,R=[f(0n)],D=[1n],power=[1n],pbank=[];
 for(let n=1;n<=N;n++){let x=g(n);ok(eq(x,gg(n))&&x[1]%2n===1n,"source");D.push(D[n-1]*x[1]/gcd(D[n-1],x[1]));R.push(plus(scale(R[n-1],16n),x));power.push(power[n-1]*16n);ok(D[n]%R[n][1]===0n,"denominator")}
 for(let p=2;p<=8*N;p++){let v=true;for(let j=2;j*j<=p;j++)if(p%j===0){v=false;break}if(v)pbank.push(BigInt(p))}
 const C={sourceSteps:N,nativeClock:0,clockIsometry:0,CRTProducts:0,GreenPairs:0,splitIdentities:0,finiteFloors:0,wordSplitIdentities:0,entropyReleases:0,capacityTests:0,adelicShear:0,coherentTransport:0,lockWords:0,lateOnlyControls:0};
 const shells=[];
 for(const B of [16,32,64,128]){
  const m=Math.log2(B),BB=BigInt(B),den=D[2*B-1],D2=den**2n,norm=BB**2n*D2,t=Array.from({length:B},(_,i)=>B+i),u=t.map(n=>Number(res(R[n],BB))),a=t.map(n=>mod(R[n][0]*(den/R[n][1]),den));
  ok(new Set(u).size===B,"unique source clock");for(let i=0;i<B;i++){ok(BigInt(u[i])===clk(t[i],BB),"native clock");C.nativeClock++;for(let j=0;j<B;j++)for(let q=1;q<=B;q*=2){ok(((u[i]-u[j])%q===0)===((i-j)%q===0),"clock isometry");C.clockIsometry++}}
  let dd=den;const qs=[];for(const p of pbank){let q=1n;while(dd%p===0n){q*=p;dd/=p}if(q>1n)qs.push(q)}ok(dd===1n,"factorization");
  for(const x of a){let s=0n;for(const q of qs){let M=den/q;s+=mod(x*inv(M,q),q)*M}ok(mod(s,den)===x,"CRT character argument");C.CRTProducts++}
  const K=a.map(x=>a.map(y=>{let d=mod(x-y,den);C.GreenPairs++;return D2-6n*d*(den-d)}));
  const pair=(A,Z)=>{let s=0n;for(const i of A)for(const j of Z)s+=K[i][j];return s};
  const group=q=>{let G=Array.from({length:q},()=>[]);u.forEach((x,i)=>G[x%q].push(i));ok(G.every(A=>A.length===B/q),"equal classes");return G};
  let prior=null;const energy=[];
  for(let q=1;q<=B;q*=2){let G=group(q),v=BigInt(q)*G.reduce((s,A)=>s+pair(A,A),0n);ok(v>=BigInt(q*q)*D2&&v<=norm,"floor");C.finiteFloors++;if(q>1){let w=0n;for(let j=0;j<q/2;j++){let A=G[j],Z=G[j+q/2];w+=pair(A,A)+pair(Z,Z)-pair(A,Z)-pair(Z,A)}ok(w>=0n&&v-prior===BigInt(q/2)*w,"split");C.splitIdentities++}energy.push(Number(v*1000000n/norm)/1000000);prior=v}
  ok(prior===norm,"terminal");
  for(const L of [1,2,3]){let M=16**L,word=a.map(x=>Number(x*BigInt(M)/den)),last=null,lastH=null;
   for(let q=1;q<=B;q*=2){let G=group(q),H=G.map(A=>{let h=new Map();for(const i of A)h.set(word[i],(h.get(word[i])||0)+1);return h}),ss=0n,P=1n;
    for(const h of H)for(const c of h.values()){ss+=BigInt(c*c);P*=BigInt(c)**BigInt(c)}let e=BigInt(M*q)*ss-BB**2n,Hratio=f(BigInt(B/q)**BB,P);ok(Hratio[0]>=Hratio[1]&&Hratio[0]<=Hratio[1]*BigInt(Math.min(M,B/q))**BB,"capacity");C.capacityTests++;
    if(q>1){let w=0n;for(let j=0;j<q/2;j++){let X=H[j],Y=H[j+q/2];for(const key of new Set([...X.keys(),...Y.keys()]))w+=BigInt((X.get(key)||0)-(Y.get(key)||0))**2n}ok(e-last===BigInt(M*q/2)*w,"word orthogonality");C.wordSplitIdentities++;let r=f(lastH[0]*Hratio[1],lastH[1]*Hratio[0]);ok(r[0]>=r[1]&&r[0]<=r[1]*2n**BB,"release <= one bit");C.entropyReleases++}last=e;lastH=Hratio}
   ok(last===BigInt(M-1)*BB**2n&&eq(lastH,f(1n)),"resolved word");
  }
  const beta=div(R[2*B],power[2*B]),tail=t.map(n=>minus(scale(beta,power[n]),R[n]));
  for(const d0 of [1,2,3,4,5,6,9,12,16,24,35,48]){let d=BigInt(d0),tw=1n,o=d;while(o%2n===0n){tw*=2n;o/=2n}let zclock=new Map();
   t.forEach((n,i)=>{let z=o*mod(res(R[n],tw)*inv(o,tw),tw),actual=fr(div(minus(R[n],f(z)),d)),completed=fr(div(scale(beta,power[n]),d));ok(eq(actual,fr(minus(completed,div(plus(tail[i],f(z)),d)))),"shear");C.adelicShear++;let c=n%Number(tw);if(zclock.has(c))ok(zclock.get(c)===z,"conditional shear");else zclock.set(c,z);ok(eq(fr(div(scale(beta,power[n+1]),d)),fr(scale(completed,16n))),"transport");C.coherentTransport++});
  }
  for(const T of tail)for(const L of [1,2]){let M=16n**BigInt(L),x=fr(scale(T,-1n));ok(x[0]*M/x[1]===M-1n,"finite same-forcing lock");C.lockWords++}
  const late=u.map(x=>Math.floor(x/(B/16)));for(let q=1;q<=B/16;q*=2)for(const A of group(q)){let h=Array(16).fill(0);for(const i of A)h[late[i]]++;ok(h.every(c=>c===A.length/16),"late-only release");C.lateOnlyControls++}
  shells.push({B,energyTruncated6:energy});
 }
 return {status:"PASS",exact:true,counts:C,shells,scope:"exact finite replay only; no physical or asymptotic claim"};
}
console.log(JSON.stringify(run(),null,2));
