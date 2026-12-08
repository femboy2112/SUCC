// Run: node multiplace_probe.js. Exact original rational and modular place checks.
function multiPlaceProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"denominator");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=a=>sub(a,R(floor(a))),fmt=a=>a.map(String).join("/");
 function inv(a,b){let x=0n,y=1n,r=b,s=mod(a,b);while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"inverse");return mod(x,b)}
 const residue=(a,b)=>mod(a[0]*inv(a[1],b),b);
 function crt(a,m,b,n){return mod(a+m*mod((b-a)*inv(m,n),n),m*n)}
 function factors(n){const a=[];for(let p=2n;p*p<=n;p+=(p===2n?1n:2n)){if(n%p!==0n)continue;let q=1n,e=0;while(n%p===0n){q*=p;e++;n/=p}a.push([p,q,e])}if(n>1n)a.push([n,n,1]);return a}
 const r=n=>{const t=BigInt(n);return R(120n*t*t-89n*t+16n,(2n*t-1n)*(4n*t-1n)*(8n*t-7n)*(8n*t-3n))};
 function direct(n){const t=BigInt(n);return [[4n,8n*t-7n],[-2n,8n*t-4n],[-1n,8n*t-3n],[-1n,8n*t-2n]].reduce(add,R(0))}
 let u=R(0),principalChecks=0,radixChecks=0,decimalChecks=0,terminationChecks=0,mutant5=0,b3=0;const samples=[],states=[u],M=2701n;
 for(let n=0;n<=64;n++){
   if(n){ok(eq(r(n),direct(n)),"original four poles");u=add(mul(R(16),u),direct(n));states.push(u)}
   // The original denominators have prime factors <=8n; avoid trial division to sqrt(huge denominator).
   let den=u[1],parts=[];
   for(let p=2n;p<=BigInt(Math.max(2,8*n));p++){
     if(den%p!==0n)continue;let q=1n,e=0;while(den%p===0n){den/=p;q*=p;e++}
     ok(p!==2n,"odd original denominator");
     const a=residue(mul(R(q),u),q);
     ok(a>0n&&gcd(a,q)===1n,"reduced primary numerator");
     parts.push({p,q,e,r:R(a,q)});principalChecks++;
   }
   ok(den===1n,"all denominator factors exhausted");
   const sum=parts.reduce((a,v)=>add(a,v.r),R(0)),carry=floor(sum);
   ok(eq(frac(sum),frac(u)),"full real-place reconstruction");
   const wind=sub(u,sum);ok(wind[1]===1n&&wind[0]+carry===floor(u),"retained integer winding");
   for(const b of [2n,9n,10n,16n])for(let k=1;k<=3;k++){
     const s=b**BigInt(k),scaled=parts.map(x=>mul(R(s),x.r));
     const pieces=scaled.reduce((z,v)=>z+floor(v),0n),cross=floor(scaled.reduce((z,v)=>add(z,frac(v)),R(0)));
     ok(pieces-s*carry+cross===floor(mul(R(s),frac(u))),"exact real prefix seam");
     ok(eq(frac(scaled.reduce(add,R(0))),frac(mul(R(s),u))),"exact forward fractional transport");
     radixChecks++;
   }
   const five=parts.find(x=>x.p===5n),three=parts.find(x=>x.p===3n),e5=five?.e||0;
   const clear=mul(R(5n**BigInt(e5)),u);
   for(let k=1;k<=3;k++){
     const a=2n**BigInt(k),b=5n**BigInt(k),A=residue(clear,a),B=residue(clear,b);
     ok(crt(A,a,B,b)===residue(clear,a*b),"5-cleared decimal CRT");decimalChecks++;
   }
   if(five){ok(frac(mul(R(10n**BigInt(e5)),five.r))[0]===0n,"5-primary decimal termination");terminationChecks++;if(!eq(frac(sub(sum,five.r)),frac(u)))mutant5++}
   if(three){ok(frac(mul(R(9n**BigInt(Math.ceil(three.e/2))),three.r))[0]===0n,"3-primary base-nine termination");terminationChecks++}
   if(n>=10&&n<=18){const p=parts.find(x=>x.p===37n),q=parts.find(x=>x.p===73n);ok(p?.e===1&&q?.e===1,"B3 occupied depths");const a=residue(mul(R(M),u),M);ok(mod(4n*a-110n*(16n**BigInt(n)),M)===0n,"actual B3 congruence");ok(eq(frac(add(p.r,q.r)),R(a,M)),"B3 joint real primary sector");b3++}
   if([0,1,5,10,18,64].includes(n))samples.push({n,phase:n<=18?fmt(frac(u)):undefined,integerWinding:n<=5?String(floor(u)):undefined,e5,primaryCount:parts.length,cofactorBits:u[1].toString(2).length,decimalClearedMod100:String(residue(clear,100n))});
 }
 ok(mutant5>0&&b3===9,"nontrivial control");
 const max=37+8*9*25;let a=0n,j=0n;const aa=[a],jj=[j];for(let n=1;n<=max;n++){a=mod(16n*a+residue(r(n),8n),8n);j=mod(16n*j+1n,225n);aa.push(a);jj.push(j)}
 let completeBlocks=0,clockChecks=0;
 for(const start of [0,11,37])for(let e=1;e<=3;e++)for(let b=0;b<=2;b++)for(let c=0;c<=2;c++){
   const A=2**e,B=3**b,C=5**c,D=A*B*C,seen=new Uint8Array(D);
   for(let n=start;n<start+D;n++){const x=Number(aa[n]%BigInt(A)),y=Number(jj[n]%BigInt(B)),z=Number(jj[n]%BigInt(C)),k=x+A*(y+B*z);ok(!seen[k],"joint counting permutation");seen[k]=1;clockChecks++}
   ok(seen.every(x=>x===1),"joint complete count");completeBlocks++;
 }
 function order(a,m){let z=1n,k=0;do{z=mod(z*a,m);k++;ok(k<10000,"order termination")}while(z!==1n);return k}
 function group(gens,m){const seen=new Set(["1"]),todo=[1n];for(let i=0;i<todo.length;i++)for(const g of gens){const z=mod(todo[i]*BigInt(g),m);if(!seen.has(String(z))){seen.add(String(z));todo.push(z)}}return todo}
 const groups=[];for(const gs of [[16],[16,9],[16,10],[16,9,10],[2,9,10]])groups.push({generators:gs,size:group(gs,M).length});
 ok(groups.map(x=>x.size).join(",")==="9,162,216,648,2592","group sizes");
 const dec=mod(81n*inv(16n**3n,M),M);
 ok(dec%73n===1n&&dec%37n===16n**5n%37n&&order(dec,M)===9,"separate 37 clock");
 ok(9n**9n%37n===1n&&9n**9n%73n===72n,"ternary sign");
 ok(10n**3n%37n===1n&&order(10n**3n,73n)===8,"decimal complement sector");
 const clock9=Array.from({length:9},(_,i)=>Number(jj[i]%9n));ok(new Set(clock9).size===9,"J mod nine decoder");
 const seed9=Array.from({length:9},(_,i)=>Number(16n**BigInt(i)%9n));ok(new Set(seed9).size===3,"1/9 tag alone aliases");
 const ords=[37n,73n,M].map(p=>({modulus:String(p),orders:[2,3,5,9,10,16].map(a=>order(BigInt(a),p))}));
 return {principalChecks,radixChecks,decimalChecks,terminationChecks,omitted5RejectedAtClocks:mutant5,actualB3Clocks:b3,completeBlocks,clockChecks,clock9,seed9,groups,orders:ords,samples};
}
console.log(JSON.stringify(multiPlaceProbe(),null,2));
