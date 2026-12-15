// Run: node root_compiler_probe.mjs
function probe(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const pow=(a,k)=>a**BigInt(k);
 function C(n){let z=3n*n+1n;while(z%2n===0n)z/=2n;return z}
 function gap(n){let z=3n*n+1n,a=0;while(z%2n===0n){a++;z/=2n}return a}
 function L(y){for(let a=1;a<=6;a++){let z=pow(2n,a)*y-1n;if(z%9n===0n)return z/3n}throw Error("unit")}
 function minRoot(y,d,lane=false){
  if(d===1){
   if(lane)return y%9n===5n?(2n*y-1n)/3n:null;
   return L(y);
  }
  let best=null;
  for(let a=1;a<=2*3**d;a++){let num=pow(2n,a)*y-1n;if(num%3n!==0n)continue;let z=num/3n;if(z%3n===0n)continue;let w=minRoot(z,d-1,lane);if(w!==null&&(best===null||w<best))best=w}
  return best;
 }
 // two different implementations: direct finite source enumeration vs inverse compiler.
 let H=65535n, maps=Array.from({length:3},()=>new Map()),lanes=Array.from({length:3},()=>new Map());
 for(let n=3n;n<=H;n+=6n){let z=n;for(let d=0;d<3;d++){z=C(z);if(!maps[d].has(z))maps[d].set(z,n);if(n%12n===3n&&!lanes[d].has(z))lanes[d].set(z,n)}}
 let out={rootChecks:0,lanes:[],minima:[],rootRail:0,depth3Checks:0,phaseControls:[],descent:[],horizon:[]};
 for(let y=1n;y<8192n;y+=2n)if(y%3n!==0n){let n=L(y);ck(n%6n===3n&&C(n)===y&&gap(n)<=6,"root");let next=L(C(y));ck(C(next)===C(C(n)),"conjugacy");for(let j=0;j<3;j++){n=64n*n+21n;ck(C(n)===y,"root rail");out.rootRail++}out.rootChecks++}
 for(let d=1;d<=3;d++){let counts=[0,0];for(let y=1n;y<=(d===3?255n:4095n);y+=2n)if(y%3n!==0n){for(let l=0;l<=1;l++){let v=minRoot(y,d,!!l),expected=(l?lanes:maps)[d-1].get(y);ck((v!==null&&v<=H?v:undefined)===expected,"minimum oracle "+d+" "+y+" "+l);if(v!==null){let z=v;for(let j=0;j<d;j++)z=C(z);ck(z===y&&v%6n===3n&&(!l||v%12n===3n),"witness")}counts[l]++}}out.minima.push([d,...counts])}
 // Aperiodic exact horizon counterfamily with an explicit terminal inverse word.
 // n+1=2^(h+1)*q, n=0 mod3^h, first h accelerated gaps one.
 // choose terminal J_t=(4^t-1)/3 with y=C^h(n)=2*3^h*q-1.
 // require y=2^? actually y=2*3^h*q-1, then q=(y+1)/(2*3^h) odd, and n=0 mod3^h.
 // use FO-04 endpoint G^j(1) with specified residue modulo 3^(2h) and odd binary class y=1 mod4 automatic for G^j(1), while required y=1 mod4 iff q odd.
 for(let h=1;h<=7;h++){
   let B=pow(3n,h),mod=B*B, A=pow(2n,h);
   // y=(B*n+B-A)/A; integrality and n mod3^h iff A*y=B-A mod B^2.
   let ymod=1n%mod,t=0;while((A*ymod-(B-A))%mod!==0n){ymod=(4n*ymod+1n)%mod;t++;ck(t<Number(mod),"odometer")}
   // choose h up to 5 materialize; larger classes verified modularly, avoid giant numbers
   if(h<=5){let y=1n;for(let j=0;j<t;j++)y=4n*y+1n;while(A*y<=B-A){for(let j=0;j<Number(mod);j++)y=4n*y+1n}
     let n=(A*y-(B-A))/B;ck(n%pow(3n,h)===0n&&n%4n===3n,"lane");
     let z=n;for(let j=0;j<h;j++){ck(gap(z)===1,"growth");z=C(z)}ck(z===y&&C(y)===1n,"terminal");
     out.horizon.push([h,t,n.toString(2).length,n<1000000n?n.toString():null])
   }else out.horizon.push([h,t,null,null]);
 }
 // scope: compare smaller roots sharing endpoint at equal or unequal accelerated time <=h
 for(let n of [3n,9n,15n,21n,27n,33n,39n,45n,63n,81n,117n,243n,729n]){
  let z=n,mins=[];for(let d=1;d<=3;d++){z=C(z);let eq=minRoot(z,d,false),lane=minRoot(z,d,true);mins.push([d,z.toString(),eq.toString(),lane===null?null:lane.toString()])}out.phaseControls.push([n.toString(),mins])
 }
 return out;
}
console.log(JSON.stringify(probe(),null,2));
