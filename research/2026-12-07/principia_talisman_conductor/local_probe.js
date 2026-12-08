// Run: node local_probe.js
function localProbe(){
 const ck=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b,lc=a=>a.reduce(lcm,1n);
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ck(b!==0n,"den");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],fmt=a=>a.map(String).join("/");
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ck(r===1n,"unit");return mod(x,m)}
 function local(n){let t=BigInt(n),p=[2n*t-1n,4n*t-1n,8n*t-7n,8n*t-3n],q=[2n*t-1n,4n*t-3n,8n*t-5n,8n*t-1n];
 const P=[R(4,8n*t-7n),R(-2,8n*t-4n),R(-1,8n*t-3n),R(-1,8n*t-2n)].reduce(add,R(0));
 const Q=[R(4,8n*t-6n),R(2,8n*t-5n),R(2,8n*t-4n),R(-1,2n*(8n*t-1n))].reduce(add,R(0));
 return {p:lc(p),q:lc(q),P,Q,odd:2n*t-1n};
 }
 let localGCD=0,actualOutside3=0,localAnchors=0,rounding=0,negativeRejected=0,positiveSpacing=0,forms=0,maxJointBits=0;
 let P0=null;const examples=[];
 for(let n=1;n<=4096;n++){
  const t=BigInt(n),a=local(n),{P,Q}=a,g=gcd(a.p,a.q),L=lcm(a.p,a.q);
  ck(g===lcm(3n,a.odd),"local envelope gcd");localGCD++;
  ck(a.p%P[1]===0n&&a.q%Q[1]===0n,"actual local envelopes");
  let h=gcd(P[1],Q[1]),d=a.odd;while(h%3n===0n)h/=3n;while(d%3n===0n)d/=3n;
  ck(h===d,"actual common forcing outside 3");actualOutside3++;
  ck(eq(P,R(120n*t*t-89n*t+16n,(2n*t-1n)*(4n*t-1n)*(8n*t-7n)*(8n*t-3n)))&&eq(Q,add(add(R(2,4n*t-3n),R(2,8n*t-5n)),R(3n*t,(2n*t-1n)*(8n*t-1n)))),"independent factored forms");forms+=2;
  const delta=sub(P,Q),r=mul(R(L),delta),A=a.p/g,B=a.q/g;ck(r[1]===1n,"null integral");
  const anchor=R(mod(r[0]*inv(B,A),A),a.p);
  if(n===1){P0={P:fmt(P),Q:fmt(Q),g:String(g),anchor:fmt(anchor)};ck(!eq(P,anchor),"first exception")}
  else{
    ck(P[0]>0n&&P[0]*g<P[1]&&eq(anchor,P),"local source restored from null");localAnchors++;
    ck(sub(P,R(1,g))[0]<0n,"negative common correction rejected");negativeRejected++;
    ck(sub(add(P,R(1,g)),P)[0]===1n,"minimum positive spacing");positiveSpacing++;
  }
  for(const s of [-1n,1n]){
    // Exact nearest integer to r+s/3 via floor with a nonnegative translated numerator.
    const z=3n*r[0]+s,k=z>=0n?(2n*z+3n)/6n:-((2n*(-z)+3n)/6n);
    ck(k===r[0],"null rounding guard");rounding++;
  }
  ck(L<=(8n*t)**7n,"seven address height");maxJointBits=Math.max(maxJointBits,L.toString(2).length);
  if([2,3,7,31,1024,4096].includes(n))examples.push({n,common:String(g),actualCommon:String(gcd(P[1],Q[1])),P:fmt(P),Q:fmt(Q),jointBits:L.toString(2).length});
 }
 const end=1024,prime=new Uint8Array(8*end+1);let D=1n;
 for(let p=3;p<=8*end;p+=2)if(!prime[p]){for(let j=p*p;j<=8*end;j+=2*p)prime[j]=1;let a=p;while(a*p<=8*end)a*=p;D*=BigInt(a)}
 const X=[0n],Y=[0n],CO=[0n],AL=[0n],G=[1n],births=[];
 let lp=1n,lq=1n,x=0n,y=0n,oldk=0n,oldg=1n,olda=0n,states=0,cofactor=0,reset=0,transfer=0,fresh=0,mut=0,reduced=0,ffP=R(0),ffQ=R(0);
 const pow=(a,e,m)=>{let z=1n;while(e){if(e&1n)z=z*a%m;a=a*a%m;e>>=1n}return z%m};
 function at(u,L,p){ck(L%p===0n&&L%(p*p)!==0n,"single prime");const z=u*L/D;ck(z*D===u*L,"phase lattice");return mod(z*inv(L/p,p),p)}
 for(let n=1;n<=end;n++){
  const a=local(n),f=a.P[0]*(D/a.P[1]),h=a.Q[0]*(D/a.Q[1]);lp=lcm(lp,a.p);lq=lcm(lq,a.q);
  const oldx=x,oldy=y,olp=n===1?1n:lcm(1n,0n+1n); // old envelopes retained below separately
  x=mod(16n*x+f,D);y=mod(16n*y+h,D);X.push(x);Y.push(y);
  const g=gcd(lp,lq),A=lp/g,B=lq/g,L=lcm(lp,lq),r=(x-y)*L/D;ck(r*D===(x-y)*L,"actual chart difference");
  const an=mod(r*inv(B,A),A)*(D/lp),k=(x-an)*g/D;
  ck(an>=0n&&an*g<D&&k>=0n&&k<g&&(x-an)*g===k*D,"state CRT reconstruction");states++;
  const c=(16n*olda+f-an)*g/D;
  ck(c*D===(16n*olda+f-an)*g&&mod(16n*(g/oldg)*oldk+c,g)===k,"selected cofactor injection");cofactor++;
  AL.push(an);CO.push(k*(D/g));G.push(g);
  if(n<=64){ffP=add(mul(R(16),ffP),a.P);ffQ=add(mul(R(16),ffQ),a.Q);ck(mod(ffP[0]*(D/ffP[1]),D)===x&&mod(ffQ[0]*(D/ffQ[1]),D)===y,"full reduced rational history");reduced+=2}
  for(const z of [4*n-3,4*n-1])if(z>3&&!prime[z]){
   const p=BigInt(z);ck(g%p===0n&&oldg%p!==0n&&gcd(a.p,a.q)%p!==0n,"fresh common birth and local exclusion");fresh++;
   if(z>5){
     const t=Math.ceil(z/8),ww=z%8===1?R(4):z%8===5?R(-1):z%8===3?R(2):R(-1,2);
     const expectedOld=mod(ww[0]*inv(ww[1],p)*pow(16n,BigInt(n-t),p),p);
     const isP=z%4===3;
     ck(isP?(a.p%p===0n&&a.q%p!==0n):(a.p%p!==0n&&a.q%p===0n),"new lane vs transfer");
     ck(isP?(at(x,lp,p)===mod(-inv(2n,p),p)&&at(y,lq,p)===expectedOld):(at(x,lp,p)===expectedOld&&at(y,lq,p)===2n),"actual birth residues");transfer++;
   }
   ck(c=== (16n*olda+f-an)*g/D&&mod(k,p)===mod(c,p),"fresh common integer reset");reset++;
   const rp=add(a.P,R(1,p)),rq=add(a.Q,R(1,p));ck(a.p%rp[1]!==0n||a.q%rq[1]!==0n,"instantaneous mutation inadmissible");mut++;
   births.push({n,p:z,type:z%4===3?"P-fresh":"Q-fresh",cofactorMod:String(mod(k,p))});
  }
  olda=an;oldg=g;oldk=k;
 }
 return {localGCD,actualOutside3,localAnchors,rounding,negativeRejected,positiveSpacing,forms,maxJointBits,P0,examples,states,cofactor,reset,transfer,fresh,mut,reduced,births:births.slice(0,12),birthCount:births.length};
}
console.log(JSON.stringify(localProbe(),null,2));
