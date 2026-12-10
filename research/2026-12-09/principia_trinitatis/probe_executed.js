"use strict";
function probe(){
  const check=(x,m)=>{if(!x)throw Error(m)};
  const mod=(x,m)=>((x%m)+m)%m;
  const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b){[a,b]=[b,a%b]}return a};
  const F=(a,b=1n)=>{if(b<0n){a=-a;b=-b}const d=gcd(a,b);return [a/d,b/d]};
  const add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
  const sub=(x,y)=>add(x,[-y[0],y[1]]);
  const mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]);
  const scale=(x,k)=>F(x[0]*k,x[1]);
  const frac=x=>F(mod(x[0],x[1]),x[1]);
  const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
  const le=(x,y)=>x[0]*y[1]<=y[0]*x[1];
  const r=n=>{n=BigInt(n);return [F(4n,8n*n-7n),F(-2n,8n*n-4n),F(-1n,8n*n-3n),F(-1n,8n*n-2n)].reduce(add,F(0n))};
  const Q=1n<<48n, grid=x=>{x=frac(x);return x[0]*Q/x[1]};
  let u=F(0n), source=[u], steps=[],sourceChecks=0,directChecks=0,tailChecks=0,clockChecks=0;
  for(let n=1;n<=1024;n++){
    let v=frac(add(scale(u,16n),r(n)));
    let d=frac(sub(v,u));check(eq(d,frac(add(scale(u,15n),r(n)))),"step");sourceChecks++;
    steps.push(d);source.push(v);u=v;
    if(n<=48){let t=F(0n);for(let j=1;j<=n;j++)t=add(t,scale(r(j),16n**BigInt(n-j)));check(eq(frac(t),u),"independent source");directChecks++;}
    const g=scale(r(n),15n);check(mod(g[1],2n)===1n&&mod(g[0],2n)===BigInt(n%2),"binary parity");clockChecks++;
  }
  for(let n=1;n<=128;n++){
    let e=F(0n);for(let j=1;j<=16;j++)e=add(e,mul(sub(r(n+1),r(n+j)),F(15n,16n**BigInt(j))));
    const err=add(e,mul(r(n+1),F(1n,16n**16n)));
    check(le(F(0n),e)&&le(err,F(1n,4n*BigInt(n+1)**3n)),"cubic tail");tailChecks++;
  }
  let greens=0,pairs=0;
  function energy(v,direct=false){
    v=v.slice().sort((a,b)=>a<b?-1:a>b?1:0);
    let N=BigInt(v.length), s=v.reduce((a,b)=>a+b,0n),s2=v.reduce((a,b)=>a+b*b,0n);
    let dif=v.reduce((a,b,i)=>a+(2n*BigInt(i)-N+1n)*b,0n),sq=N*s2-s*s;
    let numerator=N*N*Q*Q+12n*(sq-Q*dif),denominator=6n*N*N*Q*Q;
    check(numerator>=0n,"positive Green");
    if(direct){let t=0n;for(const a of v)for(const b of v){let z=mod(a-b,Q);t+=6n*z*z-6n*Q*z+Q*Q;pairs++;}check(t===numerator,"pair oracle");}
    greens++;return Number(numerator)/Number(denominator);
  }
  let shells=[];
  for(let B of [16,32,64,128,256,512]){
    const v=source.slice(B,2*B).map(grid),d=steps.slice(B,2*B).map(grid),sym=d.concat(d.map(x=>mod(-x,Q)));
    shells.push({B,position:energy(v,B<=64),step:energy(d,B<=64),evenStep:energy(sym,B<=64),gridError:1/Number(Q)});
  }
  // Independently test the symmetrized Green formula against rounded rational synthetic controls.
  const locked=energy(Array(32).fill(0n),true),uniform=energy(Array.from({length:32},(_,i)=>BigInt(i)*Q/32n),true);
  check(Math.abs(locked-1/6)<1e-15&&Math.abs(uniform-1/(6*32*32))<1e-15,"Green controls");
  const bin=(n,k)=>{if(k<0||k>n)return 0n;let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n-i+1)/BigInt(i);return z};
  const K=(N,k,j)=>{let a=0n;for(let l=0;l<=k;l++)a+=(l%2?-1n:1n)*bin(j,l)*bin(N-j,k-l);return a};
  let eigen=0,orth=0,arrival=0;
  for(let N=1;N<=16;N++){
    const m=Array.from({length:N+1},(_,k)=>Array.from({length:N+1},(_,j)=>K(N,k,j)));
    for(let k=0;k<=N;k++)for(let j=0;j<=N;j++){
      check(BigInt(j)*(m[k][j-1]??0n)+BigInt(N-j)*(m[k][j+1]??0n)===BigInt(N-2*k)*m[k][j],"clock eig");eigen++;
    }
    for(let k=0;k<=N;k++)for(let l=0;l<=N;l++){
      let s=0n;for(let j=0;j<=N;j++)s+=bin(N,j)*m[k][j]*m[l][j];
      check(s===(k===l?(2n**BigInt(N))*bin(N,k):0n),"clock orthogonality");orth++;
    }
    for(let j=0;j<=N;j++){let a=0n;for(let k=0;k<=N;k++)a+=(k%2?-1n:1n)*m[k][j];check(a===(j===N?2n**BigInt(N):0n),"perfect arrival");arrival++;}
  }
  let triangle=0,reversible=0;
  for(let d of [3,5,7]){
    const m=(x)=>((x%d)+d)%d;
    for(let a=0;a<d;a++)for(let b=0;b<d;b++)for(let R=0;R<d;R++)for(let M=0;M<d;M++)for(let C=0;C<d;C++){
      let x=M,y=C; x=m(x-a*R);y=m(y-b*x);x=m(x+a*R);y=m(y+b*x);
      check(x===M&&y===m(C+a*b*R),"triangle commutator");triangle++;
    }
    for(let x=0;x<d;x++)for(let y=0;y<d;y++)for(let z=0;z<d;z++){
      // independent reversible update of a record and a model using modular shears
      let y1=m(y+x),z1=m(z+y1),y0=m(y1-x),z0=m(z1-y1);
      check(y0===y&&z0===z,"record inverse");reversible++;
    }
  }
  // Exact (integer Gaussian phase) resonator endpoint and independent ODE integration.
  let words=0,lockedE=0,alternatingE=0;
  const roots=[[1,0],[0,1],[-1,0],[0,-1]];
  for(let B=1;B<=6;B++)for(let code=0;code<4**B;code++){
    let x=code,sx=0,sy=0,rx=0,ry=0;
    for(let j=0;j<B;j++){let [a,b]=roots[x%4];x=Math.floor(x/4);sx+=a;sy+=b;rx-=a;ry-=b;}
    check(rx*rx+ry*ry===sx*sx+sy*sy,"bath energy word");words++;
  }
  // RK4 of q''+q = X(t), with X = z sin(t)/(pi B), two real rails.
  const actual=steps.slice(64,96).map(x=>{let a=2*Math.PI*Number(grid(x))/Number(Q);return [Math.cos(a),Math.sin(a)]});
  const cases=[Array.from({length:8},()=>[1,0]),Array.from({length:8},(_,i)=>[i%2?-1:1,0]),roots,actual];
  let ode=[];
  for(let [ci,zs] of cases.entries()){
    let final=[],expected=[],B=zs.length,maxErr=0;const N=1024,dt=2*Math.PI/N;
    for(let k=0;k<2;k++){
      let q=0,p=0,avg=0;
      for(const z of zs){avg+=z[k]/B;const f=(t,x)=>-x+z[k]*Math.sin(t)/(Math.PI*B);
        for(let i=0;i<N;i++){let t=i*dt;let a=p,b=f(t,q),c=p+dt*b/2,d=f(t+dt/2,q+dt*a/2),e=p+dt*d/2,h=f(t+dt/2,q+dt*c/2),j=p+dt*h,l=f(t+dt,q+dt*e);q+=dt*(a+2*c+2*e+j)/6;p+=dt*(b+2*d+2*h+l)/6;}
      }
      maxErr=Math.max(maxErr,Math.abs(q+avg),Math.abs(p));final.push([q,p]);expected.push(-avg);
    }
    check(maxErr<1e-7,"oscillator ODE comparison");ode.push({case:["locked","alternating","four roots","actual BBP clocks 64-95"][ci],expected,final,maxErr});
  }
  return {scope:"exact BigInt rational/congruence/clock/triangle checks; displayed energies and RK4 are floating; no asymptotic inference",sourceChecks,directChecks,tailChecks,clockChecks,greens,pairs,eigen,orth,arrival,triangle,reversible,words,shells,controls:{locked,uniform},ode};
}
console.log(JSON.stringify(probe(),null,2));
