"use strict";
function transportProbe(){
 const ck=(x,m)=>{if(!x)throw Error(m)},mod=(a,m)=>(a%m+m)%m;
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),t=0n,u=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[t,u]=[u,t-q*u]}ck(r===1n,"inverse");return mod(t,m)}
 function crt(a,b,A,B){return A===1n?mod(b,B):B===1n?mod(a,A):mod(a+A*mod((b-a)*inv(A,B),B),A*B)}
 const M=4096,Q=1n<<48n;
 const terms=Array.from({length:M},(_,i)=>{let n=BigInt(i+1),d=[8n*n-7n,8n*n-4n,8n*n-3n,8n*n-2n],D=d.reduce(lcm,1n),a=4n*(D/d[0])-2n*(D/d[1])-D/d[2]-D/d[3],g=gcd(a,D);return[a/g,D/g]});
 const D=terms.reduce((a,b)=>lcm(a,b[1]),1n);ck(D%2n===1n,"odd");
 const j=terms.map(([a,b])=>a*(D/b)),P=16n**BigInt(M),L=D*P;
 let raw=0n;for(let a of j)raw=16n*raw+a;
 let A=0n,V=mod(-raw,L),grid=[],lock=[],steps=0,unrolled=0;
 for(let n=0;n<M;n++){
  let B=mod(16n*A+j[n],D),W=mod(16n*V+j[n]*P,L),a=mod(B-A,D),b=mod(W-V,L);
  ck(a===mod(15n*A+j[n],D)&&b===mod(15n*V+j[n]*P,L),"source step");steps++;
  if(n<48){let z=0n;for(let k=0;k<=n;k++)z=mod(z+j[k]*16n**BigInt(n-k),D);ck(z===B,"unrolled");unrolled++}
  grid.push(Number(a*Q/D)/Number(Q));lock.push(Number(b*Q/L)/Number(Q));A=B;V=W;
 }ck(V===0n,"lock endpoint");
 // Exact grouped 15-scaled source and finite binary reference, maintained independently of selected real word.
 function f(t,A){if(A===1n)return 0n;let x=BigInt(t),a=15n*(120n*x*x-89n*x+16n),d=(2n*x-1n)*(4n*x-1n)*(8n*x-7n)*(8n*x-3n);return mod(a*inv(d,A),A)}
 function binary(t,A){let r=0n;for(let b=1n,i=0;b<A;b*=16n,i++)r=mod(r+b*f(t-i,A),A);return r}
 let schedule=0,binaryReplay=0,alias=0,controls=0,maxCaptureError=0,maxResidual=0,maxEnergyError=0;
 const g=[1n];for(let n=1;n<=7;n++)g.push(g[n-1]*BigInt(n));
 const rows=[];
 for(let [n,m] of [[1,2],[1,3],[2,3],[2,4],[3,4],[3,5],[4,5],[1,4]]){
   let R=Number((g[m]/g[n])**2n),a=BigInt(R);let A=1n;while(a%2n===0n){A*=2n;a/=2n}let B=a;
   const base=2048,labels=[];
   let F=binary(base-1,A);
   for(let t=base;t<base+R;t++){
     F=mod(16n*F+f(t,A),A);
     ck(F===binary(t,A),"independent binary clock");binaryReplay++;
     let l=Number(crt(F,mod(BigInt(t),B),A,B));labels.push(l);schedule++;
   }
   ck(new Set(labels).size===R,"CRT scan coverage");
   // The use of the actual raw word as an input suffix amplitude is a declared finite fixture.
   for(let tag of ["selected","finite-lock","zero-mode","one-hidden-mode"]){
    const h=3,vec=Array.from({length:R},(_,b)=>{
     let t=tag==="selected"?2*Math.PI*h*grid[base+b]:tag==="finite-lock"?2*Math.PI*h*lock[base+b]:tag==="zero-mode"?0:2*Math.PI*b/R;
     return [Math.cos(t)/Math.sqrt(R),Math.sin(t)/Math.sqrt(R)]});
    function port(v,l){let re=0,im=0;for(let b=0;b<R;b++){let th=2*Math.PI*((l*b)%R)/R,c=Math.cos(th),s=Math.sin(th);re+=v[b][0]*c+v[b][1]*s;im+=v[b][1]*c-v[b][0]*s}return[re/Math.sqrt(R),im/Math.sqrt(R)]}
    let rem=vec.map(x=>x.slice()),out=[],prev=0,err=0,energy=0;
    for(let l of labels){
     // Apply exp[-2pi i (l-prev)b/R] to remaining suffix and capture the constant port.
     for(let b=0;b<R;b++){let t=-2*Math.PI*mod((l-prev)*b,R)/R,c=Math.cos(t),s=Math.sin(t),[x,y]=rem[b];rem[b]=[c*x-s*y,s*x+c*y]}
     let z=port(rem,0),ref=port(vec,l);err=Math.max(err,Math.hypot(z[0]-ref[0],z[1]-ref[1]));
     for(let b=0;b<R;b++){rem[b][0]-=z[0]/Math.sqrt(R);rem[b][1]-=z[1]/Math.sqrt(R)}prev=l;
     out.push(z);energy+=z[0]**2+z[1]**2;
    }
    let residual=rem.reduce((s,z)=>s+z[0]**2+z[1]**2,0),ee=Math.abs(energy+residual-1);
    ck(err<1e-10&&residual<1e-20&&ee<1e-10,"collector");
    if(tag==="one-hidden-mode"){ck(Math.hypot(...port(vec,0))<1e-12&&Math.abs(port(vec,1)[0]-1)<1e-12,"zero-port blind");alias++}
    if(tag==="zero-mode"){ck(Math.abs(port(vec,0)[0]-1)<1e-12,"bright");controls++}
    maxCaptureError=Math.max(maxCaptureError,err);maxResidual=Math.max(maxResidual,residual);maxEnergyError=Math.max(maxEnergyError,ee);
    rows.push({n,m,R,A:Number(A),B:Number(B),tag,error:err,residual,energyError:ee,zeroPortSquared:port(vec,0).reduce((s,x)=>s+x*x,0)});
   }
 }
 let shell=[];for(let h of [1,2,3,5,17]){
  let re=0,im=0,lr=0,li=0,B=2048;for(let n=B;n<2*B;n++){let t=2*Math.PI*h*grid[n],s=2*Math.PI*h*lock[n];re+=Math.cos(t)/B;im+=Math.sin(t)/B;lr+=Math.cos(s)/B;li+=Math.sin(s)/B}
  shell.push({B,h,re,im,lockRe:lr,lockIm:li});
 }
 return {scope:"exact BBP modular source and independent binary reference, actual suffix CRT permutation; floating coherent sequential collector and trig diagnostic, not physical apparatus",steps,unrolled,denominatorBits:D.toString(2).length,lockBits:L.toString(2).length,schedule,binaryReplay,alias,controls,maxCaptureError,maxResidual,maxEnergyError,rows,shell};
}
console.log(JSON.stringify(transportProbe(),null,2));
