// Exact bilateral-rail observer aperture. Run node unfold_probe.js.
console.log(JSON.stringify((function unfoldProbe(){
 const assert=(x,s)=>{if(!x)throw Error(s)}, mod=(a,m)=>(a%m+m)%m, v2=x=>{if(x===0n)return Infinity;let z=0;while(x%2n===0n){x/=2n;z++}return z};
 function inv(a,m){let r=m,s=mod(a,m),t=0n,u=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[t,u]=[u,t-q*u]}assert(r===1n,"unit");return mod(t,m)}
 function g(n,sg,m){if(sg===1)return mod(15n*(120n*n*n-89n*n+16n)*inv((2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n),m),m);
 return mod(-15n*(480n*n*n*n-628n*n*n+229n*n-16n)*inv((2n*n-1n)*(4n*n-3n)*(8n*n-5n)*(8n*n-1n),m),m)}
 function f(n,sg,k){const m=1n<<BigInt(k);let s=0n;for(let j=0;j<Math.ceil(k/4);j++)s+=16n**BigInt(j)*g(n-BigInt(j),sg,m);return mod(s,m)}
 function dh(x,k){let a=f(x,1,k+1),b=f(x,-1,k+1);return [mod(a+b,1n<<BigInt(k)),mod(mod(a-b,1n<<BigInt(k+1))/2n,1n<<BigInt(k))]}
 const counts={finiteFoldCells:0,finiteFoldMembers:0,branchSeparations:0,chartSquares:0,chartIsometryPairs:0,exactReconstructionResidues:0,exactReconstructionFailures:0,retrodictionFilters:0,retrodictionMutations:0};
 let rows=[];
 // Exhaustively check every neutral fiber and the paid one-bit disambiguator on six valuation/precision pairs.
 for(let r=1;r<=4;r++)for(let s of [3,5,7]){
  let m=2+2*r+s,l=m-3-r,T=l+1,limit=1n<<BigInt(T),L=1n<<BigInt(l),mask=1n<<BigInt(r),modH=1n<<BigInt(r+2);
  let fibers=new Map();
  for(let x=mask;x<limit;x+=2n*mask){
   let [d,h]=dh(x,m);assert(v2(d)===2+2*r&&v2(h)===r,"rail valuation");
   let key=d.toString(),b=Number((h/modH*0n+mod(h,modH))/mask===3n),xs=fibers.get(key)||[[],[]];xs[b].push(x);fibers.set(key,xs);counts.finiteFoldMembers++;
  }
  for(let xs of fibers.values()){
   assert(xs[0].length===2&&xs[1].length===2,"fold multiplicity");counts.finiteFoldCells++;
   for(let b of [0,1]){
    assert(xs[b].every(x=>mod(x,L)===mod(xs[b][0],L)),"same branch coset");counts.branchSeparations++;
   }
   assert(v2(xs[0][0]-xs[1][0])===r+1,"sheet separation");
  }
  rows.push({r,neutralBits:m,unwrappedBits:l,enumeratedBits:T,fibers:fibers.size,pointsPerFiber:4,pointsPerBranch:2});
 }
 // Independently construct the actual square-coordinate chart at high precision.
 // The square root is the branch congruent to 1 mod4, uniquely determined in Z2.
 function sqrt1(t,k){assert(t%8n===1n,"square unit");let z=1n;for(let j=3;j<=k+1;j++){const m=1n<<BigInt(j);if(mod(z*z-t,m)!==0n)z+=1n<<BigInt(j-2);assert(mod(z*z-t,m)===0n,"lifted square root")};return mod(z,1n<<BigInt(k))}
 function U(x,k){let r=v2(x),m=1n<<BigInt(k);assert(r<Infinity,"unit at nonzero");
  let d=dh(x,k+2+2*r)[0],odd=x/(1n<<BigInt(r));assert(d%(1n<<BigInt(2+2*r))===0n,"division");
  return mod((d/(1n<<BigInt(2+2*r)))*inv(odd*odd,m),m)}
 for(let r of [1,2,3,7,16,32,64]){
  const a=1n<<BigInt(r),k=r+20,M=1n<<BigInt(k),unit=U(a,k+1),data=[];
  for(let u of [-17n,-7n,-3n,-1n,1n,3n,7n,17n]){
   let x=a*u,t=mod(U(x,k+1)*inv(unit,2n*M),2n*M),z=mod(x*sqrt1(t,k),M);
   assert(mod(unit*z*z-x*x*U(x,k),M)===0n&&v2(z)===r,"square chart");counts.chartSquares++;data.push([x,z]);
  }
  for(let i=0;i<data.length;i++)for(let j=i+1;j<data.length;j++){assert(v2(mod(data[i][0]-data[j][0],M))===v2(mod(data[i][1]-data[j][1],M)),"chart isometry");counts.chartIsometryPairs++}
 }
 // Exact observation pullback on a finite modulus of the seed. Actual literal source evaluated separately.
 // For candidate seed e, observation at t mod 2^k checks 16^t e modulo 2^k.
 const B=1024n;
 for(let root of [0n,1n,37n,341n,1023n]){
  for(let obs of [[[0,5],[1,9],[2,7]],[[0,2],[1,10],[2,16]],[[0,0],[1,4],[3,12]],[[1,6],[2,10],[3,22]],[[0,10],[2,7],[4,18]]]){
   let K=Math.max(0,...obs.map(([t,k])=>k-4*t)),m=1n<<BigInt(K),n=0;
   for(let e=0n;e<B;e++){
    let observed=obs.every(([t,k])=>{let modulus=1n<<BigInt(k);let R=k?f(BigInt(t),1,k):0n;return mod(R+16n**BigInt(t)*e,modulus)===mod(R+16n**BigInt(t)*root,modulus)});
    assert(observed===(mod(e-root,m)===0n),"history intersection");if(observed)n++;counts.retrodictionFilters++;
   }
   assert(n===Number(B/m),"multiplicity");counts.exactReconstructionResidues++;
   if(K){let t=obs.find(([t,k])=>k-4*t===K);assert(mod(16n**BigInt(t[0])*(1n<<(BigInt(K)-1n)),1n<<BigInt(t[1]))!==0n,"one bit mutation");counts.retrodictionMutations++}
  }
 }
 return {counts,rows,notes:"Exact modular replay on the actual rational four-pole rails; no statistical or limiting inference. The branch bit is of (F_plus-F_minus)/2, not an assumption of physical access."}
})(),null,2));
