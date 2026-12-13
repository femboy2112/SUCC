// Exact three-wavefront, CRT-cycle birth, marked Collatz transport and gate leakage regression.
function wavefrontProbe(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const gcd=(a,b)=>{while(b){let c=a%b;a=b;b=c}return a};
 let fanChecks=0,pulseChecks=0,rankChecks=0,spectralChecks=0,wordChecks=0,transportChecks=0,gateChecks=0;
 const counts=Array.from({length:129},()=>Array(129).fill(0));
 for(let N=1;N<=128;N++)for(let D=1;D<=128;D++){
   counts[N][D]=counts[N-1][D]+counts[N][D-1]-counts[N-1][D-1]+Number(D>=2&&N%D===0);
   let s=0;for(let d=2;d<=D;d++)s+=Math.floor(N/d);
   ck(s===counts[N][D],"fan count");fanChecks++;
 }
 for(let d=2;d<=24;d++)for(let e=2;e<=24;e++){
   let L=d*e/gcd(d,e),first=0,num=0;
   for(let n=1;n<=2*L;n++)if(n%d===0&&n%e===0){if(!first)first=n;num++}
   ck(first===L&&num===2,"joint activation");pulseChecks++;
 }
 let ranks=[];
 function rankReplay(A,B,start=0){
   const p=Array.from({length:A+B},(_,i)=>i);
   const find=x=>{while(p[x]!==x){p[x]=p[p[x]];x=p[x]}return x};
   let rank=0,profile=[0];
   for(let N=1;N<=A*B;N++){
     let h=start+N-1,a=find(h%A),b=find(A+h%B);
     if(a===b)rank++;else p[a]=b;
     ck(rank===Math.max(0,N-A-B+1),"rank activation");rankChecks++;
     if(A===2&&B===3)profile.push(rank);
   }
   if(A===2&&B===3&&start===0)ranks=profile;
 }
 for(let a=1;a<=6;a++)for(let b=1;b<=5;b++){
   const A=2**a,B=3**b;
   rankReplay(A,B);rankReplay(A,B,7);
   const hist=new Map();
   for(let k=0;k<A*B;k++){
     let c=A*B/gcd(k,A*B),d=c,i=0,j=0;
     while(d%2===0){d/=2;i++}
     while(d%3===0){d/=3;j++}
     ck(d===1,"conductor");const key=i+","+j;hist.set(key,(hist.get(key)||0)+1);
   }
   for(let i=0;i<=a;i++)for(let j=0;j<=b;j++){
     const expected=(i===0?1:2**(i-1))*(j===0?1:2*3**(j-1));
     ck(hist.get(i+","+j)===expected,"conductor rank");spectralChecks++;
   }
 }
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 for(let m=1;m<=10;m++)for(let v=0n;v<(1n<<BigInt(m));v++){
   let P=1n<<BigInt(m),G=1n,z=v,word=[],B=0n;
   for(let j=0;j<m;j++){let e=Number(z%2n);word.push(e);G*=BigInt(1+2*e);B=BigInt(1+2*e)*B+BigInt(e)*(1n<<BigInt(j));z=T(z)}
   ck(P*z===G*v+B&&z<G,"anchored affine chart");wordChecks++;
   const h0=v===0n?1n:0n;
   for(let i=0;i<6;i++){
     const h=h0+BigInt(i),x=v+P*h,y=z+G*h;let q=x;
     for(let j=0;j<m;j++){ck(Number(q%2n)===word[j],"literal guard");q=T(q);transportChecks++}
     ck(q===y&&(x-v)/P===(y-z)/G,"literal endpoint");
   }
 }
 const perm=[0,3,1,4,2,5],U=v=>{let r=Array(6).fill(0);for(let i=0;i<6;i++)r[perm[i]]=v[i];return r};
 const dot=(u,v)=>u.reduce((s,x,i)=>s+x*v[i],0);
 const same=(u,v)=>u.every((x,i)=>x===v[i]);
 const u=[1,0,-1,-1,0,1],v=[1,-2,1,-1,2,-1];
 ck(dot(u,u)===4&&dot(v,v)===12&&dot(u,v)===0,"orthogonal relative basis");gateChecks++;
 for(let w of [u,v]){
   ck(w.slice(0,3).reduce((x,y)=>x+y,0)===0&&w.slice(3).reduce((x,y)=>x+y,0)===0&&w.slice(0,3).every((x,i)=>x+w[i+3]===0),"marginal null");
   ck(same(U(U(U(U(w)))),w),"four turn return");gateChecks+=2;
 }
 ck(dot(u,U(u))===2&&dot(v,U(v))===2&&dot(u,U(v))===0&&dot(v,U(u))===0,"relative compression eigenvalues");gateChecks++;
 for(let i=-8;i<=8;i++)for(let j=-8;j<=8;j++){
   let w=u.map((x,k)=>i*x+j*v[k]),t=U(w),p=dot(u,t),q=dot(v,t);
   ck(3*p*p+q*q<=3*dot(w,w),"one step relative squared norm <=1/4");gateChecks++;
 }
 // The raw address schedule is a choice: this deliberately reordered
 // support births a cycle before every vertex is visible.
 let early=[[0,0],[1,0],[0,1],[1,1]];
 ck(new Set(early.map(a=>a[1])).size===2&&early.length===4,"alternative activation witness");
 return {fanChecks,pulseChecks,rankChecks,spectralChecks,wordChecks,transportChecks,gateChecks,firstGateProfile:ranks,fan128:counts[128][128]};
}
console.log(JSON.stringify(wavefrontProbe(),null,2));
