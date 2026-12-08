// Run: node probe.js. Exact rational and modular retained-zero / block checks.
function probe(){
 const ok=(v,m)=>{if(!v)throw Error(m)},abs=a=>a<0n?-a:a,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ok(b>0n,"den");const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,m)}
 function pow(a,e,m){let z=1n;a=mod(a,m);while(e){if(e&1n)z=z*a%m;a=a*a%m;e>>=1n}return z%m}
 function val(a,p=2n){if(!a)return Infinity;let n=0;while(a%p===0n){a/=p;n++}return n}
 const P=[4n,0n,0n,-2n,-1n,-1n,0n],Z=[8n,-8n,-4n,-8n,-2n,-2n,1n],combo=(l,m)=>P.map((x,i)=>BigInt(l)*x+BigInt(m)*Z[i]);
 function conv(a,b){const c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c}
 function force(w,n,M){let r=R(0);for(let i=0;i<w.length;i++)if(w[i])r=add(r,R(w[i],BigInt(M*(n-1)+i+1)));return r}
 function primitive(w,u,m,a,bits,c){
  const modulus=1n<<BigInt(bits);let z=0n;
  for(let j=0;a*j<bits;j++)for(let i=0;i<w.length;i++)if(w[i]){
   let d=BigInt(m*j+m-1-i);let v=val(d);ok(v<=c,"scale sufficient");d>>=BigInt(v);
   const term=w[i]*(1n<<BigInt(a*j+c-v))*pow(u,BigInt(m*j+m-1-i),modulus)*inv(d,modulus);
   z=mod(z-term,modulus)
  }
  return z
 }
 let jets=0,fd=0,insufficient=0,secondSharp=0,blockChecks=0,forceChecks=0,anchorChecks=0,mutations=0,aliases=0,ports=0,galois=0,heights=0;
 let fdrows=[],blockrows=[],portrows=[];
 for(const [l,m] of [[1,0],[0,1],[1,1],[3,-5],[-7,4],[0,0]]){
  const w=combo(l,m),n0=w.reduce((a,b)=>a+b,0n),n1=w.reduce((a,b,i)=>a+BigInt(6-i)*b,0n);
  const v=R(n0,15),dv=sub(R(n1,15),R(128n*n0,225));
  ok(eq(v,R(-m))&&eq(dv,R(l+6*m)),"reciprocal derivative formula");jets+=2;
  for(const s of [2,3,5,8])for(const k of [2,4,8,16]){
   const bits=k+2*s+2+8,modulus=1n<<BigInt(bits),h=1n<<BigInt(s);
   const plus=primitive(w,1n+h,8,4,bits,2),minus=primitive(w,1n-h,8,4,bits,2),mid=primitive(w,1n,8,4,bits,2);
   ok(mid===0n,"anchor");
   const nD1=mod(plus-minus,modulus),nD2=mod(plus+minus-2n*mid,modulus);
   const d1=8n*h,d2=4n*h*h;
   ok(nD1%d1===0n&&nD2%d2===0n,"exact divisibility of central differences");
   const r1=mod(nD1/d1-BigInt(-m),modulus/d1),r2=mod(nD2/d2-BigInt(l+6*m),modulus/d2);
   ok(val(r1)>=2*s&&val(r2)>=2*s-1,"central difference precision bound");fd+=2;
   const lam=mod(nD2/d2+6n*(nD1/d1)-BigInt(l),1n<<BigInt(k));
   const mu=mod(-nD1/d1-BigInt(m),1n<<BigInt(k));
   if(2*s-1>=k)ok(lam===0n&&mu===0n,"certified jet recovery");
   else if(lam!==0n||mu!==0n)insufficient++;
   if(val(r2)===2*s-1)secondSharp++;
   if(l===1&&m===0)fdrows.push({s,k,certified:2*s-1>=k,lambdaError:lam.toString(),muError:mu.toString()})
  }
 }
 for(const k of [1,2,4,8,16]){
  const M=8*k,b=16n**BigInt(k),a=4*k,cc=Math.log2(M)-1;
  const S=Array(8*(k-1)+1).fill(0n);
  for(let l=0;l<k;l++)S[8*l]=16n**BigInt(k-1-l);
  const D=Array(9).fill(0n);D[0]=16n;D[8]=-1n;
  const prod=conv(S,D);ok(prod.length===M+1&&prod[0]===b&&prod[M]===-1n&&prod.slice(1,-1).every(v=>v===0n),"block denominator identity");
  const row={k,lanes:M-1,kernelDimension:2,heightMin:String(4n*16n**BigInt(k-1)),anchorMutations:[]};
  for(const [l,m] of [[1,0],[0,1],[3,-5]]){
   const w0=combo(l,m),w=conv(S,w0);ok(w.length===M-1,"degree");
   let u=R(0),v=R(0);
   for(let n=1;n<=12;n++){
    let f=R(0);
    for(let j=1;j<=k;j++){const r=force(w0,k*(n-1)+j,8);f=add(mul(R(16),f),r);u=add(mul(R(16),u),r)}
    const q=force(w,n,M);ok(eq(q,f),"block source");forceChecks++;
    v=add(mul(R(b),v),q);ok(eq(v,u),"block state");blockChecks++;
   }
   for(const bits of [8,32,128]){
    ok(primitive(w,1n,M,a,bits,cc)===0n,"block binary anchor");anchorChecks++;
   }
  }
  const w=conv(S,P);
  for(const bits of [8,32,128]){
    const e=w.slice();e[0]+=1n;const res=primitive(e,1n,M,a,bits,cc);
    row.anchorMutations.push({bits,nonzero:res!==0n});if(res!==0n)mutations++;
    const alias=w.slice();alias[0]+=1n<<BigInt(bits);
    ok(primitive(alias,1n,M,a,bits,cc)===0n,"finite nonkernel alias");aliases++;
    // A nonzero constant perturbation is outside the kernel: if k>1 it is not
    // divisible by S; if k=1 it fails the tW odd-coefficient root constraint.
  }
  for(let l=-4;l<=4;l++)for(let m=-4;m<=4;m++)if(l||m){
    const w0=combo(l,m),v=conv(S,w0);
    const max=a=>a.reduce((x,y)=>abs(y)>x?abs(y):x,0n);
    ok(max(v)===16n**BigInt(k-1)*max(w0)&&max(v)>=4n*16n**BigInt(k-1),"exact integer height");heights++;
  }
  blockrows.push(row)
 }
 for(const [j,p] of [[0,17n],[1,257n],[2,65537n],[3,641n]]){
   let prime=true;for(let d=2n;d*d<=p;d++)if(p%d===0n){prime=false;break}
   const k=2**j,F=16n**BigInt(k)+1n,M=8*2**(j+1);
   ok(prime&&F%p===0n&&(BigInt(M)%p)!==0n,"prime and simple root");
   ok(pow(16n,BigInt(k),p)===p-1n,"exact primitive order of 16");ports++;
   const seen=new Set();
   for(let a=1;a<M;a+=2){const chi=(a%8===1||a%8===7)?1:-1,b=(a+(chi<0?M/2:0))%M;ok(b%2===1&&!seen.has(b),"root orbit");seen.add(b);galois++}
   ok(seen.size===M/2,"all new roots conjugate");
   portrows.push({j,prime:String(p),factorAtOne:String(F),degree:M/2,orbit:seen.size});
 }
 ok(insufficient>0&&mutations>0,"negative control coverage");
 return{jets,fd,insufficient,secondSharp,forceChecks,blockChecks,anchorChecks,mutations,aliases,ports,galois,heights,fdrows,blockrows,portrows}
}
console.log(JSON.stringify(probe(),null,2));
