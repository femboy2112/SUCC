// Run: node conditional_lifts.js
function conditionalLiftProbe(){
 const check=(x,s)=>{if(!x)throw Error(s)},mod=(x,m)=>((x%m)+m)%m;
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 function add([a,b],[c,d]){let x=a*d+c*b,y=b*d,g=gcd(x,y);return[x/g,y/g]}
 function r(n){const t=BigInt(n);return [[4n,8n*t-7n],[-2n,8n*t-4n],[-1n,8n*t-3n],[-1n,8n*t-2n]].reduce(add,[0n,1n])}
 function prime(n){if(n<2)return false;for(let i=2;i*i<=n;i++)if(n%i===0)return false;return true}
 const B=259,d=16,N=B,end=2*B+d,terms=Array.from({length:end},(_,i)=>r(i+1));let D=1n;
 for(const[a,b]of terms)D=D/gcd(D,b)*b;
 let x=0n;const us=[0n];for(const[a,b]of terms){x=mod(16n*x+a*(D/b),D);us.push(x)}
 const vs=Array.from({length:N},(_,i)=>mod(us[B+i+d]-us[B+i],D)),births=new Map;
 for(let l=8*(B+d)+1;l<=8*(2*B-1+d)-7;l++){if(l%4!==1||!prime(l)||(16n**16n-1n)%BigInt(l)===0n)continue;const t=l%8===1?(l+7)/8:(l+3)/8,j=t-d-B;if(j>=0&&j<N&&!births.has(j))births.set(j,l)}
 const e=[...new Set([0,N,...births.keys()])].sort((a,b)=>a-b),M=Math.max(...e.slice(1).map((x,i)=>x-e[i]));let H=1;while(2*H*M<=N)H*=2;
 const eligible=e.slice(0,-1).filter(l=>l>0&&births.has(l)),sample=[eligible[0],eligible[Math.floor(eligible.length/2)],eligible.at(-1)],rows=[];
 function lower(a,v){let i=0,j=a.length;while(i<j){const k=(i+j)>>1;if(a[k]<v)i=k+1;else j=k}return i}
 function upper(a,v){let i=0,j=a.length;while(i<j){const k=(i+j)>>1;if(a[k]<=v)i=k+1;else j=k}return i}
 function count(a,z,D,H){const R=(D-1n)/BigInt(H),l=z-R,h=z+R;
 const seg=(u,v)=>v<u?0:upper(a,v)-lower(a,u);
 if(l<0n)return seg(0n,h)+seg(l+D,D-1n);
 if(h>=D)return seg(l,D-1n)+seg(0n,h-D);
 return seg(l,h)}
 for(const start of sample){
  const ell=births.get(start),l=BigInt(ell),h=e[e.indexOf(start)+1],past=vs.slice(0,start).sort((a,b)=>a<b?-1:a>b?1:0);
  check(D%l===0n&&(D/l)%l!==0n,"single prime power");
  for(const z of past)check(z%l===0n,"earlier zero component");
  for(let n=start;n<h;n++){
   check(vs[n]%l!==0n,"current nonzero residue");
   const den=D/l;let inv=1n,base=den%l,k=l-2n;while(k){if(k&1n)inv=inv*base%l;base=base*base%l;k>>=1n}
   const alpha=mod(vs[n]*inv,l),delta=alpha*den,all=[];
   for(let u=1;u<ell;u++)all.push(count(past,mod(vs[n]+BigInt(u-1)*delta,D),D,H));
   const sum=all.reduce((s,c)=>s+c,0),bad4=all.filter(c=>BigInt(c)**4n>BigInt(M)**4n*BigInt(H)).length,bad2=all.filter(c=>BigInt(c)**2n>BigInt(M)**2n*BigInt(H)).length;
   check(BigInt(H)*BigInt(sum)<=BigInt(3*start*(ell-1)),"conditional mean bound");
   check(BigInt(bad4)**4n*BigInt(H)<=BigInt(6*(ell-1))**4n,"quarter bad fraction bound");
   check(BigInt(bad2)**2n*BigInt(H)<=BigInt(6*(ell-1))**2n,"half bad fraction bound");
   rows.push({n:B+n,index:n,ell,earlier:start,selected:all[0],sum,mean:sum/(ell-1),bad4,bad2,max:Math.max(...all),lifts:ell-1})
  }
 }
 // Explicit rare but selected-bad lift: 256 past points at zero; ell > 8H.
 // A residue of 1/ell makes the selected unit close to all past points.
 const h=256,M0=1,ell=2053,bank=Array(256).fill(0n);
 check(prime(ell),"synthetic prime");
 const counts=Array.from({length:ell-1},(_,i)=>count(bank,BigInt(i+1),BigInt(ell),h));
 const bad=counts.filter(c=>c>M0*16).length;
 check(counts[0]===256&&bad<ell/20,"selected-bad rare lift");
 return {B,N,H,M,rows,synthetic:{H:h,M:M0,ell,selected:counts[0],bad,total:ell-1,threshold:16}}
}
console.log(JSON.stringify(conditionalLiftProbe(),null,2));
