"use strict";
function atlas(){
const ok=(v,m)=>{if(!v)throw Error(m)},mod=(a,m)=>(a%m+m)%m;
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a<0n?-a:a};
const floor=(a,b)=>(a-mod(a,b))/b;
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
const rat=(a,b)=>{let g=gcd(a,b);return[a/g,b/g]},add=(x,y)=>rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"inverse");return mod(x,m)}
function forcing(n){return rat(120n*n*n-89n*n+16n,(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n))}
const counts={row_sums:0,column_sums:0,one_step_entries:0,composite_rows:0,composition_defect_rows:0,refinement_cells:0};let controls=[];
function matrix(L,b,r){
let B=BigInt(L),[a,d]=r,den=b*d,rr=mod(a*inv(d,B),B),rows=[],cols=Array(L*L).fill(0n);
for(let i=0n;i<B;i++)for(let j=0n;j<B;j++){
let v0=b*i*d+B*a,v1=v0+b*d,row=new Map();
for(let v=floor(v0,d);v<=floor(v1-1n,d);v++){
let w=min(v1,(v+1n)*d)-max(v0,v*d);if(w===0n)continue;
let c=floor(v,B),x=mod(v,B),z=mod(b*j+rr-c,B),target=Number(x*B+z);
row.set(target,(row.get(target)||0n)+w);
}
ok([...row.values()].reduce((s,x)=>s+x,0n)===den,"row sum");counts.row_sums++;
for(let [t,w] of row){cols[t]+=w;counts.one_step_entries++}rows.push(row)
}
for(let v of cols){ok(v===den,"column sum");counts.column_sums++}return {rows,den};
}
for(let L of [4,8,16,32]){
let r1=forcing(1n),r2=forcing(2n),r12=add(rat(16n*r1[0],r1[1]),r2);
let A=matrix(L,16n,r1),B=matrix(L,16n,r2),C=matrix(L,256n,r12);
let bad=0,maxL1=0;
for(let i=0;i<L*L;i++){
let row=new Map();for(let [j,a] of A.rows[i])for(let [k,b] of B.rows[j])row.set(k,(row.get(k)||0n)+a*b);
let keys=new Set([...row.keys(),...C.rows[i].keys()]),diff=0n;
for(let k of keys){let w=(row.get(k)||0n)*C.den-(C.rows[i].get(k)||0n)*A.den*B.den;diff+=w<0n?-w:w}
counts.composite_rows++;if(diff){bad++;counts.composition_defect_rows++}
maxL1=Math.max(maxL1,Number(diff)/Number(C.den*A.den*B.den));
}
controls.push({L,rows:L*L,nonzero_compression_defect_rows:bad,max_l1_diagnostic:maxL1});
if(L>4){let Q=matrix(L/2,16n,r1);for(let i=0;i<L/2;i++)for(let j=0;j<L/2;j++){
let a=Q.rows[i*(L/2)+j],sum=new Map();
for(let di of [0,1])for(let dj of [0,1])for(let [target,w] of A.rows[(2*i+di)*L+j+dj*(L/2)]){
let x=Math.floor(target/L),z=target%L,t=Math.floor(x/2)*(L/2)+z%(L/2);
sum.set(t,(sum.get(t)||0n)+w)}
for(let t of new Set([...sum.keys(),...a.keys()]))ok((sum.get(t)||0n)*Q.den===4n*(a.get(t)||0n)*A.den,"refinement coherence");counts.refinement_cells++}}
}
return {scope:"Exact rational transition matrix weights, exact coarse composition mismatch and refinement; displayed max L1 diagnostics converted to number.",counts,controls}
}
console.log(JSON.stringify(atlas(),null,2));
