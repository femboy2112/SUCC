// Exact rational cyclotomic roots, denominator debt and shadow-height repairs.
function cyclotomicProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const mod=(a,m)=>(a%m+m)%m;
 const pow=(a,b)=>a**BigInt(b);
 const abs=a=>a<0n?-a:a;
 const inv=(a,M)=>{let r=a,s=M,u=1n,v=0n;while(s){let k=r/s;[r,s]=[s,r-k*s];[u,v]=[v,u-k*v]}ck(r===1n,"unit");return mod(u,M)};
 function reduce(a,d){while(d&&a%3n===0n){a/=3n;d--}return [a,d]}
 const even=a=>a%2n===0n;
 function inverse([a,d],e){return e?reduce(2n*a-pow(3n,d),d+1):reduce(2n*a,d)}
 function T([a,d]){if(even(a))return [a/2n,d];return reduce((3n*a+pow(3n,d))/2n,d)}
 const equal=([a,d],[b,e])=>a===b&&d===e;
 const terminal=x=>x[1]===0&&(x[0]===1n||x[0]===2n);
 function decode(m,p){
  let K=Math.floor(p/3),t=p%3,y=[BigInt(3-t),0],w=Array.from({length:m},(_,j)=>(K>>(m-1-j))&1);
  let x=y.slice(),s=0,B=0n;
  for(let e of w){B=BigInt(1+2*e)*B+BigInt(e)*(1n<<BigInt(s));s++}
  for(let j=m-1;j>=0;j--)x=inverse(x,w[j]);
  return {x,y,w};
 }
 let layers=[],roots=0,forward=0,mirror=0,debtChecks=0,signChecks=0,lifts=0,liftSteps=0,rescues=0,terminalRescueSteps=0,maxRescueBits=0;
 let F0=0,F1=1;
 for(let m=1;m<=15;m++){
   let count=0,positive=0,negative=0,integer=0,debt=0,negFraction=0,mirrorInteger=0,denoms=Array(m+1).fill(0),sTotal=0;
   const P=pow(2n,m),M=3*2**m;
   for(let p=1;p<M;p+=2){
     if(p%3===0)continue;
     const {x,y,w}=decode(m,p);
     let [a,d]=x,z=x.slice(),s=w.reduce((a,b)=>a+b,0);
     let B=0n;
     for(let j=0;j<m;j++)B=BigInt(1+2*w[j])*B+BigInt(w[j])*pow(2n,j);
     ck(P*y[0]*pow(3n,d)===pow(3n,s)*a+B*pow(3n,d),"literal affine");
     ck(!terminal(x)&&a!==0n&&d<=s,"root boundary");
     if(a>0n)positive++;else negative++;
     if(d===0){ck(a>0n&&y[0]===2n,"integer terminal port");integer++}
     if(a<0n){ck(d>0,"negative fraction");negFraction++}
     for(let j=0;j<m;j++){
      ck(!terminal(z)&&Number(mod(z[0],2n))===w[j],"exact primitive clock");
      let zz=T(z);
      if(z[1]>0)ck(zz[1]===z[1]-w[j],"debt ledger");
      else ck(zz[1]===0,"integral closure");
      if(z[0]>0n)ck(zz[0]>0n,"positive closure");
      if(z[0]<0n&&zz[0]>0n)ck(3n*z[0]+pow(3n,z[1])>0n&&w[j]===1,"sign crossing");
      z=zz;forward++;debtChecks++;signChecks++;
     }
     ck(equal(z,y),"terminal");
     const comp=decode(m,M-p);
     if(d===0){ck(comp.x[1]===m-s,"conjugate debt");mirrorInteger++}
     ck(d>0||comp.x[1]>0,"no integral conjugate pair");mirror++;
     // Terminal-tail foreshadowing at actual integer heights.
     if(m<=9&&d>0){
       const D=pow(3n,d);
       for(let extra of [0,1,3,7]){
         let l=m+extra;while(pow(2n,l)<=abs(a))l++;
         const Q=pow(2n,l),j=mod(-a*inv(Q,D),D),n=(a+Q*j)/D;
         ck(j>0n&&j<D&&j%3n!==0n&&n>0n&&n<Q,"least positive matching lift");
         let xx=[n,0],rr=x.slice(),ones=0;
         for(let i=0;i<l;i++){ck(mod(xx[0],2n)===mod(rr[0],2n),"shadow word");ones+=Number(mod(rr[0],2n));xx=T(xx);rr=T(rr);liftSteps++}
         ck(terminal(rr)&&xx[0]===rr[0]+pow(3n,ones-d)*j,"false halt debt");
         const period=2n*pow(3n,d-1);
         // Modular exponent check without materializing enormous powers.
         let h=period,u=2n,b=1n;while(h){if(h&1n)b=b*u%D;u=u*u%D;h>>=1n}
         ck(b===1n&&mod(-a*inv(mod(Q*b,D),D),D)===j,"height coefficient period");
         lifts++;
         // A single terminal repunit future support: retain exact shadow prefix.
         if(m<=5&&extra<=3){
          const G=pow(3n,ones),t=rr[0],rhs=mod(1n-pow(3n,ones-d)*a*inv(mod(Q*t,G),G),G);
          let k=1,c=1n;
          while(c!==rhs){c=mod(4n*c+1n,G);k++;ck(k<=Number(G),"unique repunit time")}
          // c started at J_1=1; k=1 impossible for fractional root.
          ck(k>=2&&(BigInt(k)-1n)%pow(3n,ones-d)===0n&&(BigInt(k)-1n)%pow(3n,ones-d+1)!==0n,"repunit resonance");
          const yy=t*(pow(4n,k)-1n)/3n;
          const nnNum=Q*(yy-t)+pow(3n,ones-d)*a;
          ck(nnNum%G===0n&&nnNum>0n,"repunit repair integer");
          const nn=nnNum/G;
          let p0=[nn,0],pr=x.slice();
          for(let i=0;i<l;i++){ck(mod(p0[0],2n)===mod(pr[0],2n),"repunit shadow");p0=T(p0);pr=T(pr)}
          ck(p0[0]===yy&&terminal(pr),"repunit endpoint");
          let steps=0;while(!terminal(p0)){p0=T(p0);steps++;ck(steps<=2*k+1,"finite repair cap")}
          ck(steps===2*k-1+Number(t===2n),"exact repunit entry");
          rescues++;terminalRescueSteps+=steps;maxRescueBits=Math.max(maxRescueBits,nn.toString(2).length);
         }
       }
     }
     denoms[d]++;debt+=d;sTotal+=s;count++;roots++;
   }
   ck(count===2**m&&integer<=F1&&sTotal===m*count/2&&debt<=sTotal&&debt>=sTotal-2*count,"layer count and expected debt bound");
   layers.push({m,roots:count,integer,positive,negative,meanDebt:debt/count,maxDebt:denoms.findLastIndex(x=>x>0),fibBound:F1});
   [F0,F1]=[F1,F0+F1];
 }
 return {roots,forward,mirror,debtChecks,signChecks,lifts,liftSteps,rescues,terminalRescueSteps,maxRescueBits,layers};
}
console.log(JSON.stringify(cyclotomicProbe(),null,2));
