// Exact unreduced numerator replay of the Oily geometric charge hierarchy.
function probe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const mod=(a,q)=>(a%q+q)%q;
 const inv=(a,q)=>{let r=a,s=q,u=1n,v=0n;while(s){let k=r/s;[r,s]=[s,r-k*s];[u,v]=[v,u-k*v]}ck(r===1n,"inverse");return mod(u,q)};
 const H=n=>{let a=0n,b=1n;for(let j=1n;j<=BigInt(n);j++){a=a*j+b;b*=j;let g=gcd(a,b);a/=g;b/=g}return [a,b]};
 const wdata=w=>{let b=0n,P=1n,G=1n;for(let e of w){let a=e?3n:1n;b=a*b+BigInt(e)*P;G*=a;P*=2n}return [P,G,b]};
 let cycles=0,local=0,refinements=0,orders=0,harmonic=0,phase=0,fixtures=[];
 function run(w,allCuts){
   let [P,G,B]=wdata(w),D=P-G,f=gcd(D,B),q=abs(D)/f,a=(D<0n?-B:B)/f;
   let xs=[a];for(let e of w){ck(mod(a,2n)===BigInt(e),"word");let b=(e?3n*a+q:a);ck(b%2n===0n,"integral numerator");a=b/2n;ck(gcd(a,q)===1n,"permanent charge");xs.push(a)}
   ck(xs[0]===a,"cycle");cycles++;
   for(let j=0;j<w.length;j++){ck(q/gcd(q,xs[j+1]-xs[j])===q,"unit single clock");local++}
   for(let cuts of allCuts){
     let g=q,Q=1n;for(let j=0;j<cuts.length-1;j++){let [X,Y,b]=wdata(w.slice(cuts[j],cuts[j+1]));g=gcd(g,X-Y);Q=lcm(Q,q/gcd(q,xs[cuts[j+1]]-xs[cuts[j]]));ck(X*xs[cuts[j+1]]===Y*xs[cuts[j]]+q*b,"exact block");}
     ck(Q===q/g&&q%Q===0n,"partition");refinements++;
   }
   for(let ell=1;ell<=w.length;ell++){
     if(w.length%ell)continue;
     let r=w.length/ell,[X,Y]=wdata(w.slice(0,ell));
     if(Array.from({length:r},(_,i)=>wdata(w.slice(i*ell,(i+1)*ell))[1]).some(z=>z!==Y))continue;
     let h=1;
     if(q>1n){let a=mod(Y*inv(X,q),q),z=a;while(z!==1n){z=z*a%q;h++;ck(h<=r,"order");}}
     ck(r%h===0,"period");
     let N=3*r+2,returns=0,Snum=0n,Sden=1n;
     for(let d=1;d<=N;d++){
       let Q=q/gcd(q,X**BigInt(d)-Y**BigInt(d));ck((Q===1n)===(d%h===0),"phase return");
       for(let i=0;i<r;i++)ck(q/gcd(q,xs[((i+d)%r)*ell]-xs[i*ell])===Q,"stride denominator");
       phase+=r;
       if(Q===1n){returns++;Snum=Snum*BigInt(d)+Sden;Sden*=BigInt(d);let g=gcd(Snum,Sden);Snum/=g;Sden/=g;}
     }
     let [a,b]=H(Math.floor(N/h));ck(BigInt(h)*Snum*b===a*Sden&&returns===Math.floor(N/h),"harmonic closure");orders++;harmonic++;
   }
   return {q:String(q),a:xs.map(String)};
 }
 for(let p=1;p<=12;p++)for(let k=0;k<2**p;k++){
   let w=Array.from({length:p},(_,i)=>(k>>i)&1);
   let cuts=[Array.from({length:p+1},(_,i)=>i),[0,p]];
   if(p>=3)cuts.push([0,1,p-1,p]);
   run(w,cuts);
 }
 for(let blocks of [["101000","000011"],["10110","11010","11010"],["01","01"]]){
   let w=blocks.join("").split("").map(Number);fixtures.push({blocks,...run(w,[[0,...blocks.map((b,i)=>(i+1)*b.length)]])})
 }
 return {cycles,local,refinements,orders,harmonic,phase,fixtures};
}
console.log(JSON.stringify(probe(),null,2));
