// Exact reflected CUCC quadratures, sine Green inverse, marked positive rays and precision allocation.
function reflectedCUCCProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const sum=a=>a.reduce((x,y)=>x+y,0n);
 const norm=a=>sum(a.map(x=>x*x));
 const add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]);
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 const mod=(a,n)=>((a%n)+n)%n;
 const shift=(f,h)=>f.map((_,i)=>f[mod(i+h,f.length)]);
 const eq=(a,b)=>a.every((x,i)=>x===b[i]);
 let cycles=0,columns=0,unitary=0,quadratures=0,contrasts=0,mixed=0,hostile=0,native=0,wordChecks=0,sl2=0,design=0;
 for(let n=1;n<=72;n++)for(let h=0;h<n;h++){
   const d=gcd(n,2*h),L=n/d,seen=new Set();
   let traceNumer=0n,cc=0;
   for(let a=0;a<n;a++)if(!seen.has(a)){
     let orb=[],x=a;
     while(!seen.has(x)){orb.push(x);seen.add(x);x=(x+2*h)%n}
     ck(x===a&&orb.length===L,"actual orbit length");cc++;
     const l=BigInt(L),g=Array.from({length:L},(_,j)=>l*l-1n-6n*BigInt(j)*BigInt(L-j));
     // Inverse sine-square kernel with common denominator 3L.
     ck(sum(g)===0n,"mean-zero Green column");
     for(let j=0;j<L;j++){
       ck(2n*g[j]-g[mod(j+1,L)]-g[mod(j-1,L)]===12n*(j===0?l-1n:-1n),"Green inverse equation");columns++;
     }
     traceNumer+=l*g[0];
   }
   ck(cc===d&&traceNumer===BigInt(d*L)*BigInt(L*L-1),"cycle trace numerator");cycles++;
   const f=Array.from({length:n},(_,i)=>BigInt((i*i+7*i+3*h)%19-9));
   const a=shift(f,h),b=shift(f,-h),C=add(a,b),D=sub(a,b);
   ck(norm(C)+norm(D)===4n*norm(f),"sum and difference norm");
   ck(eq(sub(add(shift(C,h),shift(C,-h)),sub(shift(D,h),shift(D,-h))),f.map(x=>4n*x)),"quadratic operator identity");unitary++;
   const k=(h*h+3)%n,hh=add(shift(C,k),shift(C,-k)),hd=sub(shift(C,k),shift(C,-k)),dh=add(shift(D,k),shift(D,-k)),dd=sub(shift(D,k),shift(D,-k));
   ck(norm(hh)+norm(hd)+norm(dh)+norm(dd)===16n*norm(f),"four-corner quadrature norm");
   ck(eq(dd,sub(sub(add(shift(f,h+k),shift(f,-h-k)),shift(f,h-k)),shift(f,-h+k))),"mixed finite difference");quadratures++;
 }
 const K=t=>1n+BigInt(t)*BigInt(t);
 function pair(a,b){let v=0n;for(const [x,c] of a)for(const [y,d] of b)v+=c*d*K(x-y);return v}
 for(let a=1;a<=30;a++)for(let b=1;b<=30;b++){
   const e=[[a,1n],[-a,1n]],o=[[a,1n],[-a,-1n]],e2=[[b,1n],[-b,1n]],o2=[[b,1n],[-b,-1n]];
   ck(pair(e,o2)===0n&&pair(o,e2)===0n,"even/odd decoupling");
   ck(pair(e,e2)===2n*(K(a-b)+K(a+b))&&pair(o,o2)===2n*(K(a-b)-K(a+b)),"band cross-pairing");
   ck(pair(e,e)+pair(o,o)===4n*K(0),"signed norm conservation");
   ck(pair(o,o)<0n&&pair(e,e)>0n,"positive conserved diagonal, negative odd channel");hostile++;contrasts++;
   let q=0n;for(let j of [0,1])for(let k of [0,1]){
     let v=[];for(let s of [-1,1])for(let t of [-1,1])v.push([s*a+t*b,BigInt((j?s:1)*(k?t:1))]);
     q+=pair(v,v);
   }
   ck(q===16n*K(0),"signed four-corner split");mixed++;
 }
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 function history(x,m){let w=0n,s=0;for(let i=0;i<m;i++){let e=x%2n;w|=e<<BigInt(i);s+=Number(e);x=T(x)}return {x,w,s}}
 for(let m=0;m<=11;m++){
   let X=1n<<BigInt(m);
   for(let n=4n*X;n<5n*X;n++){
     const c=history(n,m),G=3n**BigInt(c.s);
     for(let h=1n;h<=3n;h++){
       const a=history(n-X*h,m),b=history(n+X*h,m);
       ck(a.w===c.w&&b.w===c.w&&a.x===c.x-G*h&&b.x===c.x+G*h,"legal reflected positive ray");
       ck(a.x+b.x===2n*c.x,"endpoint midpoint");native++;wordChecks+=3;
     }
   }
 }
 const Mmul=(A,B)=>[A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3]];
 for(let i=-12n;i<=12n;i++)for(let j=-12n;j<=12n;j++){
   const A=[1n+i*j,i,j,1n],inv=[A[3],-A[1],-A[2],A[0]],tr=A[0]+A[3],D=sub(A,inv),z=tr*tr-4n;
   ck(eq(Mmul(A,inv),[1n,0n,0n,1n]),"SL2 determinant");
   ck(eq(add(A,inv),[tr,0n,0n,tr]),"even trace");ck(eq(Mmul(D,D),[z,0n,0n,z]),"odd scalar square");sl2++;
 }
 // Eliminate a common even nuisance from independent +/- observations.
 // Work with unit direction (a,b)/5, independent precisions p,q.
 for(let p=1n;p<=12n;p++)for(let q=1n;q<=12n;q++)for(let r=1n;r<=6n;r++)for(let s=1n;s<=6n;s++){
   const n1=4n*p*q,d1=p+q,n2=4n*r*s,d2=r+s,W=d1+d2;
   // Direct Schur numerator, with common denominator d1*d2.
   ck((p+q)**2n-(p-q)**2n===n1,"reflected nuisance Schur");
   ck(n1<=d1*d1&&n2<=d2*d2,"equal split optimum");
   // direction 1=(1,0); direction 2=(3/5,4/5).
   let A=25n*n1*d2+9n*n2*d1,B=12n*n2*d1,C=16n*n2*d1;
   ck(A*C-B*B===400n*n1*n2*d1*d2,"D-opt determinant");
   ck(4n*(A*C-B*B)<=W*W*(25n*d1*d2)**2n,"fixed total precision bound");design++;
 }
 return {cycles,columns,unitary,quadratures,contrasts,mixed,hostile,native,wordChecks,sl2,design};
}
console.log(JSON.stringify(reflectedCUCCProbe(),null,2));
