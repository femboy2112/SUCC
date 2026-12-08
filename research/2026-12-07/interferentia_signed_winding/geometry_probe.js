// Run: node geometry_probe.js. Exact Cayley composition and source-certified tape carries.
function geometryProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=a=>a<0n?-a:a;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ok(b!==0n,"den");const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),mod=(a,m)=>((a%m)+m)%m;
 const pw=n=>16n**BigInt(n),C=(a,b)=>[R(b*b-a*a,b*b+a*a),R(2n*a*b,b*b+a*a)],cmul=(z,w)=>[sub(mul(z[0],w[0]),mul(z[1],w[1])),add(mul(z[0],w[1]),mul(z[1],w[0]))];
 const ps=[[0n,1n],[1n,1n],[-1n,1n],[1n,0n],[1n,2n],[-2n,3n],[5n,7n]];
 let group=0,norm=0,seam=0,orientation=0;
 for(const [a,b] of ps){const z=C(a,b);ok(eq(add(mul(z[0],z[0]),mul(z[1],z[1])),R(1)),"unit Cayley");norm++;
  for(const [c,d] of ps){const x=a*d+b*c,y=b*d-a*c,v=C(x,y),w=cmul(z,C(c,d));ok(eq(v[0],w[0])&&eq(v[1],w[1]),"projective group");group++;if(y===0n)seam++}
 }
 for(let j=0n;j<64n;j++){const z=C(j,64n),w=C(j+1n,64n),v=cmul([z[0],R(-z[1][0],z[1][1])],w);ok(v[1][0]>0n,"quarter turn orientation");orientation++}
 let w=C(1n,1n),wind=0n,power=1n;const windings=[];
 for(let n=0;n<=32;n++){
  ok(eq(w[0],R(n?1:0))&&eq(w[1],R(n?0:1)),"selected torsion projection");
  ok(4n*wind+BigInt(n?0:1)===power,"retained quarter count");windings.push({n,winding:String(wind),quarterRemainder:n?0:1});
  for(let j=0;j<4;j++)w=cmul(w,w);
  power*=16n;wind=power/4n;
 }
 const P=[4n,0n,0n,-2n,-1n,-1n,0n],Z=[8n,-8n,-4n,-8n,-2n,-2n,1n],T=160,U=[R(0)],V=[R(0)];
 const r=(p,n)=>p.reduce((a,w,i)=>w?add(a,R(w,8*(n-1)+i+1)):a,R(0));
 for(let n=1;n<=T+1;n++){U.push(add(mul(R(16),U.at(-1)),r(P,n)));V.push(add(mul(R(16),V.at(-1)),r(Z,n)))}
 const low=mul(U[T],R(1,pw(T))),high=add(low,mul(r(P,T+1),R(1,15n*pw(T))));
 const J=[];
 let certified=0,carryChecks=0,mut=0,returnChecks=0,returnMut=0,borrow=0,ledger=[];
 for(let n=0;n<=128;n++){let a=floor(mul(R(pw(n)),low)),b=floor(mul(R(pw(n)),high));ok(a===b,"certified prefix");J.push(a);certified++}
 for(const mu of [R(0),R(1),R(-1),R(3,2),R(17),R(-17)]){
  let M=[],s=[],changed=0,min=0n,max=0n;
  for(let n=0;n<=128;n++){M[n]=floor(add(U[n],mul(mu,V[n])));s[n]=J[n]-M[n];if(s[n]<min)min=s[n];if(s[n]>max)max=s[n];
   if(n){const d=J[n]-16n*J[n-1],c=M[n]-16n*M[n-1];ok(d>=0n&&d<16n&&d===c+s[n]-16n*s[n-1],"corrected carry");carryChecks++;if(c!==d){mut++;changed++}}
  }
  ledger.push({mu:mu.map(String),changed,min:String(min),max:String(max)})
 }
 for(let n=1;n<=96;n++)for(const k of [1,4,8]){const N=n+k,d=16,q=pw(k),mult=pw(N+d)-pw(N);
  let a=floor(mul(R(mult),low)),b=floor(mul(R(mult),high));ok(a===b,"certified return word");
  const D=J[N+d]-J[N],eps=D-a;ok(eps===0n||eps===1n,"return borrow");returnChecks++;if(eps===1n){borrow++;if(mod(D,q)!==mod(a,q))returnMut++}
 }
 ok(mut>0&&returnMut>0&&seam>0,"negative controls");
 return{group,norm,seam,orientation,windings:windings.filter(x=>[0,1,2,8,32].includes(x.n)),certified,carryChecks,mut,returnChecks,borrow,returnMut,ledger}
}
console.log(JSON.stringify(geometryProbe(),null,2));
