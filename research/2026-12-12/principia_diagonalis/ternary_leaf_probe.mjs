// Exact sterile-leaf grammar, radix-64 core and mixed-aperture certificates.
function leafProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const v2=x=>{ck(x>0n,"positive");let j=0;while(x%2n===0n){x/=2n;j++}return j};
 const A=x=>{let k=v2(3n*x+1n);return [(3n*x+1n)>>BigInt(k),k]};
 const R=x=>4n*x+1n,mod=(x,m)=>(x%m+m)%m;
 const e=[0,6,5,0,4,1,0,2,3];
 const L=y=>{let k=e[Number(y%9n)];ck(k>0,"unit");return ((1n<<BigInt(k))*y-1n)/3n};
 const peel=m=>{let a=0;while(m%128n===85n){m=(m-21n)/64n;a++}return [m,a]};
 let reduction=0,cores=0,leafClasses=0,branchChecks=0,deep=0;
 for(let n=1n;n<=65535n;n+=2n){
   let [y,k]=A(n),m=n,t=0;
   while(m%3n!==0n){m=R(m);t++}
   ck(t<=2&&A(m)[0]===y,"sideways reduction");reduction++;
   let l=L(y),[c,a]=peel(m);
   ck(c===l&&m===64n**BigInt(a)*c+21n*(64n**BigInt(a)-1n)/63n,"leaf core");
   ck(A(l)[0]===y&&A(l)[1]===e[Number(y%9n)],"leaf table");
   ck((m/3n)===64n**BigInt(a)*(c/3n)+7n*(64n**BigInt(a)-1n)/63n,"radix64");cores++;
   if(n%3n===0n){
     ck((k<=6)===(n%128n!==85n),"primitive criterion");leafClasses++;
   }
   if(n<=127n){
     for(let r=1;r<=5;r++){
       let q=3n**BigInt(r),z=n,found=0;
       for(let j=0n;j<q;j++,z=R(z)%q){if(z%q===0n)found++}
       ck(found===1,"deep ternary cover");deep++;
     }
   }
 }
 // Leaf-only grammar, generate paths with at most 4 live steps and t=0,1.
 let states=[{y:1n,m:L(1n),path:[]}],seen=new Set(["1"]),generated=0,certs=0;
 for(let depth=0;depth<=4;depth++){
   let next=[];
   for(let node of states){
     let {y,m,path}=node;
     ck(A(m)[0]===y,"stored endpoint");
     for(let j=0;j<=2;j++){
       let z=64n**BigInt(j)*m+21n*(64n**BigInt(j)-1n)/63n;
       ck(z%3n===0n,"leaf extension");
       let x=z;
       for(let i=0;i<path.length+1;i++)x=A(x)[0];
       ck(x===1n,"generated certificate");
       if(path.length) {
        let x=z;for(let i=0;i<path.length;i++)x=A(x)[0];ck(x!==1n,"exact depth");
       }
       certs++;
     }
     if(depth===4)continue;
     let k0=y%3n===1n?2:1;
     for(let k=k0;k<=6;k+=2){
       let z=((1n<<BigInt(k))*y-1n)/3n;
       ck(z%3n===0n? k===e[Number(y%9n)]:k!==e[Number(y%9n)],"three branch types");branchChecks++;
       if(z%3n===0n)continue;
       for(let t=0;t<=1;t++){
         let u=64n**BigInt(t)*z+21n*(64n**BigInt(t)-1n)/63n;
         if(y===1n&&u===1n)continue;
         ck(A(u)[0]===y&&u%3n!==0n,"live transition");
         ck(!seen.has(String(u)),"unique root path");seen.add(String(u));
         next.push({y:u,m:L(u),path:[k+6*t,...path]});generated++;
       }
     }
   }
   states=next;
 }
 // Exact finite coverage with arbitrary parity prefix and ternary residue.
 const inv=(a,M)=>{let r=a,s=M,u=1n,v=0n;while(s){let q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}ck(r===1n,"inverse");return mod(u,M)};
 const powmod=(a,k,M)=>{let z=1n;while(k){if(k&1n)z=z*a%M;a=a*a%M;k>>=1n}return z};
 // b<=8, r<=3. Root repunits indexed via direct lookup modulo 3^(s+r).
 const logs=new Map();
 function time(s,r,h){let M=3n**BigInt(s+r),key=String(M);if(!logs.has(key)){let map=new Map,z=0n;for(let t=0n;t<M;t++,z=(4n*z+1n)%M){ck(!map.has(String(z)),"repunit isometry");map.set(String(z),t)}logs.set(key,map)}return [logs.get(key).get(String(h)),M]}
 let lifts=0,clocks=0,largestBits=0;
 for(let b=1;b<=8;b++)for(let w=0;w<2**b;w++){
   let C=0n,s=0;
   for(let j=0;j<b;j++)if((w>>j)&1){C=3n*C+(1n<<BigInt(j));s++}
   const P=1n<<BigInt(b),G=3n**BigInt(s);
   for(let r=1;r<=3;r++)for(let a of [0n,1n,2n,3n**BigInt(r)-1n]){
     let M=3n**BigInt(s+r),h=mod(inv(P,M)*(C+G*a),M);
     let [t,period]=time(s,r,h);ck(t!==undefined,"phase exists");
     if(t===0n)t+=period;
     // Bound positivity by L(t)>C/P; C/P <3^s (coarse).
     if(t<=BigInt(s+1))t+=period;
     let Y=(4n**t-1n)/3n,X=(P*Y-C)/G;
     ck(X>0n&&mod(P*Y-C,G)===0n&&X%3n**BigInt(r)===a,"mixed lift");
     let z=X;
     for(let j=0;j<b;j++){let e=Number(z%2n);ck(e===((w>>j)&1),"word replay");z=(e?3n*z+1n:z)/2n;clocks++}
     ck(z===Y&&A(Y)[0]===1n,"finite certificate");
     lifts++;largestBits=Math.max(largestBits,X.toString(2).length);
   }
 }
 // Same source class is not invariant under successor closure of terminating leaves.
 // A finite inverse depth cutoff is sparse: enumerate actual odd trajectories with first-hit <=3.
 let hist=[0,0,0,0],known=0;
 for(let m=3n;m<=65535n;m+=6n){let x=m;for(let j=1;j<=3;j++){x=A(x)[0];if(x===1n){hist[j]++;known++;break}}}
 return {reduction,cores,leafClasses,branchChecks,deep,generated,certs,lifts,clocks,largestBits,depth3Counts:hist,depth3Total:known};
}
console.log(JSON.stringify(leafProbe(),null,2));
