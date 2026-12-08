// Run: node packet_probe.js. Exact original two-loop polynomials and rational tail bounds.
function packetProbe(){
 const ck=(v,m)=>{if(!v)throw Error(m)},abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ck(b!==0n,"den");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0,eq=(a,b)=>cmp(a,b)===0;
 const conv=(a,b)=>{const c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c};
 const padd=(a,b,sign=1n)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+sign*(b[i]||0n));
 const trim=a=>{while(a.length>1&&!a.at(-1))a.pop();return a};
 const p2=[0n,2n,-1n],v2=[0n,0n,1n],prod=conv(p2,v2),polys=[[1n],[0n,2n]];
 for(let j=2;j<160;j++)polys.push(trim(padd(conv([0n,2n],polys[j-1]),conv(prod,polys[j-2]),-1n)));
 let direct=0,positive=0;
 let u=[[1n]],v=[[1n]];for(let j=1;j<=16;j++){u.push(conv(u.at(-1),p2));v.push(conv(v.at(-1),v2))}
 for(let j=0;j<=16;j++){let p=[0n];for(let k=0;k<=j;k++)p=padd(p,conv(u[k],v[j-k]));ck(trim(p).every((v,i)=>v===polys[j][i])&&trim(p).length===polys[j].length,"independent two-loop polynomial");direct++}
 // Integrals of a polynomial times (1-t) t^h. Common denominator rather than per-term fractions.
 const lcm=(a,b)=>a/gcd(a,b)*b;let L=1n;for(let k=1n;k<=700n;k++)L=lcm(L,k);
 function integral(M,h){let num=0n;const scale=4n*2n**BigInt(M-1);
   for(let j=0;j<M;j++){let s=0n;for(let k=0;k<polys[j].length;k++){const a=BigInt(k+h+1),b=a+1n;ck(L%a===0n&&L%b===0n,"integral support");s+=polys[j][k]*(L/a-L/b)}num+=s*2n**BigInt(M-1-j)}
   return R(num,L*scale)
 }
 const W=[4n,0n,0n,-2n,-1n,-1n,0n,0n];function force(n){let z=R(0);for(let j=0;j<8;j++)if(W[j])z=add(z,R(W[j],8n*BigInt(n-1)+BigInt(j+1)));return z}
 const U=[R(0)];for(let n=1;n<=97;n++)U.push(add(mul(R(16),U[n-1]),force(n)));
 const xl=mul(U[96],R(1,16n**96n)),xh=add(xl,mul(force(97),R(1,15n*16n**96n)));
 const rows=[];const display=x=>{const shift=1n<<60n;return Number(x[0]*shift/x[1])/Number(shift)};
 for(const M of [1,2,4,8,16,32,64,96,128,160]){
   const x=integral(M,0),lo=sub(xl,x),hi=sub(xh,x),r=Math.ceil(Math.sqrt(2*M));
   const bound=R(1,16n*BigInt(r*r)*2n**BigInt(M));
   ck(cmp(lo,bound)>0&&cmp(hi,mul(xh,R(M+2,2n**BigInt(M+1))))<=0,"exact packet tail enclosure");positive++;
   rows.push({M,scaledLowerDisplay:display(mul(lo,R(2n**BigInt(M))))*Math.sqrt(M),scaledUpperDisplay:display(mul(hi,R(2n**BigInt(M))))*Math.sqrt(M)})
 }
 let amplification=0;const states=[];
 for(const n of [1,4,8,16,32])for(const M of [2*n,4*n,4*n+8]){
   const x=integral(M,0),a=16n**BigInt(n),b=16n**BigInt(n+16),lo=sub(xl,x),hi=sub(xh,x);
   const u=sub(mul(R(a),x),integral(M,8*n)),v=sub(mul(R(b),x),integral(M,8*(n+16)));
   const e=sub(U[n],u),f=sub(sub(U[n+16],U[n]),sub(v,u));
   ck(cmp(e,mul(R(a-1n),lo))>=0&&cmp(e,mul(R(a),hi))<=0,"unwrapped state tail");
   ck(cmp(f,mul(R(b-a),lo))>=0&&cmp(f,mul(R(b-a+1n),hi))<=0,"unwrapped return tail");
   amplification+=2;states.push({n,M,log2StateErrorDisplay:Math.log2(Number(e[0].toString().length)) /* replaced below by bit length ratio */,stateErrorMagnitudeBits:e[0].toString(2).length-e[1].toString(2).length});
 }
 for(const s of states)delete s.log2StateErrorDisplay;
 return {grades:160,independentPolynomialComparisons:direct,positiveTailIntervals:positive,amplification,rows,states};
}
console.log(JSON.stringify(packetProbe(),null,2));
