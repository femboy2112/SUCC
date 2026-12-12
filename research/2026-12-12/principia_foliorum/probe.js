// Exact BigInt replay for FOLIORUM (standalone).
function probe(){
  const counts={sibling:0,leaf:0,normalization:0,lift:0,compiler:0,grammar:0,controls:0};
  function check(p,k){if(!p)throw Error(k);counts[k]++}
  const pow=(b,e)=>b**BigInt(e), mod=(x,m)=>(x%m+m)%m;
  function val(x,p){if(!x)throw Error("zero valuation");let a=0;while(x%p===0n){x/=p;a++}return a}
  function step(x){const z=3n*x+1n,a=val(z,2n);return [z>>BigInt(a),a]}
  function G(x,r=1n){const b=4n**r;return b*x+(b-1n)/3n}
  function pm(b,e,m){let t=1n;b%=m;while(e){if(e&1n)t=t*b%m;b=b*b%m;e>>=1n}return t}
  function Gmod(x,r,M){let p=pm(4n,r,3n*M);return mod(p*x+(p-1n)/3n,M)}
  function lift(x,target,q){let r=0n,M=1n;for(let i=0;i<q;i++){const d=mod(target-Gmod(x,r,3n*M),3n*M);if(d%M)throw Error("digit mismatch");r+=d/M*M;M*=3n;}return r}
  function affine(w){let A=1n,B=1n,D=0n;for(const a of w){D=3n*D+A;A*=pow(2n,a);B*=3n}return [A,B,D]}
  function compile(x,w,c,s){let [A,B,D]=affine(w),M=pow(3n,w.length+s),K=w.reduce((a,b)=>a+b,0);
    const y0=mod((D+B*c)*pm((M+1n)/2n,BigInt(K),M),M);
    const r=lift(x,y0,w.length+s),y=G(x,r);
    if((A*y-D)%B)throw Error("integer");
    return {r,y,z:(A*y-D)/B};
  }
  const row=[5n,7n,17n,13n,11n,1n];
  for(let x=1n;x<8192n;x+=2n){
    const [y,a]=step(x);let b=0;
    for(let r=0;r<3;r++){const z=G(x,BigInt(r)),[t,c]=step(z);check(t===y&&c===a+2*r,"sibling");if(z%3n===0n)b++}
    check(b===1,"sibling");
    let seen=0;
    for(let A=1;A<=6;A++){
      if((pow(2n,A)*y-1n)%9n!==0n)continue;
      seen++;const z=(pow(2n,A)*y-1n)/3n,[t,c]=step(z);
      check(z%6n===3n&&t===y&&c===A,"leaf");
      check(y%18n===row[A-1],"leaf");
      check(G(z,3n)===64n*z+21n&&step(G(z,3n))[1]===A+6,"leaf");
    }
    check(seen===1,"leaf");
    if(x%3n===0n){
      let z=x;
      while(step(z)[1]>6){check((z-21n)%64n===0n,"normalization");z=(z-21n)/64n;check(z>0n&&z%6n===3n&&step(z)[0]===y,"normalization")}
      check(step(z)[1]>=1&&step(z)[1]<=6,"normalization");
    }
    const f=compile(x,[1],0n,1);
    check(f.r<9n&&f.z%12n===3n,"compiler");
    check(step(f.z)[0]===f.y&&step(f.z)[1]===1&&step(f.y)[0]===y,"compiler");
  }
  for(let q=1;q<=7;q++){
    const M=pow(3n,q);
    for(const x of [1n,3n,7n,101n]){
      const seen=new Set();
      for(let r=0n;r<M;r++){
        let y=Gmod(x,r,M);
        check(!seen.has(String(y)),"lift");seen.add(String(y));
        check(lift(x,y,q)===r,"lift");
      }
      check(seen.size===Number(M),"lift");
    }
  }
  for(let m=1;m<=4;m++)for(let code=0;code<4**m;code++){
    let t=code,w=[];for(let j=0;j<m;j++){w.push(1+t%4);t=Math.floor(t/4)}
    const [A,B,D]=affine(w);
    for(const x of [1n,3n,11n,27n,1001n])for(let s=0;s<=2;s++){
      const M=pow(3n,s),c=BigInt(code+Number(x))%M;
      const {r,y,z}=compile(x,w,c,s);
      check(z>0n&&z%2n===1n&&z%M===c&&r<pow(3n,m+s),"compiler");
      check(A*y===B*z+D,"compiler");
      let j=z;for(const a of w){const [next,b]=step(j);check(a===b,"compiler");j=next}
      check(j===y&&step(j)[0]===step(x)[0],"compiler");
      const next=G(x,r+pow(3n,m+s)),z2=(A*next-D)/B;
      check(z2>z&&z2%M===c&&(z2-z)%(2n*A)===0n,"compiler");
    }
  }
  let frontier=[{x:1n,w:[]}];
  for(let d=0;d<9;d++){
    let next=[];
    for(const {x,w} of frontier){
      let y=x;
      for(const a of w){const [z,b]=step(y);check(a===b,"grammar");y=z}
      check(y===1n,"grammar");
      const ww=w.length?[w[0]+2,...w.slice(1)]:[4];
      next.push({x:G(x),w:ww});
      if(x%3n!==0n){const a=x%3n===1n?2:1;next.push({x:(pow(2n,a)*x-1n)/3n,w:[a,...w]})}
      else check(Array.from({length:12},(_,i)=>(pow(2n,i+1)*x-1n)%3n!==0n).every(Boolean),"controls");
    }
    frontier=next;
  }
  return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(probe(),null,2));
