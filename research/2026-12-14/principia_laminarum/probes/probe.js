// Exact finite tests; run with node. No external packages.
const mod=(a,m)=>(a%m+m)%m;
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
function inv(a,m){let t=0n,u=1n,b=m; a=mod(a,m);while(a){let q=b/a;[b,a]=[a,b-q*a];[t,u]=[u,t-q*u]}if(b!==1n)throw Error("non-unit");return mod(t,m)}
function pow(a,b,m){if(b<0n)return pow(inv(a,m),-b,m);let r=1n;a=mod(a,m);while(b){if(b&1n)r=r*a%m;a=a*a%m;b>>=1n}return r}
function rat(a,b=1n){let g=gcd(a,b);return [a/g,b/g]}
function add([a,b],[c,d]){return rat(a*d+b*c,b*d)}
const W=[[1,4,1],[4,-2,4],[5,-1,1],[6,-1,2]];
let parity=n=>{let s="";for(let i=0;i<3;i++){let o=n%2===1;s+=o?"O":"E";n=o?3*n+1:n/2}return s};
let T=n=>n%2?3*n+1:n/2, counts={},checks=0;
for(let r=0;r<8;r++){counts[r]=parity(r+8);for(let n=r+8;n<10000;n+=8){if(parity(n)!==counts[r])throw Error("parity");checks++}}
let desired=["EEO","EOE","OEE"].sort().join(","), triple=[];
for(let r=0;r<8;r++)if([0,1,2].map(i=>counts[(r+i)%8]).sort().join(",")===desired)triple.push(r);
if(String(triple)!=="4")throw Error("triple");
let rCount=Object.values(counts).reduce((a,r)=>(a[r]=(a[r]||0)+1,a),{});
if(String([4,5,6].map(r=>2/rCount[counts[r]]))!=="2,1,1")throw Error("weights");
let tangent=0,crt=0,deformation=0,affine=0,split=0,primary=0;const lcm=(a,b)=>a/gcd(a,b)*b;
const selector=[2,4,1,1,4];
for(let n=0;n<=75;n++){let L=1n,S=[0n,1n];for(let k=0;k<=n;k++)for(const [r,w] of W){let d=BigInt(8*k+r);L=lcm(L,d);S=add(S,rat(BigInt(w)*16n**BigInt(n-k),d))}
if(S[1]%2n===0n)throw Error("dyadic");let A=L*S[0]/S[1],M=L*L;
for(let c of [-3n,-1n,0n,1n,2n,13n]){let G=1n;for(let k=0;k<=n;k++)for(let [r,w] of W){let d=BigInt(8*k+r);G=G*pow(1n+c*M/d,BigInt(w)*16n**BigInt(n-k),M)%M}if(G!==mod(1n+c*L*A,M))throw Error("full tangent");tangent++}
for(let p of [3n,5n,7n,11n,13n]){let q=1n;while(L%(q*p)===0n)q*=p;if(q===1n)continue;let a=mod(A*inv(L/q,q),q);let g=1n,m=q*q;for(let k=0;k<=n;k++)for(let [r,w] of W){let d=BigInt(8*k+r),v=1n;while(d%p===0n){v*=p;d/=p}let x=q*q/v*inv(d,m);g=g*pow(1n+x,BigInt(w)*16n**BigInt(n-k),m)%m}if(g!==mod(1n+q*a,m))throw Error("local tangent");crt++}
let x=BigInt(8*n),f=rat(0n);for(let [r,w] of W)f=add(f,rat(BigInt(w),x+BigInt(r)));let g=rat(0n);for(let [a,b,c] of [[1,4,4],[4,5,1],[4,6,1]])g=add(g,rat(BigInt(c*(b-a)),(x+BigInt(a))*(x+BigInt(b))));if(String(f)!==String(g)||f[0]<=0n)throw Error("split");deformation++;
}
for(let n=0;n<1000;n++){
 let j=selector[n%5],a=3n**BigInt(j),b=4n**BigInt(j),F=rat(0n),B=rat(0n),D=rat(0n);
 for(let [r,w,c] of W){let d=BigInt(8*n+r),C=BigInt(c),W0=BigInt(w);
 if(4*T(T(T(Number(d))))!==3*Number(d)+c)throw Error("affine");affine++;
 let z=a*d+(b-a)*C;if(z%3n===0n||z%5n===0n)throw Error("selector");primary+=2;
 F=add(F,rat(W0,d));B=add(B,rat(W0*a,z));D=add(D,rat(W0*(b-a)*C,d*z));
 }
 if(String(F)!==String(add(B,D)))throw Error("defect");split++;
}
// Exact witness: projected observation is constant on a high-cut/progression cell,
// whereas the omitted middle record need not be. No numerical Fourier claim.
let condition=[];for(let N of [1000,5000,20000]){
 const ps=[3n,5n],info=ps.map(p=>{let K=0,q=1n;while(q*p<=BigInt(16*N+6)){q*=p;K++}let a=Math.ceil(K/5),ell=Math.floor((5*a-1)/6),b=Math.floor(3*K/5),j=Math.floor(K/5);return {p,K,q,a,ell,b,j,Q:p**BigInt(j),A:[0n,0n,0n]}});
 let S=Number(info.reduce((x,o)=>x*o.p**BigInt(o.a),1n)),seg=0,cells=new Map(),same=0,nonconstant=0,witness=null;
 for(let n=0;n<2*N;n++){let cut=false;
 for(let o of info){let {p,q,ell,b}=o;o.A=o.A.map(x=>16n*x%q);
 for(let [r,w] of W){let d=BigInt(8*n+r),v=0,pv=1n;while(d%p===0n){d/=p;v++;pv*=p}if(!v)continue;
 let z=v<=ell?0:v>b?2:1;if(z===2)cut=true;o.A[z]=mod(o.A[z]+BigInt(w)*(q/pv)*inv(d,pv),q)}}
 if(cut)seg++;
 if(n<N)continue;
 let z=info.map(o=>mod(o.A.reduce((a,b)=>a+b,0n),o.Q).toString()).join(","),m=info.map(o=>o.A[1].toString()).join(","),key=seg+":"+(n%S);
 if(cells.has(key)){let e=cells.get(key);if(z!==e.z)throw Error("conditional projection not constant");same++;if(m!==e.m){nonconstant++;if(!witness)witness={first_n:e.n,n,projection:z,first_middle:e.m,middle:m}}}else cells.set(key,{z,m,n});
 }
 condition.push({N,S,cells:cells.size,within_cell_checks:same,middle_nonconstant_checks:nonconstant,witness});
}
const receipt={parity_map:counts,cylinder_sizes:rCount,start_residue:triple,parity_checks:checks,tangent_checks:tangent,local_crt_checks:crt,positive_differential_checks:deformation,affine_checks:affine,unit_checks:primary,defect_checks:split,conditional_cells:condition};
console.log(JSON.stringify(receipt,null,2));
