"use strict";
function localControl(){
 const check=(v,m)=>{if(!v)throw Error(m)},p=97n,mod=a=>(a%p+p)%p;
 function pow(a,n){let v=1n;for(;n;n>>=1n,a=mod(a*a))if(n&1n)v=mod(v*a);return v}
 const inv=a=>pow(a,p-2n);
 function rank(A,k){A=A.map(r=>r.slice());let r=0;for(let c=0;c<k&&r<A.length;c++){let j=r;while(j<A.length&&A[j][c]===0n)j++;if(j===A.length)continue;[A[r],A[j]]=[A[j],A[r]];let z=inv(A[r][c]);A[r]=A[r].map(x=>mod(x*z));for(let i=0;i<A.length;i++)if(i!==r&&A[i][c]!==0n){let a=A[i][c];A[i]=A[i].map((x,b)=>mod(x-a*A[r][b]));}r++;}return r}
 const root=pow(5n,6n);check(pow(root,16n)===1n&&pow(root,8n)!==1n,"order");
 let fullRank=0,defect=0,shift=0;
 for(let k=1;k<=8;k++)for(let start=0;start<16;start++)for(const offset of [0,3,7]){
   const outside=Array.from({length:k},(_,i)=>(start+i*3)%16),rows=outside.map(j=>Array.from({length:k},(_,i)=>pow(root,BigInt((j*(i+offset))%16))));
   check(rank(rows,k)===k,"full rank");fullRank++;
   check(rank(rows.slice(0,-1),k)===k-1,"rank-defect control");defect++;
   for(let i=0;i<k;i++)for(let j of outside){check(pow(root,BigInt((j*(i+offset+1))%16))===mod(pow(root,BigInt((j*(i+offset))%16))*pow(root,BigInt(j))),"phase shift");shift++}
 }
 return {status:"PASS",scope:"finite field discrete Fourier rank control only; not a spectral measurement or proof of the continuum locality theorem",prime:97,rootOrder:16,fullRank,rankDefect:defect,phaseShift:shift};
}
console.log(JSON.stringify(localControl(),null,2));
