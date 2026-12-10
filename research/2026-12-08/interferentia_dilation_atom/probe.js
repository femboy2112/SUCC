// Run: node probe.js
function probe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=a=>a<0n?-a:a,mod=(x,m)=>(x%m+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function vp(a,p){a=abs(a);ok(a!==0n,"nonzero valuation");let v=0;while(a%p===0n){a/=p;v++}return v}
 function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true}
 function mu(n){let m=n,a=1;for(let p=2;p*p<=m;p++)if(m%p===0){m/=p;a=-a;if(m%p===0)return 0;while(m%p===0)m/=p}return m>1?-a:a}
 const divs=n=>Array.from({length:n},(_,i)=>i+1).filter(d=>n%d===0);
 function mul(a,b){let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c}
 function trim(a){while(a.length>1&&a.at(-1)===0n)a.pop();return a}
 function sub(a,b){return trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)-(b[i]||0n)))}
 function exactdiv(a,b){let c=a.slice(),z=Array(a.length-b.length+1).fill(0n);for(let i=z.length-1;i>=0;i--){ok(c[i+b.length-1]%b.at(-1)===0n,"integer division");z[i]=c[i+b.length-1]/b.at(-1);for(let j=0;j<b.length;j++)c[i+j]-=z[i]*b[j]}ok(c.every(x=>x===0n),"polynomial remainder zero");return trim(z)}
 function ev(a,x){return a.reduceRight((s,y)=>s*x+y,0n)}
 const cyclo=[null];let cycloChecks=0;
 for(let s=1;s<=12;s++){let a=Array(s+1).fill(0n);a[0]=-1n;a[s]=1n;let p=a.slice();for(let d of divs(s))if(d<s)p=exactdiv(p,cyclo[d]);cyclo.push(p);let prod=[1n];for(let d of divs(s))prod=mul(prod,cyclo[d]);ok(prod.length===a.length&&prod.every((v,i)=>v===a[i]),"cyclotomic polynomial decomposition");cycloChecks++;
 for(let b of [2n,3n,16n]){ok(divs(s).reduce((v,d)=>v*ev(cyclo[d],b),1n)===b**BigInt(s)-1n,"integer return denominator");cycloChecks++}}
 let ordChecks=0;for(let p of [19n,37n,73n,109n]){ok(ev(cyclo[9],16n)%p===0n&&16n**3n%p!==1n&&16n**9n%p===1n,"nine-clock prime order");ordChecks++}
 ok(ev(cyclo[9],16n)===3n*19n*37n*73n*109n,"full nine-clock factorization");ordChecks++;
 let fixed=0,mobius=0,zeta=0,unit=0,period=0,annuli=0;
 for(let b of [2,3,4,16]){
  for(let s=1;s<= (b===16?3:5);s++){
   const d=b**s-1,hist=new Map();
   for(let j=0;j<d;j++){let k=j,l=0;do{k=(b*k)%d;l++}while(k!==j&&l<=s);ok(l<=s&&s%l===0,"periodic alias");hist.set(l,(hist.get(l)||0)+1);fixed++}
   for(let r of divs(s)){const c=divs(r).reduce((a,t)=>a+mu(r/t)*(b**t-1),0);ok(c===(hist.get(r)||0)&&c%r===0,"exact period Mobius");mobius++}
   const q=b**s;let c=0;for(let j=0;j<q;j++)if(gcd(BigInt(j),BigInt(q))===1n)c++;
   // all nonzero vectors vs Z/q units: q prime power only for tested b=2,3,4,16
   let p=b%2===0?2:3;ok(c===q-q/p&&((s===1&&prime(b))?c===q-1:c<q-1),"ring-unit distinction");unit++;
   ok(d===q-1,"fixed point count");period++;
  }
  // dynamical-zeta coefficients via exact logarithmic derivative recurrence:
  // k c_k=sum_{i=1}^k (#Fix_i)c_(k-i).
  let a=[1n],bb=BigInt(b);
  for(let k=1;k<=10;k++){let z=0n;for(let i=1;i<=k;i++)z+=(bb**BigInt(i)-1n)*a[k-i];ok(z%BigInt(k)===0n,"integer zeta coefficient");a.push(z/BigInt(k));ok(a[k]===bb**BigInt(k)-bb**BigInt(k-1),"dynamical totient coefficient");zeta++}
 }
 for(let b of [2n,3n,16n])for(let k=1;k<=5;k++)for(let N=1;N<=8;N++){let a=b**BigInt(k),z=0n;for(let i=0;i<N;i++)z+=(a-1n)*a**BigInt(N-i-1);ok(z===a**BigInt(N)-1n,"finite annular geometric telescope");annuli++}
 let cutoffs=0;for(let ps of [[2],[2,3],[2,3,5],[3,5,7],[2,3,5,7,11]]){
  let P=ps.reduce((a,p)=>a*p,1),phi=ps.reduce((a,p)=>a*(p-1),1),cnt=0;for(let j=0;j<P;j++)if(gcd(BigInt(j),BigInt(P))===1n)cnt++;
  ok(cnt===phi&&ps.reduce((a,p)=>a*(1-p),1)===mu(P)*phi,"signed inverse degree and CRT units");cutoffs++
 }
 // Actual BBP source, common denominator and independent positive endpoint enclosure.
 const M=180,sv=new Uint8Array(8*(M+1)+1),pow=Array.from({length:M+2},(_,n)=>16n**BigInt(n));let D=1n;
 for(let p=3;p<sv.length;p+=2)if(!sv[p]){for(let j=p*p;j<sv.length;j+=2*p)sv[j]=1;let a=p;while(a*p<sv.length)a*=p;D*=BigInt(a)}
 let U=[0n],r=[0n],H=[1n];
 for(let n=1;n<=M+1;n++){const t=BigInt(n),z=8n*(D/(8n*t-7n))-D/(2n*t-1n)-2n*(D/(8n*t-3n))-D/(4n*t-1n);ok(z%2n===0n,"odd source");const f=z/2n;ok(f*(2n*t-1n)*(4n*t-1n)*(8n*t-7n)*(8n*t-3n)===D*(120n*t*t-89n*t+16n),"factored force");r.push(f);U.push(16n*U.at(-1)+f);H.push(lcm(H.at(-1),lcm(3n,2n*t-1n)))}
 const L=15n*pow[M],lo=15n*U[M],hi=lo+r[M+1]; // x in [lo/(D L),hi/(D L)]
 const T=[[1n],[-1n,2n]];for(let m=2;m<=115;m++)T.push(sub(mul([-2n,4n],T.at(-1)),T.at(-2)));
 let chebChecks=0,valuations=0,fresh=0,seed=0,coeffChecks=0;const rows=[];
 function certify(n,m){
  const Q=T[m],a=ev(Q,16n);ok(a>0n&&a%2n===1n&&Q.at(-1)===2n**BigInt(2*m-1),"Chebyshev normalization");chebChecks++;
  const z=Q.reduce((s,v,j)=>s+v*U[j],0n),num=pow[n]*z;
  ok(vp(num,2n)===4*n+1+2*vp(BigInt(m),2n),"exact binary precision");valuations++;
  let E0=num*L-pow[n]*a*lo,E1=num*L-pow[n]*a*hi,E=abs(E0)>abs(E1)?abs(E0):abs(E1);
  ok(E<=pow[n]*hi,"rigorous Chebyshev error bound");chebChecks++;
  const c1=Q[1];ok(vp(c1,2n)===1+2*vp(BigInt(m),2n),"linear coeff valuation");
  for(let j=2;j<=m;j++){ok(vp(Q[j],2n)>=vp(c1,2n),"coefficient valuation");if(j%2===1)ok(vp(Q[j],2n)>vp(c1,2n),"odd higher coeff strictly deeper");coeffChecks++}
  // Actual source changed by integer seed 1, normalized homogeneous mode shifts exactly.
  const mut=Q.reduce((s,v,j)=>s+v*(U[j]+D*pow[j]),0n);
  ok(mut-z===D*a,"exact seed transfer");seed++;
  if(m<=96)for(let p=8*m-7;p<=8*m;p++)if(p>17&&p%4===1&&prime(p)&&D/BigInt(p)%BigInt(p)!==0n){
    ok(vp(num,BigInt(p))-vp(D*a,BigInt(p))===-1-vp(a,BigInt(p)),"latest fresh prime retained");fresh++}
  return{n,m,denBits:a.toString(2).length,binary:vp(num,2n),Hbits:H[n].toString(2).length,realUpperBits:(D*L*a).toString(2).length-E.toString(2).length,uniformBoundBits:(D*L*a).toString(2).length-(pow[n]*hi).toString(2).length}
 }
 for(let n of [16,32,64,96])for(let m of [n,n+Math.floor(n/5)])rows.push(certify(n,m));
 for(let m=1;m<=96;m++)certify(Math.min(m,32),m);
 return{cycloChecks,ordChecks,fixed,mobius,zeta,unit,period,annuli,cutoffs,sourceTerms:M+1,chebChecks,valuations,fresh,seed,coeffChecks,rows}
}
console.log(JSON.stringify(probe(),null,2));
