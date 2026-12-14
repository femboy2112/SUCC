// Exact BigInt/rational calibration. Run: node verify_negative_activation.js
function verifyNegativeActivation(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const abs=a=>a<0n?-a:a, mod=(x,q)=>(x%q+q)%q;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const F=(n,d=1n)=>{assert(d!==0n,"den");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
 const plus=(a,b)=>F(a[0]*b[1]+a[1]*b[0],a[1]*b[1]), neg=a=>[-a[0],a[1]], sub=(a,b)=>plus(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],pow=(a,k)=>F(a[0]**BigInt(k),a[1]**BigInt(k));
 const fac=n=>{let v=1n;for(let j=2;j<=n;j++)v*=BigInt(j);return v};
 const bin=(n,k)=>fac(n)/(fac(k)*fac(n-k));
 const bern=[F(1n),F(-1n,2n),F(1n,6n),F(0n),F(-1n,30n),F(0n),F(1n,42n)];
 const BP=(n,a)=>{let r=F(0n);for(let j=0;j<=n;j++)r=plus(r,mul(F(bin(n,j)),mul(bern[j],pow(a,n-j))));return r};
 const hz=(k,a)=>div(neg(BP(k+1,a)),F(BigInt(k+1)));
 function inv(a,q){if(q===1n)return 0n;let r=q,s=mod(a,q),t=0n,u=1n;while(s){const k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}assert(r===1n,"inverse");return mod(t,q)}
 function step(x){const b=mod(x,2n);return (3n**b*x+b)/2n}
 function replay(x,w){for(const ch of w){assert(mod(x,2n)===BigInt(ch),"integer word");x=step(x)}return x}
 function rationalReplay(p,q,w){const start=p;for(const ch of w){const b=mod(p,2n);assert(b===BigInt(ch),"rational word");const n=3n**b*p+b*q;assert(n%2n===0n,"rational integrality");p=n/2n}assert(p===start,"periodic return")}
 function data(w){let A=1n,B=1n,c=0n,s=0;for(const ch of w){const b=BigInt(ch);c=3n**b*c+b*A;A*=2n;B*=3n**b;s+=Number(b)}return {w,A,B,c,s}}
 function kernelCheck(a){ // independent division of formal exponential series
   const H=[];for(let j=0;j<=6;j++){
     let t=div(pow(neg(a),j),F(fac(j)));
     for(let i=1;i<=j;i++)t=sub(t,mul(F(i%2?-1n:1n,fac(i+1)),H[j-i]));
     H.push(t);
   }
   assert(eq(H[0],F(1n)),"kernel pole");
   for(let k=0;k<=5;k++)assert(eq(H[k+1],div(mul(F(k%2?-1n:1n),hz(k,a)),F(fac(k)))),"Laurent activation coefficient");
 }
 let words=0,expanding=0,contracting=0,integerExp=0,integerCon=0,phaseTests=0,replays=0,zetaTests=0,mirrorTests=0,heightTests=0,fullKernel=0,pairedRescues=0,cycleReports=[],levels=[];
 const anchors=[-1n,-5n,-17n,1n,2n];
 for(const a of anchors){let y=a,w="";do{w+=String(mod(y,2n));y=step(y);assert(w.length<100,"cycle control");}while(y!==a);const D=data(w);assert(D.c===(D.A-D.B)*a,"known cycle identity");cycleReports.push({anchor:String(a),word:w,A:String(D.A),B:String(D.B),c:String(D.c)})}
 const rationalControl=data("1110");assert(eq(F(rationalControl.c,rationalControl.A-rationalControl.B),F(-19n,11n)),"fractional shadow control");
 const sameCount=["110110","111100"].map(w=>{const d=data(w),a=F(d.c,d.A-d.B);return {w,A:String(d.A),B:String(d.B),p:String(a[0]),q:String(a[1])}});assert(sameCount[0].q==="1"&&sameCount[1].q!=="1","same counts control");
 for(let m=1;m<=11;m++){
   let local=0,ie=0,ic=0;
   for(let bits=1;bits<2**m;bits++){
     const w=bits.toString(2).padStart(m,"0"),{A,B,c,s}=data(w),[p,q]=F(c,A-B);
     assert(q%2n===1n&&q%3n!==0n&&gcd(q,A)===1n,"odd prime-to-6 denominator");
     rationalReplay(p,q,w);words++;local++;
     if(B>A){expanding++;if(q===1n){integerExp++;ie++}}else{contracting++;if(q===1n){integerCon++;ic++}}
     let k=1,Ak=A,Bk=B;while(Ak<=abs(p)||Bk<=abs(p)){Ak*=A;Bk*=B;k++}
     for(let jrep=0;jrep<3;jrep++,k++,Ak*=A,Bk*=B){
       const j0=q===1n?1n:mod(-p*inv(Ak,q),q);
       assert(j0>0n&&j0<=q&&gcd(j0,q)===1n,"reduced activation phase");
       const a=F(j0,q),xn=p+Ak*j0,yn=p+Bk*j0;
       assert(xn%q===0n&&yn%q===0n,"common lift");
       const x=xn/q,y=yn/q,word=w.repeat(k);
       assert(x>0n&&y>0n&&replay(x,word)===y&&replay(x+Ak,word)===y+Bk,"actual positive support");replays+=2;
       const v=q===1n?j0-2n*q:j0-q;
       const xx=(p+Ak*v)/q,yy=(p+Bk*v)/q;
       assert((p+Ak*v)%q===0n&&(p+Bk*v)%q===0n&&xx<0n&&yy<0n&&replay(xx,word)===yy,"actual negative support");replays++;
       assert(eq(F(y-x,Bk-Ak),a),"normalized displacement phase");
       assert(eq(F(p-q*x),F(-Ak*j0)),"height aperture");heightTests++;
       if(q>1n)assert(mod(j0*Ak+p,q)===0n&&j0<q,"cyclic denominator phase");
       const gap=sub(hz(1,a),F(-1n,12n)),base=mul(a,sub(F(1n),a));
       assert(eq(gap,div(base,F(2n)))&&gap[1]===q*q,"zeta squared denominator");
       assert((gap[0]===0n)===(q===1n),"exact seam test");
       if(q>1n){
         const oriented=plus(F(1n,2n),div(mul(F(3n),hz(2,a)),mul(F(2n),gap)));
         assert(eq(oriented,a),"odd/even zeta orientation");
         assert(gap[0]*2n>=q-1n,"quantized lower gap");
       }
       const b=q===1n?F(1n):sub(F(1n),a);
       for(let d=0;d<=5;d++){
         const sign=d%2?1n:-1n;
         // For q=1, d=0 requires the boundary atom, not a reflected zero offset.
         if(q===1n&&d===0)assert(eq(plus(plus(hz(d,a),hz(d,b)),F(1n)),F(0n)),"anchor count");
         else assert(eq(hz(d,b),mul(F(sign),hz(d,a))),"signed reflected finite parts");
         zetaTests++;
         // Compare finite-part normalization with exact activation of one term.
         assert(eq(sub(hz(d,a),hz(d,plus(a,F(1n)))),pow(a,d)),"one-step activation");
       }
       const g4=sub(hz(3,a),hz(3,F(1n))),g6=sub(hz(5,a),hz(5,F(1n)));
       assert(g4[0]<=0n&&g6[0]>=0n,"higher alternating signs");
       phaseTests++;mirrorTests++;
       if(m<=4){kernelCheck(a);fullKernel++}
     }
     // Bilateral basin lifts through a prescribed known signed unit anchor.
     if(m<=7){
       let e=0,power2=1n;
       while(mod(A*power2-c,B)!==0n){power2*=2n;e++;assert(e<=2*Number(B),"rescue search")}
       const minus=-(power2*2n**(B/3n)); // 2^(3^(s-1))=-1 mod B
       assert(mod(A*minus-c,B)===0n,"opposite unit phase");
       const xp=(A*power2-c)/B,xn=(A*minus-c)/B;
       assert(xp>0n&&xn<0n&&mod(xp-xn,A)===0n&&replay(xp,w)===power2&&replay(xn,w)===minus,"bilateral basin");
       assert(replay(power2,"0".repeat(e))===1n&&replay(minus,"0".repeat(e+Number(B/3n)))===-1n,"actual basin endpoint");pairedRescues++;
     }
   }
   levels.push({m,words:local,negativeIntegerWords:ie,positiveIntegerWords:ic})
 }
 return {words,expanding,contracting,integerExp,integerCon,phaseTests,replays,zetaTests,mirrorTests,heightTests,fullKernel,pairedRescues,cycleReports,sameCount,levels};
}
console.log(JSON.stringify(verifyNegativeActivation(),null,2));
