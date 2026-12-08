// Run: node atom_probe.js. Exact literal source address and joint polynomial checks.
function atomProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,b)=>((a%b)+b)%b;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"den");if(b<0n){a=-a;b=-b;}let g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=a=>sub(a,R(floor(a)));
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"inverse");return mod(x,m)}
 function pow(a,e,m){let z=1n;a=mod(a,m);while(e){if(e&1n)z=z*a%m;a=a*a%m;e>>=1n}return z%m}
 function vp(x,p,K){let v=0;while(v<K&&x%p===0n){x/=p;v++}return v}
 function depth(B,p){let K=0,Q=1n;while(Q*p<=8n*B){Q*=p;K++}return {K,Q}}
 const bin=(t,j)=>{let a=1n;for(let i=1;i<=j;i++)a=a*(t-BigInt(i-1))/BigInt(i);return a};
 const W=[4n,0n,0n,-2n,-1n,-1n,0n,0n],d=16n,C=16n**d-1n;
 const sets=[[5n],[5n,37n],[5n,37n,73n],[13n,17n,37n,73n]];
 function order(p){let x=16n%p,k=1n;while(x!==1n){x=x*16n%p;k++;ok(k<p,"order")}return k}
 function atoms(B,ps){return ps.map(p=>{const {K,Q}=depth(B,p),t=(Q+7n)/8n,w=W[Number((Q-1n)%8n)];ok(p%4n===1n&&w!==0n&&w%p!==0n&&t<=B,"active atom");return {p,K,Q,t,w}})}
 function x(a,n){return n<a.t?0n:mod(a.w*pow(16n,n-a.t,a.Q),a.Q)}
 function rv(a,n){return mod(x(a,n+d)-x(a,n),a.Q)}
 function scaleTerm(m,p,Q){let v=Q;while(m%p===0n){m/=p;v/=p;}ok(v>0n,"available scale");return v*inv(m,Q)}
 let modular=0,rational=0,returnComparisons=0,atomsCount=0,poly=0,leading=0,mutations=0;
 const small=[];
 for(const B of [127,509,1021]){
   const end=2*B+Number(d)-1;
   for(const ps of sets){
    const as=atoms(BigInt(B),ps);atomsCount+=as.length;ok(new Set(as.map(a=>String(a.Q))).size===as.length,"unique addresses");
    const rr=as.map(a=>({a,M:depth(BigInt(end),a.p).Q,u:0n,z:0n,om:0n,us:[0n],zs:[0n]}));
    let U=R(0),V=R(0),Us=[U],Vs=[V];
    for(let n=1;n<=end;n++){
      let r=R(0),s=R(0);
      for(let j=0;j<8;j++)if(W[j]){
       const m=8n*BigInt(n-1)+BigInt(j+1),isAtom=as.some(a=>a.Q===m);
       if(B===127){r=add(r,R(W[j],m));if(!isAtom)s=add(s,R(W[j],m));}
      }
      if(B===127){U=add(mul(R(16),U),r);V=add(mul(R(16),V),s);const zz=as.reduce((z,a)=>BigInt(n)<a.t?z:add(z,R(a.w*16n**(BigInt(n)-a.t),a.Q)),R(0));ok(eq(sub(U,V),zz),"full rational one-address split");Us.push(U);Vs.push(V);rational++;}
      for(const z of rr){
        let r=0n,s=0n;
        for(let j=0;j<8;j++)if(W[j]){
          const m=8n*BigInt(n-1)+BigInt(j+1),v=W[j]*scaleTerm(m,z.a.p,z.M);
          r+=v;if(!as.some(a=>a.Q===m))s+=v;
        }
        z.u=mod(16n*z.u+r,z.M);z.om=mod(16n*z.om+s,z.M);
        z.z=mod(16n*z.z+(BigInt(n)===z.a.t?z.a.w*(z.M/z.a.Q):0n),z.M);
        ok(z.z===x(z.a,BigInt(n))*(z.M/z.a.Q)&&mod(z.u-z.om,z.M)===z.z,"full recurrence, omitted address and closed atom");modular++;
        z.us.push(z.u);z.zs.push(z.z);
      }
    }
    for(let n=B+(4-B%4)%4;n<2*B;n+=4){
      const xx=as.reduce((z,a)=>add(z,R(rv(a,BigInt(n)),a.Q)),R(0));
      for(const z of rr){
        ok(mod(z.zs[n+16]-z.zs[n],z.M)===rv(z.a,BigInt(n))*(z.M/z.a.Q),"return atom");returnComparisons++;
      }
      if(B===127){ok(eq(frac(sub(sub(Us[n+16],Us[n]),sub(Vs[n+16],Vs[n]))),frac(xx)),"exact real sum/residual");rational++}
    }
    small.push({B,rank:ps.length,atoms:as.map(a=>({p:String(a.p),address:String(a.Q),birth:String(a.t)}))});
   }
 }
 const giant=[];
 for(const B of [10n**18n+123n,10n**24n+457n,10n**30n+789n])for(const ps of sets){
   const m=ps.length,k=m+1,num=2*k+1,den=2*k*(k+1),as=atoms(B,ps),M=ps.reduce((z,p)=>lcm(z,order(p)),4n);
   let stride=M;
   for(const a of as){
     a.s=0;while(a.p**BigInt(den*(a.s+1))<=B**BigInt(num))a.s++;
     const gg=pow(16n,M,a.Q),v=vp(gg-1n,a.p,a.K);a.min=v;
     const nu=vp(C,a.p,a.K);a.nu=nu;a.r=a.K-nu;a.D=a.p**BigInt(a.r);
     a.valid=a.s>=v&&k*a.s<a.r&&a.r<=(k+1)*a.s;
     if(a.s>=v)stride*=a.p**BigInt(a.s-v);
   }
   const n0=B+(4n-B%4n)%4n,row={B:String(B),rank:m,k,stride:String(stride),depths:as.map(a=>({p:String(a.p),K:a.K,s:a.s,r:a.r,valid:a.valid}))};
   if(!as.every(a=>a.valid)||n0+BigInt(k+2)*stride>=2n*B){row.applicable=false;giant.push(row);continue;}
   row.applicable=true;
   for(const a of as){a.g=pow(16n,stride,a.D);a.unit=rv(a,n0)/a.p**BigInt(a.nu);ok(vp(a.g-1n,a.p,a.r)===a.s&&gcd(a.unit,a.D)===1n,"actual stride and reduced unit")}
   const Q=as.reduce((z,a)=>z*a.D,1n);
   let lc=0n,denom=1n;let fact=1n;for(let j=1;j<=k;j++)fact*=BigInt(j);
   for(const a of as){const c=mod(a.unit*pow(a.g-1n,BigInt(k),a.D)*inv(fact,a.D),a.D);lc+=c*(Q/a.D);denom*=a.p**BigInt(a.r-k*a.s);}
   ok(Q/gcd(Q,lc)===denom,"mixed exact leading denominator");leading++;
   for(let j=0;j<=k+2;j++){
     let aa=0n,bb=0n;
     for(const a of as){
       let z=0n,zz=0n;for(let t=0;t<=k;t++){let term=a.unit*bin(BigInt(j),t)*pow(a.g-1n,BigInt(t),a.D);z+=term;if(t<k)zz+=term;}
       const actual=rv(a,n0+stride*BigInt(j))/a.p**BigInt(a.nu);
       ok(mod(z,a.D)===actual,"literal source address versus exact polynomial");poly++;aa+=actual*(Q/a.D);bb+=mod(zz,a.D)*(Q/a.D);
     }
     if(j===k){ok(mod(aa-bb,Q)!==0n,"top-degree deletion rejected");mutations++}
   }
   row.leadingDenominator=String(denom);giant.push(row);
 }
 return {atomsCount,modular,rational,returnComparisons,poly,leading,mutations,small,giant};
}
console.log(JSON.stringify(atomProbe(),null,2));
