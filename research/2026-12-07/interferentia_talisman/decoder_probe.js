// Run: node decoder_probe.js
function decoderProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"den");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,m)}
 const res=(a,q)=>mod(a[0]*inv(a[1],q),q),pw=n=>16n**BigInt(n);
 function choose(m,i){let a=1n;for(let j=1;j<=i;j++)a=a*BigInt(m-j+1)/BigInt(j);return a}
 const Q=m=>1n<<BigInt(3*m-m.toString(2).replaceAll("0","").length);
 const J=n=>[2n*BigInt(n)-1n,4n*BigInt(n)-1n,8n*BigInt(n)-7n,8n*BigInt(n)-3n].reduce(lcm,1n);
 const source=n=>[[4,8*n-7],[-2,8*n-4],[-1,8*n-3],[-1,8*n-2]].map(([a,b])=>R(a,b)).reduce(add,R(0));
 const truth=[R(0)],f=[R(0)],u=[R(0)];
 for(let n=1;n<=256;n++){f.push(source(n));truth.push(add(mul(R(16),truth.at(-1)),f[n]));if(n<=31)u.push(truth[n]);}
 let decoded=0,localOrderChecks=0,predecessorChanges=0,emptyContract=0;const rows=[];
 for(let n=32;n<=256;n++){
  const j=J(n),top=4n*j/BigInt(n)**2n;let m=1;while(Q(m)<=top)m++;
  ok(2*m<=n,"local history available");const q=Q(m);
  let past=0n;for(let i=0;i<m;i++)past+=((m-i)%2?-1n:1n)*choose(m,i)*res(u[n-2*m+2*i],q);
  const a=mod(j*(q/2n-16n*res(u[n-1],q)-past),q);
  ok(a>=1n&&a<=top,"unique candidate");const ff=R(a,j);
  u.push(add(mul(R(16),u.at(-1)),ff));ok(eq(ff,f[n])&&eq(u[n],truth[n]),"independent sequential reconstruction");
  decoded++;localOrderChecks++;
  const r=mod(a+q/2n,q);
  if(r===0n||r>top)emptyContract++;
  else predecessorChanges++;
  if([32,64,128,256].includes(n))rows.push({n,order:m,modulusBits:q.toString(2).length-1,numerator:String(a),denominator:String(j)});
 }
 // Explicit rational partial fractions: polynomial numerator of degree <=2 over
 // each parity's four original factors -> unique regular blocked eight-lane row.
 const offsets=[7,4,3,2],w=[4n,-2n,-1n,-1n];
 function D(t){return [R(2),R(4),R(8),R(8)].map((a,i)=>sub(mul(a,t),R([1,1,7,3][i]))).reduce(mul,R(1))}
 function coeff(c){return offsets.map((a,i)=>{
  const t=R(a,8);let den=R(1,4); // D(n)=(1/8)*prod(8n-a)? 2n-1=(8n-4)/4; 4n-1=(8n-2)/2
  den=R(1,8);for(let j=0;j<4;j++)if(j!==i)den=mul(den,R(a-offsets[j]));
  return mul(add(add(R(c[0]),mul(R(c[1]),t)),mul(R(c[2]),mul(t,t))),R(den[1],den[0]));
 })}
 let partial=0,blocked=0;
 for(const [co,ce] of [[[16,-89,120],[16,-89,120]],[[1,2,3],[-7,5,1]],[[0,1,0],[5,0,0]]]){
  const po=coeff(co),pe=coeff(ce);
  const val=(c,n)=>R(BigInt(c[0])+BigInt(c[1])*BigInt(n)+BigInt(c[2])*BigInt(n)**2n, D(R(n))[0]);
  for(let n=1;n<=8;n++){
   const c=n%2?co:ce,p=n%2?po:pe;
   const v=p.map((a,i)=>mul(a,R(1,8*n-offsets[i]))).reduce(add,R(0));
   ok(eq(v,val(c,n)),"partial fraction");partial++;
  }
  const W=Array.from({length:15},()=>R(0));
  for(let i=0;i<4;i++){W[7-offsets[i]]=mul(R(16),po[i]);W[15-offsets[i]]=pe[i]}
  for(let n=1;n<=8;n++){
   const v=W.map((a,i)=>mul(a,R(1,16*(n-1)+i+1))).reduce(add,R(0));
   ok(eq(v,add(mul(R(16),val(co,2*n-1)),val(ce,2*n))),"dyadic block replay");blocked++;
  }
  if(co[0]===16&&ce[0]===16){ok(po.every((a,i)=>eq(a,R(w[i])))&&pe.every((a,i)=>eq(a,R(w[i]))),"authentic weights")}
 }
 return{decoded,localOrderChecks,emptyContract,alternativeHalfResidueInside:predecessorChanges,partial,blocked,rows};
}
console.log(JSON.stringify(decoderProbe(),null,2));
