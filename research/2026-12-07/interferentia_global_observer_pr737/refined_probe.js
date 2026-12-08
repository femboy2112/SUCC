// Run node refined_probe.js. Exact source-address refinements.
function refinedProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,b)=>((a%b)+b)%b;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ok(b>0n,"denominator");const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),frac=a=>R(mod(a[0],a[1]),a[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 function pow(a,e,m){let v=1n;a=mod(a,m);while(e){if(e&1n)v=v*a%m;a=a*a%m;e>>=1n}return v%m}
 function order(p){let a=16n%p,k=1n;while(a!==1n){a=a*16n%p;k++;ok(k<p,"multiplicative order")}return k}
 function vp(x,p,max=100000){let k=0;while(k<max&&x%p===0n){x/=p;k++}return k}
 function root(B,k){let lo=0n,hi=1n;while(hi**BigInt(k)<=B)hi*=2n;while(hi-lo>1n){let m=(lo+hi)/2n;if(m**BigInt(k)<=B)lo=m;else hi=m}return lo}
 function bin(t,k){let a=1n;for(let j=1;j<=k;j++)a=a*BigInt(t-j+1)/BigInt(j);return a}
 const bank=[5n,13n,17n,37n],rows=[];let applicable=0,nonapplicable=0,valuation=0,pointChecks=0,leadingChecks=0,mutation=0,factorial=0,fiber=0;
 const C=16n**16n-1n;
 for(const B of [10n**24n+457n,10n**120n+321n,10n**240n+987n])for(let m=1;m<=4;m++){
  const k=m+1,ps=bank.slice(0,m),num=BigInt(2*k+1),den=BigInt(2*k*(k+1)),target=B**num;
  let M=4n;for(const p of ps)M=lcm(M,order(p));
  let Delta=M,as=[];
  for(const p of ps){
   let K=0,Q=1n;while(Q*p<=8n*B){Q*=p;K++}
   let s=0,S=1n,V=p**den;while(S*V<=target){S*=V;s++}
   const c=vp(16n**M-1n,p),nu=vp(C,p),r=K-nu,good=s>=c&&k*s<r&&r<=(k+1)*s;
   if(s>=c)Delta*=p**BigInt(s-c);
   const t=(Q+7n)/8n,w=Q%8n===1n?4n:-1n;
   ok(t<=B&&p%4n===1n&&(Q%8n===1n||Q%8n===5n),"source birth");
   as.push({p,K,Q,s,c,nu,r,D:r>0?p**BigInt(r):1n,t,w,good});
  }
  let u=0,two=1n;while((two*2n)**BigInt(4*k)<=B){two*=2n;u++}
  const step=two*Delta,Rb=root(B,4*k),cell=Rb/2n,ceil=(a,b)=>(a+b-1n)/b,
    l=B+ceil(cell*B,Rb),rr=B+ceil((cell+1n)*B,Rb),n0=4n*ceil(l,4n);
  let ell=0,Qdelay=1n;while(Qdelay*65536n<=B*B){Qdelay*=65536n;ell+=4}
  const row={Bdigits:B.toString().length,m,k,clockBits:u,macroCellsDigits:Rb.toString().length,stepDigits:step.toString().length,depths:as.map(a=>({p:String(a.p),K:a.K,r:a.r,s:a.s,valid:a.good})),applicable:as.every(a=>a.good)&&n0+BigInt(k+2)*step<rr};
  if(!row.applicable){nonapplicable++;rows.push(row);continue}
  applicable++;
  for(const a of as){
   const g0=pow(16n,Delta,a.D),g=pow(16n,step,a.D);
   ok(vp(g0-1n,a.p,a.r)===a.s&&vp(g-1n,a.p,a.r)===a.s,"refined and unrefined valuations");valuation+=2;
   a.g=g;a.unit=mod((C/a.p**BigInt(a.nu))*a.w*pow(16n,n0+BigInt(ell)-a.t,a.D),a.D);
   ok(gcd(a.unit,a.D)===1n,"reduced atom unit");
  }
  let fac=1n;for(let j=1;j<=k;j++)fac*=BigInt(j);
  for(const hs of [ps.map(()=>1n),ps.map((p,i)=>i%2?-p:p)]){
   let lead=R(0);for(let i=0;i<m;i++){let a=as[i];lead=add(lead,R(hs[i]*a.unit*(a.g-1n)**BigInt(k),a.D*fac))}
   for(let i=0;i<m;i++){let a=as[i];const v=vp(hs[i],a.p),vf=vp(fac,a.p);ok(vp(lead[1],a.p)===a.r-k*a.s-v+vf,"exact refined leading conductor");leadingChecks++;if(vf)factorial++}
   for(let j=0;j<=k+2;j++){
    const n=n0+BigInt(j)*step;ok(n%4n===0n&&mod(n,step)===mod(n0,step)&&Rb*(n-B)/B===cell,"same refined macro and binary fiber");fiber++;
    let phase=R(0),poly=R(0),trunc=R(0);
    for(let i=0;i<m;i++){const a=as[i],direct=mod((C/a.p**BigInt(a.nu))*a.w*pow(16n,n+BigInt(ell)-a.t,a.D),a.D);
     let z=0n,v=0n;for(let l=0;l<=k;l++){let term=a.unit*bin(j,l)*(a.g-1n)**BigInt(l);z+=term;if(l<k)v+=term}
     ok(mod(z,a.D)===direct,"literal delayed atom polynomial");pointChecks++;
     phase=add(phase,R(hs[i]*direct,a.D));poly=add(poly,R(hs[i]*mod(z,a.D),a.D));trunc=add(trunc,R(hs[i]*mod(v,a.D),a.D));
    }
    ok(eq(frac(phase),frac(poly)),"mixed polynomial");
    if(j===k){ok(!eq(frac(phase),frac(trunc)),"top-degree deletion");mutation++}
   }
  }
  rows.push(row);
 }
 ok(applicable>0&&nonapplicable>0,"finite depth boundary coverage");
 return{applicable,nonapplicable,valuation,pointChecks,leadingChecks,mutation,factorial,fiber,rows};
}
console.log(JSON.stringify(refinedProbe(),null,2));
