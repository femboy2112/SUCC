/* Independent leading-residue recurrence and exact Gaussian-integer echo algebra. */
const run = function run(){
const C={};const ck=(x,k)=>{if(!x)throw Error(k);C[k]=(C[k]||0)+1};
const mod=(x,p)=>(x%p+p)%p;function inv(a,p){let u=0,v=1,r=p,s=mod(a,p);while(s){let q=Math.floor(r/s);[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}if(r!==1)throw Error("inverse");return mod(u,p)}
function pow(a,n,p){let r=1;while(n){if(n%2)r=r*a%p;a=a*a%p;n=Math.floor(n/2)}return r}
const lanes={1:[7,4],4:[4,-2],5:[3,-1],6:[2,-1]},cert=[];
for(let [p,d,last] of [[17,2,5],[257,4,236],[65537,8,940]]){
 let a=0,t0=0,s=0,N=0;
 for(let l=1;l<p;l++)if(lanes[l%8]){
  let [off,c]=lanes[l%8],t=(l+off)/8;
  a=mod(pow(16,t-t0,p)*a+c*inv(l,p),p);t0=t;N++;
  ck(a!==0,"direct birth recurrence nonzero");
  // independently recover rotating-frame sum via recurrence, not a sum of inverse phases
  s=mod(a*inv(pow(16,t,p),p),p); 
 }
 ck(s===last,"cross-language certificate endpoint");
 cert.push({p,entries:N,last:s});
}
const roots=[[1,0],[0,1],[-1,0],[0,-1]];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],sq=a=>a[0]**2+a[1]**2;
const coords=Array.from({length:16},(_,i)=>[i%4,Math.floor(i/4)]);
const chi=(k,x)=>roots[mod(k[0]*x[0]+k[1]*x[1],4)];
const ind=x=>mod(x[0],4)+4*mod(x[1],4);
let state=1729;const rnd=()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return (state>>>16)%4};
const cases=[];
for(let t=0;t<64;t++)cases.push(Array.from({length:16},()=>roots[rnd()]));
for(let k of coords)cases.push(coords.map(x=>chi(k,x)));
for(let g of cases){
 const powers=coords.map(k=>sq(coords.reduce((s,x,i)=>add(s,mul(g[i],chi(k,x))),[0,0])));
 ck(powers.reduce((s,x)=>s+x,0)===256,"exact Fourier Parseval");
 for(let a of coords){
  const D=coords.reduce((s,x,i)=>s+sq(sub(g[i],g[ind(add(x,a))])),0);
  let spectral=0;
  for(let i=0;i<coords.length;i++){
   let lam=sq(sub([1,0],chi(coords[i],a)));
   ck(lam*powers[i]<=16*D,"exact echo coefficient bound");
   spectral+=lam*powers[i];
  }
  ck(spectral===16*D,"exact translation Dirichlet identity");
 }
}
return {checks:Object.values(C).reduce((a,b)=>a+b,0),counts:C,certificates:cert,phase_functions:cases.length}
};
console.log(JSON.stringify(run(),null,2));
