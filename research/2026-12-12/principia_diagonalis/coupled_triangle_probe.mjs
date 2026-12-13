// Exact BBP source brackets, complementary ternary phase and path-law regressions.
function coupledTriangleProbe(){
 const assert=(b,m)=>{if(!b)throw Error(m)},abs=a=>a<0n?-a:a;
 const B=65536,G=64,N=(B+G)/4,S=1n<<BigInt(B+G);
 let lo=0n;
 for(let j=1;j<=N;j++){
   const n=BigInt(j),a=120n*n*n-89n*n+16n,d=(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n);
   lo+=a*(1n<<BigInt(B+G-4*j))/d;
 }
 const prefix=lo>>BigInt(G);
 assert(prefix===(lo+BigInt(N)+1n)>>BigInt(G),"BBP bracket");
 function atan(q,scale){
   let l=0n,h=0n,p=q,j=0n;
   while(true){
     const d=scale*(2n*j+1n)*p;
     if(d>S){if(j%2n)l--;else h++;return [l,h,Number(j)]}
     const a=S/d;if(j%2n){l-=a+1n;h-=a}else{l+=a;h+=a+1n}j++;p*=q*q;
   }
 }
 const [a,b,an]=atan(5n,1n),[c,d,cn]=atan(239n,4n);
 assert(prefix===(a-d)>>BigInt(G)&&prefix===(b-c)>>BigInt(G),"Machin bracket");
 assert((prefix>>16384n).toString(16).slice(-32)==="19516c77f3df7f5a6b1384d6fcb22f10","prior overlap");
 const tape=prefix.toString(2).padStart(B,"0");
 const F=[[1,2],[0,2],[1,0]],pairs=[[2,2],[1,2],[2,1]],g=(z,e)=>(2*(e?3*z+1:z))%3;
 const label=(z,w)=>pairs.findIndex(([x,y])=>x===z&&y===w),mirror=s=>(3-s)%3;
 let branchChecks=0,phaseChecks=0,synchronizationChecks=0,sourceClocks=0,blockChecks=0,pathWindows=0,poissonChecks=0,runChecks=0;
 for(let s=0;s<3;s++)for(let e=0;e<2;e++){
   const [z,w]=pairs[s],y=F[s][e];
   assert(label(g(z,e),g(w,1-e))===y&&y!==s&&F[s][0]!==F[s][1],"triangle branch");
   assert(F[mirror(s)][1-e]===mirror(y),"complement reflection");
   assert((s+(1-2*e)*(s===0?1:-1)+3)%3===y,"oriented phase");branchChecks++;
 }
 for(let m=2;m<=10;m++)for(let w=1;w<(1<<m)-1;w++){
   let end=[];
   for(let s=0;s<3;s++){let t=s;for(let j=m-1;j>=0;j--)t=F[t][(w>>j)&1];end.push(t)}
   assert(end.every(t=>t===end[0]),"both symbols synchronize");synchronizationChecks++;
 }
 function replay(tape){
   let z=0,w=0,states=[],seen0=false,seen1=false,last=-1,run=0;
   for(let j=0;j<tape.length;j++){
     let s=label(z,w),e=Number(tape[j]);states.push(s);
     if(seen0&&seen1){
       assert(s>=0,"admissible pair");
       assert(s===(run%2===0?0:last===0?1:2),"run parity");runChecks++;
     }
     let nz=g(z,e),nw=g(w,1-e);
     if(s>=0){
       const t=label(nz,nw),h=s===0?1:-1;
       assert(t===F[s][e]&&t===((s+(1-2*e)*h+3)%3),"source phase");
       assert(F[s].indexOf(t)===e,"lossless decoder");phaseChecks++;
     }
     z=nz;w=nw;seen0||=e===0;seen1||=e===1;
     if(e===last)run++;else{last=e;run=1}sourceClocks++;
   }
   states.push(label(z,w));return states;
 }
 const states=replay(tape),fmt=(a,b)=>Number(a*1000000000n/b)/1e9;
 function measure(word,ss,start,end){
   const M=BigInt(end-start),counts=[0n,0n,0n],E=[0n,0n,0n],D=[0n,0n,0n];
   let ones=0n;
   for(let j=start;j<end;j++){let s=ss[j],e=Number(word[j]);assert(s>=0,"window start");counts[s]++;E[s]+=e?-1n:1n;ones+=BigInt(e)}
   for(let s=0;s<3;s++){D[F[s][0]]+=E[s];D[F[s][1]]-=E[s]}
   for(let s=0;s<3;s++){const b=BigInt((ss[start]===s)-(ss[end]===s));assert(3n*counts[s]-M===D[s]+2n*b,"exact Poisson triangle");poissonChecks++}
   const tv=counts.reduce((x,y)=>x+abs(3n*y-M),0n),eta=E.reduce((x,y)=>x+abs(y),0n);
   assert(tv<=2n*eta+4n,"innovation bound");
   return {counts:counts.map(Number),ones:Number(ones),tv:fmt(tv,6n*M),innovation:fmt(eta,2n*M)};
 }
 function windows(start,end){
   const rows=[];
   for(let m of [1,2,4,8]){
     const M=end-start-m+1,A=BigInt(M),W=1<<m,R=BigInt(3*W),pc=Array(3*W).fill(0n),bc=Array(W).fill(0n);
     for(let j=start;j<start+M;j++){
       let w=0;
       for(let i=0;i<m;i++){let e=F[states[j+i]].indexOf(states[j+i+1]);assert(e===Number(tape[j+i]),"block decode");w=2*w+e}
       pc[states[j]*W+w]++;bc[w]++;pathWindows++;
     }
     let P=pc.reduce((s,v)=>s+abs(v*R-A),0n),Q=bc.reduce((s,v)=>s+abs(v*BigInt(W)-A),0n);
     assert(Q*R<=P*BigInt(W),"data processing");
     for(let L of [4,8]){
       let K=1<<(L+m),counts=Array(K).fill(0n);
       for(let j=start;j<start+M;j++){
         let w=0;for(let k=j-L;k<j+m;k++)w=2*w+Number(tape[k]);counts[w]++;
       }
       const V=counts.reduce((s,v)=>s+abs(v*BigInt(K)-A),0n);
       assert(P*BigInt(K)<=2n*V*R+8n*A*R*BigInt(K)/(1n<<BigInt(L)),"finite source path transfer");
       blockChecks++;
     }
     rows.push({m,bitTV:fmt(Q,2n*A*BigInt(W)),pathTV:fmt(P,2n*A*R)});
   }
   return rows;
 }
 const hold1=measure(tape,states,32768,49152),hold2=measure(tape,states,49152,65536);
 const blocks=windows(49152,65536);
 let periodic="011".repeat(4096),ps=replay(periodic),locked=measure(periodic,ps,3,periodic.length);
 assert(locked.tv===0&&locked.ones*3===2*(periodic.length-3),"uniform marginal hostile");
 let stack=[0],labels=[],edges=[[1,1],[1,1],[1,1]],word=[];
 while(stack.length){let z=stack.at(-1),e=edges[z][0]?0:edges[z][1]?1:-1;
   if(e>=0){edges[z][e]=0;stack.push(F[z][e]);labels.push(e)}
   else{stack.pop();if(labels.length)word.push(labels.pop())}
 }
 word.reverse();const ew=word.join(""),et=ew.repeat(4096),es=replay(et),euler=measure(et,es,12,et.length);
 assert(ew.length===6&&euler.tv===0&&euler.innovation===0,"Eulerian false friend");
 return {bits:B,bbpTerms:N,machinTerms:[an,cn],lastHex:prefix.toString(16).slice(-32),branchChecks,phaseChecks,synchronizationChecks,sourceClocks,blockChecks,pathWindows,poissonChecks,runChecks,hold1,hold2,blocks,locked,eulerWord:ew,euler};
}
console.log(JSON.stringify(coupledTriangleProbe(),null,2));
