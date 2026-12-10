"use strict";
function potestatisProbe(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a||1n};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),str=a=>a.join("/"),mod=(a,m)=>(a%m+m)%m,assert=(c,m)=>{if(!c)throw Error(m)},pow=(a,n,m)=>{let r=1n;for(a=mod(a,m);n;n>>=1n,a=a*a%m)if(n&1n)r=r*a%m;return r};
 const J={1:[7,60],4:[4,-30],5:[3,-15],6:[2,-15]},R=[1,3,5,7];
 function pulse(r,m){const j=J[(r*m)%8];if(!j)return Q(0);const [s,c]=j,sign=(r===3||r===5)&&m%2?-1:1;return Q(BigInt(sign*c),BigInt(m)*2n**BigInt((m+s)/2))}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const Mlist=[1,2,3,4,5,6,7,8,11,16,31,64],data=[];
 for(const M of Mlist){const sums=R.map(r=>Array.from({length:M},(_,i)=>pulse(r,i+1)).reduce(add,Q(0))),D=sums.reduce((a,b)=>lcm(a,b[1]),1n);data.push({M,charges:sums.map(str),protected:String(D)});}
 const Pmax=5000,c=new Uint8Array(Pmax+1),ps=[];for(let p=2;p<=Pmax;p++)if(!c[p]){ps.push(p);if(p*p<=Pmax)for(let j=p*p;j<=Pmax;j+=p)c[j]=1}
 let pulseChecks=0,cumulative=0,protectedChecks=0,denomChecks=0,weyl=0,rank=0,threshold=0,controls=0;
 // Independent direct lane-address replay in mod p, bounded before p^2.
 for(const p of ps.filter(p=>p>67)){const P=BigInt(p),r=p%8;let direct=0n,closed=Q(0),last=0;
 for(let m=1;m<=64;m++){const n=Math.floor((m*p+7)/8);for(let t=last+1;t<=n;t++){for(const [j,coef] of Object.values(J)){const a=8*t-j;if(a%p!==0)continue;assert(a%(p*p)!==0,"unexpected deeper conductor");const d=mod(BigInt(coef)*pow(BigInt(a/p),P-2n,P)*pow(pow(16n,BigInt(t),P),P-2n,P),P);direct=mod(direct+d,P);const u=pulse(r,a/p);assert(d===mod(u[0]*pow(u[1],P-2n,P),P),"pulse formula");pulseChecks++;}}last=n;closed=add(closed,pulse(r,m));assert(direct===mod(closed[0]*pow(closed[1],P-2n,P),P),"cumulative charge");cumulative++;
 if(Mlist.includes(m)){const k=(direct*closed[1]-closed[0])/P;assert(direct*closed[1]-closed[0]===k*P,"phase decomposition");assert(mod(k*P+closed[0],closed[1])===0n,"residue phase");protectedChecks+=2;}
 }}
 for(const ell of ps.filter(p=>p>=7&&p<=127)){const r=ell%8,prev=Array.from({length:ell-1},(_,i)=>pulse(r,i+1)).reduce(add,Q(0)),cur=add(prev,pulse(r,ell));assert(prev[1]%BigInt(ell)!==0n&&cur[1]%BigInt(ell)===0n,"new odd protected factor");denomChecks++;}
 // Weyl commutator exponents and affine covariance on finite prime powers.
 for(const p of [3,5,7,11,17])for(const a of [1,2]){const M=BigInt(p)**BigInt(a);for(const u of [1n,2n,M-1n])if(gcd(u,M)===1n)for(const x of [0n,1n,M-1n])for(const h of [1n,2n,M-1n]){const y=mod(x+u,M);assert(mod(h*y-h*x,M)===mod(h*u,M),"Weyl commutator");assert(mod(mod(16n*u,M)*h,M)===mod(u*mod(16n*h,M),M),"dual clock");weyl+=2}}
 // Exact real-valued carry-sign matrix, rank via rational elimination.
 const carry=(a,P,b,Q)=>a*Q+b*P>=P*Q;
 function rnk(A){let M=A.map(r=>r.map(x=>Q(x))),r=0;for(let j=0;j<M[0].length&&r<M.length;j++){let k=M.findIndex((v,i)=>i>=r&&v[j][0]!==0n);if(k<0)continue;[M[r],M[k]]=[M[k],M[r]];const pivot=M[r][j];for(let i=r+1;i<M.length;i++)if(M[i][j][0]){const x=M[i][j],f=Q(x[0]*pivot[1],x[1]*pivot[0]);for(let l=j;l<M[i].length;l++){const v=M[r][l];M[i][l]=add(M[i][l],Q(-f[0]*v[0],f[1]*v[1]));}}r++;}return r}
 for(const P of [2,3,5,7,11])for(const Z of [3,4,7,13,17])if(gcd(BigInt(P),BigInt(Z))===1n){const A=Array.from({length:P},(_,i)=>Array.from({length:Z},(_,j)=>carry(i,P,j,Z)?-1:1));assert(rnk(A)===Math.min(P,Z),"carry Schmidt rank");rank++;
 for(const K of [1,2,4,8]){const step=Math.ceil(Z/K);let err=0;const C=A.map((row,i)=>{const t=row.findIndex(x=>x===-1),cut=t<0?Z:t,rounded=Math.floor(cut/step)*step;return row.map((x,j)=>{const y=j>=rounded?-1:1;if(x!==y)err++;return y})});assert(err<=P*step,"threshold approximation");assert(rnk(C)<=K+1,"rank approximation");threshold+=2}
 // A nontrivial plaquette phase witnesses nonproduct coupling.
 assert(A[0][0]*A[P-1][Z-1]!==A[0][Z-1]*A[P-1][0],"carry rectangle");controls++;
 }
 // Finite character protection for actual cumulative charge across primes.
 const diagnostics=[];
 for(const M of [1,4,7])for(const beta of [1,0.75]){const D=BigInt(data.find(x=>x.M===M).protected);const dlist=[1n,8n,32n,D];let logs=dlist.map(()=>0);for(const p of ps.filter(p=>p>67)){const s=Array.from({length:M},(_,i)=>pulse(p%8,i+1)).reduce(add,Q(0)),P=BigInt(p),a=mod(s[0]*pow(s[1],P-2n,P),P),q=p**(-beta);for(let i=0;i<dlist.length;i++){const theta=2*Math.PI*Number(mod(a*dlist[i],P))/p;logs[i]-=.5*Math.log1p(2*q*(1-Math.cos(theta))/(1-q)**2)}}
 diagnostics.push({M,beta,primes_through:Pmax,harmonics:dlist.map(String),moduli:logs.map(Math.exp)})}
 return {exact:{pulseChecks,cumulative,protectedChecks,denomChecks,weyl,rank,threshold,controls},protected:data,diagnostics,scope:"Integer/rational checks, floating bath diagnostics only. No test of literal selected asymptotic phase."}
}
console.log(JSON.stringify(potestatisProbe(),null,2));
