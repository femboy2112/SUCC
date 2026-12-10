// Execute with node green_screen_probe.js
console.log(JSON.stringify((function greenScreenProbe(){
 const ok=(c,s)=>{if(!c)throw Error(s)},b=16n,abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m,gcd=(a,d)=>{a=abs(a);d=abs(d);while(d)[a,d]=[d,a%d];return a},lcm=(a,d)=>a/gcd(a,d)*d;
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),t=0n,u=1n;while(s){let k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}ok(r===1n,"unit");return mod(t,m)}
 function frac(n,d){let g=gcd(n,d);return[n/g,d/g]}
 function add(x,y){return frac(x[0]*y[1]+y[0]*x[1],x[1]*y[1])}
 function ratio(x,y){if(x===0n)return 0;let a=x.toString(2),d=y.toString(2);return Number("0b"+a.slice(0,53))/Number("0b"+d.slice(0,53))*2**(Math.max(0,a.length-53)-Math.max(0,d.length-53))}
 let counts={sourceTransitions:0,phaseVertices:0,greenCells:0,pairOracles:0,lockCells:0,singletonControls:0,sparseCompletionControls:0};
 const Blist=[16,32,64,128],rows=[],terms=[[1,60],[4,-30],[5,-15],[6,-15]];let a=0n,D=1n;
 for(let n=1;n<=2*Blist.at(-1)+1;n++){let d=1n;for(const[j]of terms)d=lcm(d,BigInt(8*n-8+j));let c=0n;for(const[j,w]of terms)c+=BigInt(w)*(d/BigInt(8*n-8+j));let g=gcd(c,d);c/=g;d/=g;const nd=lcm(D,d);a=b*a*(nd/D)+c*(nd/d);D=nd;rows.push({a,D});counts.sourceTransitions++}
 function sortedNumer(v,D){let ar=v.slice().sort((x,y)=>x<y?-1:x>y?1:0),k=BigInt(ar.length),s=0n,sq=0n,a=0n;for(let i=0;i<ar.length;i++){const z=ar[i];s+=z;sq+=z*z;a+=(2n*BigInt(i)-k+1n)*z}return 12n*(k*sq-s*s)-6n*D*a*2n+k*k*D*D}
 function calc(X,D,B,m,lock=false){let cells=Array.from({length:m},()=>[]);for(let t=0;t<B;t++)cells[t%m].push(X[t]);let z=[0n,1n];
  for(let ar of cells){let k=BigInt(ar.length),num=sortedNumer(ar,D);ok(num>=0n&&num<=k*k*D*D,"positive bounded Green");counts.greenCells++;if(lock)counts.lockCells++;
   if(B<=32||m===1||m===B||m===7){let direct=0n;for(let a of ar)for(let b of ar){let x=abs(a-b);direct+=6n*x*x-6n*D*x+D*D}ok(direct===num,"independent pair oracle");counts.pairOracles++}
   z=add(z,frac(num,6n*D*D*BigInt(B)*k));
  }return z}
 let out=[];
 for(let B of Blist){let N=2*B+1,T=rows[N-1],g=gcd(T.a,T.D),A=T.a/g,q=T.D/g,Q=1n,E=q;for(let p of [3n,5n])while(E%p===0n){E/=p;Q*=p}let c=mod(A*inv(E,Q),Q),u=mod(A*inv(Q,E),E),z=(A-c*E-u*Q)/q,S=b**BigInt(B),D=Q*S,w=mod(z+c*inv(Q,S),S),lock=mod(c*inv(Q,S),S),R=[],C=[],P=[],r=c,p=1n;
  for(let t=1;t<=B;t++){p*=b;r=r*inv(b,Q)%Q;let real=mod(z*Q+c,Q*p)*(S/p);let fromPorts=mod(r*S+(w%p)*Q*(S/p),D);ok(real===fromPorts,"exact phase transport");R.push(real);P.push(r*S);C.push(mod(r*S+(lock%p)*Q*(S/p),D));counts.phaseVertices++}
  let G=[],H=[],J=[];for(let m=1;m<=B;m++){G.push(calc(R,D,B,m));H.push(calc(P,D,B,m));J.push(calc(C,D,B,m,true))}
  for(let x of [G[B-1],H[B-1],J[B-1],calc(Array(B).fill(0n),D,B,1)]){ok(x[0]===1n&&x[1]===6n,"singleton or constant Green max");counts.singletonControls++}
  for(let c of [1,2]){let s=1+c/Math.log(B),Z=0,pr=0,ar=0,lr=0;for(let m=1;m<B;m++){let w=m**(-s);Z+=w;pr+=w*ratio(...H[m-1]);ar+=w*ratio(...G[m-1]);lr+=w*ratio(...J[m-1])}let lo=B**(1-s)/(s-1),hi=lo+B**(-s),tail=(lo/(Z+lo)+hi/(Z+hi))/2;
   out.push({B,c,tail,baseline:tail/6,primaryGreen:tail/6+(1-tail)*pr/Z,actualGreen:tail/6+(1-tail)*ar/Z,lockedGreen:tail/6+(1-tail)*lr/Z,actualM1Green:ratio(...G[0])})
  }
 }
 // Finite schedule for sparse positive tape with every arithmetic progression/word accessible.
 let cursor=0,nonzero=0;for(let m=1;m<=12;m++)for(let r=0;r<m;r++)for(let word of ["0","1","ABC","FFF"]){let pos=Math.max(cursor+1,100*(nonzero+word.length));while(pos%m!==r)pos++;ok(pos%m===r&&pos>cursor&&100*(nonzero+word.length)<=pos,"sparse cylinder insert");cursor=pos+word.length;nonzero+=word.length;counts.sparseCompletionControls++}
 return {counts,rows:out,notes:"Rational Bernoulli Green energies and independent pair oracle exact. Noninteger zeta weight and displayed ratios floating diagnostics. Sparse schedule finite control only."}
})(),null,2));
