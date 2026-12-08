// Run: node mirror_probe.js
function mirrorProbe(){
const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ok(b>0n,"den");const g=gcd(a,b);return[a/g,b/g]}
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=a=>sub(a,R(floor(a)));
function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"inverse");return mod(x,m)}
const res=(a,m)=>m===1n?0n:mod(a[0]*inv(a[1],m),m);
const W=[4n,0n,0n,-2n,-1n,-1n,0n,0n],B=16n;
function r(n){let z=R(0);for(let j=0;j<8;j++)if(W[j])z=add(z,R(W[j],8n*BigInt(n-1)+BigInt(j+1)));return z}
let gridVisits=0,grids=0,inverse=0,ordinary=0,omitted=0,actual=0,character=0,mirror=0;
for(const n of [1,2,17,64])for(const L of [1,2,3])for(const K of [0,1]){
 const f=r(n),D=B**BigInt(L),Z=B**BigInt(K),D1=D/B,Z1=B*Z,seen=new Set();
 const q=f[1],den=D1*q;
 const fmod=res(f,Z1);
 // For real grid x=a/D, x' is a point on the translated grid f + j/D1.
 for(let a=0n;a<D;a++){
  const y=a*q+f[0]*D1,c=y/den,x=mod(y,den),j=a%D1;
  ok(x===mod(j*q+f[0]*D1,den),"translated grid");
  if(c!==a/D1)ordinary++;
  for(let z=0n;z<Z;z++){
    const z1=mod(B*z+fmod-c,Z1),key=String(j)+"/"+String(z1);
    ok(!seen.has(key),"bijective resolution transfer");seen.add(key);gridVisits++;
    const rr=mod(fmod-z1,B);
    const v=sub(f,R(x,den));
    // c is the unique integer in [f-x', f-x'+b) with residue r-z' mod b.
    const lo=-floor(mul(R(-1),v)),ci=lo+mod(rr-lo,B);
    ok(ci===c&&mod((z1-fmod+c)/B,Z)===z,"inverse");
    ok(eq(mul(add(sub(R(x,den),f),R(ci)),R(1,B)),R(a,D)),"real inverse");
    if(c%B!==0n&&mod(fmod-z1,B)!==0n)omitted++;
    inverse++;
  }
 }
 ok(BigInt(seen.size)===D1*Z1,"complete grid");grids++;
}
const U=[R(0)],cs=[0n];let z=R(0),x=R(0);
for(let n=1;n<=112;n++){
 const f=r(n);U.push(add(mul(R(B),U.at(-1)),f));
 const c=floor(add(mul(R(B),x),f)),nx=frac(add(mul(R(B),x),f)),nz=sub(add(mul(R(B),z),f),R(c));cs.push(c);
 ok(eq(nx,frac(U[n]))&&eq(nz,nx)&&nz[1]%2n===1n,"actual diagonal rational");
 const v=sub(f,nx),lo=-floor(mul(R(-1),v)),ci=lo+mod(res(sub(f,nz),B)-lo,B);
 ok(ci===c&&eq(mul(add(sub(nz,f),R(ci)),R(1,B)),z),"actual inverse");
 actual++;x=nx;z=nz;
}
function chi(a,x,z){const v=mul(a,z);let p=1n;while(v[1]%(2n*p)===0n)p*=2n;const ppart=p===1n?R(0):R(res(mul(R(p),v),p),p);return frac(sub(mul(a,x),ppart))}
for(const n of [1,2,17,64,96])for(const ell of [1,2,3,4])for(const h of [-3,1,7]){
 const a=R(h,B**BigInt(ell)),v=frac(U[n+ell]);let rhs=chi(R(h),frac(U[n]),frac(U[n]));
 for(let j=1;j<=ell;j++){const f=r(n+j);rhs=frac(add(rhs,chi(R(h,B**BigInt(j)),f,f)))}
 ok(eq(chi(a,v,v),rhs),"exact character pullback");character++;
}
for(const n of [1,2,17,64,96])for(const kind of ["state","return"]){
 const v=kind==="state"?frac(U[n]):frac(sub(U[n+16],U[n]));const D=v[1];let a=v[0],back=a,fw=a;
 let past=0n,future=0n;
 for(let j=1;j<=8;j++){
   let prev=mod(back*inv(B,D),D),c=(B*prev-back)/D;ok(c>=0n&&c<B,"backward digit");
   past+=c*B**BigInt(j-1);back=prev;
   future=B*future+(B*fw/D);fw=B*fw%D;
   ok(res(v,B**BigInt(j))===mod(-past,B**BigInt(j)),"2-adic reflected past");
   ok(floor(mul(R(B**BigInt(j)),v))===future,"real forward digits");mirror++;
 }
}
return{grids,gridVisits,inverse,ordinaryDigitMutations:ordinary,omittedCarryWitnesses:omitted,actual,character,mirror}
}
console.log(JSON.stringify(mirrorProbe(),null,2));
