// Run: node tail_probe.js
function tailProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x,floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b,odd=a=>{while(a%2n===0n)a/=2n;return a},pw=n=>16n**BigInt(n);
 const N=224, S=pw(N+4);let lo=0n;
 const P=[4n,0n,0n,-2n,-1n,-1n,0n,0n];
 for(let n=1;n<=N;n++)for(let i=0;i<8;i++)if(P[i])lo+=floor(P[i]*pw(N+4-n),BigInt(8*(n-1)+i+1));
 const hi=lo+BigInt(4*N)+((pw(4)+14n)/15n);
 let M=1n;for(let j=1n;j<=2048n;j++)M=lcm(M,odd(j));const U=[0n];
 for(let n=1;n<=256;n++){let a=0n;for(let i=0;i<8;i++)if(P[i]){const d=BigInt(8*(n-1)+i+1);ok(4n*M%d===0n,"lane envelope");a+=P[i]*(4n*M/d)}ok(a%4n===0n,"2-integral");U.push(16n*U.at(-1)+a/4n)}
 const fact=m=>{let a=1n;for(let i=2;i<=m;i++)a*=BigInt(i);return a};
 function diff(n,hs){let a=0n;for(let mask=0;mask<2**hs.length;mask++){let k=n,j=0;for(let i=0;i<hs.length;i++)if(mask&(1<<i)){k+=hs[i];j++}a+=(hs.length-j)%2?-U[k]:U[k]}return a}
 let tailChecks=0,signChecks=0,upperChecks=0,lowerChecks=0;
 for(const n of [1,7,16,37,81])for(const bank of [[2,4,6,8,10,12,14],[2,2,2,2,2,2,2],[4,8,16,2,6,10,12]])for(let m=1;m<=7;m++){
  const a=bank.slice(0,m), C=pw(n)*a.reduce((z,h)=>z*(pw(h)-1n),1n), D=diff(n,a)*S;
  const e0=D-C*M*hi,e1=D-C*M*lo,L=m%2?e0:-e1,H=m%2?e1:-e0,den=M*S;
  ok(L>0n&&H>=L,"exact signed tail interval");signChecks++;
  let bd=1n;for(let j=1;j<=m+2;j++)bd*=BigInt(8*n+j);
  const fn=fact(m+1),up=fn*a.reduce((z,h)=>z*BigInt(8*h),1n);
  ok(H*bd<=den*up,"moment upper bound");upperChecks++;
  ok(4n*L*bd>=den*fn,"uniform moment lower bound");lowerChecks++;tailChecks++;
 }
 return{N,tailChecks,signChecks,upperChecks,lowerChecks};
}
console.log(JSON.stringify(tailProbe(),null,2));
