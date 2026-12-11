"use strict";
function probe(){
 const b=16n,mod=(x,m)=>((x%m)+m)%m,abs=x=>x<0n?-x:x;
 function gcd(a,c){a=abs(a);c=abs(c);while(c)[a,c]=[c,a%c];return a}
 const lcm=(a,c)=>a/gcd(a,c)*c;
 function rat(a,d=1n){const g=gcd(a,d);return[a/g,d/g]}
 const add=([a,d],[c,e])=>rat(a*e+c*d,d*e),scale=([a,d],k)=>rat(k*a,d),frac=([a,d])=>rat(mod(a,d),d),eq=([a,d],[c,e])=>a*e===c*d,fmt=([a,d])=>`${a}/${d}`,dec=([a,d])=>Number(a*1000000000000n/d)/1e12;
 function ck(t,m){if(!t)throw Error(m)}
 function inj(n,mut=false){const s=8n*BigInt(n);return [[4n,s-7n],[-2n,s-4n],[-1n,s-3n],[mut?1n:-1n,s-2n]].map(([a,d])=>rat(a,d)).reduce(add,[0n,1n])}
 ck(eq(inj(1),[47n,15n]),"first source term");
 function cloud(B,mut=false){let x=[0n,1n],H=1n;const rows=[];for(let n=1;n<2*B;n++){x=frac(add(scale(x,b),inj(n,mut)));H=lcm(lcm(H,3n),BigInt(2*n-1));if(n>=B)rows.push([x[0]*H/x[1],H])}return{H,k:rows.map(([k,h])=>k*(H/h))}}
 function pair(k,H){const B=BigInt(k.length);let S=0n;for(const x of k)for(const y of k){const d=abs(x-y),m=d<H-d?d:H-d,t=H-b*m;if(t>0n)S+=t}return rat(b*S-H*B*B,b*H*B*B)}
 function sweep(k,H){const B=BigInt(k.length),c=Array(16).fill(0n),ev=[];for(const x of k){const j=Number(b*x/H),t=mod(-b*x,H);c[j]++;if(t>0n)ev.push([t,j])}ev.sort((a,c)=>a[0]<c[0]?-1:a[0]>c[0]?1:0);let q=c.reduce((a,v)=>a+v*v,0n),sum=0n,t0=0n;for(const[t,j]of ev){sum+=(t-t0)*q;t0=t;const l=(j+1)%16;q+=2n*(c[l]-c[j]+1n);c[j]--;c[l]++}sum+=(H-t0)*q;return rat(b*sum-H*B*B,b*H*B*B)}
 function midpoint(k,H,twist=false){const B=BigInt(k.length),M=b*H,ev=new Set(["0",M.toString()]);for(const x of k)for(let j=0n;j<b;j++)ev.add(mod(j*H-b*x,M).toString());const a=[...ev].map(BigInt).sort((x,y)=>x<y?-1:x>y?1:0);let sum=0n;for(let i=1;i<a.length;i++){const c=Array(16).fill(0n);for(const x of k){const j=Number(mod(2n*b*x+a[i]+a[i-1],2n*M)/(2n*H));c[j]+=twist&&j%2?-1n:1n}const q=c.reduce((x,y)=>x+y*y,0n),s=c.reduce((x,y)=>x+y,0n);sum+=(a[i]-a[i-1])*(b*q-s*s)}return rat(sum,b*M*B*B)}
 const selected=[],controls=[];
 for(const B of [2,4,8,16,32,64,128]){const{k,H}=cloud(B),p=pair(k,H);ck(eq(p,sweep(k,H)),`pair/sweep ${B}`);if(B<=32)ck(eq(p,midpoint(k,H)),`midpoint ${B}`);ck(p[0]>=0n&&p[0]*16n<=15n*p[1],"range");selected.push({B,H_bits:H.toString(2).length,p:fmt(p),decimal_truncated:dec(p),midpoint_checked:B<=32})}
 function control(name,k,H,expect){const p=pair(k,H);ck(eq(p,sweep(k,H))&&eq(p,midpoint(k,H)),name);if(expect)ck(eq(p,expect),name+" expected");controls.push({name,p:fmt(p),decimal_truncated:dec(p)})}
 control("constant lock",Array(16).fill(0n),1n,[15n,16n]);const roots=Array.from({length:16},(_,i)=>BigInt(i));control("uniform roots",roots,16n,[0n,1n]);control("duplicate roots",Array.from({length:32},(_,i)=>BigInt(i%16)),16n,[0n,1n]);control("half-bin seam",[0n,1n],32n,[11n,16n]);ck(eq(midpoint(roots,16n,true),[1n,16n]),"relative twist");controls.push({name:"uniform roots with alternating digit phase",p:"1/16"});for(const B of [8,16,32]){const{k,H}=cloud(B,true);control("fourth pole sign mutation B="+B,k,H,null)}
 const a=cloud(16),c=cloud(16,true);ck(!eq(pair(a.k,a.H),pair(c.k,c.H)),"mutation discriminates");
 // Stationary three-digit parity-block control: one aligned and two unaligned phases.
 // Integer weight of each triple: aligned gives 16 if sum=0, otherwise 0; other phases give 2.
 const q=Array.from({length:4096},(_,i)=>2+(((i>>8)+((i>>4)&15)+(i&15))%16===0?16:0));
 ck(q.reduce((s,v)=>s+v,0)===12288,"triple norm");
 for(const [i,j] of [[0,1],[0,2],[1,2]]){const counts=Array(256).fill(0);for(let n=0;n<4096;n++){const d=[n>>8,(n>>4)&15,n&15];counts[16*d[i]+d[j]]+=q[n]}ck(counts.every(v=>v===48),"pair uniform")}
 const zero=q.reduce((s,v,i)=>s+(((i>>8)+((i>>4)&15)+(i&15))%16===0?v:0),0);ck(zero===4608,"triple constraint");
 controls.push({name:"stationary random-phase parity blocks",pair_marginals:"uniform",triple_sum_zero:fmt(rat(BigInt(zero),12288n)),uniform_triple_sum_zero:"1/16",nontrivial_triple_character:"1/3"});
 // Exhaustive exact matrix checks of controlled SWAP: b=2, two clocks, scaled projector 4P.
 const P=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i%2===j%2?1:-1));
 const G=Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>{const a=i>>2,c=j>>2,u=i&3,v=j&3,sw=((v&1)<<1)|((v&2)>>1);return(u===v?4*(a===c?1:0)-P[a][c]:0)+(u===sw?P[a][c]:0)}));
 const ex=i=>(i&1)+((i>>1)&1);
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)ck(P.reduce((s,row,k)=>s+P[i][k]*row[j],0)===4*P[i][j],"P²=P");
 for(let i=0;i<16;i++)for(let j=0;j<16;j++){ck(G[i][j]===G[j][i],"G Hermitian");ck(G.reduce((s,row,k)=>s+G[i][k]*row[j],0)===16*(i===j?1:0),"G²=I");ck(!G[i][j]||ex(i)===ex(j),"energy conservation")}
 return{base:"129234acb83f00ba3f25647b67b89bcedcc143a2",selected,controls,checks:"Exact BigInt pair/sweep/midpoint; parity triples; integer scaled projector and controlled exchange gate. All assertions passed.",scope:"Finite arithmetic and gate identities only. No root suite, Lean, hosted CI or QFT simulation."}
}
console.log(JSON.stringify(probe(), null, 2));
