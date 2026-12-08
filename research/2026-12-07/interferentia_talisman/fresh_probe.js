// Run: node fresh_probe.js
function freshProbe(){
 const ok=(b,s)=>{if(!b)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b,odd=a=>{while(a%2n===0n)a/=2n;return a};
 function vp(x,p=2n){if(!x)return Infinity;let c=0;while(x%p===0n){x/=p;c++}return c}
 function inv(a,m){let r=m,s=mod(a,m),u=0n,v=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}ok(r===1n,"inverse");return mod(u,m)}
 const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),round=(a,b)=>floor(2n*a+b,2n*b),pw=n=>16n**BigInt(n);
 const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 function choose(n,k){let a=1n;for(let j=1;j<=k;j++)a=a*BigInt(n-j+1)/BigInt(j);return a}
 const sig=m=>2*m-1+vp(fact(m));
 const den=n=>{const t=BigInt(n);return(2n*t-1n)*(4n*t-1n)*(8n*t-7n)*(8n*t-3n)};
 const num=n=>{const t=BigInt(n);return 120n*t*t-89n*t+16n};
 function diff(xs,n,m){let a=0n;for(let j=0;j<=m;j++)a+=(m-j)%2?-choose(m,j)*xs[n+2*j]:choose(m,j)*xs[n+2*j];return a}
 const end=176,T=360,N=80,c=2,E=pw(T+4);
 let M=1n;for(let n=1n;n<=8n*BigInt(end);n++)M=lcm(M,odd(n));
 const P=[4n,0n,0n,-2n,-1n,-1n,0n,0n],U=[0n],F=[0n],D=[den(0)],J=[1n],env=[1n],numerator=[0n];
 let lanes=0,lcmBounds=0,productVal=0,stateVal=0,polynomial=0,mutations=0,highControls=0,parityChecks=0,localReconstruction=0;
 for(let n=1;n<=end;n++){
  const a=[2n*BigInt(n)-1n,4n*BigInt(n)-1n,8n*BigInt(n)-7n,8n*BigInt(n)-3n],j=a.reduce(lcm,1n),dd=den(n),p=num(n);
  let f=0n;for(let i=0;i<8;i++)if(P[i]){let d=BigInt(8*(n-1)+i+1);ok((4n*M)%d===0n,"lane support");f+=P[i]*(4n*M/d)}
  ok(f%4n===0n&&(f/4n)*dd===M*p,"literal forcing");lanes++;
  ok(dd%j===0n&&dd<=15n*j&&M%j===0n,"instantaneous envelope");lcmBounds++;
  D.push(dd);J.push(j);F.push(f/4n);U.push(16n*U.at(-1)+F[n]);env.push(lcm(env.at(-1),j));numerator.push(p);
  if(n>=32){
    const m=Math.ceil(Math.log2(n))+6,V=sig(m),q=1n<<BigInt(V+1),half=q/2n;
    ok(n>=2*m&&q*BigInt(n)**2n>4n*j,"local modulus dominates numerator interval");
    let invM=inv(M,q),past=0n;
    for(let i=0;i<m;i++)past+=((m-i)%2?-1n:1n)*choose(m,i)*mod(U[n-2*m+2*i]*invM,q);
    const candidate=mod(j*(half-16n*mod(U[n-1]*invM,q)-past),q);
    ok(candidate>0n&&candidate*BigInt(n)**2n<=4n*j&&candidate*M===F[n]*j,"recover withheld injection from past residues");
    localReconstruction++;
  }
 }
 for(const n of [1,2,7,8,31])for(let m=0;m<=12;m++){
  ok(vp(diff(D,n,m))>=2*m+vp(fact(m)),"den polynomial discrete divisibility");productVal++;
  if(m){ok(vp(diff(U,n,m))===sig(m),"canonical signature");stateVal++}
  if(m>2){ok(diff(numerator,n,m)===0n,"exact source polynomial");polynomial++}
 }
 for(const n of [16,32,64,96,128]){
  let m=Math.floor(n/2),s=n%2,V=sig(m),d=diff(U,s,m),unit=M/J[n],large=(1n<<BigInt(V+1))*unit;
  ok(vp(d)===V&&vp(d+unit)!==V,"unit late mutation rejected");mutations++;
  ok(vp(d+large)===V&&(F[n]+large)*BigInt(n)**2n>4n*M,"paid large numerator control");highControls++;
 }
 const alt=Array.from({length:40},(_,n)=>BigInt(n*n+((n%2)?2*n+3:-n+7)));
 for(let n=1;n<=6;n++){ok(diff(alt,n,3)===0n,"parity polynomial");parityChecks++}
 const unitThird=alt[4]-3n*alt[3]+3n*alt[2]-alt[1];ok(unitThird!==0n,"not one quadratic");
 let lo=0n;for(let n=1;n<=T;n++)for(let i=0;i<8;i++)if(P[i])lo+=floor(P[i]*pw(T+4-n),BigInt(8*(n-1)+i+1));
 const hi=lo+BigInt(4*T)+(pw(4)+14n)/15n;
 const pre=lo/pw(T+4-128);ok(pre===hi/pw(T+4-128),"original prefix certificate");
 const primes=[];for(let p=3;p<=8*end;p+=2){let z=true;for(let k=3;k*k<=p;k+=2)if(p%k===0){z=false;break}if(z)primes.push(BigInt(p))}
 function suffix(kind){let s="";if(kind==="normal"){for(let n=1;s.length<192;n++)s+=n.toString(16);return s.slice(0,192)}return Array.from({length:192},(_,i)=>Number.isInteger(Math.sqrt(i+1))?"1":"0").join("")}
 let residues=0,forceChecks=0,positive=0,allPairs=0,oldPrime=0,freshAvoid=0,changed=0,tracked=0,firstFailures=0,localFailures=0,extra=0,tailBounds=0;const rows=[];
 for(const kind of ["normal","sparse"]){
  const yl=(pre*pw(192)+BigInt("0x"+suffix(kind)))*pw(T+4-320),yh=yl+pw(T+4-320);
  const dl=yl-hi,dh=yh-lo,Z=[0n],W=[0n],altF=[0n];
  let first=0,maxSearch=0,sourceChanged=0;
  for(let n=1;n<=end;n++){
   let z=0n,f=F[n],pick=0;
   const nn=BigInt(n),s=Math.floor(Math.log2(n)),q=1n<<BigInt(s+c),j=J[n];
   if(n>N){
    const anchor=n-2**s,prior=16n*Z[n-1],r=mod(j*(Z[anchor]-prior)*inv(M,q),q);
    const u=j*(pw(n)*(dl+dh)*M-2n*E*prior)-2n*E*M*r, v=2n*E*M*q;
    let a=r+q*round(u,v),bad=[];
    for(const p of primes)if(j%p===0n&&p**4n>nn**3n&&p*p>8n*nn){
      const pM=p**BigInt(vp(M,p));
      if(U[n]%pM!==0n)bad.push(pM)
    }
    ok(bad.length<=4,"bounded fresh large-prime bank");
    while(bad.some(pM=>(U[n]+prior+a*(M/j))%pM===0n)&&pick<4){a+=q;pick++}
    ok(!bad.some(pM=>(U[n]+prior+a*(M/j))%pM===0n),"five-grid avoidance");
    freshAvoid+=bad.length;extra+=pick;maxSearch=Math.max(maxSearch,pick);
    z=prior+a*(M/j);f=F[n]+a*(M/j);
    ok(vp(z-Z[anchor])>=s+c,"clock extension");residues++;
    for(const delta of [dl,dh])ok(abs(z*E-pw(n)*delta*M)*j<=5n*q*M*E,"whole interval tracking");
    tracked+=2;
   }
   Z.push(z);W.push(U[n]+z);altF.push(f);
   ok(f===W[n]-16n*W[n-1]&&f*j%M===0n&&W[n]*env[n]%M===0n,"local envelope and exact replay");forceChecks++;
   ok(f>0n&&f*nn*nn<=4n*M,"positive bounded forcing");positive++;
   if(f!==F[n]){sourceChanged++;changed++;if(!first)first=n}
   for(let m=0;m<n;m++){const v=vp(BigInt(n-m));ok(vp(Z[n]-Z[m])>=v+c&&vp(W[n]-W[m])===v,"all pair clock isometry");allPairs++}
   for(const p of primes)if(p**4n>nn**3n&&p*p>8n*nn&&env[n]%p===0n){
    const pM=p**BigInt(vp(M,p));if(U[n]%pM!==0n){ok(W[n]%pM!==0n,"preserve occupied old prime");oldPrime++}
   }
   if(n>N+1){
     const p=n-1, qp=1n<<BigInt(Math.floor(Math.log2(p))+c);
     ok(abs(f-F[n])*J[n]*J[p]<=5n*M*(q*J[p]+16n*qp*J[n]),"fresh polynomial error bound");tailBounds++;
   }
  }
  ok(first>N&&sourceChanged>0,"nontrivial rival");
  let m=Math.floor(first/2),s=first%2;
  const v0=vp(diff(U,s,m)),v1=vp(diff(W,s,m));
  ok(v0===sig(m)&&v1!==v0,"first departure high-order witness");firstFailures++;
  const local=Math.ceil(Math.log2(first))+6,lv0=vp(diff(U,first-2*local,local)),lv1=vp(diff(W,first-2*local,local));
  ok(lv0===sig(local)&&lv1!==lv0,"logarithmic first departure witness");localFailures++;
  rows.push({kind,first,order:m,authenticValuation:v0,rivalValuation:v1,localOrder:local,localAuthenticValuation:lv0,localRivalValuation:lv1,freshChanges:sourceChanged,maxSearch,finalFreshDenBits:(M/gcd(M,altF[end])).toString(2).length,finalStateDenBits:(M/gcd(M,W[end])).toString(2).length,originalFinalDenBits:(M/gcd(M,U[end])).toString(2).length});
 }
 return{sourceClocks:end,lanes,lcmBounds,productVal,stateVal,polynomial,mutations,highControls,parityChecks,localReconstruction,prefix:pre.toString(16),endpointTerms:T,matched:N,residues,forceChecks,positive,allPairs,oldPrime,freshAvoid,changed,tracked,firstFailures,localFailures,extra,tailBounds,rows};
}
console.log(JSON.stringify(freshProbe(),null,2));
