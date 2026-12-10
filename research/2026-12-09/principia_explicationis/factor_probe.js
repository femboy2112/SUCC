"use strict";
function factorProbe(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const choose=(n,k)=>{let c=1n;for(let j=1;j<=k;j++)c=c*BigInt(n-j+1)/BigInt(j);return c};
 const facts=n=>{let f=[];for(let p=2;p*p<=n;p++)if(n%p===0){let a=0;while(n%p===0){n/=p;a++}f.push([p,a]);}if(n>1)f.push([n,1]);return f};
 const M=1024,counts=Array(M+1).fill(1n);counts[0]=0n;let checks=0,local=0;const examples=[];
 for(let k=1;k<=8;k++){if(k>1){const next=Array(M+1).fill(0n);for(let d=1;d<=M;d++)for(let a=1;a*d<=M;a++)next[a*d]+=counts[a];for(let n=0;n<=M;n++)counts[n]=next[n];}
 for(let n=1;n<=M;n++){const f=facts(n);const predicted=f.reduce((x,[p,a])=>x*choose(a+k-1,k-1),1n);assert(counts[n]===predicted,"factor path count");checks++;if(k===3&&[12,60,360,1024].includes(n))examples.push({n,k,count:String(predicted),factors:f});}
 for(let a=0;a<30;a++){let sum=0n;if(k===1)sum=1n;else for(let i=0;i<=a;i++)sum+=choose(a-i+k-2,k-2);assert(sum===choose(a+k-1,k-1),"local composition");local++;}
 }
 return {checks,local,examples,scope:"Exact divisor-convolution vs prime occupation multiplicity; no numeric evaluation of zeta or near-critical entropy."};
}
console.log(JSON.stringify(factorProbe(),null,2));
