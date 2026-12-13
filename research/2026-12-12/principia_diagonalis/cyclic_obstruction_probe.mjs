// Independent BigInt direct-sum replay of cyclic obstruction bounds.
function cyclicObstructionProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t}return a};
 const sum=w=>w.reduce((a,b)=>a+b,0);
 const B=(w,h=3n)=>w.reduce((z,e,j)=>z+BigInt(e)*(2n**BigInt(j))*(h**BigInt(sum(w.slice(j+1)))),0n);
 const D=w=>2n**BigInt(w.length)-3n**BigInt(sum(w));
 const q=w=>abs(D(w))/gcd(D(w),B(w));
 const word=(k,p)=>Array.from({length:p},(_,i)=>(k>>(p-1-i))&1);
 const rep=(w,r)=>Array.from({length:r},()=>w).flat();
 const eq=(u,v)=>u.length===v.length&&u.every((e,j)=>e===v[j]);
 const range=(l,s)=>(2n**BigInt(l-s)-1n)*(3n**BigInt(s)-2n**BigInt(s));
 let words=0,rotationChecks=0,localChecks=0,balanced=0,defects=0,exclusions=0,large=0,swaps=0;
 for(let p=2;p<=12;p++)for(let k=0;k<2**p;k++){
   const w=word(k,p),s=sum(w);if(!s||s===p)continue;
   const b=B(w),d=D(w),g=gcd(d,b);
   for(let i=1;i<p;i++){
     const v=w.slice(i).concat(w.slice(0,i));
     ck(gcd(d,B(v))===g,"rotation charge");rotationChecks++;
     if(eq(v,w))continue;
     let a=0,c=p-1;while(v[a]===w[a])a++;while(v[c]===w[c])c--;
     const u0=w.slice(a,c+1),v0=v.slice(a,c+1),r=sum(u0);
     ck(r===sum(v0),"same count");
     const diff=B(v0)-B(u0);
     ck(diff!==0n&&abs(diff)<=range(u0.length,r)&&diff%g===0n,"localized rotation gcd");
     localChecks++;
     if(u0.length===2){ck(g===1n,"rotation swap full charge");swaps++;}
   }
   words++;
 }
 for(let p=2;p<=80;p++)for(let s=1;s<p;s++){
   let g=Number(gcd(BigInt(p),BigInt(s))),l=p/g,k=s/g;
   const mech=(p,s,i)=>Array.from({length:p},(_,j)=>Math.floor(((j+1)*s+i)/p)-Math.floor((j*s+i)/p));
   let u=mech(l,k,0),v=mech(l,k,1),w=mech(p,s,0);
   ck(eq(w,rep(u,g))&&q(w)===abs(D(u))&&q(v)===abs(D(u)),"balanced denominator");
   ck(Array.from({length:l},(_,i)=>i).some(i=>eq(v,u.slice(i).concat(u.slice(0,i)))),"balanced rotation");balanced++;
 }
 for(let l=2;l<=6;l++)for(let k=1;k<2**l;k++){
   let u=word(k,l),s=sum(u),X=2n**BigInt(l),Y=3n**BigInt(s);
   if(!s||X<=Y)continue;
   for(let t of [1,2]){
     if(l*t>10)continue;
     let us=rep(u,t);
     for(let j=0;j<2**(l*t);j++){
       let v=word(j,l*t);if(sum(v)!==t*s||eq(v,us))continue;
       const b=B(v)-B(us);
       for(let r of [t+1,2*t+1,2*t+3]){
         let C=(X**BigInt(r)-Y**BigInt(r))/(X-Y),w=v.concat(rep(u,r-t));
         ck(gcd(C,B(w))===gcd(C,b)&&q(w)%(C/gcd(C,b))===0n,"localized defect");
         if(abs(b)<C){ck(q(w)>1n,"exact threshold");exclusions++}
         if(r>=2*t+1)ck(abs(b)<C,"universal threshold");
         defects++;
       }
     }
   }
 }
 // Longer repetitions outside the finite enumeration, computing signal by block composition.
 for(let l=2;l<=16;l++){
   let u=Array.from({length:l},(_,i)=>i%2===0?1:0),s=sum(u),X=2n**BigInt(l),Y=3n**BigInt(s);
   if(X<=Y)continue;
   let v=u.slice();[v[0],v[1]]=[v[1],v[0]];
   for(let r of [3,7,31,101,257]){
     let C=(X**BigInt(r)-Y**BigInt(r))/(X-Y),dw=(X-Y)*C,bs=B(u)*C+Y**BigInt(r-1)*(B(v)-B(u));
     ck(gcd(C,bs)===1n&&dw/gcd(dw,bs)>=C,"large repeated carriers");large++;
   }
 }
 let u=word(40,6),v=word(3,6),w=u.concat(v),C=73n;
 ck(B(v)-B(u)===C&&gcd(C,B(w))===C&&q(w)===55n,"geometric factor fully cancelled");
 return {words,rotationChecks,localChecks,balanced,defects,exclusions,large,swaps,cancelControl:{u:u.join(""),v:v.join(""),q:String(q(w))}};
}
console.log(JSON.stringify(cyclicObstructionProbe(),null,2));
