"use strict";
function currentProbe(){
 const check=(c,m)=>{if(!c)throw Error(m)},abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a||1n},Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);check(b!==0n,"denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]},add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),cmp=(a,b)=>{let c=a[0]*b[1]-b[0]*a[1];return c<0n?-1:c>0n?1:0},mod=(a,m)=>(a%m+m)%m,fl=a=>(a[0]-mod(a[0],a[1]))/a[1],inv=(a,m)=>{if(m===1n)return 0n;let b=m,x=1n,y=0n;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}check(a===1n,"inverse");return mod(x,m)},pow=n=>16n**BigInt(n),q=256n;
 const g=n=>[[60,8*n-7],[-30,8*n-4],[-15,8*n-3],[-15,8*n-2]].map(([a,b])=>Q(a,b)).reduce(add,Q(0)),R=[Q(0)],z=[],s=[],D=[];
 let source=0,crt=0,current=0,paths=0,phaseChecks=0,canonical=0,seams=0,entropy=0;const rows=[];
 const M=535;
 for(let n=1;n<=M;n++){R.push(add(mul(Q(16),R[n-1]),g(n)));source++;}
 for(let n=1;n<=M;n+=2){const [A,d]=R[n];let E=d;for(const p of [3n,5n])while(E%p===0n)E/=p;const C=d/E,c=mod(A*inv(E,C),C),u=mod(A*inv(C,E),E),zz=(A-c*E-u*C)/d;check(A===zz*d+c*E+u*C,"CRT");z[(n-1)/2]=zz;s[(n-1)/2]=add(Q(c,C),Q(u,E));crt++;}
 for(let k=1;2*k+3<=M;k++){D[k]=z[k+1]-q*z[k];check(D[k]>=-1n&&D[k]<=517n,"current bounds");const v=add(sub(mul(Q(q),s[k]),s[k+1]),add(mul(Q(16),g(2*k+2)),g(2*k+3)));check(cmp(v,Q(D[k]))===0,"current independent fraction");current++;}
 // Use one much later terminal to certify integer carries and canonical words.
 const tau=Q(15,(8*M+1)*(8*M+2)),X=[],m=[],safe=[];
 for(let k=1;2*k+1<=M;k++){const n=2*k+1,d=pow(M-n),x=sub(Q(R[M][0],R[M][1]*d),Q(z[k])),hi=add(x,Q(tau[0],tau[1]*d));X[k]=x;safe[k]=fl(x)===fl(hi);m[k]=fl(x);if(safe[k]){check(m[k]>=0n&&m[k]<=2n,"carry");canonical++;}else seams++;}
 function word(k,L){let A=0n;for(let j=0;j<L;j++)A=q*A+D[k+j];return A;}
 function hist(xs){const f=new Map();for(const x of xs){const k=String(x);f.set(k,(f.get(k)||0)+1);}return f;}
 function H(xs){const f=hist(xs);let h=0;for(const n of f.values()){let p=n/xs.length;h-=p*Math.log(p);}return h;}
 function phase(a){return Number(mod(a[0],a[1])*1000000000000000n/a[1])/1e15;}
 for(const K of [16,32,64,128]){
  const y=Array.from({length:K},(_,i)=>phase(X[K+i]));
  for(const L of [1,2,3,4,8]){
   const P=q**BigInt(L),u=[],c=[],dwords=[],md=[];
   let uncert=0;
   for(let k=K;k<2*K;k++){
    const A=word(k,L),U=mod(A,P);u.push(U);dwords.push(D.slice(k,k+L).map(String).join(","));
    // exact rational decode phase, tail compared to later finite leader
    const dx=sub(X[k],Q(A,P));check(cmp(dx,Q(0))>=0&&cmp(dx,Q(3,P))<0,"decoder enclosure");phaseChecks++;
    const n=2*k+1,hi=add(X[k],Q(tau[0],tau[1]*pow(M-n))),cl=fl(mul(Q(P),X[k])),ch=fl(mul(Q(P),hi));
    if(cl===ch&&safe[k+L]&&safe[k]){const C=mod(cl,P);check(C===mod(A+m[k+L],P),"endpoint carry quotient");check(A===C+P*m[k]-m[k+L],"full telescoping");c.push(C);md.push(m[k+L]);canonical+=2;}else uncert++;
    for(const end of [0n,1n,2n]){
     let p=end,C=0n,f=1n,ok=true;for(let j=L-1;j>=0;j--){let u=D[k+j]+p,a=mod(u,q);p=(u-a)/q;if(p<0n||p>2n){ok=false;break;}C+=f*a;f*=q;}
     if(ok){check(A===C+P*p-end,"carry path");paths++;}
    }
   }
   const delta=L*Math.log(256)-H(u);const dRaw=H(dwords);check(delta>=-1e-10,"entropy deficit");
   if(!uncert){check(Math.abs(H(c)-H(u))<=Math.log(3)+1e-10,"endpoint entropy");entropy++;}
   let worst=0;
   for(const h of [1,7,128,257]){
    let re=0,im=0;for(const x of y){re+=Math.cos(2*Math.PI*h*x);im+=Math.sin(2*Math.PI*h*x);}const W=Math.hypot(re,im)/K;
    const bound=Math.sqrt(2*Math.max(0,delta)/L)+(L-1)/K+2*Math.PI*Math.abs(h)*3/(255*L);
    check(W<=bound+1e-9,"entropy transport diagnostic");worst=Math.max(worst,W-bound);
   }
   rows.push({K,L,uncertified:uncert,quotientDistinct:hist(u).size,currentDistinct:hist(dwords).size,quotientEntropyPerDigit:H(u)/L,rawEntropyPerDigit:dRaw/L,deficitPerDigit:delta/L,diagnosticViolation:Math.max(0,worst)});
  }
 }
 return {source,crt,current,paths,phaseChecks,canonical,seams,entropy,rows,scope:"Exact rational source/current/endpoint verification, entropy and trigonometric comparisons floating diagnostics only. Common finite leader plus analytic positive tail certifies digit seams."};
}
console.log(JSON.stringify(currentProbe(),null,2));
