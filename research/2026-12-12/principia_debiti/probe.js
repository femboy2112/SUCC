// Exact BigInt probe; no random data. Run with node probe.js.
function run() {
  const counts={loans:0,neutral:0,future:0,ledger:0,rescue:0,frequency:0,delay:0,controls:0};
  function ok(t,k){if(!t)throw Error(k);counts[k]++}
  function v(x,p){if(x===0n)throw Error("v(0)");let n=0;while(x%p===0n){x/=p;n++}return n}
  function pow(p,n){return p**BigInt(n)}
  function step(x){const t=3n*x+1n,a=v(t,2n);return [t>>BigInt(a),a]}
  function affine(word){let A=1n,B=1n,C=0n;for(const a of word){C=3n*C+A;B*=3n;A*=pow(2n,a)}return [A,B,C]}
  for(let x=3n;x<4096n;x+=2n){
    const m=v(x+1n,2n)-1,u=(x+1n)>>BigInt(m+1);
    let y=x;
    for(let j=0;j<m;j++){
      const [next,a]=step(y);y=next;
      ok(a===1&&y+1n===pow(2n,m+1-j-1)*pow(3n,j+1)*u,"loans");
      ok(v(y+1n,3n)===j+1+v(u,3n),"loans");
    }
    ok(step(y)[1]>=2&&y+1n===2n*pow(3n,m)*u,"loans");
    const r=Math.floor((v(y-1n,2n)-1)/2);let z=y;
    for(let j=0;j<r;j++){
      const [next,a]=step(z);z=next;
      ok(a===2&&pow(4n,j+1)*(z-1n)===pow(3n,j+1)*(y-1n),"neutral");
      ok(v(z-1n,3n)===v(y-1n,3n)+j+1,"neutral");
    }
    ok(step(z)[1]!==2,"neutral");
    let q=y,word=[];
    for(let j=0;j<12;j++){const [n,a]=step(q);word.push(a);q=n}
    const [A,B,C]=affine(word),tag=A*q+B-C;
    ok(tag===B*(y+1n),"future");ok(v(tag,2n)===1&&v(tag,3n)===m+12+v(u,3n),"future");
    let current=x,aa=1n,bb=1n,cc=0n,delta=0n;
    for(let j=0;j<20;j++){
      const [next,a]=step(current);
      delta=3n*delta+aa*(pow(2n,a)-4n);
      cc=3n*cc+aa;aa*=pow(2n,a);bb*=3n;current=next;
      ok(delta===aa-bb-cc&&aa*(current-1n)===bb*(x-1n)-delta,"ledger");
    }
  }
  let rows=[];
  for(let m=0;m<=6;m++){
    const mod=pow(3n,m+1),T=2*3**m;
    for(let y=1n;y<=49n;y+=2n){
      if(y%3n===0n)continue;
      let e=1,t=2n%mod;while((t*y+1n)%mod!==0n){t=2n*t%mod;e++;if(e>T)throw Error("primitive root")}
      const u=(pow(2n,e)*y+1n)/mod,x=pow(2n,m+1)*u-1n;
      ok(u%2n===1n&&v(x+1n,2n)===m+1,"rescue");
      let z=x;for(let j=0;j<m;j++){const [n,a]=step(z);ok(a===1,"rescue");z=n}
      const [last,a]=step(z);ok(a===e+1&&last===y,"rescue");
      if(y===1n){ok(e===3**m,"rescue");rows.push({m,a,seedBits:x.toString(2).length,seed:m<=3?String(x):null})}
    }
  }
  for(let m=1;m<=12;m++){
    const M=pow(2n,m+1),q=pow(3n,m+1);let good=0;
    for(let u=1n;u<M;u+=2n){if((q*u-1n)%M===0n)good++}
    ok(good===1,"frequency");
  }
  for(let m=1;m<=3;m++)for(let r=0;r<=5;r++){
    const w=Array(m).fill(1).concat(Array(r).fill(2)),[A,B,C]=affine(w),mod=3n*B;
    let a=1,t=2n*A%mod,period=2*3**(m+r);
    while((t-A-3n*C)%mod!==0n){t=2n*t%mod;a++;if(a>period)throw Error("rescue class")}
    while(a<=m+2||A*((pow(2n,a)-1n)/3n)<=C)a+=period;
    const x=(A*((pow(2n,a)-1n)/3n)-C)/B;
    ok(x>0n&&x%2n===1n,"delay");let z=x;
    for(const e of w){const [n,f]=step(z);ok(e===f,"delay");z=n}
    const [last,f]=step(z);ok(last===1n&&f===a,"delay");
  }
  for(let m=1;m<=64;m++){
    const x=pow(2n,m+1)-1n;let z=x;
    for(let j=0;j<m;j++){const [n,a]=step(z);ok(a===1,"controls");z=n}
    const a=step(z)[1],formula=(m+1)%2===1?2:3+v(BigInt(m+1),2n);
    ok(a===formula,"controls");
  }
  return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),rescue:rows};
}
console.log(JSON.stringify(run(),null,2));
