// Exact standalone BigInt calibration, no random inputs.
function probe(){
  const counts={decoder:0,return:0,inverse:0,affine:0,density:0,controls:0};
  const check=(p,k)=>{if(!p)throw Error(k);counts[k]++};
  const v=(x,p)=>{if(x===0n)throw Error("zero valuation");let n=0;while(x%p===0n){x/=p;n++}return n};
  const p=(b,n)=>b**BigInt(n);
  function C(x){let s=3n*x+1n,a=v(s,2n);return [s/p(2n,a),a]}
  function decode(k){let j=k,t=0;while(j%4n===1n){j=(j-1n)/4n;t++}const e=j%2n===0n?0:1;return {t,e,q:e?(j-3n)/4n:j/2n}}
  function ret(k){let [y,a]=C(4n*k+1n),m=v(y+1n,2n)-1,z=y;for(let j=0;j<m;j++){const [w,b]=C(z);check(b===1,"return");z=w}check(z%4n===1n,"return");return {a,m,y,kp:(z-1n)/4n}}
  for(let k=0n;k<32768n;k++){
    const {t,e,q}=decode(k),V=(p(4n,t)-1n)/3n;
    const {a,m,y,kp}=ret(k);
    check(k===V+p(4n,t)*(e?4n*q+3n:2n*q),"decoder");
    check(a===2+2*t+e&&y===6n*q+BigInt(e?5:1),"decoder");
    check(m===(e?v(q+1n,2n):v(3n*q+1n,2n)),"return");
    const u=(y+1n)/p(2n,m+1),w=2n*kp+1n;
    check(w===p(3n,m)*u&&u%2n===1n,"return");
    check(u%3n===(e?0n:(m%2?2n:1n)),"return");
    check(k===(p(2n,a-2)*(p(2n,m+1)*u-1n)-1n)/3n,"affine");
    const r=ret(k+p(2n,a+m));
    check(r.a===a&&r.m===m&&r.kp===kp+p(3n,m+1),"affine");
    if(k>0n&&a>=m+2)check(kp<k,"controls");
  }
  for(let z=0n;z<4096n;z++){
    const w=2n*z+1n,h=v(w,3n),u0=w/p(3n,h),d=(u0%3n===(h%2?2n:1n));
    let n=0;
    for(let m=0;m<=h+1;m++){
      if(w%p(3n,m)!==0n){check(m===h+1,"inverse");continue}
      const u=w/p(3n,m),y=p(2n,m+1)*u-1n;
      const valid=y%3n!==0n;
      check(valid===(m<h||(m===h&&d)),"inverse");
      if(!valid)continue;n++;
      const a0=y%3n===1n?2:3;
      for(let t=0;t<3;t++){
        const a=a0+2*t,x=(p(2n,a)*y-1n)/3n;
        check(x>0n&&x%4n===1n,"inverse");
        const r=ret((x-1n)/4n);
        check(r.a===a&&r.m===m&&r.kp===z,"inverse");
      }
    }
    check(n===h+(d?1:0),"inverse");
  }
  for(let q=1;q<=8;q++){
    const M=p(3n,q),D=p(2n,q+1)*M,by=Array(q+1).fill(0n);
    let total=0n;
    for(let z=0n;z<M;z++){
      const w=2n*z+1n;let mass=0n;
      for(let m=0;m<q;m++){
        if(w%p(3n,m)!==0n)continue;
        const u=w/p(3n,m),digit=u%3n;
        if(digit===0n)mass+=p(2n,q-m)*p(3n,m);
        if(digit===(m%2?2n:1n))mass+=p(2n,q+1-m)*p(3n,m);
      }
      const h=v(w,3n);
      if(h>=q){
        mass+=2n*M;
        check(mass===4n*M-p(2n,q+1),"density");
        by[q]+=mass;
      }else{
        const u=w/p(3n,h),d=u%3n===(h%2?2n:1n);
        const expected=(d?2n:1n)*p(2n,q+1-h)*p(3n,h)-p(2n,q+1);
        check(mass===expected,"density");
        by[h]+=mass;
      }
      total+=mass;
    }
    check(total===D,"density");
    for(let h=0;h<q;h++)check(by[h]===p(2n,q+1-h)*M-p(2n,q+2)*p(3n,q-h-1),"density");
    check(by[q]===4n*M-p(2n,q+1),"density");
  }
  return {counts,total:Object.values(counts).reduce((s,x)=>s+x,0)};
}
console.log(JSON.stringify(probe(),null,2));
