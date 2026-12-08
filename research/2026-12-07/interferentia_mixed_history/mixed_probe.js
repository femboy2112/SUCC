// Run: node mixed_probe.js
function mixedProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const lcm=(a,b)=>a/gcd(a,b)*b,odd=a=>{while(a%2n===0n)a/=2n;return a};
 function vp(x){if(!x)return Infinity;let n=0;while(x%2n===0n){x/=2n;n++}return n}
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let k=r/s;[r,s]=[s,r-k*s];[x,y]=[y,x-k*y]}ok(r===1n,"unit");return mod(x,m)}
 const pow=(k)=>16n**BigInt(k);
 let M=1n;for(let a=1n;a<=2048n;a++)M=lcm(M,odd(a));
 const P=[4n,0n,0n,-2n,-1n,-1n,0n,0n],Q=[0n,8n,4n,4n,0n,0n,-1n,0n];
 const state=[{name:"P",w:P,scale:1n,U:[0n],r:[0n],env:[1n]},{name:"Q",w:Q,scale:2n,U:[0n],r:[0n],env:[1n]}];
 let sourceChecks=0;
 for(let n=1;n<=256;n++)for(const s of state){
  let a=0n,e=s.env.at(-1);
  for(let j=0;j<8;j++)if(s.w[j]){
   const d=BigInt(8*(n-1)+j+1);e=lcm(e,odd(d));ok((4n*M)%d===0n,"denominator support");a+=s.w[j]*(4n*M/d);
  }
  ok(a%(4n*s.scale)===0n,"2 integral");const f=a/(4n*s.scale);
  s.r.push(f);s.U.push(16n*s.U.at(-1)+f);s.env.push(e);ok(e%(M/gcd(M,s.U.at(-1)))===0n,"state envelope");sourceChecks++;
 }
 const U=state[0].U, fact=m=>{let f=1n;for(let j=2;j<=m;j++)f*=BigInt(j);return f};
 function diff(U,n,steps){let a=0n;for(let mask=0;mask<2**steps.length;mask++){let t=n,p=0;for(let j=0;j<steps.length;j++)if(mask&(1<<j)){t+=steps[j];p++}ok(t>=0&&t<U.length,"clock bounds");a+=(steps.length-p)%2?-U[t]:U[t]}return a}
 function expected(steps){return steps.length-1+vp(fact(steps.length))+steps.reduce((s,a)=>s+vp(BigInt(a)),0)}
 let mixed=0,signed=0,oddPass=0,oddFail=0,permutations=0,lagValues=0;const vals=[];
 const banks=[[2,4,6,8,10,12,14],[2,2,2,2,2,2,2],[4,8,16,2,6,10,12]];
 for(const n of [0,1,7,16,37,81])for(const a of banks)for(let m=1;m<=7;m++){
   const h=a.slice(0,m),v=expected(h),d=diff(U,n,h);ok(vp(d)===v,"all-order exact valuation");mixed++;
   if(n===81){const h2=h.map((x,i)=>i%2?-x:x);ok(vp(diff(U,n,h2))===v,"signed valuation");signed++}
   if(n===37){vals.push({steps:h,order:m,valuation:v})}
   const hh=h.map((x,i)=>i===0?1:x);
   if(vp(diff(U,n,hh))===expected(hh))oddPass++;else oddFail++;
 }
 for(const fixed of [[],[2],[2,4],[2,4,6]])for(const n of [0,1,7,16])for(let k=1;k<=5;k++){
   const q=1n<<BigInt(k),v=expected([...fixed,2]),scale=1n<<BigInt(v),seen=new Set;
   for(let j=0;j<Number(q);j++){
    const d=j?diff(U,n,[...fixed,2*j]):0n;
    ok(d%scale===0n,"lag integral");const t=mod((d/scale)*inv(M,q),q);ok(!seen.has(String(t)),"lag permutation");seen.add(String(t));if(j)ok(vp(d/scale)===vp(BigInt(j)),"normalized lag");lagValues++;
   }
   ok(BigInt(seen.size)===q,"complete lag bank");permutations++;
 }
 const primes=[];for(let p=3;p<=2048;p+=2){let yes=true;for(let j=3;j*j<=p;j+=2)if(p%j===0){yes=false;break}if(yes)primes.push(BigInt(p))}
 const mul=(a,b)=>{const z=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]+=a[i]*b[j];return z};
 const binomDiff=h=>{const a=Array(h+1).fill(0n);a[0]=-1n;a[h]=1n;return a};
 const filters=[{name:"identity",a:[1n]},{name:"two-return",a:mul(binomDiff(2),binomDiff(2))},{name:"mixed-3",a:[2,4,6].map(binomDiff).reduce(mul)},{name:"zero",a:[-16n,1n]},{name:"zero-mixed",a:mul([-16n,1n],binomDiff(8))},{name:"near-zero",a:[-15n,1n]},{name:"large-cancel-factor",a:[17n,0n,-17n]},{name:"signed",a:[7n,-5n,0n,3n,0n,-11n]},{name:"reset-8",a:[-pow(8),...Array(7).fill(0n),1n]}];
 let green=0,fresh=0,old=0,oldSurvival=0,oldKilled=0,oldAbsent=0,oldExceptions=0,zeroFilter=0,coeff=0;const rows=[];
 for(const s of state)for(const n of [17,37,64,97,129,193,239])for(const {name,a} of filters){
   const H=a.length-1;if(n+H>256)continue;
   const A=a.reduce((x,w,j)=>x+w*pow(j),0n),value=a.reduce((x,w,j)=>x+w*s.U[n+j],0n);
   let E=0n,J=1n;
   for(let l=1;l<=H;l++){const c=a.slice(l).reduce((x,w,j)=>x+w*pow(j),0n);E+=c*s.r[n+l];coeff++;for(let j=0;j<8;j++)if(s.w[j])J=lcm(J,odd(BigInt(8*(n+l-1)+j+1)))}
   ok(value===A*s.U[n]+E,"Green decomposition");green++;ok(J%(M/gcd(M,E))===0n,"fresh denominator");fresh++;
   const den=M/gcd(M,value),oldDen=M/gcd(M,s.U[n]);if(A===0n){ok(J%den===0n,"exact annihilator");zeroFilter++}
   let count=0;
   for(const p of primes)if(p>BigInt(n)/2n&&p*p>BigInt(8*(n+H))&&s.env[n]%p===0n&&J%p!==0n){
      old++;
      if(oldDen%p!==0n){ok(den%p!==0n,"old absent stays absent");oldAbsent++;continue}
      ok((den%p===0n)===(A%p!==0n),"actual old prime survival iff multiplier unit");count++;
      if(A%p===0n)oldKilled++;else oldSurvival++;
   }
   if(A!==0n&&count===0)oldExceptions++;
   if(s.name==="P"&&[64,239].includes(n))rows.push({chart:s.name,n,name,H,A:A.toString(),oldDenBits:oldDen.toString(2).length,freshEnvelopeBits:J.toString(2).length,outputDenBits:den.toString(2).length});
 }
 ok(oddFail>0&&oldKilled>0&&oldSurvival>0&&zeroFilter>0,"negative and positive control coverage");
 return{sourceChecks,mixed,signed,oddPass,oddFail,permutations,lagValues,green,fresh,old,oldSurvival,oldKilled,oldAbsent,oldExceptions,zeroFilter,coeff,vals,rows};
}
console.log(JSON.stringify(mixedProbe(),null,2));
