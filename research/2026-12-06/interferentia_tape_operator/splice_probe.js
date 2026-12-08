// Run: node splice_probe.js. Exact rational fixed seed and word splices.
function spliceProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){let z=a%b;a=b;b=z}return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ok(b>0n,"den");const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),ceil=([a,b])=>-floor([-a,b]),frac=x=>sub(x,R(floor(x))),ar=x=>R(abs(x[0]),x[1]),cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const pw=n=>16n**BigInt(n),dist=x=>{let y=frac(x);return cmp(y,R(1,2))>0?sub(R(1),y):y};
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,m)}
 const W=[4n,0n,0n,-2n,-1n,-1n,0n,0n],U=[R(0)],F=[R(0)],T=320;
 for(let n=1;n<=T+1;n++){let r=R(0);for(let j=0;j<8;j++)if(W[j])r=add(r,R(W[j],8*(n-1)+j+1));F.push(r);U.push(add(mul(R(16),U.at(-1)),r))}
 const xl=mul(U[T],R(1,pw(T))),xh=add(xl,mul(F[T+1],R(1,15n*pw(T))));
 let fixed=0,binary=0,proximity=0,phase=0,lock=0,normalSplice=0;
 const rows=[];let z="";
 for(let k=1;z.length<320;k++)z+=k.toString(16);
 const M=pw(320),zlo=R(BigInt("0x"+z.slice(0,320)),M),zhi=add(zlo,R(1,M));
 for(const N of [16,32,64,128,256]){
   const L=Math.floor(Math.sqrt(N)),K=L,A=floor(mul(xl,R(pw(L))));
   ok(A===floor(mul(xh,R(pw(L)))),"certified anchor digits");
   const q=pw(K),r=mod(U[N][0]*inv(U[N][1],q),q),mid=N-L-K;
   for(const kind of ["lock","concatenation"]){
     const C=kind==="lock"?0n:BigInt("0x"+z.slice(0,mid));
     const J=A*pw(N-L)+C*q+r,s=mul(sub(R(J),U[N]),R(1,pw(N)-1n));
     ok(eq(sub(add(mul(R(pw(N)),s),U[N]),s),R(J)),"exact circle fixed point");fixed++;
     ok(s[1]%2n===1n&&s[0]%q===0n,"exact 2-adic anchor");binary++;
     ok(cmp(ar(s),add(R(1,pw(L)),R(3,pw(N))))<0,"real seed proximity");proximity++;
     const a=R(J,pw(N)),phaseErr=R(3,pw(N));
     for(const x of [xl,xh])ok(cmp(ar(sub(add(x,s),a)),phaseErr)<=0,"certified endpoint splice interval");
     let maxRaw=R(0),interior=0;
     for(let n=0;n<=N;n++){
       const un=add(U[n],mul(R(pw(n)),s)),tl=sub(mul(R(pw(n)),xl),U[n]),th=sub(mul(R(pw(n)),xh),U[n]);
       ok(tl[0]>0n&&cmp(ar(sub(add(un,tl),mul(R(pw(n)),a))),mul(R(pw(n)),phaseErr))<=0&&cmp(ar(sub(add(un,th),mul(R(pw(n)),a))),mul(R(pw(n)),phaseErr))<=0,"raw state and complete splice interval");phase++;
       if(n>=L&&n<=N-K){
         const bound=R(4,pw(N-K-n));
         if(kind==="lock"){
           ok(cmp(dist(un),add(bound,th))<=0,"locked raw phase bound");lock++;
           if(n>=N/2&&n<N-K){interior++;const d=dist(un);if(cmp(d,maxRaw)>0)maxRaw=d;}
         }else{
           for(const y of [zlo,zhi]){
             ok(cmp(dist(sub(un,mul(R(pw(n-L)),y))),add(bound,th))<=0,"normal suffix splice circle bound");normalSplice++;
           }
         }
       }
     }
     rows.push({N,L,K,kind,anchorPrefix:A.toString(16).padStart(L,"0"),trailing:r.toString(16).padStart(K,"0"),seedMagnitudeLog2Upper:s[0]===0n?null:abs(s[0]).toString(2).length-s[1].toString(2).length+1,lockedInterior:interior,maxLockedInteriorDisplay:Number(maxRaw[0]*(1n<<40n)/maxRaw[1])/2**40});
   }
 }
 return{fixed,binary,proximity,phase,lock,normalSplice,rows}
}
console.log(JSON.stringify(spliceProbe(),null,2));
