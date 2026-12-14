// Exact source-moment radius bounds and signed exchangeable refinement controls.
import {readFileSync} from 'node:fs';
function debtProbe(receipt){
 const ck=(b,m)=>{if(!b)throw Error(m)},S=BigInt(receipt.scale),upper=receipt.h.map(x=>BigInt(x[1]));
 const abs=x=>x<0n?-x:x;
 const safe=(L,r,T,M=1n)=>{const j=BigInt(r);return 2n*L>j*j&&M*9n**(j-1n)*(2n*L-j*j)*S>upper[r-1]*4n**(j-1n)*2n*L*T**j};
 // Bootstrap the lower bound for D=A+|w|^2 using Re(x^r).
 const steps=[[1,32n],[2,160n],[3,190n],[4,197n],[5,198n]];
 let L=2n,bootstrap=[];
 for(const [r,T] of steps){ck(safe(L,r,T),"certified radius bootstrap");bootstrap.push({r,old:String(L),new:String(T)});L=T}
 const offWitness=upper.map((_,i)=>i+1).filter(r=>safe(L,r,240n,2n));
 ck(offWitness.length>0,"off-critical conjugate pair bound");
 // Rational margins for arg x < 67/1000 and arg(1-x)<1/1500.
 ck(32n*1000n<67n*479n,"x angle");
 ck(288n*1500n<454571n,"1-x angle");
 ck(23n*67n<1570n&&2355n*100n===157n*1500n,"rectangular phase bound");
 // pi>3.14: Machin pi =16 atan(1/5)-4 atan(1/239).
 // atan(1/5) >=1/5-1/(3*5^3); atan(1/239)<=1/239.
 ck((16n*74n*239n-4n*375n)*100n>314n*375n*239n,"pi lower bound");
 // R^2 <= 25600/25599 < (50001/50000)^2.
 ck(25600n*50000n**2n<25599n*50001n**2n,"rate cap");
 const M=128,fact=[1n];for(let i=1;i<=M;i++)fact.push(fact[i-1]*BigInt(i));
 const C=(n,k)=>k<0||k>n?0n:fact[n]/(fact[k]*fact[n-k]);
 const cmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
 const pow=(x,m)=>{let a=[1n,0n];for(let i=0;i<m;i++)a=cmul(a,x);return a};
 function make(kind,m){
  const v=[];
  for(let k=0;k<=m;k++){
   if(kind==="complex")v.push(C(m,k)*cmul(pow([4n,3n],k),pow([4n,-3n],m-k))[0]);
   if(kind==="signed_real")v.push(C(m,k)*(2n*4n**BigInt(m-k)-4n**BigInt(k)));
   if(kind==="phase_cancel")v.push(C(m,k)*((-1n)**BigInt(k)*3n**BigInt(m-k)+3n**BigInt(k)*(-1n)**BigInt(m-k)));
   if(kind==="passive")v.push(C(m,k)*(2n**BigInt(k)*3n**BigInt(m-k)));
  }
  const D=kind==="complex"?8n**BigInt(m):kind==="phase_cancel"?2n**BigInt(m+1):5n**BigInt(m);
  return {v,D,N:v.reduce((a,x)=>a+abs(x),0n)}
 }
 let sheets=0,thin=0,sign=0,phase=0,local=0,rows=[];
 for(const kind of ["complex","signed_real","phase_cancel","passive"]){
  const A=Array.from({length:M+1},(_,m)=>make(kind,m));
  for(let m=0;m<=M;m++){
   const {v,D,N}=A[m];ck(v.reduce((a,x)=>a+x,0n)===D,"signed normalization");sheets++;
   if(kind==="complex"){
    // ||W_m|| >= ((5/4)^m-(7/20)^m)/2, <= (5/4)^m.
    ck(2n*N*20n**BigInt(m)>=D*(25n**BigInt(m)-7n**BigInt(m)),"phase lower bound");
    ck(N*4n**BigInt(m)<=D*5n**BigInt(m),"complex norm upper");
    for(let k=0;k<=Math.min(m,4);k++){ck(abs(v[k])<=C(m,k)*5n**BigInt(m),"fixed-cell decay envelope");local++}
   }
   if(kind==="phase_cancel"){
    const f=v.reduce((a,x,k)=>a+(k%2?-x:x),0n);
    ck(f===(m%2?0n:D*2n**BigInt(m)),"exact destructive generating-function phase");phase++;
   }
   if(kind==="signed_real")ck(N<=3n*D,"bounded negative mass real support");
   if(kind==="passive")ck(N===D,"positive law");
   if(m){
    const B=A[m-1];ck(N*B.D>=B.N*D,"monotone absolute charge");
    for(let j=0;j<m;j++){ck(((BigInt(m-j)*v[j]+BigInt(j+1)*v[j+1])*B.D)===BigInt(m)*D*B.v[j],"thinning");thin++}
   }
   if(m<=40&&m>0){
    for(const l of [...new Set([0,1,Math.floor(m/2),m-1])]){
     let total=0n,net=0n,success=0n,den=C(m,l);
     for(let j=0;j<=l;j++){
      let p=0n,q=0n;
      for(let k=0;k<=m;k++){let w=abs(v[k])*C(k,j)*C(m-k,l-j);if(v[k]>=0n)p+=w;else q+=w}
      ck((p-q)*A[l].D===A[l].v[j]*D*den,"coarse signed joint");
      total+=p+q;net+=abs(p-q);success+=p>q?p:q;sign++;
     }
     ck(total===N*den&&net*A[l].D===A[l].N*D*den&&2n*success===total+net,"optimal sign prediction");
    }
   }
   if([0,1,2,4,8,16,32,64,128].includes(m))rows.push({kind,m,chargeNumerator:String(N),chargeDenominator:String(D)});
  }
 }
 ck(AtoyNegative(),"signed_real contains negative mass");
 function AtoyNegative(){return make("signed_real",1).v.some(x=>x<0n)}
 return {bootstrap,offWitness,globalD:"198",offCriticalD:"240",rectangle:{successes:22,failures:2355,entries:23*2356},sheets,thin,sign,phase,local,rows,scope:"Exact arithmetic tests. All actual-zeta bounds use the prior rigorous moment interval upper endpoints and strip symmetry, not zero positions. The four finite spectral controls are declared synthetic models."}
}
console.log(JSON.stringify(debtProbe(JSON.parse(readFileSync(new URL('./carry_eta_receipt.json',import.meta.url),'utf8'))),null,2));
