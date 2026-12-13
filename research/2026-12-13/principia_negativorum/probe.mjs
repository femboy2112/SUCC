// Exact signed Collatz periodic-word, Hurwitz-zeta Green and terminating-shadow checks.
function verify(){
 const ok=(v,s)=>{if(!v)throw Error(s)};
 const mod=(x,m)=>(x%m+m)%m;
 const abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function powmod(a,k,m){let v=1n;a=mod(a,m);while(k){if(k&1n)v=mod(v*a,m);a=mod(a*a,m);k>>=1n}return mod(v,m)}
 function choose(n,k){let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n-i+1)/BigInt(i);return x}
 const bit=x=>Number(mod(x,2n));
 const T=x=>(bit(x)?3n*x+1n:x)/2n;
 function wordForce(w){let b=0n,s=0n;for(let j=0;j<w.length;j++){let e=BigInt(w[j]);b=(e?3n*b:b)+e*2n**BigInt(j);s+=e}return [b,s]}
 let words=0,legalSteps=0,greenChecks=0,positive=0,negative=0,zero=0;
 const rows=[],integerOrbits=new Map();
 for(let L=1;L<=13;L++){
   let counts=[0,0,0],ln=BigInt(L);
   for(let mask=0;mask<2**L;mask++){
     const w=Array.from({length:L},(_,j)=>(mask>>j)&1),[B,s]=wordForce(w),D=2n**ln-3n**s;
     // Keep the signed denominator. All rotations are legal rational points.
     let num=B,den=D;
     for(let j=0;j<L;j++){
       ok(bit(num)===w[j],"rational periodic parity");
       let a=BigInt(w[j]),num2=(a?3n*num:num)+a*den;
       ok(num2%2n===0n,"exact branch");
       num=num2/2n;legalSteps++;
     }
     ok(num===B,"periodic return");
     const sg=B===0n?1:D<0n?0:2;counts[sg]++;
     if(B%D===0n){
       let orbit=[],x=B/D;
       do{orbit.push(x);x=T(x);ok(orbit.length<=L,"integer return")}while(x!==B/D);
       let m=orbit.reduce((a,b)=>a<b?a:b);integerOrbits.set(String(m),{period:orbit.length,min:String(m)});
     }
     // F_j=D_j(-1)=A_j/(12 L) with chronological series n>=1.
     let A=[];
     for(let j=0;j<L;j++){
       let a=0n;
       for(let k=1;k<=L;k++){let t=BigInt(k);a-=BigInt(w[(j+k)%L])*(6n*t*t-6n*t*ln+ln*ln)}
       A.push(a);
     }
     ok(A.reduce((a,b)=>a+b,0n)===-ln*s,"mean zeta anchor");
     let grad=0n,source=0n;
     for(let j=0;j<L;j++){
       let j1=(j+1)%L,j0=(j+L-1)%L;
       ok(2n*A[j]-A[j1]-A[j0]===-12n*(ln*BigInt(w[j])-s),"Green activation recovery");
       grad+=(A[j1]-A[j])**2n;
       source-=12n*A[j]*(ln*BigInt(w[j])-s);greenChecks++;
     }
     ok(grad===source&&source>=0n,"Green action");
     words++;
   }
   let bin=[0n,1n,0n];for(let s=1;s<=L;s++)bin[3n**BigInt(s)>2n**ln?0:2]+=choose(L,s);
   ok(counts.every((a,i)=>BigInt(a)===bin[i]),"exact sign counts");
   negative+=counts[0];zero+=counts[1];positive+=counts[2];rows.push({L,negative:counts[0],zero:counts[1],positive:counts[2]});
 }
 let shadowCases=0,shadowSteps=0,periodReturns=0,congruenceCases=0,materialized=0,exactEscapeCases=0;
 function discreteLift(a,y,k){ // a=2 or 4, mod 3^k, target in its cyclic group
   if(k===0)return [0n,1n];
   let d=a===2n?2n:1n,modulus=3n,j=a===2n&&mod(y,3n)===2n?1n:0n;
   ok(powmod(a,j,modulus)===mod(y,modulus),"base discrete log");
   for(let i=1;i<k;i++){modulus*=3n;let found=[];
     for(let t=0n;t<3n;t++){let c=j+t*d;if(powmod(a,c,modulus)===mod(y,modulus))found.push(c)}
     ok(found.length===1,"unique discrete lift");j=found[0];d*=3n;
   }
   ok(powmod(a,j,modulus)===mod(y,modulus),"discrete log return");return [j,d]
 }
 for(const start of [-1n,-5n,-17n]){
   let cycle=[start],c=T(start);while(c!==start){cycle.push(c);c=T(c)}
   let L=cycle.length,s=cycle.reduce((a,b)=>a+bit(b),0);
   ok(3n**BigInt(s)>2n**BigInt(L),"negative expansion");
   for(const z of cycle){
     let target=z,S=0;
     for(let K=1;K<=64;K++){
       S+=bit(target);target=T(target);
       const scale=2n**BigInt(K),weight=3n**BigInt(S);
       for(let h of [1n,3n,5n]){
         let x=z+scale*h;if(x<=0n)continue;
         let x0=x,c0=z,p=0;
         for(let j=0;j<K;j++){
           ok(bit(x0)===bit(c0),"positive shadow parity");
           p+=bit(c0);x0=T(x0);c0=T(c0);
           ok(x0>0n&&x0-c0===3n**BigInt(p)*2n**BigInt(K-j-1)*h,"exact relative drift");shadowSteps++;
         }
         ok(c0===target&&x0===target+weight*h&&bit(x0)!==bit(c0),"first differing bit");shadowCases++;exactEscapeCases++;
         if(K%L===0){ok(x0===z+3n**BigInt(K/L*s)*h&&x0>x,"expansive full return");periodReturns++}
       }
       if(S===0||scale<=abs(z))continue;
       // Force the terminal value to have parity opposite to target and to terminate.
       let a=bit(target)?2n:4n,exp=S+(a===4n?1:0),rhs=a===2n?target:3n*target+1n;
       let [j,d]=discreteLift(a,rhs,exp);if(j===0n)j=d;
       const modulus=3n**BigInt(exp);
       ok(powmod(a,j,modulus)===mod(rhs,modulus),"terminating exit congruence");congruenceCases++;
       if(j<=4096n){
         let y=a===2n?2n**j:(4n**j-1n)/3n;
         ok(y>0n&&(y-target)%weight===0n,"positive exit lift");
         let h=(y-target)/weight,x=z+scale*h;
         ok(x>0n&&h%2n!==0n,"exact shadow-length exit");
         for(let i=0;i<K;i++)x=T(x);
         ok(x===y&&bit(y)!==bit(target),"constructive terminal");
         if(a===4n)ok(3n*y+1n===4n**j,"odd terminal known return");
         else ok((y&(y-1n))===0n,"power-of-two terminal");
         materialized++;
       }
     }
   }
 }
 return {words,legalSteps,greenChecks,negative,zero,positive,rows,integerOrbits:[...integerOrbits.values()],shadowCases,shadowSteps,periodReturns,congruenceCases,materialized,exactEscapeCases};
}
console.log(JSON.stringify(verify(),null,2));
