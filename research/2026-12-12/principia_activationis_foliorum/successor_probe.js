// Exact BigInt replay of the bounded-splice obstruction and Gamma tail.
function successorProbe(){
 const C=x=>{let y=3n*x+1n,a=0;while(y%2n===0n){y/=2n;a++}return [y,a]};
 let counts={literal:0,affine:0,disjoint:0,certified:0,gamma:0};
 function ok(t,k){if(!t)throw Error(k);counts[k]++}
 function check(n,L){
   let a=n,b=n+12n,y=11n,A=0;
   let p=new Set([String(a)]),q=new Set([String(b)]);
   for(let i=1;i<=L;i++){
     let [an,aa]=C(a),[bn,ab]=C(b),[yn,ay]=C(y);a=an;b=bn;y=yn;A+=ay;
     ok(aa===1&&ab===ay,"literal");
     ok((a+1n)*2n**BigInt(i)===(n+1n)*3n**BigInt(i),"affine");
     ok((b-y)*2n**BigInt(A)===(n+1n)*3n**BigInt(i),"affine");
     p.add(String(a));q.add(String(b));
   }
   for(const x of p)ok(!q.has(x),"disjoint");
 }
 for(let L=1;L<=256;L++){
   let K=2*L+3,n=11n*2n**BigInt(K)-1n;
   ok(n%12n===3n&&(n+1n)>18n*2n**BigInt(2*L+2),"literal");
   check(n,L);
 }
 // Explicitly terminating predecessors in the same protected binary/ternary cylinder.
 // For K=2L+3, q=(2^(5*3^(K-1))+1)/3^K is an odd positive integer, q=2 mod3.
 // Limit sizes for this independent control; do not conflate with all-seed proof.
 for(let L=1;L<=3;L++){
   let K=2*L+3,e=5n*3n**BigInt(K-1),den=3n**BigInt(K);
   let q=(2n**e+1n)/den;
   let n=2n**BigInt(K)*q-1n;
   ok((2n**e+1n)%den===0n&&q%3n===2n&&n%12n===3n,"certified");
   let x=n;for(let j=0;j<K-1;j++){let [y,a]=C(x);ok(a===1,"certified");x=y;}
   let [y,a]=C(x);ok(y===1n&&BigInt(a)===e+1n,"certified");
   check(n,L);
 }
 // Exact rational check of the Gamma tail geometric bound on finite odd truncations.
 // Compare sum of relative weights against 1/(1-rho), using common denominator.
 function fac(n){let f=1n;for(let j=2;j<=n;j++)f*=BigInt(j);return f}
 for(let b=1;b<=99;b+=2){let f=fac(b),F=fac(b+20),den=F*F,sum=0n;
   for(let j=b;j<=b+20;j+=2){let v=F/fac(j);sum+=f*f*v*v;}
   let u=BigInt((b+1)*(b+2));let z=u*u;
   ok(sum>=den&&sum*(z-1n)<=den*z,"gamma");
 }
 return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(successorProbe(),null,2));
