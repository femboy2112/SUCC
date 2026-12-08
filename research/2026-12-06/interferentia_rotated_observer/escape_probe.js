// Run: node escape_probe.js. Exact moving-bank CRT/Newton rival.
function escapeProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ok(b>0n,"den");const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const ar=a=>R(abs(a[0]),a[1]),floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),ceil=([a,b])=>-floor(R(-a,b)),frac=a=>sub(a,R(floor(a)));
 const pw=n=>16n**BigInt(n);
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"inverse");return mod(x,m)}
 function vi(x,p){x=abs(x);if(!x)return Infinity;let a=0;while(x%p===0n){x/=p;a++}return a}
 const vp=(x,p)=>vi(x[0],p)-vi(x[1],p),odd=x=>{while(x%2n===0n)x/=2n;return x};
 function prime(n){if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true}
 const P=[R(4),R(0),R(0),R(-2),R(-1),R(-1),R(0),R(0)],Q=[R(0),R(4),R(2),R(2),R(0),R(0),R(-1,2),R(0)];
 const force=(w,n)=>w.reduce((s,a,i)=>add(s,mul(a,R(1,8*(n-1)+i+1))),R(0));
 function primary(x,p){const e=Math.max(0,-vp(x,p));if(!e)return R(0);const q=p**BigInt(e),z=mul(R(q),x);return R(mod(z[0]*inv(z[1],q),q),q)}
 function bin(n,j){let z=1n;for(let i=1;i<=j;i++)z=z*BigInt(n-i+1)/BigInt(i);return z}
 const T=448,depth=64,N=48,end=144,scale=pw(T+4);
 let lo=0n;for(let n=1;n<=T;n++){const r=force(P,n);lo+=floor(mul(R(pw(T+4-n)),r))}
 const hi=lo+BigInt(T)+ceil(mul(R(pw(4),15),force(P,T+1)));
 const xlo=R(lo,scale),xhi=R(hi,scale),prefix=floor(mul(R(pw(depth)),xlo));
 ok(prefix===floor(mul(R(pw(depth)),xhi)),"certified original prefix");
 const U=[R(0)],V=[R(0)],F=[R(0)],H=[R(0)],G=[1n],LP=[1n],LQ=[1n],alpha=[R(0)];
 let lp=1n,lq=1n;
 for(let n=1;n<=end;n++){
   const p=force(P,n),q=force(Q,n);F.push(p);H.push(q);U.push(add(mul(R(16),U[n-1]),p));V.push(add(mul(R(16),V[n-1]),q));
   for(let j=0;j<8;j++){const a=BigInt(8*(n-1)+j+1);if(P[j][0])lp=lcm(lp,odd(a));if(Q[j][0])lq=lcm(lq,odd(a))}
   LP.push(lp);LQ.push(lq);const g=gcd(lp,lq);G.push(g);ok(g%G[n-1]===0n&&lp%U[n][1]===0n&&lq%V[n][1]===0n,"actual envelopes");
   let A=lp/g,B=lq/g,delta=mul(R(lp*B),sub(U[n],V[n]));ok(delta[1]===1n,"actual chart difference");
   const a=A===1n?R(0):R(mod(delta[0]*inv(B,A),A),lp);
   ok(eq(a,mul(frac(mul(R(g),U[n])),R(1,g))),"independent tack");alpha.push(a);
 }
 function suffix(kind,len){if(kind==="normal"){let s="";for(let k=1;s.length<len;k++)s+=k.toString(16);return s.slice(0,len)}return Array.from({length:len},(_,i)=>Number.isInteger(Math.sqrt(i+1))?"1":"0").join("")}
 let local=0,pair=0,env=0,anchorChecks=0,interval=0,forces=0,binary=0,nontrivial=0;const rows=[];
 for(const kind of ["normal","sparse_nonnormal"]){
   const digits=suffix(kind,512),y=prefix*pw(digits.length)+BigInt("0x"+digits),den=pw(depth+digits.length);
   const ds=[sub(R(y,den),xhi),sub(R(y+1n,den),xlo)],mid=mul(add(ds[0],ds[1]),R(1,2));
   const beta=[R(0)],Z=[R(0)],Up=[R(0)],Vp=[R(0)];let localRows=[];
   for(let n=1;n<=end;n++){
     const ps=[];for(let p=3;p*p<=n;p+=2)if(prime(p))ps.push(BigInt(p));
     const L=1+Math.floor(Math.log2(n)),K=4+Math.floor(Math.log2(n)),A=2n**BigInt(K),g=G[n];
     let z=R(0),step=R(0),past=R(0);
     if(n>N){
       for(let j=1;j<n;j++)past=add(past,mul(beta[j],R(bin(n,j))));
       const b=mul(R(g),past);ok(b[1]===1n,"Newton history denominator");
       let M=1n;for(const p of ps)M*=p**BigInt(vi(g,p)+L);
       const a0=M*mod(b[0]*inv(M,A),A),spacing=A*M;step=R(spacing,g);
       const goal=sub(mul(R(pw(n)*g),mid),R(a0)),units=mul(goal,R(1,spacing)),a=a0+spacing*floor(add(units,R(1,2)));
       z=R(a,g);const bnew=sub(z,past);
       ok(vp(bnew,2n)>=K,"Newton binary congruence");binary++;
       for(const d of ds)ok(cmp(ar(sub(z,mul(R(pw(n)),d))),step)<0,"whole endpoint interval");
       interval+=2;
       if(z[0])nontrivial++;
       beta.push(bnew);
       if([49,81,121,144].includes(n))localRows.push({n,protected:ps.map(String),precision:L,conductorBits:g.toString(2).length,stepLog2Upper:step[0].toString(2).length-step[1].toString(2).length+1});
     }else beta.push(R(0));
     Z.push(z);
     const dr=sub(z,mul(R(16),Z[n-1])),p=add(F[n],dr),q=add(H[n],dr);
     ok(cmp(p,R(0))>0&&cmp(q,R(0))>0,"positive perturbation");forces+=2;
     const u=add(U[n],z),v=add(V[n],z);
     Up.push(u);Vp.push(v);ok(eq(u,add(mul(R(16),Up[n-1]),p))&&eq(v,add(mul(R(16),Vp[n-1]),q)),"actual shifted recurrence");
     ok(LP[n]%u[1]===0n&&LQ[n]%v[1]===0n&&g%z[1]===0n,"original envelope retained");env+=3;
     ok(eq(sub(u,v),sub(U[n],V[n]))&&eq(mul(frac(mul(R(g),u)),R(1,g)),alpha[n]),"same tack");anchorChecks++;
     ok(vp(z,2n)>=4,"fixed binary precision");
     for(const p of ps){ok(vp(z,p)>=L&&eq(primary(u,p),primary(U[n],p))&&eq(primary(v,p),primary(V[n],p)),"protected local primary parts");local+=2}
     for(let m=0;m<n;m++){const v2=vi(BigInt(n-m),2n);ok(vp(sub(Z[n],Z[m]),2n)>=v2+4&&vp(sub(Up[n],Up[m]),2n)===v2,"preserved binary isometry");pair++}
   }
   rows.push({kind,localRows});
 }
 return{T,depth,prefix:prefix.toString(16),matched:N,end,local,pair,env,anchorChecks,interval,forces,binary,nontrivial,rows}
}
console.log(JSON.stringify(escapeProbe(),null,2));
