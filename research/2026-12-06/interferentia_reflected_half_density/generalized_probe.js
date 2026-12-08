// Run: node generalized_probe.js. Exact finite path and cofactor checks.
function generalizedProbe(){
 const ck=(v,s)=>{if(!v)throw Error(s)};
 const abs=x=>x<0n?-x:x,mod=(a,b)=>((a%b)+b)%b;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ck(b!==0n,"den");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return [a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const ar=a=>R(abs(a[0]),a[1]),floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=a=>sub(a,R(floor(a))),pow=(a,k)=>R(a[0]**BigInt(k),a[1]**BigInt(k));
 const P=[R(4),R(0),R(0),R(-2),R(-1),R(-1),R(0),R(0)],Q=[R(0),R(4),R(2),R(2),R(0),R(0),R(-1,2),R(0)],A=P.map((x,i)=>add(x,Q[i]));
 const oddL=n=>{let d=1n;for(let k=1n;k<=BigInt(n);k+=2n)d=lcm(d,k);return d};
 const oddpart=n=>{while(n%2n===0n)n/=2n;return n};
 function inv(a,b){let x=0n,y=1n,r=b,s=mod(a,b);while(s){const q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ck(r===1n,"inverse");return mod(x,b)}
 function anchor(Lp,Lq,d){let G=gcd(Lp,Lq),a=Lp/G,b=Lq/G,L=G*a*b,v=mul(R(L),d);ck(v[1]===1n,"compatible");return a===1n?R(0):R(mod(v[0]*inv(b,a),a),Lp)}
 function atan(x,J){let z=R(0);for(let i=0;i<J;i++)z=add(z,mul(R(i%2?-1:1,2*i+1),pow(x,2*i+1)));return z}
 const chi2=q=>[1,7].includes(q%8)?1:-1,chi4=q=>q%4===1?1:-1;
 let checks=0,reflection=0,shift=0;
 // Independently verify the exact logarithmic cancellation and both cleared Mellin equations
 // at rational w=2-t. x=w/sqrt2, so use c=(w+2/w)/2, h=(w-2/w)/2.
 for(let d=1;d<=20;d++)for(let n=0;n<=d;n++){
   let t=R(n,d),w=sub(R(2),t),c=mul(R(1,2),add(w,R(2n*w[1],w[0]))),h=mul(R(1,2),sub(w,R(2n*w[1],w[0])));
   let f3=add(pow(sub(t,R(1)),2),R(1)),ang=R(f3[1],2n*f3[0]);
   ck(eq(mul(mul(R(-4),sub(c,R(1))),ang),R(-w[1],w[0])),"log differential");reflection++;
   const D=sub(R(16),pow(t,8)),Y=P.map((v,i)=>sub(v,Q[i])),Ynum=Y.reduceRight((s,v)=>add(v,mul(t,s)),R(0));
   const yden=mul(Ynum,R(D[1],D[0]));
   ck(eq(mul(mul(sub(R(2),c),sub(c,R(1))),mul(w,yden)),mul(R(1,4),h)),"cleared odd Mellin kernel");
   ck(eq(mul(sub(c,R(1)),mul(w,ang)),R(1,4)),"cleared even Mellin kernel");shift+=2;
 }
 const rows=[];
 for(const q of [3,5,7,9,11,15]){
   const b=2n**BigInt((q+1)/2)-BigInt(chi2(q));
   // Choose the nearest of the two adjacent Gaussian powers straddling the diagonal.
   let a=1n,c=0n,m=0;
   function next(a,c){return [b*a-c,a+b*c]}
   while(true){let [u,v]=next(a,c);if(u<=v)break;[a,c]=[u,v];m++;ck(m<10000,"finite crossing")}
   let [u,v]=next(a,c);ck(u>0n&&v>0n&&u<=v&&a>c,"diagonal crossing");
   let r=R(a-c,a+c),r2=R(u-v,u+v);if(cmp(ar(r2),ar(r))<0){r=r2;m++;[a,c]=[u,v]}
   ck(cmp(ar(r),R(1,b))<=0,"residual angle");
   ck(eq(r,R(a-c,a+c)),"Gaussian residual");
   let U=R(0),V=R(0),E=R(0),lp=1n,lq=1n,lastG=1n,lastAnchor=R(0),lastK=0n;
   for(let n=1;n<=24;n++){
     let rp=R(0),rq=R(0),e=R(0);
     for(let j=1;j<=8;j++){
       const k=BigInt(8*(n-1)+j),a=P[j-1],b0=Q[j-1];
       rp=add(rp,mul(a,R(1,k)));rq=add(rq,mul(b0,R(1,k)));
       if(k%BigInt(q)===0n)e=add(e,mul(A[j-1],R(1,k)));
       if(a[0])lp=lcm(lp,oddpart(k));if(b0[0])lq=lcm(lq,oddpart(k));
     }
     U=add(mul(R(16),U),rp);V=add(mul(R(16),V),rq);E=add(mul(R(16),E),e);
     const scale=16n**BigInt(n);let J=1;while(b**BigInt(2*J+1)<scale)J++;
     const W=add(mul(R(BigInt(m*q*chi2(q)*chi4(q)),2n),E),mul(R(scale,4),atan(r,J)));
     const l=oddL(Math.floor(8*n/q)),H=4n*l*r[1]**BigInt(2*J-1),G0=gcd(lp,lq),G=gcd(G0,H);
     ck(H%W[1]===0n&&G%l===0n&&G0%G===0n,"hybrid envelope");
     ck(G%lastG===0n,"nested intersection");
     // The extra part divides the fixed rational residual denominator power.
     let z=G/l;ck(gcd(z,r[1]**BigInt(2*J-1))===z,"only fixed residual primes");
     const x=anchor(lp,lq,sub(U,V)),y=anchor(G0,H,sub(sub(U,W),x)),p=add(x,y),p0=sub(p,R(floor(mul(R(G),p)),G));
     const k=mul(R(G),sub(frac(U),p0));
     ck(k[1]===1n&&k[0]>=0n&&k[0]<G,"exact cofactor");
     ck(eq(frac(add(p0,R(k[0],G))),frac(U)),"phase reconstruction");
     const inj=mul(R(G),sub(add(mul(R(16),lastAnchor),rp),p0));
     ck(inj[1]===1n&&mod(16n*(G/lastG)*lastK+inj[0],G)===k[0],"exact affine step");
     lastG=G;lastAnchor=p0;lastK=k[0];checks++;
     if(n===24)rows.push({q,b:String(b),m,residual:r.map(String),J,pairBits:G0.toString(2).length,tripleBits:G.toString(2).length,oddLBits:l.toString(2).length});
   }
 }
 return {logDifferentialPoints:reflection,clearedMellinKernelChecks:shift,generalizedCofactorClocks:checks,rows};
}
console.log(JSON.stringify(generalizedProbe(),null,2));
