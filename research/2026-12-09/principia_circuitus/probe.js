"use strict";
function probe(){
const ok=(x,m)=>{if(!x)throw Error(m)},mod=(a,m)=>(a%m+m)%m;
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a<0n?-a:a};
function pow(a,n,m){let x=1n%m;a=mod(a,m);for(;n;n>>=1n,a=a*a%m)if(n&1n)x=x*a%m;return x}
function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"inverse");return mod(x,m)}
const counts={source_steps:0,occupation_roundtrips:0,spectral_pairs:0,coefficient_multisets:0,joint_keys:0,adjacent_keys:0,hilbert_visits:0,hilbert_edges:0,hilbert_blocks:0,leaf_centers:0,leaf_refinements:0,grid_root_filters:0,mixed_stationary_root_values:0,mixed_stationary_censuses:0};
const P=[2,3,5],M=180,rs=[];let D=1n;
for(let n=1n;n<=BigInt(M);n++){let a=120n*n*n-89n*n+16n,b=(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n),g=gcd(a,b);a/=g;b/=g;rs.push([a,b]);D=D/gcd(D,b)*b}
let U=[0n];for(let [a,b] of rs){U.push(mod(16n*U.at(-1)+a*(D/b),D));counts.source_steps++}
function factor(n){let c=n,k=[];for(let p of P){let v=0;while(c%p===0){c/=p;v++}k.push(v)}ok(c*P.reduce((s,p,i)=>s*p**k[i],1)===n,"factor");counts.occupation_roundtrips++;return {c,k}}
let vals=[];
for(let N of [4,8,16,32])for(let [p,q] of [[2,3],[2,5],[3,5]]){
let size=q*N,fibers=new Map(),kp=P.indexOf(p),kq=P.indexOf(q),formal=new Map(),direct=new Map();
for(let n=1;n<=size;n++){let {c,k}=factor(n);if(!fibers.has(c))fibers.set(c,[]);fibers.get(c).push({n,k})}
let add=(map,phase)=>{let key=mod(phase,D).toString();map.set(key,(map.get(key)||0)+1)};
for(let fiber of fibers.values())for(let a of fiber)for(let b of fiber)if(a.k.every((v,i)=>v-b.k[i]===(i===kp?1:i===kq?-1:0))){add(formal,U[a.n]-U[b.n]);counts.spectral_pairs++}
for(let n=1;n<=N;n++)add(direct,U[p*n]-U[q*n]);ok(formal.size===direct.size&&[...direct].every(([k,v])=>formal.get(k)===v),"ratio spectrum");counts.coefficient_multisets++;
if(N===32){let re=0,im=0;for(let [x,v] of formal){let ang=2*Math.PI*Number((BigInt(x)<<53n)/D)/2**53;re+=v*Math.cos(ang);im+=v*Math.sin(ang)}vals.push({p,q,N,abs:Math.hypot(re,im)/N})}
}
for(let M0 of [7,19,64,180]){
let seen=new Set();
for(let n=1;n<=M0;n++)for(let m=1;m<=M0;m++)if(n!==m){let g=Number(gcd(BigInt(n),BigInt(m))),a=n/g,b=m/g,d=n-m,key=`${a}/${b}:${d}`;ok(!seen.has(key),"joint key");seen.add(key);ok(d*a/(a-b)===n&&d*b/(a-b)===m,"joint inverse");counts.joint_keys++;if(d===1){ok(a===n&&b===m,"seam ratio");counts.adjacent_keys++}}
}
function hilbert(L,d){let x=0,y=0,t=d;for(let s=1;s<L;s*=2){let rx=1&(t>>1),ry=1&(t^rx);if(ry===0){if(rx===1){x=s-1-x;y=s-1-y}[x,y]=[y,x]}x+=s*rx;y+=s*ry;t>>=2}return[x,y]}
function reverseBits(v,k){let x=0;for(let j=0;j<k;j++){x=2*x+(v&1);v>>=1}return x}
for(let k=1;k<=6;k++){
let L=2**k,seen=new Set(),last=null,coarse=null,leaf=new Set();
for(let d=0;d<L*L;d++){let [x,y]=hilbert(L,d),key=x+":"+y;ok(!seen.has(key),"Hilbert bijection");seen.add(key);counts.hilbert_visits++;
if(last){ok(Math.abs(x-last[0])+Math.abs(y-last[1])===1,"Hilbert adjacency");counts.hilbert_edges++}last=[x,y];
if(k>1){let a=hilbert(L/2,Math.floor(d/4));ok(Math.floor(x/2)===a[0]&&Math.floor(y/2)===a[1],"Hilbert nested");counts.hilbert_blocks++}
let j=reverseBits(y,k);if(k>1){ok(reverseBits(Math.floor(y/2),k-1)===j%(L/2),"2adic nesting");counts.leaf_refinements++}
let i=d%L,n=Math.floor(d/L),z=(L-n)%L;
let leafKey=i+":"+z;ok(!leaf.has(leafKey),"leaf bijection");leaf.add(leafKey);counts.leaf_centers++;
// t=(2d+1)/(2L); canonical x=(2i+1)/(2L), z=-n. Pay real displacement.
ok(2*d+1===2*n*L+2*i+1,"leaf lift");
}
}
// Exact root-of-unity discrete filter as multiplicity of formal exponents; no floating DFT cancellation claims.
for(let L of [2,4,8,16])for(let a=-L+1;a<L;a++)for(let b=-L+1;b<L;b++){
let hist=Array(L).fill(0);for(let u=0;u<L;u++)for(let v=0;v<L;v++)hist[(a*u+b*v+2*L*L)%L]++;
if(a===0&&b===0)ok(hist[0]===L*L,"zero mode");else {let g=Number(gcd(gcd(BigInt(Math.abs(a)),BigInt(Math.abs(b))),BigInt(L)));ok(hist.every((v,j)=>v===(j%g===0?L*g:0)),"nonzero subgroup filter")}counts.grid_root_filters++;
}
// Uniform root count for unequal coefficients (one unit is enough), adversarial nonunit and cancellation cases.
for(let [p,q,l] of [[2n,3n,7n],[3n,5n,7n],[3n,5n,11n]])for(let k=1;k<=3;k++){
let m=l**BigInt(k);
for(let [a,b] of [[1n,-1n],[1n,l],[l,1n],[l-1n,l-2n],[0n,1n]]){
let hist=new Map();for(let x=1n;x<m;x++)if(x%l){let c=mod(-p*a*pow(x,p,m)-q*b*pow(x,q,m),m);hist.set(c,(hist.get(c)||0)+1);counts.mixed_stationary_root_values++}
ok(BigInt(Math.max(...hist.values()))<=2n*q*l**BigInt(Math.floor(k/2)),"root bound");counts.mixed_stationary_censuses++;
}
}
return {scope:"Exact integer/formal phase coefficient tests; only sample magnitudes are floating.",counts,vals}
}
console.log(JSON.stringify(probe(),null,2));
