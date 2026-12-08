// Run: node source_probe.js
function sourceProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"den");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=a=>R(mod(a[0],a[1]),a[1]),pw=n=>16n**BigInt(n);
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){const t=r/s;[r,s]=[s,r-t*s];[x,y]=[y,x-t*y]}ok(r===1n,"odd denominator invertible");return mod(x,m)}
 const rho=(x,m)=>mod(x[0]*inv(x[1],m),m),d=16,C=pw(d)-1n;
 const P=[4n,0n,0n,-2n,-1n,-1n,0n],f=n=>P.reduce((z,w,i)=>w?add(z,R(w,8*(n-1)+i+1)):z,R(0));
 const U=[R(0)],F=[R(0)];for(let n=1;n<=193;n++){let r=f(n);ok(r[1]%2n===1n&&r[0]>0n,"2-integral positive forcing");F.push(r);U.push(add(mul(R(16),U.at(-1)),r))}
 const lo=mul(U[192],R(1,pw(192))),hi=add(lo,mul(F[193],R(1,15n*pw(192))));
 const D=n=>sub(U[n+d],U[n]),E=n=>[sub(D(n),mul(R(C*pw(n)),hi)),sub(D(n),mul(R(C*pw(n)),lo))];
 function bound(n,s){return [mul(R(C*pw(n)),add(lo,s)),mul(R(C*pw(n)),add(hi,s))]}
 function certified(n,s){let a=bound(n,s),j=floor(a[0]);ok(j===floor(a[1]),"certified completed return floor");return j}
 function clock(n,r){const q=pw(4*r);let v=0n;for(let j=0;j<4*r;j++)v=mod(v+pw(j)*(rho(F[n+d-j],q)-rho(F[n-j],q)),q);return v}
 let words=0,residues=0,clockChecks=0,carryChecks=0,tailChecks=0,blankSeams=0,seedFixtures=0,seedWords=0,omissionRejections=0;
 const rows=[];
 function check(n,r,s,isSeed){
  const q=pw(4*r),raw=add(D(n),mul(R(C*pw(n)),s)),J=certified(n,s),J0=certified(n-4*r,s);
  const eps=floor(raw)-J;ok(eps===0n||eps===1n,"one-bit endpoint seam");
  let u=bound(n-4*r,s);
  const a0=floor(mul(R(q),sub(u[0],R(J0)))),a1=floor(mul(R(q),sub(u[1],R(J0))));
  ok(a0===a1&&a0===J-q*J0&&a0===mod(J,q),"direct previous completed word");words++;
  const K=clock(n,r);ok(K===rho(D(n),q)&&K===rho(raw,q),"source clock residue unchanged");clockChecks++;
  const z=rho(frac(raw),q);ok(mod(K-z-eps,q)===a0,"binary transported predecessor");residues++;
  // Verify the same integer residue via a direct future source recurrence.
  const prior=add(D(n-4*r),mul(R(C*pw(n-4*r)),s));let replay=prior;
  for(let j=n-4*r+1;j<=n;j++)replay=add(mul(R(16),replay),sub(F[j+d],F[j]));
  ok(eq(replay,raw),"exact block recurrence");
  ok(mod(rho(raw,q)-rho(prior,q)*q,q)===K,"clock carry");carryChecks++;
  if(eps){ok(mod(K-z,q)!==a0,"omitted seam mutation");omissionRejections++}
  if(isSeed){ok(eps===1n&&frac(raw)[0]===0n,"targeted seam");seedWords++}
  else if(eps)blankSeams++;
  return eps;
 }
 for(let n=4;n<=128;n+=4){const [a,b]=E(n);ok(a[0]>0n&&cmp(b,R(1))<0,"strict positive return completion error");tailChecks++;
  for(let r=1;r<=Math.min(4,n/4);r++)check(n,r,R(0),false);
 }
 for(const n of [16,32,64,96]){
  const J=rho(D(n),pw(n));let s=mul(sub(R(J),D(n)),R(1,C*pw(n)));s=frac(s);
  ok(s[1]%2n===1n&&eq(frac(add(D(n),mul(R(C*pw(n)),s))),R(0)),"rational seed integer return");seedFixtures++;
  for(let r=1;r<=4;r++)check(n,r,s,true);
  rows.push({cut:n,seedDenBits:s[1].toString(2).length,priorWords:4,seam:1});
 }
 return{sourceClocks:193,endpointTerms:192,words,residues,clockChecks,carryChecks,tailChecks,blankSeams,seedFixtures,seedWords,omissionRejections,rows}
}
console.log(JSON.stringify(sourceProbe(),null,2));
