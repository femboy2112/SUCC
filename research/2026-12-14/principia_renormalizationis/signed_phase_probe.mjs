// Run: node signed_phase_probe.mjs
function probe(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const v=(x,p)=>{x=abs(x);ok(x!==0n,"zero valuation");let a=0;while(x%p===0n){x/=p;a++}return a};
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const norm=(p,q)=>{if(q<0n){p=-p;q=-q}let g=gcd(p,q);return [p/g,q/g]};
 const pow=(x,k)=>x**BigInt(k);
 function block(n){let r=v(n+1n,2n),q=(n+1n)/pow(2n,r),z=pow(3n,r)*q-1n,s=v(z,2n);return {r,s,y:z/pow(2n,s)}}
 function rationalBlock(p,q){let r=v(p+q,2n),z=pow(3n,r)*((p+q)/pow(2n,r))-q,s=v(z,2n);return {r,s,p:z/pow(2n,s),q}}
 function anchor(w){let P=1n,Q=1n,D=0n,R=0,K=0;for(let {r,s} of w){let A=pow(2n,r+s),G=pow(3n,r);D=G*D+(G-pow(2n,r))*P;P*=A;Q*=G;R+=r;K+=r+s}let [p,q]=norm(D,P-Q);return {p,q,P,Q,D,R,K}}
 let out={sources:0,markedWords:0,rationalReplay:0,anchorInjectivity:0,pairChecks:0,shadowCases:0,exitCases:0,rootFamilies:[],horizon:[ ],finiteHorizon:[]};
 let groups=new Map();
 for(let n=3n;n<=32767n;n+=6n){let x=n,w=[];for(let j=1;j<=5;j++){let b=block(x);w.push(b);x=b.y;let a=anchor(w);let p=a.p,q=a.q;ok(q%2n!==0n&&q%3n!==0n&&p%3n!==0n,"anchor unit");
 let cp=p;for(let bb of w){let c=rationalBlock(cp,q);ok(c.r===bb.r&&c.s===bb.s,"anchor phase");cp=c.p;out.rationalReplay++}ok(cp===p,"closure");
 let delta=q*n-p,dy=q*x-p;ok(dy*a.P===delta*a.Q,"affine displacement");ok(v(dy,3n)===a.R&&v(delta,2n)>=a.K+1,"valuation clock");
 let key=x.toString(),ref=p+"/"+q;let map=groups.get(key);if(!map){map=new Map();groups.set(key,map)}let prior=map.get(ref);ok(!prior||(prior.n===n&&prior.j===j),"root anchor uniqueness");
 if(!prior){for(let other of [...map.values()].slice(0,4)){let diff=p*other.q-other.p*q;ok(diff!==0n,"distinct");let vd=v(diff,3n);ok(a.R===other.R?vd>=a.R:vd===Math.min(a.R,other.R),"ultrametric phase compatibility");out.pairChecks++}map.set(ref,{n,j,p,q,R:a.R});out.anchorInjectivity++}
 out.markedWords++;}out.sources++}
 for(let n=1n;n<=131071n;n+=2n){let d=v(n+5n,2n),h=Math.floor((d-1)/3),x=n;for(let j=0;j<h;j++){let b=block(x);ok(b.r===2&&b.s===1,"negative shadow");x=b.y;ok((x+5n)*pow(8n,j+1)===(n+5n)*pow(9n,j+1),"negative displacement")}let b=block(x);ok(!(b.r===2&&b.s===1),"exact exit");out.shadowCases++;
 if(h&&d%3===2){let u=(n+5n)/pow(2n,d);ok(b.r===2+v(pow(9n,h)*u-1n,2n),"phase exit");out.exitCases++}}
 for(let h=1;h<=40;h++){let n=4n*pow(8n,h)-5n,x=n;for(let j=0;j<h;j++){let b=block(x);ok(b.r===2&&b.s===1,"family shadow");x=b.y}ok(x===4n*pow(9n,h)-5n,"family endpoint");ok(block(x).r===5+v(BigInt(h),2n),"LTE exit");ok((n%3n===0n)===(h%2===1),"root parity");if(h<=9&&h%2)out.rootFamilies.push([h,n.toString(),x.toString(),block(x).r])}
 // terminal construction: solve y=G^t(1) with 8^h(y+5) = 5*9^h mod 3^(2h+H)
 for(let h=1;h<=5;h++){let H=2,A=pow(8n,h),Q=pow(9n,h),M=Q*pow(3n,H),y=1n,t=0;while((A*(y+5n)-5n*Q)%M!==0n){y=(4n*y+1n)%M;t++;ok(BigInt(t)<M,"odometer")}let yy=(pow(4n,t+1)-1n)/3n;while(A*(yy+5n)<=5n*Q||yy===1n){t+=Number(M);yy=(pow(4n,t+1)-1n)/3n}let n=A*(yy+5n)/Q-5n;ok(n%9n===0n&&n%4n===3n,"lane");let x=n;for(let j=0;j<h;j++){let b=block(x);ok(b.r===2&&b.s===1&&x>1n,"terminal shadow");x=b.y}ok(x===yy&&block(x).y===1n,"terminal");out.horizon.push([h,H,t,n.toString(2).length])}
 // finite exact asynchronous lane census, no reliance on termination
 let N=131071n,ns=[];for(let n=3n;n<=N;n+=12n)ns.push(n);
 let histories=[ns],live=new Set(ns.slice(1)),owners=new Map(ns.map(n=>[n,n]));
 for(let h=1;h<=12;h++){let row=histories[h-1].map(n=>block(n).y);histories.push(row);for(let i=0;i<ns.length;i++){let n=ns[i],y=row[i];if(!owners.has(y)||owners.get(y)>n)owners.set(y,n)}for(let i=1;i<ns.length;i++)if(live.has(ns[i])&&histories.some(z=>owners.get(z[i])<ns[i]))live.delete(ns[i]);out.finiteHorizon.push([h,live.size,[...live].slice(0,5).map(String)])}
 return out;
}
console.log(JSON.stringify(probe(),null,2));
