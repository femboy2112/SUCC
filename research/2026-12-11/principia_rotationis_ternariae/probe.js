/* Exact selected ternary boundary controls. Run: node probe.js */
const run = function run(){
const C={};const check=(v,k)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
const mod=(a,m)=>(a%m+m)%m;
function inv(a,m){let r=m,s=mod(a,m),u=0,v=1;while(s){let q=Math.floor(r/s);[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}if(r!==1)throw Error("inverse");return mod(u,m)}
function pow(a,n,m){let x=1;while(n){if(n%2)x=x*a%m;a=a*a%m;n=Math.floor(n/2)}return x}
const lanes=[[7,4],[4,-2],[3,-1],[2,-1]];
function contribution(d,c,m,j){let v=0;while(d%3===0){d/=3;v++}check(v<=m,"source valuation cap");if(m-v>=j)return 0;return mod(c*3**(m-v)*inv(d,3**j),3**j)}
function impulse(m,j,B){let Q=3**j,L=3**(m-j+1),events=new Map();for(let [off,c] of lanes){let start=mod(off*inv(8,L),L);if(!start)start=L;for(let n=start;n<2*B;n+=L){let v=contribution(8*n-off,c,m,j);events.set(n,mod((events.get(n)||0)+v,Q))}}return events}
function green(count,Q,B){let s=0n;for(let [x,a] of count)for(let [y,b] of count){let d=BigInt(mod(x-y,Q)),q=BigInt(Q);s+=BigInt(a)*BigInt(b)*(6n*d*d-6n*d*q+q*q)}return s}
function disp(n,d){return Number(n*1000000000000n/d)/1e12}
const shells=[];
for(let m of [4,6,8,10,12,14]){
 let P=3**m,B=(P+7)/8,j=Math.ceil(m/3),Q=3**j,L=3**(m-j+1),R=3**(j-1),q=5;
 let events=impulse(m,j,B),x=0,y=0,last=0,count=new Map(),joint=new Map(),brute=new Map();
 const add=(map,k,v=1)=>map.set(k,(map.get(k)||0)+v);
 let cuts=0;const selectedEvents=[...events.keys()].filter(n=>n>B).sort((a,b)=>a-b);
 // Sparse event jumps to B; dense literal denominator replay through B for small/medium.
 for(let n of [...events.keys()].filter(n=>n<=B).sort((a,b)=>a-b)){x=mod(pow(16,n-last,Q)*x+events.get(n),Q);last=n}
 x=pow(16,B-last,Q)*x%Q;let birth=x;
 if(m<=10){for(let n=1;n<=B;n++){let f=0;for(let [off,c] of lanes){let d=8*n-off;if(d%L===0)f+=contribution(d,c,m,j)}y=mod(16*y+f,Q)}check(x===y,"independent dense prefix")}
 let segmentStarts=[B,...selectedEvents,2*B],v=birth;
 for(let i=0;i<segmentStarts.length-1;i++){
   let a=segmentStarts[i],b=segmentStarts[i+1],len=b-a;
   if(i)v=mod(v+(events.get(a)||0),Q);
   let reps=Math.floor(len/R),rem=len%R,w=v;
   for(let t=0;t<R;t++){if(reps+(t<rem?1:0)>0)add(count,w,reps+(t<rem?1:0));w=16*w%Q}
   check(w===v,"period cycle");
   let period=q*R,reps2=Math.floor(len/period),rem2=len%period;w=v;
   for(let t=0;t<period;t++){let z=reps2+(t<rem2?1:0);if(z)add(joint,`${w},${(a+t)%q}`,z);w=16*w%Q}
   check(w===v,"joint period cycle");v=pow(16,len,Q)*v%Q;cuts++;
 }
 x=birth;
 for(let n=B;n<2*B;n++){
   if(n>B)x=mod(16*x+(events.get(n)||0),Q);
   if(m<=10&&n>B){let f=0;for(let [off,c] of lanes){let d=8*n-off;if(d%L===0)f+=contribution(d,c,m,j)}y=mod(16*y+f,Q);check(x===y,"dense selected replay")}
   check(x%3===1,"actual leading ternary unit");add(brute,x);
 }
 check(count.size===brute.size&&[...count].every(([z,a])=>a===brute.get(z)),"sparse cycle histogram");
 check([...count.values()].reduce((a,b)=>a+b,0)===B,"source sample cardinality");
 const tvN=[...Array(R)].reduce((s,_,i)=>s+Math.abs((count.get(1+3*i)||0)*R-B),0),tvD=2*B*R;
 const jN=[...Array(R)].reduce((s,_,i)=>s+[...Array(q)].reduce((z,_,k)=>z+Math.abs((joint.get(`${1+3*i},${k}`)||0)*q*R-B),0),0),jD=2*B*q*R;
 check(tvN<=tvD*cuts*(R-1)/B,"selected TV block bound");
 check(jN<=jD*cuts*(q*R-1)/B,"selected joint TV bound");
 check(cuts<=4*B/L+5,"sparse gate count");
 let gn=green(count,Q,B),gd=12n*BigInt(B)**2n*BigInt(Q)**2n;
 let tn=BigInt(tvN),td=BigInt(tvD),rr=BigInt(R);
 // E <= (4 TV² + R^-2)/12.
 check(12n*gn*td**2n*rr**2n<=gd*(4n*tn**2n*rr**2n+td**2n),"selected exact Green upper");
 let push=new Map();for(let [a,c] of count)add(push,16*a%Q,c);
 let pn=256n*gn-green(push,Q,B);
 check(pn>=0n,"primitive Green nonnegative");
 shells.push({m,B,j,grid:R,impulses:events.size,blocks:cuts,tv:[tvN,tvD],jointTV:[jN,jD],green:disp(gn,gd),primitiveGreen:disp(pn,gd*256n),upperTV:Math.min(1,cuts*(R-1)/B)});
}
// Independent finite composite witnesses for actual frozen heads, no huge conductor required.
const cases=[];
for(let [m,S] of [[4,0],[8,0],[12,0],[14,1],[14,2]]){
 let e=m-S-1,top=3**m,ds=[];
 for(let c=2;c<=3**(S+1);c+=2){let n=c*3**e+1,d=2;while(d*d<=n&&n%d)d++;check(d*d<=n&&n%d===0,"other-prime order exclusion");ds.push([n,d])}
 check(pow(16,3**(m-1),top)===1&&pow(16,3**(m-2),top)!==1,"full ternary order");
 let step=3**(e-1),rot=pow(16,step,top),q=3**(S+1),seen=new Set();
 let a=4%top;for(let t=0;t<q;t++){seen.add(a);check(a%3**e===4%3**e,"frozen free coset");a=a*rot%top;}
 check(a===4%top&&seen.size===q,"frozen exact free grid");
 cases.push({m,S,e,head:(top+7)/8,grid:q,compositeWitnesses:ds})
}
// Constructive modular progression certificate with manageable exponents: use residues rather than huge 3^e.
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a}
function lcm(a,b){return a/gcd(a,b)*b}
function order(a,q){let v=a%q,k=1;while(v!==1){v=v*a%q;k++;if(k>q)throw Error("order")}return k}
const progressions=[];
for(let S=0;S<=3;S++){let e0=(S%2===0)?3:2;let ds=[];let L=2;for(let c=2;c<=3**(S+1);c+=2){let d=c*3**e0+1,o=order(3,d);L=lcm(L,o);ds.push([c,d,o])}
 // BigInt modular exponent check at e=e0+L, L may exceed safe integer use per-order proof not explicit L if unsafe.
 for(let [c,d,o] of ds){check(pow(3,e0+o,d)===pow(3,e0,d)&&mod(c*pow(3,e0,d)+1,d)===0,"progression divisibility")}
 progressions.push({S,e0,numberOfForbiddenCandidates:ds.length,orders:ds.map(v=>v[2])})
}
return {checks:Object.values(C).reduce((a,b)=>a+b,0),counts:C,shells,frozen:cases,progressions}
};
console.log(JSON.stringify(run(),null,2));
