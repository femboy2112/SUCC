// Run: node signs_probe.js. Exact finite random-sign moment controls.
function signsProbe(){
 const ck=(v,s)=>{if(!v)throw Error(s)};
 let laws=0,signBanks=0,moments=0,dual=0,pairs=0;
 const out=[];
 for(const [b,q] of [[2,1],[2,2],[2,4],[4,1],[4,2]]){
   const d=b*q;
   for(const kind of ["balanced","lock","uneven"]){
     const counts=Array.from({length:d},(_,i)=>BigInt(kind==="balanced"?1:kind==="lock"?(i===0?d:0):1+(i*i+3*i+1)%7));
     const N=counts.reduce((a,v)=>a+v,0n);
     const marg=Array(q).fill(0n);for(let k=0;k<d;k++)marg[k%q]+=counts[k];
     const z=counts.map((c,k)=>BigInt(b)*c-marg[k%q]),s2=z.reduce((s,v)=>s+v*v,0n),s4=z.reduce((s,v)=>s+v**4n,0n);
     let M2=0n,M4=0n,large=0n;const S=1<<d;
     for(let m=0;m<S;m++){
       let a=0n;for(let k=0;k<d;k++)a+=((m>>k)&1?1n:-1n)*z[k];
       M2+=a*a;M4+=a**4n;
       if(2n*a*a>=s2)large++;
       signBanks++;
     }
     ck(M2===BigInt(S)*s2&&M4===BigInt(S)*(3n*s2*s2-2n*s4),"exact second and fourth moments");moments+=2;
     if(s2)ck(12n*large>=BigInt(S),"Paley-Zygmund finite count");dual++;
     const E=BigInt(q)*s2;
     ck(E>=0n&&N>0n,"nonnegative energy");laws++;
     out.push({b,q,kind,signBanks:S,successCount:String(large),secondMomentNumerator:String(s2),signedCountScale:String(BigInt(b)*N)});
   }
 }
 // Double-centered contrasts on small exact tables; paired kernel and squared norm.
 for(const [b,q] of [[2,1],[2,2],[4,1]])for(const kind of ["uniform","lock","pattern"]){
   const d=b*b*q,a=Array.from({length:d},(_,k)=>BigInt(kind==="uniform"?1:kind==="lock"?(k===0?d:0):1+(k*k+7*k)%5));
   const N=a.reduce((s,x)=>s+x,0n),at=(i,v,c)=>a[(i*q+v)*b+c];
   const z=[],sumav=(i,v)=>Array.from({length:b},(_,c)=>at(i,v,c)).reduce((s,x)=>s+x,0n),sumvc=(v,c)=>Array.from({length:b},(_,i)=>at(i,v,c)).reduce((s,x)=>s+x,0n);
   for(let i=0;i<b;i++)for(let v=0;v<q;v++)for(let c=0;c<b;c++){
     let s=0n;for(let j=0;j<b;j++)s+=sumav(j,v);
     z.push(BigInt(b*b)*at(i,v,c)-BigInt(b)*sumvc(v,c)-BigInt(b)*sumav(i,v)+s);
   }
   let P=0n;for(let i=0;i<b;i++)for(let j=0;j<b;j++)for(let v=0;v<q;v++)for(let c=0;c<b;c++)for(let e=0;e<b;e++){
     P+=at(i,v,c)*at(j,v,e)*BigInt((b*Number(i===j)-1)*(b*Number(c===e)-1));pairs++;
   }
   ck(z.reduce((s,x)=>s+x*x,0n)===BigInt(b*b)*P&&P>=0n&&N>0n,"double centered random-sign norm");
   dual++;
 }
 return{laws,signBanks,moments,dual,pairs,rows:out};
}
console.log(JSON.stringify(signsProbe(),null,2));
