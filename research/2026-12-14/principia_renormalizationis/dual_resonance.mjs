// Run with node dual_resonance.mjs.
function dual(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 function mp(b,e,m){let a=1n;while(e){if(e&1n)a=a*b%m;b=b*b%m;e>>=1n}return a}
 let e=2n,period=6n,M=9n,rows=[];
 for(let h=0;h<=18;h++){
   ck(mp(2n,e,M)===13n%M,"target");
   let r=(e-3n+period)%period; if(r===0n)r=period;
   ck(r%6n===5n,"Mersenne class");
   if(r<=10000n){let m=2n**r-1n,n=(8n*m-5n)/9n;ck(n>0n&&n<m&&n%3n**BigInt(h)===0n,"materialized origin");ck((9n*n+5n)/8n===m&&n%16n===11n,"first block");}
   rows.push([h,r.toString(),period.toString()]);
   M*=3n;let hits=[0n,1n,2n].filter(t=>mp(2n,e+t*period,M)===13n%M);ck(hits.length===1,"unique lift");e+=hits[0]*period;period*=3n;
 }
 return rows;
}
console.log(JSON.stringify(dual(),null,2));
