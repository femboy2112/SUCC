// Run: node analytic_rival_probe.js
function rivalProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const lcm=(a,b)=>a/gcd(a,b)*b,odd=a=>{while(a%2n===0n)a/=2n;return a},floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),ceil=(a,b)=>-floor(-a,b);
 function vp(x,p=2n){if(!x)return Infinity;let k=0;while(x%p===0n){x/=p;k++}return k}
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,m)}
 const b=16n,pw=n=>b**BigInt(n),c=4,N=32,end=96,T=192,D=pw(320),sc=pw(T+4),P=[4n,0n,0n,-2n,-1n,-1n,0n,0n],Q=[0n,8n,4n,4n,0n,0n,-1n,0n];
 const primes=[];for(let p=3;p<=8*end;p+=2){let z=true;for(let j=3;j*j<=p;j+=2)if(p%j===0){z=false;break}if(z)primes.push(BigInt(p))}
 function rf(n){let t=BigInt(n),a=120n*t*t-89n*t+16n,dd=(2n*t-1n)*(4n*t-1n)*(8n*t-7n)*(8n*t-3n);return[a,dd]}
 let lo=0n;for(let n=1;n<=T;n++){let [a,d]=rf(n);lo+=pw(T+4-n)*a/d}
 let [a,d]=rf(T+1),hi=lo+BigInt(T)+ceil(pw(4)*a,15n*d);
 const pre=lo/pw(T+4-64);ok(pre===hi/pw(T+4-64),"certified common 64 hex prefix");
 const xlo=lo*(D/sc),xhi=hi*(D/sc);
 let M=1n;for(let j=1n;j<=8n*BigInt(end);j++)M=lcm(M,odd(j));
 const U=[0n],V=[0n],LP=[1n],LQ=[1n],G=[1n],F=[0n],H=[0n];
 for(let n=1;n<=end;n++){let fp=0n,fq=0n,l=LP.at(-1),m=LQ.at(-1);for(let j=0;j<8;j++){
  if(!P[j]&&!Q[j])continue;
  let a=BigInt(8*(n-1)+j+1),v=4n*M/a;ok(4n*M%a===0n,"den support");fp+=P[j]*v;fq+=Q[j]*v;if(P[j])l=lcm(l,odd(a));if(Q[j])m=lcm(m,odd(a));
 }ok(fp%4n===0n&&fq%8n===0n,"2-integral");fp/=4n;fq/=8n;
 F.push(fp);H.push(fq);U.push(b*U.at(-1)+fp);V.push(b*V.at(-1)+fq);LP.push(l);LQ.push(m);G.push(gcd(l,m));
 }
 function suffix(kind){if(kind==="normal"){let s="";for(let n=1;s.length<256;n++)s+=n.toString(16);return s.slice(0,256)}return Array.from({length:256},(_,i)=>Number.isInteger(Math.sqrt(i+1))?"1":"0").join("")}
 function bin(n,j){let x=1n;for(let i=1;i<=j;i++)x=x*BigInt(n-i+1)/BigInt(i);return x}
 function diff(U,n,hs){let x=0n;for(let mask=0;mask<2**hs.length;mask++){let t=n,p=0;for(let j=0;j<hs.length;j++)if(mask&(1<<j)){t+=hs[j];p++}x+=(hs.length-p)%2?-U[t]:U[t]}return x}
 let newton=0,envelopes=0,tacks=0,oddPlaces=0,protectedLarge=0,forces=0,rounding=0,changed=0,mixed=0,forcingBounds=0,forcingHeights=0,searchOffset=0,nontrivialSearch=0;const rows=[];
 for(const kind of ["normal","sparse"]){
  const ylo=pre*pw(256)+BigInt("0x"+suffix(kind)),yhi=ylo+1n,dl=ylo-xhi,dh=yhi-xlo;
  const bet=[0n],Z=[0n],Up=[0n],Vp=[0n],steps=[0n];let selectedRows=[];
  for(let n=1;n<=end;n++){
   const g=G[n],nn=BigInt(n),k=n+c+n-n.toString(2).replaceAll("0","").length,A=1n<<BigInt(k),Ln=1+Math.floor(Math.log2(n));
   let zz=0n,beta=0n,step=0n;
   const small=primes.filter(p=>p*p<=nn);
   const large=primes.filter(p=>g%p===0n&&p**4n>nn**3n&&p*p>8n*nn);
   const forbidden=[];
   for(const p of large){
    for(const W of [U,V]){
      let gg=gcd(M,W[n]),den=M/gg,num=W[n]/gg;
      if(den%p===0n){ok(den%(p*p)!==0n,"large prime depth one");const v=mod(num*inv(den/p,p),p);forbidden.push([p,mod(-v*(g/p),p)])}
    }
   }
   if(n>N){
    let past=0n;for(let j=1;j<n;j++)past+=bin(n,j)*bet[j]*(g/G[j]);
    let m=1n;for(const p of small)m*=p**BigInt(vp(g,p)+Ln);
    const residue=m*mod(past*inv(m,A),A),spacing=A*m;step=spacing*(M/g);
    const target=(dl+dh)*pw(n)*g-2n*D*residue,den=2n*D*spacing;
    let num=residue+spacing*floor(2n*target+den,2n*den),offset=0;
    while(forbidden.some(([p,v])=>mod(num,p)===v)&&offset<8*n){num+=spacing;offset++}
    ok(!forbidden.some(([p,v])=>mod(num,p)===v),"finite candidate bank");
    searchOffset+=offset;if(offset)nontrivialSearch++;
    zz=num*(M/g);beta=num-past;ok(vp(beta)>=k,"analytic Newton congruence");newton++;
    for(const d of [dl,dh]){ok(abs(num*D-g*pw(n)*d)<BigInt(8*n+1)*spacing*D,"whole target interval");rounding++}
    if(zz)changed++;
    if([33,48,64,96].includes(n))selectedRows.push({n,Gbits:g.toString(2).length,NewtonBits:k,searchOffset:offset,gridLog2Upper:spacing.toString(2).length-g.toString(2).length+1});
   }
   bet.push(beta);Z.push(zz);steps.push(step);Up.push(U[n]+zz);Vp.push(V[n]+zz);
   ok((g*zz)%M===0n&&LP[n]*Up[n]%M===0n&&LQ[n]*Vp[n]%M===0n,"envelope");envelopes+=3;
   ok(Up[n]-Vp[n]===U[n]-V[n]&&g*(Up[n]-U[n])%M===0n,"common tack");tacks++;
   for(const p of small){ok(vp(zz,p)-vp(M,p)>=Ln,"all protected integral precision");oddPlaces++}
   for(const [p] of forbidden){const od=M/gcd(M,U[n]),qd=M/gcd(M,V[n]);if(od%p===0n)ok((M/gcd(M,Up[n]))%p===0n,"P large occupancy");if(qd%p===0n)ok((M/gcd(M,Vp[n]))%p===0n,"Q large occupancy");protectedLarge++}
   const dr=zz-b*Z[n-1];ok(F[n]+dr>0n&&H[n]+dr>0n,"positive altered forces");forces+=2;
   if(n>N+1){ok(abs(dr)<BigInt(8*n+1)*steps[n]+b*BigInt(8*(n-1)+1)*steps[n-1],"exponential-grid force bound");forcingBounds++}
   if(dr){const den=M/gcd(M,dr);ok(abs(dr)*den>=M,"nonzero rational absolute lower bound");forcingHeights++}
  }
  for(const n of [16,32,48,64])for(const bank of [[2,2,2,2,2],[2,4,6,8,10]])for(let m=1;m<=5;m++){
   const h=bank.slice(0,m),orig=diff(U,n,h),alt=diff(Up,n,h);
   ok(vp(orig)===vp(alt)&&vp(alt-orig)>=vp(orig)+c+1,"all-order analytic rival valuation");mixed++;
  }
  rows.push({kind,selectedRows});
 }
 return{T,end,matched:N,prefix:pre.toString(16),newton,envelopes,tacks,oddPlaces,protectedLarge,forces,rounding,changed,mixed,forcingBounds,forcingHeights,searchOffset,nontrivialSearch,rows};
}
console.log(JSON.stringify(rivalProbe(),null,2));
