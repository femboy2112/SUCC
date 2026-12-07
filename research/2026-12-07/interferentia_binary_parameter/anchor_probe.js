// Run: node anchor_probe.js. Exact polynomial and modular anchor calibration.
function anchorProbe(){
 const ck=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ck(r===1n,"unit");return mod(x,m)}
 const P=[4n,0n,0n,-2n,-1n,-1n,0n],Z=[8n,-8n,-4n,-8n,-2n,-2n,1n];
 function rem(w,c0,c1){let a=[0n,...w];for(let j=a.length-1;j>=2;j--){a[j-1]-=c1*a[j];a[j-2]-=c0*a[j]}return [a[0],a[1]]}
 function constraints(w){return [rem(w,-2n,0n)[1],...rem(w,2n,0n),...rem(w,2n,2n)]}
 const basis=Array.from({length:7},(_,i)=>Array.from({length:7},(_,j)=>i===j?1n:0n));
 const cols=basis.map(constraints),A=Array.from({length:5},(_,i)=>cols.map(c=>c[i]));
 function det(a){if(!a.length)return 1n;return a[0].reduce((s,x,i)=>s+(i%2?-1n:1n)*x*det(a.slice(1).map(row=>row.filter((_,j)=>j!==i))),0n)}
 let minor=0n,minorCols=[];
 for(let i=0;i<7;i++)for(let j=i+1;j<7;j++){
  const inds=Array.from({length:7},(_,k)=>k).filter(k=>k!==i&&k!==j),d=det(A.map(row=>inds.map(k=>row[k])));if(d!==0n&&!minor){minor=d;minorCols=inds}
 }
 ck(minor!==0n&&constraints(P).every(x=>x===0n)&&constraints(Z).every(x=>x===0n),"five independent equations and two kernel vectors");
 const four=[0,3,4,5],B=A.map(row=>four.map(i=>row[i]));
 let d3=0n;for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)for(let k=j+1;k<5;k++)for(let l=0;l<4;l++){
   const ds=det([i,j,k].map(t=>B[t].filter((_,c)=>c!==l)));if(ds&&!d3)d3=ds
 }
 ck(d3!==0n,"restricted rank three");
 // 4 times F0 has an integral sum for each integer coefficient vector.
 function anchor(w,bits){const m=1n<<BigInt(bits+2);let z=0n;
  for(let j=0;4*j<bits+2;j++)for(let i=0;i<7;i++)if(w[i]){
   let d=BigInt(8*j+7-i),a=4n;while(d%2n===0n){d/=2n;a/=2n}
   z=mod(z-(1n<<BigInt(4*j))*w[i]*a*inv(d,m),m)
  }return z
 }
 let zero=0,mutations=0,aliases=0,rootChecks=0,nonzeroBasis=0;const rows=[];
 for(let c=-6;c<=6;c++)for(let d=-6;d<=6;d++){
   const w=P.map((v,i)=>BigInt(c)*v+BigInt(d)*Z[i]);ck(constraints(w).every(x=>x===0n),"kernel linear combinations");rootChecks++
 }
 for(const bits of [8,16,32,64,128,256]){
  for(const w of [P,Z,P.map((v,i)=>3n*v-5n*Z[i])]){ck(anchor(w,bits)===0n,"exact scaled backward zero");zero++}
  const vals=basis.map(w=>anchor(w,bits));let n=0;
  for(let i=0;i<7;i++){let w=P.map((x,j)=>x+basis[i][j]),v=anchor(w,bits);ck(v===vals[i],"mutation linearity");mutations++;if(v!==0n)n++}
  if(bits===256){ck(n===7,"all coordinate directions detected at depth 256");nonzeroBasis=n}
  const alias=P.map((x,i)=>x+(1n<<BigInt(bits+2))*basis[0][i]);ck(anchor(alias,bits)===0n&&constraints(alias).some(x=>x!==0n),"finite precision nonkernel alias");aliases++;
  rows.push({bits,nonzeroCoordinateMutations:n,scaledFirstBasisHex:vals[0].toString(16)})
 }
 let oddMoments=0;for(let k=0;k<=64;k++){const mu=Z.reduce((s,w,i)=>s+w*BigInt(7-i)**BigInt(k),0n);ck(mu%2n!==0n,"null source divergent common-center jet");oddMoments++}
 return{matrix:A.map(row=>row.map(String)),minor:minor.toString(),minorCols,fourRankWitness:d3.toString(),rootChecks,zero,mutations,aliases,nonzeroBasis,oddMoments,rows}
}
console.log(JSON.stringify(anchorProbe(),null,2));
