// Run: node phase_height_probe.mjs
function check(){
 const a=x=>x<0n?-x:x;
 const g=(x,y)=>{x=a(x);y=a(y);while(y)[x,y]=[y,x%y];return x};
 const v=(x,p)=>{x=a(x);if(x===0n)throw Error("zero");let k=0;while(x%p===0n){x/=p;k++}return k};
 const word=w=>{let P=1n,Q=1n,D=0n,K=0,R=0;for(let [r,s] of w){let A=2n**BigInt(r+s),B=3n**BigInt(r);D=B*D+(B-2n**BigInt(r))*P;P*=A;Q*=B;K+=r+s;R+=r}let q=P-Q,p=D;if(q<0n){q=-q;p=-p}let d=g(p,q);p/=d;q/=d;return {p,q,H:a(p)>q?a(p):q,R,K,P,Q,D}};
 const diff=(x,y)=>x.p*y.q-y.p*x.q;
 let pair=0,roots=0,refills=0,examples=[];
 for(let r=1;r<=8;r++)for(let s=1;s<=6;s++)for(let t=1;t<=8;t++)for(let u=1;u<=6;u++){
  let c=word([[r,s]]),d=word([[t,u]]),e=word([[r,s],[t,u]]),d0=diff(c,d);if(!d0)continue;
  let A=v(d0,2n),B=v(d0,3n);
  let left=2n**BigInt(c.K+A)*3n**BigInt(B),right=2n**BigInt(A)*3n**BigInt(d.R+B);
  if(2n*e.H*c.H<left||2n*e.H*d.H<right)throw Error("triangle height");
  pair++;
 }
 const block=n=>{let r=v(n+1n,2n),q=(n+1n)/2n**BigInt(r),z=3n**BigInt(r)*q-1n,s=v(z,2n);return {r,s,y:z/2n**BigInt(s)}};
 for(let n=3n;n<32768n;n+=12n){let w=[],x=n;for(let j=1;j<=6;j++){
  let b=block(x);w.push([b.r,b.s]);x=b.y;let c=word(w),dx=c.q*n-c.p,dy=c.q*x-c.p;
  if(v(dx,2n)<c.K+1||v(dx,3n)!==0||v(dy,3n)!==c.R)throw Error("clock");
  if(c.H*(n+1n)<2n**BigInt(c.K+1)||c.H*(x+1n)<2n*3n**BigInt(c.R))throw Error("source height");
  roots++;
  let next=block(x),d=word([[next.r,next.s]]),delta=d.q*x-d.p;
  if(delta!==0n){let A=v(delta,2n),B=v(delta,3n);if(A<0||B<0||d.H*(x+1n)<2n**BigInt(A)*3n**BigInt(B))throw Error("seam price");refills++;}
 }}
 for(let h=1;h<=12;h++){let c=word(Array.from({length:h},()=>[2,1])),d=word([[5,1]]),e=word([...Array.from({length:h},()=>[2,1]),[5,1]]);examples.push([h,c.H.toString(),d.H.toString(),e.H.toString()]);}
 return {pair,roots,refills,examples};
}
console.log(JSON.stringify(check(),null,2));
