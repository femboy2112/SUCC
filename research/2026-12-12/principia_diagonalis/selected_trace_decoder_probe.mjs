// Exact source brackets, causal decoder, stationary path and alias-mutation tests.
function selectedDecoderProbe(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const abs=a=>a<0n?-a:a;
 const B=49152,G=64,S=1n<<BigInt(B+G),N=(B+G)/4;
 let lo=0n;
 for(let j=1;j<=N;j++){
   const n=BigInt(j),num=120n*n*n-89n*n+16n,den=(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n);
   lo+=num*(1n<<BigInt(B+G-4*j))/den;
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
 assert((prefix>>16384n).toString(16).slice(-32)==="338abbd602547adf0ba38209cf746ce7","prior overlap");
 const tape=prefix.toString(2).padStart(B,"0");
 const start=32768,end=B,H=end-start;
 const add=(m,k,v)=>m.set(k,(m.get(k)||0n)+v);
 const approx=(a,b)=>Number(a*1000000000n/b)/1e9;
 const TVnum=(a,A,b,B)=>{
   let n=0n;
   for(const k of new Set([...a.keys(),...b.keys()]))n+=abs((a.get(k)||0n)*B-(b.get(k)||0n)*A);
   return n;
 };
 let weights=[1n],den=1n,sourceClocks=0,refPaths=0,selectedPaths=0,bounds=0,sharpChecks=0,results=[];
 for(let r=1;r<=7;r++){
   const q=3**r,h=(q+1)/2,c=(q-1)/2,Q=BigInt(q);
   const g0=z=>(z*h)%q,g1=z=>((3*z+1)*h)%q;
   // h*(3z+1) <= 3*q^2/2, exact Number arithmetic at these depths.
   const prev=weights,L=2*q/3;weights=Array(q).fill(0n);
   den*=((1n<<BigInt(L))-1n);
   let inv=1;
   for(let k=1;k<=L;k++){
     inv=inv*h%q;const w=1n<<BigInt(L-k);
     for(let z=0;z<prev.length;z++)weights[(3*z+1)*inv%q]+=prev[z]*w;
   }
   assert(weights.reduce((a,b)=>a+b,0n)===den,"reference mass");
   assert(weights[c]*BigInt(r+1)<=den,"reference collision cap");
   // Sharp minimal-return fixture: first bit arbitrary, r-1 ones, then zero.
   for(let e of [0,1]){
     let z=c;const w=[e,...Array(r-1).fill(1),0];
     for(let j=0;j<w.length;j++){z=w[j]?g1(z):g0(z);assert((z===c)===(j===r),"sharp return");sharpChecks++}
   }
   let z=0,ys=0,states=[],alias=0,flips=0,last=-r-1,minGap=null,maxGap=null;
   for(let j=0;j<B;j++){
     states.push(z);const e=Number(tape[j]);
     if(j>=start&&z===c){
       alias++;flips+=e;
       if(last>=start){let gap=j-last;assert(gap>=r+1,"source collision spacing");minGap=minGap===null?gap:Math.min(minGap,gap);maxGap=maxGap===null?gap:Math.max(maxGap,gap)}
       last=j;
     }
     const dec=z===c?0:g0(z)=== (e?g1(z):g0(z))?0:1;
     assert(z===c||dec===e,"source bit decode");
     if(j===start)ys=z;
     z=e?g1(z):g0(z);
     if(j>=start){ys=dec?g1(ys):g0(ys);assert(ys===z,"mutant same path")}
     sourceClocks++;
   }
   states.push(z);
   assert(alias<=Math.ceil(H/(r+1)),"universal bound");
   const row={r,alias,flips,minGap,maxGap,referenceAlias:approx(weights[c],den),blocks:[]};
   if(r<=5)for(const m of [1,4,8]){
     const M=H-m+1,A=BigInt(M),W=1<<m,R=den*BigInt(W);
     let pathCounts=new Map(),bitCounts=new Map(),ref=new Map(),err=0n,referr=0n;
     for(let j=start;j<start+M;j++){
       let w=0,bad=false;
       for(let k=0;k<m;k++){let e=Number(tape[j+k]);w=2*w+e;if(e&&states[j+k]===c)bad=true;}
       if(bad)err++;
       add(bitCounts,w,1n);add(pathCounts,states.slice(j,j+m+1).join(","),1n);selectedPaths++;
     }
     for(let s=0;s<q;s++)if(weights[s]!==0n){
       for(let w=0;w<W;w++){
         let z=s,key=String(z),bad=false;
         for(let k=m-1;k>=0;k--){let e=(w>>k)&1;if(e&&z===c)bad=true;z=e?g1(z):g0(z);key+=","+z}
         add(ref,key,weights[s]);if(bad)referr+=weights[s];refPaths++;
       }
     }
     assert([...ref.values()].reduce((a,b)=>a+b,0n)===R,"reference path mass");
     const uniform=new Map(Array.from({length:W},(_,w)=>[w,1n]));
     const Vp=TVnum(pathCounts,A,ref,R),Vb=TVnum(bitCounts,A,uniform,BigInt(W));
     // Dbit <= Dpath + error_selected + error_reference; exact common denominator.
     assert(Vb*R<=Vp*BigInt(W)+2n*(err*R+referr*A)*BigInt(W),"decoding TV bound");
     assert(err<=BigInt(m*alias),"selected union bound");
     assert(2n*referr*den<=BigInt(m)*weights[c]*R,"reference union bound");
     bounds++;
     row.blocks.push({m,bitTV:approx(Vb,2n*A*BigInt(W)),pathTV:approx(Vp,2n*A*R),decodeError:approx(err,A),referenceDecodeError:approx(referr,R)});
   }
   results.push(row);
 }
 return {bits:B,bbpTerms:N,machinTerms:[an,cn],lastHex:prefix.toString(16).slice(-32),holdout:[start,end],sourceClocks,refPaths,selectedPaths,bounds,sharpChecks,results};
}
console.log(JSON.stringify(selectedDecoderProbe(),null,2));
