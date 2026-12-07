// Run: node fresh_probe.js. Direct source history vs freshly reset convolution.
function freshProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"inverse");return mod(x,m)}
 function pow(a,e,m){let z=1n;a=mod(a,m);while(e){if(e&1n)z=z*a%m;a=a*a%m;e>>=1n}return z%m}
 const bin=(t,k)=>{let a=1n;for(let j=1;j<=k;j++)a=a*(t-BigInt(j-1))/BigInt(j);return a};
 const vp=(x,p,K)=>{let v=0;while(v<K&&x%p===0n){x/=p;v++}return v};
 function depth(n){let K=0,Q=1n;while(Q*5n<=8n*BigInt(n)){Q*=5n;K++}return {K,Q}}
 const W=[4n,0n,0n,-2n,-1n,-1n,0n,0n],p=5n,d=16,step=9,rows=[];
 let history=0,oldCubic=0,adjusted=0,freshNonzero=0,quartic=0,independent=0;
 for(const B of [1021,4099]){
   const K0=depth(B).K,T=depth(B).Q/5n,stop=2*B+d-1,Q=depth(stop).Q;
   const u=[0n],x=[0n],y=[0n],fr=[0n],edges=[B];
   for(let n=1;n<=stop;n++){
     let r=0n,deep=0n;
     for(let j=1;j<=8;j++)if(W[j-1]){
       let m=8n*BigInt(n-1)+BigInt(j),v=Q,k=m;while(k%p===0n){k/=p;v/=p}
       const z=W[j-1]*v*inv(k,Q);r+=z;if(m%T===0n)deep+=z
     }
     fr.push(mod(r-deep,Q));u.push(mod(16n*u.at(-1)+r,Q));x.push(mod(16n*x.at(-1)+deep,Q));y.push(mod(16n*y.at(-1)+r-deep,Q));
     if(n>B&&(depth(n).K!==depth(n-1).K||8n*BigInt(n)/T!==8n*BigInt(n-1)/T))edges.push(n)
   }
   edges.push(stop+1);
   const Cd=16n**16n-1n;let good=0,localQuartic=0,localFresh=0;
   for(let j=0;j<edges.length-1;j++){
     const L=edges[j],R=edges[j+1],end=Math.min(2*B,R-d);
     if(L>=end)continue;
     const J=[0n];for(let n=L+1;n<R;n++)J.push(mod(16n*J.at(-1)+fr[n],Q));
     const base=mod(Cd*y[L],Q);
     for(let n=L;n<end;n++){
       const old=mod(pow(16n,BigInt(n-L),Q)*base,Q),fresh=mod(J[n+d-L]-J[n-L],Q),ds=mod(y[n+d]-y[n],Q);
       ok(mod(old+fresh,Q)===ds,"fresh injection identity");history++;good++;
       if(fresh!==0n){freshNonzero++;localFresh++}
       if(n===L||n===end-1){let a=0n,b=0n;for(let k=L+1;k<=n+d;k++){const z=fr[k];a=mod(a+pow(16n,BigInt(n+d-k),Q)*z,Q);if(k<=n)b=mod(b+pow(16n,BigInt(n-k),Q)*z,Q)}ok(mod(a-b,Q)===fresh,"independent finite Green convolution");independent++}
     }
     for(let c=0;c<step;c++){
       const n0=L+((c-L%step+step)%step);if(n0>=end)continue;
       const n1=depth(n0).Q,scale=Q/n1,K=depth(n0).K,
             A=mod(x[n0+d]-x[n0],Q)/scale,H=mod(pow(16n,BigInt(n0-L),Q)*base,Q)/scale,g=pow(16n,BigInt(step),n1);
       // Verify the bound by the actual modulus divisibility, independently of val().
       ok(H%p**BigInt(K-(K0-2))===0n,"old shallow denominator bound");
       const s=vp(g-1n,p,K),r=K-vp(A,p,K),quarticHere=4*s<r&&r<=5*s;
       if(4*s<K0-2)continue;
       const vpoly=(a,t,m)=>{let z=0n;for(let k=0;k<=m;k++)z+=a*bin(t,k)*pow(g-1n,BigInt(k),n1);return mod(z,n1)};
       for(let n=n0,t=0n;n<end;n+=step,t++){
         const old=mod(pow(16n,BigInt(n-L),Q)*base,Q)/scale,deep=mod(x[n+d]-x[n],Q)/scale;
         ok(vpoly(H,t,3)===old,"shallow old cubic");oldCubic++;
         if(quarticHere){ok(vpoly(A,t,4)===deep,"deep quartic");quartic++;localQuartic++;
           ok(mod(vpoly(A,t,4)+vpoly(H,t,3),n1)===mod(old+deep,n1),"adjusted carrier");adjusted++;}
       }
     }
   }
   rows.push({B,good,localFresh,localQuartic});
 }
 return {history,oldCubic,adjusted,freshNonzero,quartic,independent,rows};
}
console.log(JSON.stringify(freshProbe(),null,2));
