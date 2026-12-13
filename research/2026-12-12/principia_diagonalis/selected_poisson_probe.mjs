// Independent exact source brackets and finite Poisson/Eulerian controls.
function selectedPoissonProbe(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const abs=a=>a<0n?-a:a;
 const mod=(a,m)=>(a%m+m)%m;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const F=(a,b=1n)=>{if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
 const add=([a,b],[c,d])=>F(a*d+b*c,b*d);
 const neg=([a,b])=>[-a,b];
 const sub=(a,b)=>add(a,neg(b));
 const mul=([a,b],[c,d])=>F(a*c,b*d);
 const div=([a,b],[c,d])=>F(a*d,b*c);
 const eq=([a,b],[c,d])=>a*d===b*c;
 const zero=F(0n),one=F(1n),two=F(2n);
 const B=24576,G=64,N=(B+G)/4,S=1n<<BigInt(B+G);
 let lo=0n;
 for(let n=1n;n<=BigInt(N);n++){
   const numerator=120n*n*n-89n*n+16n,den=(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n);
   lo+=(numerator*(1n<<BigInt(B+G-4*Number(n))))/den;
 }
 const prefix=lo>>BigInt(G);
 assert(prefix===(lo+BigInt(N)+1n)>>BigInt(G),"combined BBP prefix");
 function atan(q,scale){
   let l=0n,h=0n,p=q,j=0n;
   while(true){
     const d=scale*(2n*j+1n)*p;
     if(d>S){if(j%2n)l--;else h++;return [l,h,Number(j)]}
     const a=S/d;
     if(j%2n){l-=a+1n;h-=a}else{l+=a;h+=a+1n}
     j++;p*=q*q;
   }
 }
 const [a,b,an]=atan(5n,1n),[c,d,cn]=atan(239n,4n);
 assert(prefix===(a-d)>>BigInt(G)&&prefix===(b-c)>>BigInt(G),"Machin");
 const tape=prefix.toString(2).padStart(B,"0");
 assert((prefix>>8192n).toString(16).slice(-32)==="ee8efd85561d99735a969a7aac50c06c","prior prefix overlap");
 const solve=(M,n)=>{
   M=M.map(r=>r.slice());
   for(let i=0;i<n;i++){
     let p=i;while(p<n&&M[p][i][0]===0n)p++;
     assert(p<n,"singular");
     [M[i],M[p]]=[M[p],M[i]];
     const f=M[i][i];for(let j=i;j<M[i].length;j++)M[i][j]=div(M[i][j],f);
     for(let k=0;k<n;k++)if(k!==i&&M[k][i][0]!==0n){const f=M[k][i];for(let j=i;j<M[k].length;j++)M[k][j]=sub(M[k][j],mul(f,M[i][j]));}
   }
   return M.map(row=>row.slice(n));
 };
 let stationaryChecks=0,poissonChecks=0,sourceChecks=0,clockChecks=0,eulerChecks=0,carryChecks=0;
 let results=[];
 for(let r=1;r<=3;r++){
   const q=3**r,n=q,Q=BigInt(q),h=(Q+1n)/2n;
   const a=Array.from({length:q},(_,z)=>Number(mod(BigInt(z)*h,Q)));
   const b=Array.from({length:q},(_,z)=>Number(mod(BigInt(3*z+1)*h,Q)));
   const A=Array.from({length:q},(_,i)=>Array.from({length:q},(_,j)=>F(BigInt(2*(i===j)-(a[i]===j)-(b[i]===j)))));
   let stat=A.map((row,i)=>Array.from({length:q},(_,j)=>A[j][i]).concat([zero]));
   stat[0]=Array(q).fill(one).concat([one]);
   const nu=solve(stat,q).map(v=>v[0]);
   for(let i=0;i<q;i++){let s=zero;for(let j=0;j<q;j++)s=add(s,mul(A[j][i],nu[j]));assert(eq(s,zero)&&nu[i][0]>=0n,"stationary");stationaryChecks++}
   let M=A.map((row,i)=>row.concat(Array.from({length:q},(_,j)=>mul(two,sub(F(BigInt(i===j)),nu[j])))));
   M[1]=Array.from({length:q},(_,i)=>F(BigInt(i===1))).concat(Array(q).fill(zero));
   const P=solve(M,q);
   for(let i=0;i<q;i++)for(let j=0;j<q;j++){
     const p=sub(mul(two,P[i][j]),add(P[a[i]][j],P[b[i]][j]));
     assert(eq(p,mul(two,sub(F(BigInt(i===j)),nu[j]))),"Poisson equation");poissonChecks++;
   }
   function replay(word,skip,end){
     let z=0,start=0,stop=0,counts=Array(q).fill(0n),E=Array(q).fill(0n);
     for(let i=0;i<end;i++){
       const e=Number(word[i]);
       if(i===skip)start=z;
       if(i>=skip){counts[z]++;E[z]+=e?-1n:1n;}
       z=e?b[z]:a[z];if(i===end-1)stop=z;clockChecks++;
     }
     const M=BigInt(end-skip), eta=E.reduce((x,y)=>x+abs(y),0n);
     let TV=zero;
     for(let j=0;j<q;j++){
       let rhs=sub(P[start][j],P[stop][j]);
       for(let i=0;i<q;i++)rhs=add(rhs,mul(F(E[i],2n),sub(P[a[i]][j],P[b[i]][j])));
       const lhs=sub(F(counts[j]),mul(F(M),nu[j]));
       assert(eq(lhs,rhs),"exact selected Poisson identity");sourceChecks++;
       let diff=sub(F(counts[j],M),nu[j]);TV=add(TV,F(abs(diff[0]),2n*diff[1]));
     }
     return {tv:Number(TV[0]*1000000000n/TV[1])/1e9,innovation:Number(eta*1000000000n/(2n*M))/1e9,counts:r<=2?counts.map(Number):null};
   }
   const hold=replay(tape,16384,B);
   const control=replay("01".repeat(1024),1024,2048);
   if(r<=2){
     // Exact Eulerian circuit of fair outgoing labels on the stationary graph.
     let den=1n;for(const f of nu)den=den*f[1]/gcd(den,f[1]);
     const outgoing=nu.map(([a,b])=>[Number(a*(den/b)),Number(a*(den/b))]);
     const V=[1],labels=[],path=[];
     while(V.length){let z=V.at(-1),e=outgoing[z][0]>0?0:outgoing[z][1]>0?1:-1;
       if(e>=0){outgoing[z][e]--;V.push(e?b[z]:a[z]);labels.push(e)}
       else{V.pop();if(labels.length)path.push(labels.pop())}
     }
     path.reverse();let word=path.join("");
     assert(BigInt(word.length)===2n*den&&outgoing.every(v=>v[0]===0&&v[1]===0),"Euler edges");
     const x=replay(word.repeat(3),word.length,3*word.length);
     assert(x.tv===0&&x.innovation===0,"periodic false friend");eulerChecks++;
     results.push({r,hold,control,eulerLength:word.length,eulerWord:r===1?word:null});
   }else results.push({r,hold,control});
 }
 for(let b=0;b<=12;b++){
   const m=2**b;for(let a=0;a<m;a++)for(let e=0;e<2;e++){
     let v=(a+e*m+1)%(2*m),carry=Number(a===m-1);
     assert(v===(a+1)%m+(e^carry)*m,"successor lift carry");
     // Hadamard detail sign at wrap, exact integer coefficient.
     assert((e^carry? -1:1)===(e?-1:1)*(carry?-1:1),"detail phase");
     carryChecks++;
   }
 }
 return {bits:B,bbpTerms:N,machinTerms:[an,cn],stationaryChecks,poissonChecks,sourceChecks,clockChecks,eulerChecks,carryChecks,results};
}
console.log(JSON.stringify(selectedPoissonProbe(),null,2));
