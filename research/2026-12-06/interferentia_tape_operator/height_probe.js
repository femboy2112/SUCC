// Exploratory exact denominator minimization; run node height_probe.js
function heightProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){let z=a%b;a=b;b=z}return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ok(b>0n,"den");const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,m)}
 const pw=n=>16n**BigInt(n),W=[4n,0n,0n,-2n,-1n,-1n,0n,0n];
 let U=R(0),witness=0,divisibility=0,centers=0,rows=[];
 for(let n=1;n<=96;n++){
  let r=R(0);for(let j=0;j<8;j++)if(W[j])r=add(r,R(W[j],8*(n-1)+j+1));U=add(mul(R(16),U),r);
  const [A,D]=U,M=pw(n)-1n;let c=M,g=gcd(c,D);while(g>1n){c/=g;g=gcd(c,D)}const supp=M/c,qmin=D*supp;
  const j=c===1n?0n:mod(A*inv(D,c),c),s=R(j*D-A,M*D);
  ok(s[1]===qmin&&eq(sub(add(mul(R(pw(n)),s),U),s),R(j)),"exact minimum denominator witness");witness++;
  for(const k of [-3n,-1n,0n,1n,2n,3n,j,j+1n,j+c]){const t=R(k*D-A,M*D);ok(t[1]%qmin===0n,"all fixed seed denominators multiple of minimum");divisibility++}
  const f=R(-A,M*D),d=sub(f,U),v=d[0];let h=0,nn=BigInt(n);while(nn%2n===0n){nn/=2n;h++}
  let z=abs(v),v2=0;while(z&&z%2n===0n){z/=2n;v2++}
  ok(d[1]%2n===1n&&v2===4*n+h,"fixed center binary approximation");centers++;
  if([1,2,4,16,32,64,96].includes(n))rows.push({n,stateDenBits:D.toString(2).length,minFixedSeedDenBits:qmin.toString(2).length,sharedRadixPeriodFactorBits:supp.toString(2).length});
 }
 return{lastClock:96,witness,divisibility,centers,rows}
}
console.log(JSON.stringify(heightProbe(),null,2));
