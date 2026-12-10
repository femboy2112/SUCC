// Exact literal history aperture probe; run node history_probe.js.
console.log(JSON.stringify((function probe(){
 const b=16n,mod=(x,m)=>(x%m+m)%m,check=(v,s)=>{if(!v)throw Error(s)};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}check(r===1n,"unit");return mod(x,m)}
 function gmod(n,M){let a=15n*(120n*n*n-89n*n+16n),d=(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n);return mod(a*inv(d,M),M)}
 function fmod(n,d,M){let v=0n;for(let r=d-1;r>=0;r--)v=mod(b*v+gmod(n-BigInt(r),M),M);return v}
 function root(d,k){let x=0n,M=1n;for(let j=1;j<=k;j++){let N=M*b,vs=[];for(let a=0n;a<b;a++){let y=x+M*a;if(fmod(y,d,N)===0n)vs.push(y)}check(vs.length===1,"unique lifting");x=vs[0];M=N}return x}
 function vp2(x){if(x===0n)return Infinity;let v=0;while(x%2n===0n){x/=2n;v++}return v}
 let counts={formulaChecks:0,isometryChecks:0,rootChecks:0,finiteRootEnumeration:0,sourceSteps:0,cosetMembershipChecks:0,lateCollisionChecks:0,entropySandwichChecks:0,aliasChecks:0,aliasAdmissionChecks:0};
 for(const k of [1,2,3]){let M=b**BigInt(k);for(let d=1;d<=k+2;d++){let r=root(d,k);let z=0;for(let n=0n;n<M;n++){let x=fmod(n,d,M);if(x===0n){check(n===r,"root enumeration");z++}counts.finiteRootEnumeration++}check(z===1,"root count");counts.rootChecks++}}
 for(const M of [16n,256n,4096n])for(let i=-17n;i<=17n;i++)for(let j=-17n;j<i;j++){let a=gmod(i,M),c=gmod(j,M);check(Math.min(vp2(a-c),vp2(M))===Math.min(vp2(i-j),vp2(M)),"g isometry");for(let d of [1,2,5])check(Math.min(vp2(fmod(i,d,M)-fmod(j,d,M)),vp2(M))===Math.min(vp2(i-j),vp2(M)),"lag isometry");counts.isometryChecks+=4}
 const Bs=[64,256,1024,4096],rows=[{a:0n,D:1n}],terms=[[1n,60n],[4n,-30n],[5n,-15n],[6n,-15n]];let a=0n,D=1n;
 for(let n=1;n<=2*Bs.at(-1)+1;n++){
  const x=BigInt(n);let d=1n;for(const [j] of terms)d=lcm(d,8n*x-8n+j);let c=0n;for(const [j,w] of terms)c+=w*(d/(8n*x-8n+j));let v=gcd(c,d);c/=v;d/=v;
  const f=15n*(120n*x*x-89n*x+16n),dd=(2n*x-1n)*(4n*x-1n)*(8n*x-7n)*(8n*x-3n);check(c*dd===f*d&&d%2n===1n,"source formula");counts.formulaChecks++;
  const dn=lcm(D,d);a=b*a*(dn/D)+c*(dn/d);D=dn;rows.push({a,D});counts.sourceSteps++;
 }
 const h2=p=>p<=0||p>=1?0:-p*Math.log2(p)-(1-p)*Math.log2(1-p),S=r=>h2((1+Math.min(1,r))/2);
 const ceil=(a,d)=>a>=0n?(a+d-1n)/d:a/d;
 const out=[];
 for(const B of Bs){
  const N=2*B+1,terminal=rows[N],K=b**BigInt(N)*terminal.D;
  let k=1;while(b**BigInt(k)<BigInt(B))k++;const M=b**BigInt(k),rs=Array.from({length:k},(_,i)=>root(i+1,k));
  const pts=[],angles=[];
  for(let n=B+1;n<=2*B;n++){const x=rows[n],X=mod(x.a*(terminal.D/x.D)*b**BigInt(N-n),K);pts.push(X);angles.push(2*Math.PI*Number((mod(x.a,x.D)<<52n)/x.D)/2**52)}
  const tests=[];
  for(const j of [0,Math.floor(B/2),B,Math.floor(5*B/4),Math.floor(3*B/2),2*B-k,2*B]){
   const L=K/(b**BigInt(j)*rows[j].D),groups=new Map();let early=Math.max(0,Math.min(B,j-B)),bad=0,lateCollisions=0,earlyExtras=0;
   for(let i=0;i<B;i++){const n=B+1+i,r=pts[i]%L,key=r.toString();const prev=groups.get(key);if(n>j){const flag=n-j<k||rs.includes(BigInt(n)%M);if(flag)bad++;if(prev){check(flag,"unflagged late collision");lateCollisions++;counts.lateCollisionChecks++;if(r===0n&&early>0)earlyExtras++;}}
     if(n<=j)check(r===0n,"native early points");counts.cosetMembershipChecks++;
     if(prev)prev.push(i);else groups.set(key,[i]);
   }
   const bound=k-1+k*Math.ceil(B/Number(M));check(bad<=bound&&lateCollisions<=bad,"exception budget");
   let nonSingleton=0;for(const inds of groups.values())if(inds.length>1)nonSingleton+=inds.length;
   const E=(()=>{let sum=0;for(const inds of groups.values()){let re=0,im=0;for(const i of inds){re+=Math.cos(angles[i]);im+=Math.sin(angles[i])}sum+=inds.length/B*S(Math.hypot(re,im)/inds.length)}return sum})();
   let re=0,im=0;for(let i=0;i<early;i++){re+=Math.cos(angles[i]);im+=Math.sin(angles[i])}
   const base=early?early/B*S(Math.hypot(re,im)/early):0;
   const err=2*bad/B+(bad/B<=.5?h2(bad/B):1);
   check(E+1e-10>=base&&E<=base+err+1e-10,"entropy sandwich");counts.entropySandwichChecks++;
   if(!early)check(nonSingleton<=2*bad,"non singleton count");
   tests.push({j,early,bad,lateCollisions,earlyExtras,cosets:groups.size,nonSingleton,accessBits:E,earlyContributionBits:base,upperErrorBits:err});
  }
  // Same-screen old alias: an all-zero word in the zero seed-prefix, using the actual old conductor.
  const g=gcd(terminal.a,terminal.D),num=terminal.a/g,q=terminal.D/g;
  let E=q;for(let p of [3n,5n])while(E%p===0n)E/=p;
  const Q=q/E,E0=gcd(E,rows[B].D),P=b**BigInt(B),KN=b**BigInt(N);
  const J=ceil(4n*num-q,4n*q*P),lo=4n*q*J*P+q-4n*num,hi=lo+2n*q,den=4n*q*KN;
  check(lo>=0n&&hi*P<=den,"alias prefix");
  let u=ceil(lo*E0,den),end=ceil(hi*E0,den);
  while(u<end&&gcd(num+(q/E0)*KN*u,q)!==1n)u++;
  const aliasFound=u<end;
  let aliasTau=null;
  if(aliasFound){const z=num+(q/E0)*KN*u,frac=mod(z,q);check(gcd(z,q)===1n&&mod(z-num,Q)===0n&&mod(z-num,KN)===0n&&mod(z/q,P)===0n&&4n*frac>=q&&4n*frac<3n*q,"alias screen");counts.aliasChecks++;
   const ord=E0/gcd(u,E0);aliasTau=0;while(rows[aliasTau].D%ord!==0n)aliasTau++;
   for(let n=0;n<=2*B;n++){check((rows[n].D%ord!==0n)===(n<aliasTau),"native admission");counts.aliasAdmissionChecks++}
  }
  out.push({B,k,roots:rs.map(String),tests,aliasFound,aliasTau});
 }
 return {counts,rows:out,notes:"Exact BigInt arithmetic for source, roots, coset partition, and collision/admission counts; entropy evaluations are floating diagnostics of declared coherent history states. No physical preparation or selected normality proof."}
})(),null,2));
