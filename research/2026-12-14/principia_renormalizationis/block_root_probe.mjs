// Run: node block_root_probe.mjs
function test(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const v=(x,p)=>{let t=0;while(x%p===0n){x/=p;t++}return t};
 const B=n=>{let r=v(n+1n,2n),z=3n**BigInt(r)*((n+1n)/2n**BigInt(r))-1n;return z/2n**BigInt(v(z,2n))};
 function candidate(y,d){
   for(let i=d;i>=1;i--){let r=i===1?2:1,m=3n**BigInt(r+1),target=3n**BigInt(r)-1n;let s=1;while((2n**BigInt(s)*y)%m!==target){s++;ck(s<=2*3**r,"lift")}y=2n**BigInt(r)*(2n**BigInt(s)*y+1n)/3n**BigInt(r)-1n;ck(y%3n===(i===1?0n:1n),"candidate type")}
   return y;
 }
 function min(y,d,lane,H){
   let best=H===null?candidate(y,d):H;
   let got=null;
   function visit(y,i){
     let cap=best+1n;for(let j=1;j<i;j++)cap*=cap;
     // n+1 <= cap and 2^s y+1 <= cap^2
     const smax=(cap*cap).toString(2).length;
     for(let s=1;s<=smax;s++){
       let Z=2n**BigInt(s)*y+1n,t=v(Z,3n);
       for(let r=1;r<=t;r++){
         let x=2n**BigInt(r)*(Z/3n**BigInt(r))-1n;
         if(x+1n>cap)continue;
         if(i===1){if(x%3n!==0n||lane&&x%4n!==3n)continue;if(x<=best){best=x;got=x}}
         else if(x%3n!==0n)visit(x,i-1);
       }
     }
   }
   visit(y,d);return got
 }
 let H=16383n,bank=[new Map(),new Map()],lanes=[new Map(),new Map()];
 for(let n=3n;n<=H;n+=6n){let y=n;for(let i=0;i<2;i++){y=B(y);if(!bank[i].has(y))bank[i].set(y,n);if(n%4n===3n&&!lanes[i].has(y))lanes[i].set(y,n)}}
 let counts=[0,0],candidateChecks=0,unbounded=0,classes=0,examples=[];
 for(let y=1n;y<=511n;y+=2n)if(y%3n!==0n){for(let d=1;d<=2;d++){let x=candidate(y,d),z=x;ck(x%12n===3n,"lane");for(let j=0;j<d;j++)z=B(z);ck(z===y,"candidate replay");candidateChecks++;
 for(let l=0;l<2;l++){let x=min(y,d,!!l,H),exp=(l?lanes:bank)[d-1].get(y)??null;ck(x===exp,"minimum");counts[d-1]++;if(y<32n){let a=min(y,d,!!l,null);ck(a!==null,"unbounded minimum");let z=a;for(let j=0;j<d;j++)z=B(z);ck(z===y&&a%3n===0n&&(!l||a%4n===3n),"unbounded replay");unbounded++;if(l)examples.push([Number(y),d,a.toString()])}}}}
 for(let y=1n;y<=255n;y+=2n)if(y%3n!==0n)for(let s=1;s<=32;s++){let Z=2n**BigInt(s)*y+1n,t=v(Z,3n);for(let r=1;r<=t;r++){let q=Z/3n**BigInt(r),x=2n**BigInt(r)*q-1n;ck(B(x)===y,"inverse");ck((x%3n===0n)===(r===t&&2n**BigInt(r)*q%3n===1n),"root classification");classes++}}
 return {counts,candidateChecks,unbounded,classes,examples};
}
console.log(JSON.stringify(test(),null,2));
