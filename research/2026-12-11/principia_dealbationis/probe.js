/* DEALBATIONIS exact modular and cycle controls. Run: node probe.js */
const run = function run(){
 const C={};function ck(v,k){if(!v)throw Error(k);C[k]=(C[k]||0)+1;}
 const mod=(a,m)=>(a%m+m)%m;
 function inv(a,m){let r=m,s=mod(a,m),u=0,v=1;while(s){let q=Math.floor(r/s);[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}if(r!==1)throw Error("inverse");return mod(u,m)}
 function pow(a,n,m){let x=1;while(n){if(n%2)x=x*a%m;a=a*a%m;n=Math.floor(n/2)}return x}
 function floorlog(x,p){let e=0;while(x>=p){x/=p;e++}return e}
 const lanes=[[7,4],[4,-2],[3,-1],[2,-1]];
 function top3(n){let m=4,P=81;while((9*P+7)/8<=n){P*=9;m+=2}
 if(n<(P+7)/8)throw Error("3 start");
 if(n<(4*P+4)/8)return [m,1];
 if(n<(5*P+3)/8)return [m,2];
 if(n<(6*P+2)/8)return [m-1,2];
 return [m+1,1];}
 function top5(n){let m=1,P=5;function birth(e,p){return (p+(e%2?3:7))/8}
 while(birth(m+1,P*5)<=n){m++;P*=5}
 return [m,n<(4*P+4)/8?4:1]}
 function grid(B,p,j,top){
 let N=2*B-1, M=floorlog(8*N,p),min=Infinity,max=-1;let regs=[];
 for(let n=B;n<=N;n++){let [e,c]=top(n);min=Math.min(min,e);max=Math.max(max,e);if(!regs.length||regs.at(-1).e!==e||regs.at(-1).c!==c)regs.push({n,e,c});}
 ck(M>=max&&min>=j,"aperture domain");
 let q=p**(j+M-min),d0=p**(min-j+1);let events=new Map();
 for(let [off,c] of lanes){let start=mod(off*inv(8,d0),d0);if(!start)start=d0;
 for(let n=start;n<=N;n+=d0){let d=8*n-off,v=0;while(d%p===0){v++;d/=p}
 ck(v<=M,"denominator cap");let f=c*p**(M-v)*inv(d,q);
 events.set(n,mod((events.get(n)||0)+f,q));}}
 // literal sparse prefix and all actual clock updates (only possible impulses)
 let a=0,at=0;for(let n of [...events.keys()].filter(n=>n<=B).sort((a,b)=>a-b)){a=mod(pow(16,n-at,q)*a+events.get(n),q);at=n}
 a=pow(16,B-at,q)*a%q;
 let values=[],starts=new Set([B,...regs.map(v=>v.n),...[...events.keys()].filter(n=>n>B&&events.get(n)!==0)]);
 for(let n=B;n<=N;n++){if(n>B)a=mod(16*a+(events.get(n)||0),q);let [e,c]=top(n),d=p**(M-e);
 ck(a%d===0,"exact predicted valuation");let v=(a/d)%p**j;ck(v%p===c,"exact predicted leading digit");values.push(v);}
 return {values,starts,regs,q,power:p**j,R:p**(j-1),events:events.size,emin:min,emax:max};}
 function add(m,k,v=1){if(v)m.set(k,(m.get(k)||0)+v)}
 function energy(hist,Q,B){let s=0n,q=BigInt(Q);for(let [x,a] of hist)for(let [y,b] of hist){let d=BigInt(mod(x-y,Q));s+=BigInt(a)*BigInt(b)*(6n*d*d-6n*d*q+q*q)}return [s,12n*BigInt(B)**2n*q*q]}
 function calc(B,divisor){let j3=1+Math.floor(floorlog(B,3)/divisor),j5=1+Math.floor(floorlog(B,5)/divisor);let a=grid(B,3,j3,top3),b=grid(B,5,j5,top5);
 let Q=a.power*b.power,R=a.R*b.R,starts=[...new Set([...a.starts,...b.starts,2*B])].sort((a,b)=>a-b);
 let hist=new Map(),expected=new Map(),cycleHist=new Map(),D=0;
 for(let i=0;i<B;i++)add(hist,mod(a.values[i]*b.power+b.values[i]*a.power,Q));
 for(let t=0;t<starts.length-1;t++){
 let l=starts[t],len=starts[t+1]-l,u=a.values[l-B],v=b.values[l-B],r=len%R;D+=r;
 let seen=new Set();
 for(let i=0;i<R;i++){
 let z=mod(u*b.power+v*a.power,Q);seen.add(z);add(expected,z,len);add(cycleHist,z,Math.floor(len/R)+(i<r?1:0));u=u*16%a.power;v=v*16%b.power;
 }
 ck(seen.size===R,"full joint rotation injective");
 ck(u===a.values[l-B]&&v===b.values[l-B],"joint cycle closes");
 // every consecutive actual step inside block obeys two rotors
 for(let n=l+1;n<l+len;n++){ck(a.values[n-B]===16*a.values[n-B-1]%a.power&&b.values[n-B]===16*b.values[n-B-1]%b.power,"clean joint step");}
 }
 ck(cycleHist.size===hist.size&&[...hist].every(([k,v])=>v===cycleHist.get(k)),"literal vs block-cycle histogram");
 let tvN=0;for(let k of new Set([...hist.keys(),...expected.keys()]))tvN+=Math.abs((hist.get(k)||0)*R-(expected.get(k)||0));let tvD=2*B*R;
 ck(tvN<=2*R*D,"exact reference TV bound");ck(D<=(starts.length-1)*(R-1),"unfinished cycle bound");
 let [num,den]=energy(hist,Q,B),tn=BigInt(tvN),td=BigInt(tvD),rr=BigInt(R);
 ck(12n*num*td**2n*rr**2n<=den*(4n*tn**2n*rr**2n+td**2n),"selected sum Green upper");
 return {B,divisor,j3,j5,grid3:a.R,grid5:b.R,product:R,blocks:starts.length-1,unfinished:D,TV:[tvN,tvD],green:Number(num*10n**12n/den)/1e12,ternaryValuations:[a.emin,a.emax],quinaryValuations:[b.emin,b.emax]};}
 let rows=[];
 for(let B of [32,50,92,200,511,821,1493,4096,7382,10000,32768,65536,100003,250001]){
 for(let d of [4,5])rows.push(calc(B,d));}
 return {checks:Object.values(C).reduce((a,b)=>a+b,0),counts:C,rows}
};
console.log(JSON.stringify(run(),null,2));
