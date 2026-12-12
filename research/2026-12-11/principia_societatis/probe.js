/* Exact focused probe; node probe.js. No dependencies. */
const run = function run(){
  let checks=0; const assert=(x,msg)=>{if(!x)throw Error(msg);checks++};
  const mod=(a,m)=>(a%m+m)%m;
  const inv=(a,m)=>{let [r,s,u,v]=[mod(a,m),m,1n,0n];while(s){let q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}if(r!==1n)throw Error("not invertible");return mod(u,m)};
  const centered=(a,m)=>{let r=mod(a,m);return 2n*r>=m?r-m:r};
  const abs=x=>x<0n?-x:x;
  function walk(x,m){let w=[];for(let i=0;i<m;i++){let y=3n*x+1n,a=0;while(y%2n===0n){y/=2n;a++}w.push(a);x=y}return [w,x]}
  function coeff(w){let K=0,C=0n;for(let a of w){C=3n*C+2n**BigInt(K);K+=a}return [2n**BigInt(K),3n**BigInt(w.length),C]}
  function decode(w,xx,yy,bank){let [A,B,C]=coeff(w),D=A*yy-B*xx-C;let x,y;
    if(bank==="binary"){let e=centered(-D*inv(B,2n*A),2n*A);x=xx-e;let n=B*x+C;if(n%A!==0n)return null;y=n/A;}
    else {let e=mod(D*inv(A,B),B);if(e%2n)e+=B;e=centered(e,2n*B);y=yy-e;let n=A*y-C;if(n%B!==0n)return null;x=n/B;}
    if(x<1n||y<1n||x%2n!==1n||y%2n!==1n)return null;return [x,y]}
  const cube=[];
  for(let w of [[1,2],[2,1],[2,2],[1,3]])for(let t of [0,1]){
    let K=w.reduce((a,b)=>a+b,0),x=1n;
    for(;x<5n*2n**BigInt(K+1);x+=2n){if(Number(x%5n)===t&&String(walk(x,2)[0])===String(w))break}
    let [ww,y]=walk(x,2);assert(String(ww)===String(w)&&Number(x%5n)===t,"legal cube seed");cube.push([K,Number(y%3n),t,Number(x),Number(y),w])
  }
  const margins=(rows,i,j)=>{let c={};for(let r of rows){let k=`${r[i]},${r[j]}`;c[k]=(c[k]||0)+1}return JSON.stringify(Object.entries(c).sort())};
  let plus=cube.filter(r=>(r[0]+r[1]+r[2])%2===0),minus=cube.filter(r=>(r[0]+r[1]+r[2])%2===1);
  assert(plus.length===4&&minus.length===4,"balanced classes");for(let [i,j] of [[0,1],[0,2],[1,2]])assert(margins(plus,i,j)===margins(minus,i,j),"identical pair marginal");
  let repair=0,alias=0,anchor=0;
  for(let x=1n;x<1000n;x+=2n)for(let m=1;m<=6;m++){
    let [w,y]=walk(x,m),[A,B,C]=coeff(w);assert(A*y===B*x+C,"affine identity");
    for(let e of [-2n,-1n,0n,1n,2n]){
      let ex=2n*e*(A/8n),ey=2n*e*(B/8n);
      if(abs(ex)<A){let d=decode(w,x+ex,y+1000000n,"binary");assert(d&&d[0]===x&&d[1]===y,"binary one-bank repair");repair++}
      if(abs(ey)<B){let d=decode(w,x+1000000n,y+ey,"ternary");assert(d&&d[0]===x&&d[1]===y,"ternary one-bank repair");repair++}
    }
    let X=x+2n*A,Y=y+2n*B;assert(String(walk(X,m)[0])===String(w)&&walk(X,m)[1]===Y,"coherent translated alias");let d=decode(w,X,Y,"binary");assert(d&&d[0]===X&&d[1]===Y&&X!==x,"zero syndrome false source");alias++;
    for(let t=0n;t<5n;t++){let xx=x+2n*A*t,yy=y+2n*B*t;assert((xx-x)%5n===0n ? t===0n : t!==0n,"anchor splits translates");assert(A*yy===B*xx+C,"anchor cannot change actual dynamics");anchor++}
  }
  // Exact rational arithmetic for conditional collision functional.
  const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
  const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);let g=gcd(a,b);return [a/g,b/g]};
  const add=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
  const mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]);
  const sub=(x,y)=>add(x,[-y[0],y[1]]);
  const le=(x,y)=>x[0]*y[1]<=y[0]*x[1];
  const eq=(x,y)=>le(x,y)&&le(y,x);
  const E=(table,b)=>{let N=table.flat().reduce((s,v)=>s+v,0);let q=Q(0);for(let row of table){let M=row.reduce((s,v)=>s+v,0);if(M)for(let a of row)q=add(q,Q(BigInt(a)**2n,BigInt(M)*BigInt(N)))}return sub(mul(Q(b),q),Q(1))};
  let tape=[];
  for(let b of [2,3,4,16]){
    let count=new Map();for(let a=0;a<b;a++)for(let f=0;f<b;f++){let t=(2*b-a-f)%b;for(let w of [[a,f,t],[f,t,a],[t,a,f]]){let k=w.join(",");count.set(k,(count.get(k)||0)+1)}}
    assert(count.size===b*b&&[...count.values()].every(n=>n===3),"cyclic triple counts");
    let m1=Array.from({length:b},()=>Array(b).fill(0)),m2=Array.from({length:b*b},()=>Array(b).fill(0));
    for(let [k,n] of count){let [j,f,t]=k.split(",").map(Number);m1[f][j]+=n;m2[f*b+t][j]+=n}
    assert(eq(E(m1,b),Q(0))&&eq(E(m2,b),Q(b-1)),"pairwise zero triple maximal");
    for(let [i,j] of [[0,1],[0,2],[1,2]]){let p=new Map();for(let [k,n] of count){let w=k.split(",");let key=`${w[i]},${w[j]}`;p.set(key,(p.get(key)||0)+n)}assert(p.size===b*b&&[...p.values()].every(n=>n===3),"every pair uniform")}
    tape.push({b,triples:count.size,E1:"0",E2:String(b-1)});
  }
  let tables=0,edit=0,erase=0;
  for(let a=0;a<=4;a++)for(let b=0;b<=4;b++)for(let c=0;c<=4;c++)for(let d=0;d<=4;d++){
    let z=[a,b,c,d],N=z.reduce((s,v)=>s+v,0);if(!N)continue;let tab=v=>[v.slice(0,2),v.slice(2)];let ep=E(tab(z),2);assert(le(Q(0),ep)&&le(ep,Q(1)),"energy range");tables++;
    for(let i=0;i<4;i++)if(z[i]){let q=z.slice();q[i]--;if(N>1){let ea=E(tab(q),2);assert(le(ep,add(mul(Q(N-1,N),ea),Q(1,N))),"erasure convex bound");erase++}
      for(let j=0;j<4;j++)if(i!==j){let r=q.slice();r[j]++;let diff=sub(ep,E(tab(r),2));assert(le(diff,Q(4,N))&&le([-diff[0],diff[1]],Q(4,N)),"edit Lipschitz");edit++}}
  }
  // Exact numerator matrix for P and Q on the noncommon 2D plane.
  // P=diag(1,0), Q=(3,4)(3,4)^t/25; H=2I-P-Q.
  assert(16n+34n===50n&&16n*34n-12n**2n===16n*25n,"H trace determinant");
  assert(10n*40n===400n,"eigenvalues 2/5 and 8/5 in /25 units");
  return {checks,cube,repair,alias,anchor,tape,tables,edit,erase,projector_gap:"2/5"};
};
console.log(JSON.stringify(run(),null,2));
