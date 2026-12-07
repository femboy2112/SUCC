// Run: node anchor_probe.js. Exact rational source, hybrid, tack and quotient-carry replay.
function anchorProbe(){
 const ck=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ck(b!==0n,"denominator");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=a=>sub(a,R(floor(a))),fmt=a=>a.map(String).join("/");
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ck(r===1n,"inverse");return mod(x,m)}
 const res=(a,m)=>m===1n?0n:mod(a[0]*inv(a[1],m),m);
 function odd(n){while(n%2n===0n)n/=2n;return n}
 const P=[R(4),R(0),R(0),R(-2),R(-1),R(-1),R(0),R(0)],Q=[R(0),R(4),R(2),R(2),R(0),R(0),R(-1,2),R(0)],A=P.map((x,i)=>add(x,Q[i]));
 function pairAnchor(L1,L2,delta){let g=gcd(L1,L2),a=L1/g,b=L2/g,v=mul(R(g*a*b),delta);ck(v[1]===1n,"compatibility");return a===1n?R(0):R(mod(v[0]*inv(b,a),a),L1)}
 function anchor(states,denoms){let g=denoms[0],a=R(0);for(let j=1;j<states.length;j++){a=add(a,pairAnchor(g,denoms[j],sub(sub(states[0],states[j]),a)));g=gcd(g,denoms[j]);a=sub(a,R(floor(mul(R(g),a)),g))}return [a,g]}
 function factor(v,n){const d=new Map();for(let p=3n;p<=BigInt(8*n)&&v>1n;p+=2n){if(v%p)continue;let e=0,q=1n;while(v%p===0n){v/=p;q*=p;e++}d.set(p,{e,q})}ck(v===1n,"envelope factored");return d}
 const hy=[{q:3,b:5,m:4,sign:1,r:R(-1,239),E:R(0),atan:R(0),J:0,l:1n,last:0,H:1n},{q:5,b:9,m:7,sign:-1,r:R(4765,441284),E:R(0),atan:R(0),J:0,l:1n,last:0,H:1n}];
 const modes=[{name:"P,Q",depth:0,g:1n,a:R(0),k:0n,w:0n,prev:new Map(),checks:0,parts:0,mutAnchor:0,mutLow:0,firstAnchor:null,firstLow:null},{name:"P,Q,Machin3",depth:1,g:1n,a:R(0),k:0n,w:0n,prev:new Map(),checks:0,parts:0,mutAnchor:0,mutLow:0,firstAnchor:null,firstLow:null},{name:"P,Q,Machin3,Machin5",depth:2,g:1n,a:R(0),k:0n,w:0n,prev:new Map(),checks:0,parts:0,mutAnchor:0,mutLow:0,firstAnchor:null,firstLow:null}];
 let U=R(0),V=R(0),lp=1n,lq=1n,chartChecks=0,globalChecks=0;
 for(let n=1;n<=80;n++){
   let rp=R(0),rq=R(0);
   for(let j=1;j<=8;j++){const k=BigInt(8*(n-1)+j);rp=add(rp,mul(P[j-1],R(1,k)));rq=add(rq,mul(Q[j-1],R(1,k)));if(P[j-1][0])lp=lcm(lp,odd(k));if(Q[j-1][0])lq=lcm(lq,odd(k))}
   U=add(mul(R(16),U),rp);V=add(mul(R(16),V),rq);ck(lp%U[1]===0n&&lq%V[1]===0n,"genuine P,Q envelope");
   const states=[U,V],denoms=[lp,lq],n16=16n**BigInt(n);
   for(const h of hy){
     let x=R(0);for(let j=1;j<=8;j++){const k=8*(n-1)+j;if(k%h.q===0)x=add(x,mul(A[j-1],R(1,k)))}
     h.E=add(mul(R(16),h.E),x);
     let J=1;while(BigInt(h.b)**BigInt(2*J+1)<n16)J++;
     for(let k=h.J;k<J;k++){let e=BigInt(2*k+1);h.atan=add(h.atan,R((k%2?-1n:1n)*h.r[0]**e,e*h.r[1]**e))}h.J=J;
     const cut=Math.floor(8*n/h.q);for(let k=h.last+1;k<=cut;k++)if(k%2)h.l=lcm(h.l,BigInt(k));h.last=cut;
     const W=add(mul(R(h.m*h.q*h.sign,2),h.E),mul(R(n16,4),h.atan)),H=4n*h.l*h.r[1]**BigInt(2*J-1);
     ck(H%W[1]===0n&&H%h.H===0n,"genuine hybrid envelope");h.H=H;states.push(W);denoms.push(H);chartChecks++;
   }
   const fs=factor(lp,n);
   for(const m of modes){
     const [a,G]=anchor(states.slice(0,2+m.depth),denoms.slice(0,2+m.depth));ck(G%m.g===0n&&lp%G===0n&&a[0]>=0n&&a[0]*G<a[1],"nested canonical anchor");
     let beta=R(0),z=0n,inj=0n,newPrev=new Map(),sumPrim=R(0);
     for(const [p,{e,q}] of fs){
       let g=0,t=1n;while(G%(t*p)===0n){t*=p;g++}ck(g<=e,"common depth");
       const d=q/t,ap=res(mul(R(q),U),q),b=ap%d,c=ap/d;
       ck(b===res(mul(R(q),a),d),"exclusive low bits from tack alone");
       beta=add(beta,R(b,q));sumPrim=add(sumPrim,R(ap,q));z+=c*(G/t);
       const old=m.prev.get(p)||{q:1n,t:1n,b:0n,c:0n};
       ck(q%old.q===0n&&t%old.t===0n,"nested local depths");
       const j=res(mul(R(q),rp),q),lo=16n*(q/old.q)*old.b+j%d,high=j/d,h=high+lo/d;
       ck(b===mod(lo,d)&&c===mod(16n*(t/old.t)*old.c+h,t),"variable-depth quotient step");
       inj+=h*(G/t);
       if(c!==mod(16n*(t/old.t)*old.c+high,t)){m.mutLow++;if(!m.firstLow)m.firstLow={n,p:String(p),exclusiveDepth:e-g,carry:String(lo/d)}}
       newPrev.set(p,{q,t,b,c});m.parts++;
     }
     ck(eq(frac(sumPrim),frac(U)),"full primary phase");
     const w=floor(mul(R(G),beta));
     ck(eq(a,sub(beta,R(w,G))),"canonical tack normalization");
     const kr=mul(R(G),sub(frac(U),a));ck(kr[1]===1n&&kr[0]>=0n&&kr[0]<G,"selected cofactor");
     const k=mod(w+z,G);ck(k===kr[0],"anchor winding plus high mantissa");
     if(k!==mod(z,G)){m.mutAnchor++;if(!m.firstAnchor)m.firstAnchor={n,G:String(G),w:String(w),actual:String(k),without:String(mod(z,G))}}
     const j2=w-16n*(G/m.g)*m.w+inj,oldj=mul(R(G),sub(add(mul(R(16),m.a),rp),a));
     ck(oldj[1]===1n&&mod(j2,G)===mod(oldj[0],G),"reconstructed affine injection");
     ck(mod(16n*(G/m.g)*m.k+j2,G)===k,"full global cofactor step");
     m.g=G;m.a=a;m.k=k;m.w=w;m.prev=newPrev;m.checks++;globalChecks++;
   }
 }
 ck(modes.every(m=>m.mutAnchor&&m.mutLow),"actual mutation witnesses");
 return {lastClock:80,chartChecks,globalChecks,modes:modes.map(m=>({name:m.name,checks:m.checks,primaryQuotientSteps:m.parts,omittedAnchorRejected:m.mutAnchor,omittedLowCarryRejected:m.mutLow,firstAnchor:m.firstAnchor,firstLow:m.firstLow,lastGBits:m.g.toString(2).length}))}
}
console.log(JSON.stringify(anchorProbe(),null,2));
