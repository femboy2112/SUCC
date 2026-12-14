// Independent BigInt first-crossing and sharp center envelope replay.
function betaSpiralProbe(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const B=w=>{let b=0n,P=1n;for(let e of w){b=(e?3n:1n)*b+BigInt(e)*P;P*=2n}return b};
 const bits=n=>n.toString(2).length;
 let P3=1n,bMax=0n,Cn=0n,Cd=1n,arg=0,small=[];
 for(let k=1;k<=2000;k++){
   bMax=3n*bMax+(1n<<BigInt(bits(P3)-1));P3*=3n;
   let X=1n<<BigInt(bits(P3)),D=X-P3;
   if(bMax*Cd>Cn*D){Cn=bMax;Cd=D;arg=k;}
 }
 const H=Number(Cn/Cd);ck(H===420841&&arg===1636,"exact envelope ceiling");
 let checked=0,maxK=0,maxT=0,maxSeed=0;
 // Use the alternate forward source representation: 2-adic parity chosen by actual integer,
 // maintain difference through powers of 2 and 3 only to locate the coefficient crossing.
 for(let n=2;n<=H;n++){
   let x=BigInt(n),a=1n,b=1n,k=0,t=0;
   do {
     if(x%2n){x=(3n*x+1n)/2n;b*=3n;k++;}else x/=2n;
     a*=2n;t++;
     ck(k<=2000,"unresolved at cap");
   }while(a<=b);
   ck(x<BigInt(n),"finite coefficient descent");
   if(k>maxK){maxK=k;maxSeed=n}
   maxT=Math.max(maxT,t);checked++;
 }
 let words=0;
 // Enumerate all finite bits at each candidate length independently of the Python tree.
 for(let k=1;k<=9;k++){
   const Y=3n**BigInt(k),ell=bits(Y),X=1n<<BigInt(ell),D=X-Y;
   const wmin=Array(k).fill(1).concat(Array(ell-k).fill(0)),wmax=Array(ell).fill(0);
   for(let i=0;i<k;i++)wmax[bits(3n**BigInt(i))-1]=1;
   const lo=B(wmin),hi=B(wmax);let m=null,M=null,c=0;
   for(let n=0;n<2**ell;n++){
     const w=Array.from({length:ell},(_,i)=>(n>>i)&1);
     if(w.reduce((a,b)=>a+b,0)!==k)continue;
     let A=1n,G=1n,ok=true,j=0;
     for(let e of w){A*=2n;if(e)G*=3n;j++;if(A>G&&j!==ell){ok=false;break}}
     if(!ok)continue;
     const b=B(w);ck(lo<=b&&b<=hi,"sharp history band");
     m=m===null||b<m?b:m;M=M===null||b>M?b:M;
     c++;words++;
   }
   ck(m===lo&&M===hi,"sharp endpoints");small.push([k,c])
 }
 return {K:2000,H,argmax:arg,checked,maxK,maxT,maxSeed,words,small};
}
console.log(JSON.stringify(betaSpiralProbe(),null,2));
