// Exact source and constant-run winding robustness tests. Node.js, no dependencies.
function windingRobustProbe(){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const F=[[1,2],[0,2],[1,0]];
 const winding=(w,s=0)=>{let d=[];for(let e of w){d.push((1-2*e)*(s===0?1:-1));s=F[s][e]}return d};
 const Js=[[0],[0,1],[0,2],[0,1,2],[0,3,7],[0,1,3,7],[0,7,11,19,23]];
 const sum=(d,J)=>{let a=0,l=J.at(-1);for(let i=0;i<d.length-l;i++){let x=1;for(let j of J)x*=d[i+j];a+=x}return a};
 let edits=0,editTests=0,initTests=0,maxRatio=0;
 function checkEdit(w,v){
   for(let s=0;s<3;s++){
     const a=winding(w,s),b=winding(v,s);
     for(let J of Js){const d=Math.abs(sum(a,J)-sum(b,J)),m=J.at(-1)+1;assert(d<=12*m,"single constant edit");maxRatio=Math.max(maxRatio,d/m);editTests++}
   }edits++;
 }
 for(let w=0;w<256;w++){
   let t=Array.from({length:8},(_,j)=>(w>>j)&1);
   for(let l=0;l<t.length;l++)for(let r=l+1;r<=t.length&&t.slice(l,r).every(e=>e===t[l]);r++){
     let v=t.slice();for(let j=l;j<r;j++)v[j]^=1;checkEdit(t,v);
   }
 }
 // Long constant edits with arbitrary contexts and synchronization delays.
 for(let left of [[0,1,0],[1,1,1],[]])for(let e of [0,1])for(let right of [0,1])for(let len of [1,2,3,127,128,1024,4096]){
   let w=left.concat(Array(len).fill(e),Array(1025).fill(right),[1-right,right,1-right]),v=w.slice();
   for(let j=left.length;j<left.length+len;j++)v[j]^=1;
   checkEdit(w,v);
   for(let s=0;s<3;s++)for(let t=0;t<3;t++)for(let J of Js){
     assert(Math.abs(sum(winding(w,s),J)-sum(winding(w,t),J))<=12*(J.at(-1)+1),"initial phase change");
     initTests++;
   }
 }
 // Exact rational BBP prefix independently from Machin.
 const B=73728,G=64,N=(B+G)/4,S=1n<<BigInt(B+G);
 let lo=0n;
 for(let j=1;j<=N;j++){
   let n=BigInt(j),a=120n*n*n-89n*n+16n,b=(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n);
   lo+=a*(1n<<BigInt(B+G-4*j))/b;
 }
 const prefix=lo>>BigInt(G);
 assert(prefix===(lo+BigInt(N)+1n)>>BigInt(G),"BBP bracket");
 function atan(q,scale){
   let l=0n,h=0n,p=q,j=0n;
   while(true){
     const d=scale*(2n*j+1n)*p;
     if(d>S){if(j%2n)l--;else h++;return [l,h,Number(j)]}
     const a=S/d;if(j%2n){l-=a+1n;h-=a}else{l+=a;h+=a+1n}j++;p*=q*q;
   }
 }
 const [a,b,an]=atan(5n,1n),[c,d,cn]=atan(239n,4n);
 assert(prefix===(a-d)>>BigInt(G)&&prefix===(b-c)>>BigInt(G),"Machin bracket");
 assert((prefix>>8192n).toString(16).slice(-32)==="d9ce6f36322e5f0e999505ec4777d1d2","prior overlap");
 const actual=prefix.toString(16).padStart(B/4,"0").split("").map(x=>parseInt(x,16));
 const mod=(a,m)=>(a%m+m)%m;
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 // EXACT bare source recurrence mod 1: LCM denominators, no truncation.
 let U=0n,D=1n,raw=[];
 for(let j=0;j<actual.length;j++){
   raw.push(Number(16n*U/D));
   U=16n*U%D;
   let n=BigInt(j+1);
   for(let [a,k] of [[4n,7n],[-2n,4n],[-1n,3n],[-1n,2n]]){
     let d=8n*n-k,g=gcd(D%d,d),mul=d/g;
     U=mod(U*mul+a*(D/g),D*mul);D*=mul;
   }
 }
 function bits(d){return d.flatMap(x=>[3,2,1,0].map(k=>(x>>k)&1))}
 function shell(actual,raw,B,M,L){
   const x=actual.slice(B,B+M),y=raw.slice(B,B+M);
   const errs=x.map((a,i)=>a!==y[i]);
   let bad=0,episodes=0,starts=[],edits=0,flips=0,last=-L-1;
   for(let i=0;i<M;i++){
     if(!errs[i])continue;bad++;
     assert(y[i]===(x[i]+15)%16,"one-sided decrement");
     for(let k=1;k<=L&&i+k<M;k++)assert(x[i+k]===0,"forced zero suffix");
     if(i===0||!errs[i-1]){
       starts.push(i);episodes++;
       assert(i-last>=L+1,"episode spacing");last=i;
     }
   }
   // Consecutive bad digits: at most initial nonzero digit then zeros.
   for(let i=0;i<M;){
     if(!errs[i]){i++;continue}
     if(x[i]!==0){edits+=4;i++;}
     if(i<M&&errs[i]){assert(x[i]===0,"constant error run");edits++;while(i<M&&errs[i]){assert(x[i]===0&&y[i]===15,"constant substitution");i++}}
   }
   assert(edits<=5*episodes,"edit count");
   const p=bits(x),q=bits(y),u=winding(p),v=winding(q);
   for(let i=0;i<p.length;i++)flips+=p[i]!==q[i];
   let diff=Js.map(J=>{const z=Math.abs(sum(u,J)-sum(v,J));assert(z<=60*(J.at(-1)+1)*episodes,"shell winding robustness");return z});
   return {B,M,L,bad,episodes,flips,editBudget:edits,starts:starts.slice(0,12),diff};
 }
 const Lfor=B=>{let L=0,p=16n;while(p*16n<=BigInt(B+1)**2n){p*=16n;L++;}return L};
 const shells=[];
 for(let [b,m] of [[16,128],[128,1024],[1024,4096],[4096,4096],[8192,8192],[16384,2048]])shells.push(shell(actual,raw,b,m,Lfor(b)));
 // Hostile rational digit tapes with long zero runs, using the same positive monotone tail budget.
 const pattern=[...Array(32).fill(7),...Array.from({length:8},(_,i)=>[i+1,...Array(1024+i*13).fill(0),15]).flat(),...Array(32).fill(9),1];
 const hex=pattern.map(x=>x.toString(16)).join("");
 let num=BigInt("0x"+hex),den=16n**BigInt(pattern.length),mut=[];
 for(let i=0;i<pattern.length;i++){
   const nd=16n*num,digit=Number(nd/den);
   assert(digit===pattern[i],"rational source");
   const t=BigInt(i+1)**2n;
   // residual = {16X}/16. Exact raw phase with subtraction t_n=1/(n+1)^2.
   const a=mod(num*t-den,den*t);mut.push(Number(16n*a/(den*t)));
   num=nd%den;
 }
 const hostile=shell(pattern,mut,32,pattern.length-34,Lfor(32));
 assert(hostile.bad>0.9*hostile.M,"dense digit edits control");
 return {edits,editTests,initTests,maxRatio,bits:B,bbpTerms:N,machinTerms:[an,cn],lastHex:prefix.toString(16).slice(-32),rawStates:raw.length,lastDenominatorBits:D.toString(2).length,shells,hostile};
}
console.log(JSON.stringify(windingRobustProbe(),null,2));
