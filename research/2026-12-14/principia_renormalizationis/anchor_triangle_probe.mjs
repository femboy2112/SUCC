// Run: node anchor_triangle_probe.mjs
function run(){
 const ck=(x,m)=>{if(!x)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const f=(a,b=1n)=>{if(b<0n){a=-a;b=-b}let d=gcd(a,b);return [a/d,b/d]};
 const add=(x,y)=>f(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),sub=(x,y)=>add(x,[-y[0],y[1]]);
 const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
 const v=(x,p)=>{ck(x[0]!==0n,"zero");let t=0,a=abs(x[0]),b=x[1];while(a%p===0n){a/=p;t++}while(b%p===0n){b/=p;t--}return t};
 const word=w=>{let P=1n,Q=1n,D=0n,R=0,K=0;for(let [r,s] of w){let A=2n**BigInt(r+s),G=3n**BigInt(r);D=G*D+(G-2n**BigInt(r))*P;P*=A;Q*=G;R+=r;K+=r+s}return {P,Q,D,R,K,c:f(D,P-Q)}};
 const test=(u,vv)=>{let a=word(u),b=word(vv),c=word([...u,...vv]);let d=sub(b.c,a.c),p=sub(c.c,a.c),s=sub(c.c,b.c);
 if(d[0]===0n){ck(p[0]===0n&&s[0]===0n,"same anchor");return false;}
 ck(v(p,2n)===a.K+v(d,2n)&&v(p,3n)===v(d,3n),"prefix transport");
 ck(v(s,2n)===v(d,2n)&&v(s,3n)===b.R+v(d,3n),"suffix transport");
 return true};
 let W=[];for(let r=1;r<=9;r++)for(let s=1;s<=7;s++)W.push([[r,s]]);
 let counts={singlePairs:0,equal:0,multiblock:0,refillDebt:0};
 for(let u of W)for(let v of W){if(test(u,v))counts.singlePairs++;else counts.equal++;}
 for(let j=0;j<1200;j++){let u=[...W[j%W.length],...W[(17*j+3)%W.length]],v=[...W[(29*j+5)%W.length],...W[(31*j+7)%W.length],...W[(11*j+2)%W.length]];if(test(u,v))counts.multiblock++}
 let a=word([[2,1]]),b=word([[5,1]]),c=word([[2,1],[5,1]]),d=sub(b.c,a.c);
 ck(eq(c.c,f(-2903n,1675n)),"27 combined");
 return {counts,fixture:{prefix:a.c.map(String),suffix:b.c.map(String),combined:c.c.map(String),seam:[v(d,2n),v(d,3n)],prefixDiff:[v(sub(c.c,a.c),2n),v(sub(c.c,a.c),3n)],suffixDiff:[v(sub(c.c,b.c),2n),v(sub(c.c,b.c),3n)]}};
}
console.log(JSON.stringify(run(),null,2));
