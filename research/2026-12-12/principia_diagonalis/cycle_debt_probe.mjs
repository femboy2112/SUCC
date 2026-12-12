// Exact cycle-normalized debt, depth-transfer and resonance regression. Node.js, no dependencies.
function cycleDebtProbe(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const v=(n,p)=>{ck(n!==0n,"valuation zero");let a=0;while(n%p===0n){n/=p;a++}return a};
 const pow=(a,k)=>a**BigInt(k);
 const step=x=>{let y=3n*x+1n,k=v(y,2n);return [y>>BigInt(k),k]};
 const mod=(a,m)=>(a%m+m)%m;
 const credit=k=>2*k-3-Number(k===1);
 let single=0,neutral=0,borrow=0,retention=0,phaseChecks=0,creditChecks=0,runChecks=0;
 // h(x) mod 3^r lookup: 4^h=(3x+1)/4.
 const logs=[];
 for(let r=0;r<=5;r++){
  let q=pow(3n,r+1),len=pow(3n,r),u=1n,t=new Map;
  for(let i=0n;i<len;i++){ck(!t.has(String(u)),"phase permutation");t.set(String(u),i);u=u*4n%q}
  ck(u===1n,"phase period");logs.push({q,len,t});
 }
 for(let x=3n;x<=100001n;x+=2n){
  let [y,k]=step(x),D=x-1n,E=y-1n,p=v(D,3n);
  ck(pow(2n,k)*E===3n*D+4n-pow(2n,k),"centered");
  ck((k===1)===(v(D,2n)===1),"borrow gate");
  ck((k===2)===(v(D,2n)>=3),"neutral gate");
  if(k===2){
   ck(E>0n&&v(E,2n)===v(D,2n)-2&&v(E,3n)===p+1,"depth transfer");
   ck(D/(pow(2n,v(D,2n))*pow(3n,p))===E/(pow(2n,v(E,2n))*pow(3n,v(E,3n))),"unit residual");
   neutral++;
  }
  if(k===1){
   ck(2n*(y+1n)===3n*(x+1n),"other center");
   ck(v(y+1n,2n)===v(x+1n,2n)-1&&v(y+1n,3n)===v(x+1n,3n)+1,"borrow depth");
   borrow++;
  }
  let r=Math.floor((v(D,2n)-1)/2),z=x;
  for(let i=0;i<r;i++){let [zz,j]=step(z);ck(j===2,"neutral run");z=zz}
  ck(z!==1n&&step(z)[1]!==2,"maximal neutral run");runChecks++;
  let retain=E===0n||v(E,3n)>=p+1;
  ck(retain===(k%2===0&&BigInt(k-2)%(2n*pow(3n,p))===0n),"retention congruence");retention++;
  for(let {q,len,t} of logs){
    let inv4=(q+1n)/2n;inv4=inv4*inv4%q;
    let h=t.get(String((3n*x+1n)*inv4%q));
    ck(h!==undefined,"log access");
    let e=E===0n||E%q===0n;
    ck(e===(k%2===0&&mod(BigInt(k/2-1)-h,len)===0n),"exact resonance");phaseChecks++;
  }
  if(x>=7n){
    let w=credit(k);
    if(w<0)ck(E*pow(3n,-w)<=D*pow(4n,-w),"borrow credit");
    else ck(E*pow(4n,w)<=D*pow(3n,w),"repayment credit");
    creditChecks++;
  }
  single++;
 }
 let sharp=0,exhaustive=0,fixtures=[];
 for(let p=0;p<=5;p++)for(let q=0;q<=8;q++){
   let k=Number(2n+2n*pow(3n,p)),y=1n+pow(2n,2*q+2)*pow(3n,p+1);
   let x=(pow(2n,k)*y-1n)/3n;
   ck(v(x-1n,3n)===p&&v(y-1n,3n)===p+1,"sharp depth");
   let [z,kk]=step(x);ck(z===y&&kk===k,"sharp step");
   ck(Math.floor((v(y-1n,2n)-1)/2)===q,"sharp future");
   let x1=(pow(2n,k)-1n)/3n;ck(v(x1-1n,3n)===p&&step(x1)[0]===1n,"terminal sharp");
   sharp++;
   if(p<=1&&q<=2){
    for(let a=3n;a<x;a+=2n){
      if(v(a-1n,3n)!==p)continue;
      let [b,j]=step(a);
      if(j!==2&&b>1n&&v(b-1n,3n)>=p+1&&Math.floor((v(b-1n,2n)-1)/2)>=q)throw Error("nonterminal gate violated");
      exhaustive++;
    }
    fixtures.push({p,q,k,x:String(x),y:String(y)});
   }
 }
 let longBorrow=[],borrowSteps=0;
 for(let r=1;r<=8;r++){
  let M=pow(3n,r+1),a=1n,t=0;
  while(a!==M-2n){a=a*4n%M;t++;ck(t<Number(M/3n),"log target")}
  let y=(pow(4n,t)-1n)/3n;
  ck((y+1n)%pow(3n,r)===0n,"endpoint congruence");
  let x=pow(2n,r)*(y+1n)/pow(3n,r)-1n,z=x;
  ck(x>1n&&x%2n===1n&&v(x+1n,2n)===r+1,"borrow initial");
  for(let i=0;i<r;i++){let [zz,k]=step(z);ck(k===1,"borrow run");z=zz;borrowSteps++}
  ck(z===y&&step(y)[0]===1n&&step(y)[1]===2*t,"repay endpoint");
  longBorrow.push({r,t,repayGap:2*t,seedBits:x.toString(2).length,seed:r<=2?String(x):null});
 }
 let ledgers=0,terminated=0,preterminalChecks=0,creditWordChecks=0,maxOddReturns=0;
 for(let n=3n;n<=4095n;n+=2n){
  let x=n,P=1n,A=1n,B=0n,C=n-1n,c=0,hit=-1;
  for(let j=0;j<=2048;j++){
   if(x===1n&&hit===-1)hit=j;
   ck(P*x===A*n+B&&P*(x-1n)===C&&C===A*n+B-P,"cycle balance");
   if(x>1n){ck(3n*C>=2n*A*n,"terminal gap");preterminalChecks++}else ck(C===0n,"zero balance");
   ledgers++;
   if(hit>=0&&j===hit+2){terminated++;maxOddReturns=Math.max(maxOddReturns,hit);break}
   ck(j<2048,"finite trajectory cap");
   const [y,k]=step(x),old=P;
   C=3n*C+(4n-pow(2n,k))*old;
   B=3n*B+old;P*=pow(2n,k);A*=3n;c+=credit(k);
   x=y;
   if(x>1n && n>=7n && hit<0){ // credit over a segment needs avoidance of 3 and 5: checked separately
      if(c>=0)ck(3n*C>=2n*A*n,"ledger independent of credit");
      creditWordChecks++;
   }
  }
 }
 return {single,neutral,borrow,retention,phaseChecks,creditChecks,runChecks,sharp,exhaustive,fixtures,longBorrow,borrowSteps,ledgers,terminated,preterminalChecks,creditWordChecks,maxOddReturns};
}
console.log(JSON.stringify(cycleDebtProbe(),null,2));
