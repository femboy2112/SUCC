"use strict";
function replay(){
 const assert=(x,m)=>{if(!x)throw Error(m)},mod=(a,m)=>(a%m+m)%m;
 const inv=(a,m)=>{let b=m,x=1n,y=0n;a=mod(a,m);while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}assert(a===1n,"unit");return mod(x,m)};
 const poly=(x,c)=>c.reduce((s,a)=>s*x+BigInt(a),0n);
 const gp=(x,M)=>mod(15n*poly(x,[120,-89,16])*inv((2n*x-1n)*(4n*x-1n)*(8n*x-7n)*(8n*x-3n),M),M);
 const gm=(x,M)=>mod(-15n*poly(x,[480,-628,229,-16])*inv((2n*x-1n)*(4n*x-3n)*(8n*x-5n)*(8n*x-1n),M),M);
 const F=(x,M,fun)=>{let s=0n;for(let j=0n,b=1n;b<M;j++,b*=16n)s=mod(s+b*fun(x-j,M),M);return s};
 const D=(x,M)=>mod(F(x,M,gp)+F(x,M,gm),M);
 const v2=x=>{if(x===0n)return Infinity;let v=0;while(x%2n===0n){x/=2n;v++}return v};
 let values=0,fibers=0,branchBits=0,pastPairs=0,forecast=0,weak=0;
 const rows=[];
 for(const m of [11,12,13,14,15]){const M=2n**BigInt(m),groups=new Map(),past=new Map();let max=0;
 for(let x=0n;x<M;x+=8n){const d=D(x,M),y=D(x-2n,M);values+=2;const k=String(d);if(!groups.has(k))groups.set(k,[]);groups.get(k).push(x);
  const prev=past.get(String(y));if(prev!==undefined)assert(mod(x-prev,2n**BigInt(m-4))===0n,"past inverse collision");else past.set(String(y),x);
 }
 assert(past.size===Number(2n**BigInt(m-7)),"past image count");
 for(const [d,xx] of groups){const v=v2(xx[0]);if(!Number.isFinite(v)||m<2*v+5)continue;const k=m-v-3,P=2n**BigInt(k),parts=new Map();for(const x of xx){const a=String(mod(x,P)),z=String(D(x-2n,2n**BigInt(v+6)));if(!parts.has(a))parts.set(a,z);else assert(parts.get(a)===z,"bit constant in branch");branchBits++;}
 assert(parts.size===2&&xx.length===2**(v+4),"neutral fiber count");assert(new Set(parts.values()).size===2,"branches split");fibers++;max=Math.max(max,xx.length);}
 for(let j=0;j<64;j++){const x=BigInt((j*113+7)%Number(M/8n))*8n,y=BigInt((j*j*37+19)%Number(M/8n))*8n;if(x===y)continue;const diff=mod(D(x-2n,M)-D(y-2n,M),M);assert(Math.min(v2(diff),m)===Math.min(v2(x-y)+4,m),"past scaled isometry");pastPairs++;}
 for(let j=0;j<32;j++){const a=BigInt(j*8),z=a+2n**BigInt(m-4);for(const t of [0n,1n,16n,-7n]){assert(F(a+t,M,gp)%(M/16n)===F(z+t,M,gp)%(M/16n),"forward modular prediction");forecast++;}}
 rows.push({m,domain:Number(M/8n),neutral_cells:groups.size,past_cells:past.size,max_resolved_fiber:max});
 }
 // Different implementation: sequential recurrence on the negative and positive clock, with deep past zero.
 for(const m of [12,16,24,40]){const M=2n**BigInt(m),L=Math.ceil(m/4)+2;let a=0n,b=0n;for(let x=-L-80;x<=80;x++){a=mod(16n*a+gp(BigInt(x),M),M);b=mod(16n*b+gm(BigInt(x),M),M);if(x>=-80){assert(a===F(BigInt(x),M,gp)&&b===F(BigInt(x),M,gm),"recursive replay");weak+=2;}}}
 // Direct multiplicative reachability counts and divisor-word coefficients.
 let graph=0;for(const n of [1,2,3,7,11])for(const N of [12,31,64,128]){const found=new Set([n]);let changed=true;while(changed){changed=false;for(const x of [...found])for(const p of [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127])if(x*p<=n*N&&!found.has(x*p)&&x*p<=128){found.add(x*p);changed=true;}}assert(found.size===Math.floor(Math.min(n*N,128)/n),"divisibility cone");graph++;}
 return {values,fibers,branchBits,pastPairs,forecast,recurrence:weak,graph,rows,scope:"Exact integer residue checks. Neutral factorization and asymptotics inherited/proved on paper; no zeta derivative numerical evaluation."};
}
console.log(JSON.stringify(replay(),null,2));
