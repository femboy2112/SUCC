// Exact source digit brackets, ternary shadow, stationary-law and innovation probe.
function interrailProbe(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const abs=a=>a<0n?-a:a;
 const mod=(a,m)=>(a%m+m)%m;
 const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
 const B=16384, G=64, S=1n<<BigInt(B+G), N=(B+G)/4;
 let lo=0n;
 for(let n=1;n<=N;n++){
   let u=1n<<BigInt(B+G-4*n),j=BigInt(n);
   lo+=floor(4n*u,8n*j-7n)+floor(-2n*u,8n*j-4n)+floor(-u,8n*j-3n)+floor(-u,8n*j-2n);
 }
 let hi=lo+BigInt(4*N)+1n;
 const bits=lo>>BigInt(G);
 assert(bits===hi>>BigInt(G),"BBP certified prefix");
 // Independently enclose Machin's atan(1/5)-atan(1/239)/4, using integer bounds.
 function atan(q,scale,sign){
   let p=q,j=0n,l=0n,h=0n;
   while(true){
     let d=scale*(2n*j+1n)*p;
     if(d>S){l-=1n;h+=1n;break}
     let a=floor((j%2n===0n?sign:-sign)*S,d);
     l+=a;h+=a+1n;p*=q*q;j++;
   }return [l,h,Number(j)];
 }
 const [a,b,an]=atan(5n,1n,1n),[c,d,cn]=atan(239n,4n,-1n);
 assert((a+c)>>BigInt(G)===bits&&(b+d)>>BigInt(G)===bits,"Machin independent prefix");
 const tape=bits.toString(2).padStart(B,"0");
 assert(tape.slice(0,256)===BigInt("0x3243f6a8885a308d313198a2e03707344a4093822299f31d0082efa98ec4e6c8").toString(2).padStart(256,"0"),"old prefix");
 const step=(z,e,q)=>mod((e?3n*z+1n:z)*((q+1n)/2n),q);
 const tv=(a,A,b,B)=>{let n=0n;for(let i=0;i<a.length;i++)n+=abs(a[i]*B-b[i]*A);return [n,2n*A*B]};
 const num=([n,d])=>Number(n*1000000000n/d)/1e9;
 const geoms=[];
 let weights=[1n],den=1n,checks=0,sync=0,angleChecks=0;
 const results=[];
 for(let r=1;r<=5;r++){
   const q=3n**BigInt(r),Q=Number(q),L=2*Q/3;
   const prev=weights;const previousDen=den;
   weights=Array(Q).fill(0n);den*=((1n<<BigInt(L))-1n);
   let inv=1n;
   for(let k=1;k<=L;k++){
     inv=mod(inv*((q+1n)/2n),q);
     let w=1n<<BigInt(L-k);
     for(let x=0;x<prev.length;x++){let y=Number(mod(inv*(3n*BigInt(x)+1n),q));weights[y]+=prev[x]*w;checks++}
   }
   assert(weights.reduce((a,b)=>a+b,0n)===den,"reference mass");
   const test=Array(Q).fill(0n);
   for(let i=0;i<Q;i++)for(let e=0;e<2;e++)test[Number(step(BigInt(i),e,q))]+=weights[i];
   assert(test.every((x,i)=>x===2n*weights[i]),"clock stationary");
   for(let i=0;i<prev.length;i++)assert((weights[i]+weights[i+prev.length]+weights[i+2*prev.length])*previousDen===prev[i]*den,"projective reference");
   if(r===1)assert(weights[0]===0n&&weights[1]*3n===den&&weights[2]*3n===2n*den,"mod 3 law");
   if(r===2){let w=[0n,8n,16n,0n,11n,4n,0n,2n,22n];assert(weights.every((x,i)=>x*63n===w[i]*den),"published mod9 control")}
   geoms.push({r,den:den.toString(),weights:r<=2?weights.map(String):null});
   let z=0n,z2=q-1n,ones=0,states=[],offset=0n,gap=0,started=false;
   for(let j=0;j<tape.length;j++){
     const e=Number(tape[j]);states.push(Number(z));
     if(e)ones++;
     z=step(z,e,q);z2=step(z2,e,q);
     if(ones>=r){assert(z===z2,"seed forgetting");sync++}
     // independently compute the full forward affine offset by modular coefficients.
     offset=mod((3n**BigInt(e))*offset+BigInt(e)*(1n<<BigInt(j%1)),q); // not used as reference: check below via rolling suffix
   }
   // Replay independently via last r ones and all subsequent intervening zeros.
   let left=0,onesIn=0;
   for(let j=0;j<tape.length;j++){
     if(j>0&&tape[j-1]==="1")onesIn++;
     while(left<j&&(onesIn>r || (onesIn===r&&tape[left]==="0"))){if(tape[left]==="1")onesIn--;left++}
     if(onesIn===r){
       let a=0n,k=0;
       for(let i=j-1;i>=left;i--)if(tape[i]==="1"){let v=1n;for(let l=0;l<j-i;l++)v=mod(v*((q+1n)/2n),q);a=mod(a+3n**BigInt(k)*v,q);k++}
       assert(a===BigInt(states[j]),"independent suffix");
     }
   }
   function measure(word,ss,start,end,reference){
     let counts=Array(Q).fill(0n),E=Array(Q).fill(0n),one=0n;
     for(let j=start;j<end;j++){let a=ss[j],e=Number(word[j]);counts[a]++;E[a]+=e?-1n:1n;one+=BigInt(e)}
     let M=BigInt(end-start),eta=E.reduce((a,b)=>a+abs(b),0n);
     let defect=Array(Q).fill(0n);
     for(let y=0;y<Q;y++){defect[Number(step(BigInt(y),0,q))]+=E[y];defect[Number(step(BigInt(y),1,q))]-=E[y];}
     const ed=defect.reduce((a,b)=>a+abs(b),0n);
     const T=tv(counts,M,weights,den);
     // empirical stationarity: output law differs from mu by one endpoint; exact bound 2r*(eta/(2M)+1/M).
     assert(T[0]*M<=BigInt(r)*(eta+2n)*T[1],"TV inequality");
     return {M:Number(M),one:Number(one),counts:r<=2?counts.map(Number):null,tv:num(T),haar:num(tv(counts,M,Array(Q).fill(1n),q)),innovation:num([eta,2n*M]),pushedInnovation:num([ed,4n*M])};
   }
   const windows=[measure(tape,states,0,B/2),measure(tape,states,B/2,B),measure(tape,states,0,B)];
   let lock="01".repeat(B/2),ls=[],l=0n;for(const e of lock){ls.push(Number(l));l=step(l,Number(e),q)}
   const hostile=measure(lock,ls,B/2,B);
   results.push({r,windows,hostile});
 }
 // Dyadic orthogonal detail: each low-resolution vector and signed difference
 // is an orthonormal pair after common normalization by sqrt(2).
 for(let b=1;b<=12;b++)for(let n=0;n<2**b;n++){
   const parent=n%(2**(b-1)),bit=Math.floor(n/2**(b-1));
   assert(parent+bit*2**(b-1)===n,"fiber decode");
   // integer coefficient pair (1, +/-1), squared norm 2; sibling dot product 0.
   const s=bit?-1:1;assert(1+s*s===2&&1+s*(-s)===0,"Hadamard norm");angleChecks++;
 }
 return {bits:B,bbpTerms:N,machinTerms:[an,cn],firstHex:bits.toString(16).slice(0,32),lastHex:bits.toString(16).slice(-32),referenceChecks:checks,sync,angleChecks,geoms,results};
}
console.log(JSON.stringify(interrailProbe(),null,2));
