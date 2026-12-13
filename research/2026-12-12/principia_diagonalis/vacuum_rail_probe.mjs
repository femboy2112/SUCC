// Exact two-place aperture and vacuum-tail tests. Node.js, no dependencies.
function vacuumRailProbe(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const mod=(x,m)=>(x%m+m)%m;
 function vp(x,p){if(!x)throw Error("zero valuation");let k=0;while(x%p===0n){x/=p;k++}return k}
 function powMod(a,n,m){let y=1n%m;a=mod(a,m);while(n){if(n&1n)y=y*a%m;a=a*a%m;n>>=1n}return y}
 const seeds=[0n,1n,5n,13n,21n,-2n,-31n];
 let quotient=0,conditionalWindows=0,conditionalClocks=0,crtWindows=0,crtClocks=0,mutantOrbits=0,mutantClocks=0,locks=0;
 for(let r=1;r<=6;r++){
   const Q=3n**BigInt(r),M=3n*Q;
   for(let t=0n;t<Q;t++){
     const a=powMod(4n,t,M);
     assert(a%3n===1n,"principal unit");
     const L=(a-1n)/3n;
     assert(L%3n===t%3n,"unlocked digit");
     assert(mod(3n*L+1n,M)===a,"one extra ternary digit");
     quotient++;
   }
   for(const x of seeds){
     const h=3n*x+1n;
     for(const b of [1,2,5,12,31]){
       const K=BigInt(Math.max(0,Math.ceil((b-vp(h,2n))/2))),D=1n<<BigInt(b);
       // Direct joint modular replay at a fixed binary observation horizon.
       const N=K+Q+Q/2n+1n;
       let y2=mod(x,D),y3=mod(x,Q),counts=new Map(),n=0n;
       for(let t=0n;t<N;t++){
         const plateau=mod(3n*y2+1n,D)===0n;
         assert(plateau===(t>=K),"binary horizon");
         if(plateau){const key=String(y3);counts.set(key,(counts.get(key)||0n)+1n);n++;}
         y2=mod(4n*y2+1n,D);y3=mod(4n*y3+1n,Q);conditionalClocks++;
       }
       assert(n===N-K,"tail count");
       const rem=n%Q;let variationNumerator=0n;
       for(let z=0n;z<Q;z++){
         let c=counts.get(String(z))||0n;
         assert(c===n/Q || (rem!==0n&&c===n/Q+1n),"balanced conditional count");
         let d=c*Q-n;variationNumerator+=d<0n?-d:d;
       }
       assert(variationNumerator===2n*rem*(Q-rem),"exact total variation");
       conditionalWindows++;
     }
     // Clock residues in binary and ternary output residues form an exact CRT grid.
     for(let b=0;b<=3;b++){
       const B=1n<<BigInt(b),len=B*Q,seen=new Set();
       let y=mod(x,Q);
       for(let j=0n;j<len;j++){
         const t=7n+j; // Mark an arbitrary nonzero block origin below.
         const key=`${t%B}/${y}`;
         assert(!seen.has(key),"CRT grid collision");seen.add(key);
         y=mod(4n*y+1n,Q);crtClocks++;
       }
       assert(BigInt(seen.size)===len,"CRT grid complete");crtWindows++;
     }
     for(let j=r;j<=r+3;j++){
       const t=3n**BigInt(j);
       const L=(powMod(4n,t,3n*Q)-1n)/3n;
       assert(mod(x+h*L,Q)===mod(x,Q),"sparse clock lock");locks++;
     }
   }
   for(const c of [0n,1n,3n,5n,9n,-3n])for(const x of seeds){
     const h=3n*x+c,s=h===0n?r:Math.min(r,vp(h,3n)),P=3n**BigInt(s),len=Q/P;
     let y=mod(x,Q),seen=new Set();
     for(let t=0n;t<len;t++){
       assert(mod(y-x,P)===0n,"coset support");
       assert(!seen.has(String(y)),"coset period");seen.add(String(y));
       y=mod(4n*y+c,Q);mutantClocks++;
     }
     assert(BigInt(seen.size)===len&&y===mod(x,Q),"coset coverage");mutantOrbits++;
   }
 }
 return {quotient,conditionalWindows,conditionalClocks,crtWindows,crtClocks,mutantOrbits,mutantClocks,locks};
}
console.log(JSON.stringify(vacuumRailProbe(),null,2));
