// Standalone exact spectral probe: node spectral_probe.js
function spectralProbe(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t;}return a;};
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"denominator");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),neg=a=>[-a[0],a[1]],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const ipow=(x,k)=>R(x[0]**BigInt(k),x[1]**BigInt(k));
 function bin(n,k){let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n-i+1)/BigInt(i);return z;}
 const bern=[R(1)];
 for(let n=1;n<=19;n++){let a=R(0);for(let j=0;j<n;j++)a=add(a,mul(R(bin(n+1,j)),bern[j]));bern.push(mul(neg(a),R(1,n+1)));}
 function B(n,x){let z=R(0);for(let j=0;j<=n;j++)z=add(z,mul(mul(R(bin(n,j)),bern[j]),ipow(x,n-j)));return z;}
 const c4=m=>m%2===0?0:m%4===1?1:-1,c8=m=>m%2===0?0:[1,7].includes(m%8)?1:-1,cm8=m=>c4(m)*c8(m);
 function L(k,f,chi){let a=R(0);for(let j=1;j<=f;j++)a=add(a,mul(R(chi(j)),B(k+1,R(j,f))));return mul(a,R(-(BigInt(f)**BigInt(k)),k+1));}
 const P=[R(4),R(0),R(0),R(-2),R(-1),R(-1),R(0),R(0)];
 const Q=[R(0),R(4),R(2),R(2),R(0),R(0),R(-1,2),R(0)];
 function source(w,k){let z=R(0);for(let j=1;j<=8;j++)z=add(z,mul(w[j-1],B(k+1,R(j,8))));return mul(z,R(-(8n**BigInt(k)),k+1));}
 const fmt=x=>x.map(String).join("/");
 let special=0,parity=0,sign=0;
 const rows=[];
 for(let k=0;k<=16;k++){
   const a=2n**BigInt(k),zeta=L(k,1,()=>1),l0=mul(R(1n-a),zeta),l4=L(k,4,c4),l8=L(k,8,c8),lm8=L(k,8,cm8);
   const pr=add(add(mul(R(3n-2n*a-8n*a*a,4),l0),mul(R(3n+2n*a,4),l4)),mul(R(5,4),add(l8,lm8)));
   const qr=add(add(mul(R(3n+16n*a+16n*a*a,8),l0),mul(R(-3n+16n*a,8),l4)),mul(R(5,8),add(neg(l8),lm8)));
   ok(eq(pr,source(P,k))&&eq(qr,source(Q,k)),"negative order character reconstruction");special+=2;
   const A=[mul(R(8n*a),l4),mul(R(4),lm8)],Y=[mul(R(-8n*a-16n*a*a),l0),mul(R(4),l8)];
   const zero=k%2?A:Y,nonzero=k%2?Y:A,expected=k%2?(-1)**((k+1)/2):(-1)**(k/2);
   ok(zero.every(v=>v[0]===0n),"parity zeros");parity++;
   ok(nonzero.every(v=>BigInt(expected)*v[0]>0n),"same sign nonvanishing channel");sign++;
   if(k<=4)rows.push({k,A:A.map(fmt),Y:Y.map(fmt),R_P:fmt(pr),R_Q:fmt(qr)});
 }
 function mu(n){let sign=1;for(let p=2;p*p<=n;p++){if(n%p)continue;n/=p;sign=-sign;if(n%p===0)return 0;while(n%p===0)n/=p;}return n>1?-sign:sign;}
 function extract(w,N,q){let z=R(0);for(let m=q;m<=8*N;m+=q)z=add(z,mul(w[(m-1)%8],R(1,BigInt(m)*16n**BigInt(Math.ceil(m/8)))));return z;}
 let mobius=0;
 for(const N of [1,2,3,7,12])for(const [w,target] of [[P,R(7,32)],[Q,R(5,32)]]){
   let z=R(0);for(let q=1;q<=8*N;q+=2)z=add(z,mul(R(mu(q)),extract(w,N,q)));
   ok(eq(z,target),"finite odd-divisor mobius inversion");mobius++;
 }
 return {negativeOrderSourceComparisons:special,parityZeroChecks:parity,nonzeroSignChecks:sign,finiteMobiusChecks:mobius,rows};
}
console.log(JSON.stringify(spectralProbe(),null,2));
