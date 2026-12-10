// Run: node probe.js. Exact common germ, finite prime measures and actual selected source sieve.
function probe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"nonzero denominator");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],fmt=a=>a.map(String).join("/");
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"inverse unit");return mod(x,m)}
 function v(a,p){a=abs(a);ok(a>0n,"nonzero valuation");let k=0;while(a%p===0n){a/=p;k++}return k}
 function power(a,k,p){let z=1n;a=mod(a,p);while(k){if(k&1n)z=z*a%p;a=a*a%p;k>>=1n}return z}
 function fact(k){let z=1n;for(let i=1;i<=k;i++)z*=BigInt(i);return z}
 function bin(n,k){return k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k))}
 const W=[4n,-2n,-1n,-1n],C=[7,4,3,2],WQ=[8n,4n,4n,-1n],CQ=[6,5,4,1]; // Q twice the genuine weights
 const sum=a=>a.reduce(add,R(0));
 function fold(L,n){let a=Array(L).fill(0n),D=16n**BigInt(L)-1n,x=16n**BigInt(L-1);for(let t=1;t<=L;t++){for(let i=0;i<4;i++)a[(8*(n+t)-C[i])%L]+=W[i]*x;x/=16n}return{a,D}}
 function conv(a,d){const L=a.length,z=Array(L).fill(0n);for(let j=0;j<d.length;j++)for(let i=0;i<L;i++)z[(i+j)%L]+=d[j]*a[i];return z}
 let folds=0,compat=0,integral=0,transverse=0,unitRecip=0;
 const transverseRows=[];
 // D(y)=(2-y^2)(y^2-2y+2)=4-4y+0y²+2y³-y⁴
 const Dpoly=[4n,-4n,0n,2n,-1n];
 for(const p of [2,3,5,7,11])for(const n of [0,1,7,19]){
   let prev=null,L=1;
   for(let k=1;k<=(p<=5?4:3);k++){
    L*=p;let {a,D}=fold(L,n),z=conv(a,Dpoly);
    let target=Array(L).fill(0n);target[(8*n+1)%L]+=D;target[(8*n+2)%L]-=D;
    for(let i=0;i<L;i++){ok(z[i]===target[i],"reduced group ring identity");ok(R(a[i],D)[1]%BigInt(p)!==0n,"bounded prime cylinder");folds++;integral++}
    if(prev)for(let i=0;i<prev.a.length;i++){let z=0n;for(let j=i;j<L;j+=prev.a.length)z+=a[j];ok(z*prev.D===prev.a[i]*D,"projective cylinder compatibility");compat++}
    // Unit-reciprocal congruence at precision min(k,2), computed independently as a positive moment.
    let pp=BigInt(p),q=pp**BigInt(Math.min(k,2)),M=BigInt((p-1)*p**(Math.min(k,2)-1)-1);
    if(M>=BigInt(Math.min(k,2))){
      let u=0n,m=0n;for(let i=0;i<L;i++){let w=R(a[i],D),c=mod(w[0]*inv(w[1],q),q);if(i%p!==0)u=mod(u+c*inv(BigInt(i),q),q);m=mod(m+c*power(BigInt(i),M,q),q)}
      ok(u===m,"unit-reciprocal interpolation");unitRecip++;
    }
    prev={a,D};
   }
 }
 for(let k=0;k<=4;k++){const L=2*5**k,{a,D}=fold(L,0);for(const x of a){ok(x%5n!==0n&&v(D,5n)===k+1,"transverse parity unbounded");transverse++}transverseRows.push({k,L,valuation:-(k+1)})}
 // Exact normalized DFT in Q(zeta_8), with basis 1,z,z²,z³, z⁴=-1.
 function cm(a,b){let c=[0n,0n,0n,0n];for(let i=0;i<4;i++)for(let j=0;j<4;j++){let k=i+j;c[k%4]+=(k>=4?-1n:1n)*a[i]*b[j]}return c}
 function ce(k){k=((k%8)+8)%8;let a=[0n,0n,0n,0n];a[k%4]=k>=4?-1n:1n;return a}
 const ca=(a,b)=>a.map((x,i)=>x+b[i]),sc=(a,k)=>a.map(x=>x*k),ceq=(a,b)=>a.every((x,i)=>x===b[i]);
 const vv=Array.from({length:8},()=>[0n,0n,0n,0n]),sq2=[0n,1n,0n,-1n];
 for(let i=0;i<4;i++){let d=8-C[i],z=[1n,0n,0n,0n];for(let k=0;k<d;k++)z=cm(z,sq2);vv[d]=sc(z,W[i])}
 let dft=0;const F=[];for(let r=0;r<8;r++){let a=[0n,0n,0n,0n];for(let d=0;d<8;d++)a=ca(a,cm(vv[d],ce(r*d)));let expected=r===0||r===4?[-16n,0n,0n,0n]:r===1?[16n,0n,16n,0n]:r===7?[16n,0n,-16n,0n]:[0n,0n,0n,0n];ok(ceq(a,expected),"four boundary spectral atoms");F.push(a);dft++}
 for(let d=0;d<8;d++){let a=[0n,0n,0n,0n];for(let r=0;r<8;r++)a=ca(a,cm(F[r],ce(-r*d)));ok(ceq(a,sc(vv[d],8n)),"inverse spectral comb");dft++}
 let reflect=0;function G(y){return mul(mul(y,add(R(1),mul(R(-1),y))),R(1)).map(x=>x)}
 function rf(y){let y2=mul(y,y),num=mul(y,add(R(1),mul(R(-1),y))),den=mul(add(R(2),mul(R(-1),y2)),add(add(y2,mul(R(-2),y)),R(2)));return mul(num,R(den[1],den[0]))}
 for(const y of [R(1,7),R(1,2),R(1),R(2),R(3),R(17,9),R(-1),R(-3,4)]){let a=rf(y),b=rf(R(2n*y[1],y[0])),d=add(add(mul(y,y),mul(R(-2),y)),R(2));ok(eq(add(a,b),mul(y,R(d[1],2n*d[0]))),"reciprocal reflection");reflect++}
 // Obtain R(-m) and zeta(-m) from the integer weighted endpoint sequence via Laurent transport.
 let g=[];for(let j=0;j<=13;j++)g.push(2n*(g[j-1]||0n)+2n*(g[j-3]||0n)+(g[j-4]||0n)-(j===1||j===2?1n:0n));
 let S=[[1n]];for(let m=1;m<=13;m++){let a=Array(m+1).fill(0n);for(let j=1;j<=m;j++)a[j]=BigInt(j)*(S[m-1][j]||0n)+(S[m-1][j-1]||0n);S.push(a)}
 const X=g.map((_,m)=>g.slice(0,m+1).reduce((z,c,j)=>z+c*fact(j)*S[m][j],0n));
 // Multiply by (16-y^8)/(1-y^8) at y=1+T using formal division after canceling T.
 const B=Array.from({length:9},(_,j)=>bin(8,j)),num=Array.from({length:13},(_,k)=>g.slice(0,k+2).reduce((s,x,i)=>{let j=k+1-i;return s+x*(j===0?15n:-(B[j]||0n))},0n)),q=[];
 for(let k=0;k<=11;k++){let r=R(num[k]);for(let j=1;j<=Math.min(k,7);j++)r=add(r,mul(R(B[j+1]),q[k-j]));q.push(mul(R(-1,8),r))}
 let zeta=[],seam=0;const special=[];
 function moment(j){return W.reduce((s,w,i)=>s+w*BigInt(C[i])**BigInt(j),0n)}
 for(let m=0;m<=11;m++){const value=sum(q.slice(0,m+1).map((v,j)=>mul(v,R(fact(j)*S[m][j]))));let residue=R((-1n)**BigInt(m)*moment(m+1),8*(m+1));
   if(m===0)ok(eq(value,residue),"zero seam value");
   if(m>=1){let other=residue;for(let j=2;j<=m;j++)other=add(other,mul(R((-1n)**BigInt(j)*bin(m,j)*moment(j)*8n**BigInt(m-j)),zeta[m-j]));
     let Z=mul(add(value,mul(R(-1),other)),R(-1n,BigInt(m)*15n*8n**BigInt(m-1)));zeta.push(Z);
     if(m===1)ok(eq(Z,R(-1,2)),"zeta zero recovered");if(m===2)ok(eq(Z,R(-1,12)),"zeta minus one recovered");if(m%2===1&&m>1)ok(eq(Z,R(0)),"negative even trivial zero");seam++;
   }
   special.push({m,X:String(X[m]),R:fmt(value),zeta:m?fmt(zeta.at(-1)):null});
 }
 const end=520,sv=new Uint8Array(8*end+1);let D=1n;for(let p=3;p<sv.length;p+=2)if(!sv[p]){for(let j=p*p;j<sv.length;j+=2*p)sv[j]=1;let x=p;while(x*p<sv.length)x*=p;D*=BigInt(x)}
 const U=[0n],Q=[0n],V=[0n];let H=1n;
 for(let n=1;n<=end;n++){let t=BigInt(n);const p=(8n*(D/(8n*t-7n))-D/(2n*t-1n)-2n*(D/(8n*t-3n))-D/(4n*t-1n))/2n,q=(4n*(D/(4n*t-3n))+4n*(D/(8n*t-5n))+D/(2n*t-1n)-D/(8n*t-1n))/2n;
   U.push(mod(16n*U.at(-1)+p,D));Q.push(mod(16n*Q.at(-1)+q,D));H=lcm(H,lcm(3n,2n*t-1n));V.push(U[n]*H/D*(D/H))}
 let endpoint=0,fresh=0,rotations=0,pairs=0,bankChecks=0,oneChecks=0;const rows=[];
 for(let p=7;p<=239;p+=2)if(!sv[p]){let pp=BigInt(p),{a,D}=fold(p,0),c=R(a[0],D);let val=mod(-c[0]*inv(c[1],pp),pp);ok(val===(p%4===1?0n:inv(2n,pp)),"prime special value parity law");endpoint++}
 for(const B of [31,67,127,259]){
   const ps=[];for(let p=4*B+1;p<=8*B;p+=2)if(!sv[p])ps.push(p);
   const tapes=new Map(),orders=new Map();
   for(const p of ps){
      const pp=BigInt(p),isP=p%4===1,w=isP?W:WQ,c=isP?C:CQ,history=isP?U:Q,scale=isP?1n:inv(2n,pp),Di=D/pp;ok(D%pp===0n&&Di%pp!==0n,"simple prime");
      let L=0n,arr=[],rot=1n;const wp=p%8===1?4n:p%8===5?-1n:p%8===3?2n:inv(-2n,pp); // p mod8=7: -1/2; inv(-2)
      let order=0;do{rot=rot*16n%pp;order++}while(rot!==1n);orders.set(p,order);
      for(let n=1;n<2*B;n++){
       let inc=0n;for(let i=0;i<4;i++){let a=BigInt(8*n-c[i]);inc+=w[i]*(1n-power(a,pp-1n,pp))}
       L=mod(16n*L+inc,pp);
       if(n>=B){const A=mod(L*scale,pp),trueA=mod(history[n]*inv(Di,pp),pp);ok(A===trueA&&A!==0n,"negative moment selected primary");fresh++;ok(A===mod(wp*power(16n,BigInt(n-Math.ceil(p/8)),pp),pp),"single address rotation");rotations++;arr.push(A)}
      }
      tapes.set(p,arr);
   }
   let remain=Array.from({length:B-1},(_,i)=>i+1),bank=[];
   while(remain.length){let best=ps.reduce((a,p)=>remain.filter(h=>h%orders.get(p)===0).length<remain.filter(h=>h%orders.get(a)===0).length?p:a,ps[0]);let next=remain.filter(h=>h%orders.get(best)===0);ok(next.length<remain.length,"greedy bank shrinks");remain=next;bank.push(best)}
   const keys=Array.from({length:B},(_,i)=>bank.map(p=>String(tapes.get(p)[i])).join("/"));ok(new Set(keys).size===B,"selected full clock injectivity");bankChecks++;
   const p=ps.filter(p=>p%4===1).reduce((a,p)=>orders.get(p)>orders.get(a)?p:a),ord=orders.get(p);
   let full=0n,avg=0n,diag=0n,nmatch=0;
   for(let i=0;i<B;i++)for(let j=0;j<B;j++){let d=abs(V[B+i]-V[B+j]);d=d<D-d?d:D-d;let k=16n*(D>16n*d?D-16n*d:0n)-D;full+=k;if(keys[i]===keys[j])diag+=k;if(tapes.get(p)[i]===tapes.get(p)[j]){ok((i-j)%ord===0,"exact single prime collision period");avg+=k;nmatch++}pairs++}
   ok(diag===15n*D*BigInt(B),"exact diagonal energy");ok(avg>=0n&&avg<=15n*D*BigInt(B*(1+2*Math.floor((B-1)/ord))),"single prime average bound");oneChecks++;
   const den=D*BigInt(B)**2n;let display=x=>Number(x*1000000000n/den)/1e9;
   rows.push({B,availablePrimes:ps.length,singlePrime:p,order:ord,bank,bankModulus:bank.reduce((a,p)=>a*BigInt(p),1n).toString(),pairMatches:nmatch,unmodulated:display(full),onePrimeMean:display(avg),bankMean:fmt(R(15,B))});
 }
 return{folds,compat,integral,transverse,transverseRows,unitRecip,dft,reflect,seam,special,endpoint,fresh,rotations,pairs,bankChecks,oneChecks,rows}
}
console.log(JSON.stringify(probe(),null,2));
