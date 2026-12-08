// Run: node clock_horizon_probe.js. Exact source-clock and solenoid port calibration.
function clockHorizonProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},mod=(a,m)=>((a%m)+m)%m,abs=x=>x<0n?-x:x;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"odd unit");return mod(x,m)}
 function vp(x){if(!x)return Infinity;let k=0;while(x%2n===0n){x/=2n;k++}return k}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"den");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=a=>R(mod(a[0],a[1]),a[1]),res=(a,m)=>mod(a[0]*inv(a[1],m),m);
 const P=[4n,0n,0n,-2n,-1n,-1n,0n],r=n=>{n=BigInt(n);return R(120n*n*n-89n*n+16n,(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n))};
 const pw=n=>16n**BigInt(n),beta=pw(4);
 function F(n,k){const q=1n<<BigInt(k);let z=0n;for(let j=0;4*j<k;j++)z=mod(z+pw(j)*res(r(BigInt(n)-BigInt(j)),q),q);return z}
 let perm=0,coset=0,successor=0,signed=0,oddPass=0,oddFail=0;const clockRows=[];
 for(const d of [2,4,16,32,48,128,1])for(let m=1;m<=8;m++){
   const shift=vp(BigInt(d))+4,k=m+shift,q=1n<<BigInt(k),s=1n<<BigInt(shift),Q=1n<<BigInt(m),K=c=>mod(F(4n*c+BigInt(d),k)-F(4n*c,k),q);
   const c0=K(0n),vals=[],seen=new Set();let valid=true;
   for(let c=0n;c<Q;c++){let diff=mod(K(c)-c0,q);if(diff%s!==0n){valid=false;continue}if(d!==1)coset++;let a=diff/s;vals.push(a);seen.add(String(a));}
   if(d===1){if(valid&&BigInt(seen.size)===Q)oddPass++;else oddFail++;continue}
   ok(valid&&BigInt(seen.size)===Q,"normalized permutation");perm++;
   for(let c=0;c<Number(Q);c++){ok(vp(mod(vals[(c+1)%Number(Q)]-vals[c],Q))===0,"successor unit");successor++}
   for(const [a,b]of [[-3n,7n],[-31n,17n],[0n,2n],[5n,5n+Q/2n]]){
     const actual=mod(K(a)-K(b),q),expected=shift+vp(a-b);
     ok(vp(actual)=== (expected>=k?Infinity:expected),"signed-pair valuation");signed++;
   }
   if(m===8)clockRows.push({d,scaleBits:shift,cosetResidue:String(c0%s),permutationSize:Number(Q)});
 }
 const U=[R(0)],Fs=[R(0)];
 for(let n=1;n<=256;n++){const orig=P.reduce((z,w,i)=>w?add(z,R(w,8*(n-1)+i+1)):z,R(0));ok(eq(r(n),orig)&&orig[0]>0n,"original source");Fs.push(orig);U.push(add(mul(R(16),U.at(-1)),orig))}
 const low=mul(U[224],R(1,pw(224))),high=add(low,mul(Fs[225],R(1,15n*pw(224))));
 let chars=0,resChecks=0,prior=0,conjugacy=0,hidden=0,hiddenDist=0,sourceChecks=0;
 function canon(x,z){const m=floor(x);return [sub(x,R(m)),sub(z,R(m))]}
 function ceq(x,y){return eq(x[0],y[0])&&eq(x[1],y[1])}
 function port(s,q){return frac(mul(sub(s[0],R(res(s[1],q))),R(1,q)))}
 for(const d of [1,4,16,32])for(let n=4;n<=160;n+=4){
   const D=sub(U[n+d],U[n]),Dn=sub(U[n+d+4],U[n+4]),f=sub(Dn,mul(R(beta),D)),C=pw(d)-1n;
   const raw=canon(D,D),corrected=canon(raw[0],sub(raw[1],D));
   ok(ceq(corrected,canon(D,R(0))),"actual source relative conjugacy");sourceChecks++;
   for(let j=0;j<=Math.min(4,n/4);j++){
     const q=beta**BigInt(j),k=16*j;
     if(k){ok(res(D,q)===mod(F(n+d,k)-F(n,k),q),"actual return clock");resChecks++}
     const x=port(corrected,q);ok(eq(x,frac(mul(D,R(1,q)))),"source-relative inverse port");chars++;
     const mult=C*pw(n-4*j),lo=mul(R(mult),low),hi=mul(R(mult),high),rawLift=mul(D,R(1,q));
     const el=sub(rawLift,hi),eh=sub(rawLift,lo);
     ok(el[0]>0n&&cmp(eh,R(BigInt(d),BigInt(n)**3n*q))<=0,"certified earlier lift and scaled return tail");prior++; 
   }
   for(const [x,z]of [[raw[0],raw[1]],[R(2,7),R(11,15)],[R(6,13),R(-7,3)]]){
      const a=canon(add(mul(R(beta),x),f),add(mul(R(beta),z),f));
      const z1=canon(a[0],sub(a[1],Dn));
      const priorS=canon(x,sub(z,D)),b=canon(add(mul(R(beta),priorS[0]),f),mul(R(beta),priorS[1]));
      ok(ceq(z1,b),"exact skew conjugacy with finite real forcing");conjugacy++;
   }
 }
 for(const x of [R(0),R(1,7),R(15,16)])for(const l of [0,1,2,3])for(const z of [R(0),R(1,3),R(-4,5)]){
    const a=canon(x,z),b=canon(x,add(z,R(beta**BigInt(l))));
    for(let t=0;t<=4;t++){const u=canon(mul(R(beta**BigInt(t)),a[0]),mul(R(beta**BigInt(t)),a[1])),v=canon(mul(R(beta**BigInt(t)),b[0]),mul(R(beta**BigInt(t)),b[1]));ok(eq(u[0],v[0]),"hidden fiber all future real");hidden++}
    for(let j=0;j<=l;j++)ok(eq(port(a,beta**BigInt(j)),port(b,beta**BigInt(j))),"earlier port equality at low depth");
    ok(!eq(port(a,beta**BigInt(l+1)),port(b,beta**BigInt(l+1))),"next port detects");hiddenDist++;
 }
 return{perm,coset,successor,signed,oddPass,oddFail,clockRows,chars,resChecks,prior,conjugacy,hidden,hiddenDist,sourceChecks};
}
console.log(JSON.stringify(clockHorizonProbe(),null,2));
