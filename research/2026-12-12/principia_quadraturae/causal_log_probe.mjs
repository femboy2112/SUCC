// Exact rational Cayley, native logarithmic ratio and transfer-kernel regression.
function probe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 function f(a,b=1n){if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]}
 const add=(u,v)=>f(u[0]*v[1]+v[0]*u[1],u[1]*v[1]),sub=(u,v)=>add(u,[-v[0],v[1]]),mul=(u,v)=>f(u[0]*v[0],u[1]*v[1]),div=(u,v)=>f(u[0]*v[1],u[1]*v[0]);
 const eq=(u,v)=>u[0]===v[0]&&u[1]===v[1];
 const le=(u,v)=>u[0]*v[1]<=v[0]*u[1];
 const one=f(1n),t=([a,b])=>f(a-b,a+b);
 const complexMul=([a,b],[c,d])=>[sub(mul(a,c),mul(b,d)),add(mul(a,d),mul(b,c))];
 function cay(u){let v=mul(u,u);return [div(sub(one,v),add(one,v)),div(mul(f(2n),u),add(one,v))]}
 function boost(u){return div(add(one,u),sub(one,u))}
 let cayley=0,composition=0,native=0,orbit=0,blocks=0,mass=0,ray=0,transfer=0,mean=0;
 for(let a=1n;a<=20n;a++)for(let b=1n;b<=20n;b++){
  let x=f(a,b),u=t(x),[c,s]=cay(u);
  ck(eq(boost(u),x)&&eq(t(f(b,a)),[-u[0],u[1]]),"reflection boost");
  ck(eq(c,f(2n*a*b,a*a+b*b))&&eq(s,f(a*a-b*b,a*a+b*b))&&eq(add(mul(c,c),mul(s,s)),one),"orthogonal rotation");
  for(let y of [f(2n),f(3n,2n),f(1n,3n)]){
   let v=t(y),uv=mul(u,v);
   ck(eq(t(mul(x,y)),div(add(u,v),add(one,uv))),"hyperbolic composition");
   const [cc,ss]=complexMul(cay(u),cay(v)),w=div(add(u,v),sub(one,uv));
   const [c1,s1]=cay(w);ck(eq(cc,c1)&&eq(ss,s1),"elliptic composition");composition++;
  }
  cayley++;
 }
 let b=one,R=[one,f(0n)];
 for(let n=1n;n<=100n;n++){
  let u=f(1n,2n*n+1n);
  b=mul(b,boost(u));R=complexMul(R,cay(u));
  ck(eq(b,f(n+1n))&&eq(add(mul(R[0],R[0]),mul(R[1],R[1])),one),"native ratio products");native++;
 }
 const T=n=>n%2n?(3n*n+1n)/2n:n/2n;
 for(let n=1n;n<=1024n;n++){
  let x=n,X=1n,G=1n,B=0n,product=one;
  for(let j=0;j<12;j++){
   let e=x%2n,y=T(x);product=mul(product,e?f(3n*x+1n,3n*x):one);
   B=(e?3n:1n)*B+e*X;X*=2n;G*=e?3n:1n;
   ck(X*y===G*n+B&&eq(product,f(X*y,G*n)),"multiplicative correction");orbit++;x=y;
  }
 }
 for(let m=1;m<=10;m++){
   let X=1n<<BigInt(m),hist=new Map();
   for(let r=0n;r<X;r++){
    let x=r,G=1n,B=0n,P=1n,s=0;
    for(let j=0;j<m;j++){let e=x%2n;B=(e?3n:1n)*B+e*P;G*=e?3n:1n;P*=2n;s+=Number(e);x=T(x)}
    let z=x;ck(0n<=z&&z<G&&X*z===G*r+B,"range");blocks++;
    const key=s+":"+z,h=hist.get(key)||0;hist.set(key,h+1);
    for(let k of [1n,3n,17n]){
     let n=r+X*k,y=z+G*k,y1=y+G;
     let A=f(B,G);
     // exponentiated logarithmic block mass, using actual integer endpoints.
     let source=f(n+X,n),end=f(y1,y);
     let defect=div(source,end);
     let ratio=div(mul(add(f(n),A),f(n+X)),mul(f(n),add(f(n+X),A)));
     ck(eq(defect,ratio)&&le(one,defect),"positive mass defect");mass++;
     const H=5n,n1=n+H*X,yend=y+H*G;
     ck(eq(div(f(n1,n),f(yend,y)),div(div(add(f(n),A),f(n)),div(add(f(n1),A),f(n1)))),"telescoping ray mass");ray++;
    }
   }
   // independent transfer recurrence evaluated on complete ternary aperture.
   let mod=3**m,weights=Array(mod).fill(0n);
   for(let [key,count] of hist){let [s,z]=key.split(":").map(Number),G=3**s;
    for(let y=z;y<mod;y+=G)weights[y]+=BigInt(G*count);
   }
   // W_m(y) * 2^m, built by inverse branch recurrence.
   let v=[1n];
   for(let j=1;j<=m;j++){
    const p=3**(j-1),arr=[];
    for(let y=0;y<3*p;y++)arr.push(v[(2*y)%p]+(y%3===2?3n*v[((2*y-1)/3)%p]:0n));
    v=arr;
   }
   ck(v.reduce((a,b)=>a+b,0n)===BigInt(mod)*X,"mean one");mean++;
   for(let y=0;y<mod;y++){ck(v[y]===weights[y],"transfer weights");transfer++}
   for(let [key,count] of hist){
    let [s,z]=key.split(":").map(Number);
    ck(count<=2**(m-s),"carry cap");
   }
 }
 return {cayley,composition,native,orbit,blocks,mass,ray,transfer,mean};
}
console.log(JSON.stringify(probe(),null,2));
