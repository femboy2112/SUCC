// Exact rational layer decomposition checked against every subset pressure cut.
function pressureLayersProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const gcd=(a,b)=>{a=a<0?-a:a;b=b<0?-b:b;while(b)[a,b]=[b,a%b];return a||1};
 function F(a,b=1){ck(Number.isSafeInteger(a)&&Number.isSafeInteger(b)&&b>0,"exact rational input");const g=gcd(a,b);return [a/g,b/g]}
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]);
 const cmp=(a,b)=>Math.sign(a[0]*b[1]-b[0]*a[1]),zero=F(0);
 function sums(w,mask){let p=0;for(let i=0;i<w.length;i++)if(mask>>i&1)p+=w[i];return p}
 function neigh(nb,mask,Y){let b=0;for(let i=0;i<nb.length;i++)if(mask>>i&1)b|=nb[i]&Y;return b}
 function solve(nb,P,Q){
   let X=(1<<P.length)-1,Y=(1<<Q.length)-1;
   let e=0,rows=0,blocks=[],load=Q.map(()=>zero),old=null;
   for(let i=0;i<nb.length;i++){if(!nb[i]){e+=P[i];X&=~(1<<i)}}
   while(X){
     let max=zero,S=0;
     for(let A=X;A;A=(A-1)&X){
       let B=neigh(nb,A,Y);ck(B!==0,"positive remaining row has capacity");
       let r=F(sums(P,A),sums(Q,B)),v=cmp(r,max);
       if(v>0){max=r;S=A}else if(!v)S|=A;
     }
     let B=neigh(nb,S,Y);
     ck(cmp(F(sums(P,S),sums(Q,B)),max)===0,"union is maximal density");
     if(old)ck(cmp(max,old)<0,"strictly descending layers");
     for(let A=S;A;A=(A-1)&S)ck(cmp(F(sums(P,A)),mul(max,F(sums(Q,neigh(nb,A,B)))))<=0,"layer Hall");
     for(let j=0;j<Q.length;j++)if(B>>j&1)load[j]=mul(max,F(Q[j]));
     blocks.push({S,B,r:max});X&=~S;Y&=~B;old=max;rows++;
   }
   ck(cmp(load.reduce(add,zero),F(P.reduce((a,b)=>a+b,0)-e))===0,"retained mass");
   return {load,blocks,e};
 }
 let sheets=0,thresholds=0,layers=0,empty=0,energy=0,holdouts=0;
 function test(nb,P,Q){
   const a=solve(nb,P,Q);sheets++;layers+=a.blocks.length;if(a.e)empty++;
   let cs=[zero,F(1,4),F(1,2),F(1),F(3,2),F(2),F(4),F(16),...a.blocks.map(b=>b.r)];
   // Include every affine breakpoint and interior between adjacent pressure levels.
   let ordered=[zero,...a.blocks.map(b=>b.r)].sort(cmp);
   for(let i=1;i<ordered.length;i++)cs.push(mul(add(ordered[i-1],ordered[i]),F(1,2)));
   for(let c of cs){
    let D=zero;
    for(let S=1;S<(1<<P.length);S++){let d=sub(F(sums(P,S)),mul(c,F(sums(Q,neigh(nb,S,(1<<Q.length)-1)))));if(cmp(d,D)>0)D=d;}
    let p=F(a.e);
    for(let j=0;j<Q.length;j++){let t=sub(a.load[j],mul(c,F(Q[j])));if(cmp(t,zero)>0)p=add(p,t)}
    ck(cmp(D,p)===0,"one equilibrium minimizes every hinge");thresholds++;
   }
   let E=zero,integral=zero;
   for(let j=0;j<Q.length;j++){let r=mul(a.load[j],F(1,Q[j]));E=add(E,mul(F(Q[j]),mul(r,r)));integral=add(integral,mul(F(Q[j],2),mul(r,r)))}
   ck(cmp(E,mul(F(2),integral))===0,"finite pressure area");energy++;
   return a;
 }
 for(let mask=0;mask<512;mask++){
  let nb=Array.from({length:3},(_,i)=>(mask>>(3*i))&7);
  for(let [P,Q] of [[[1,1,1],[1,1,1]],[[1,2,3],[1,2,3]],[[3,2,1],[2,2,2]],[[1,1,3],[2,1,1]]])test(nb,P,Q);
 }
 let seed=137;
 function rnd(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed}
 for(let k=0;k<500;k++){
   let nb=Array.from({length:6},()=>rnd()%32),P=Array.from({length:6},()=>1+rnd()%5),Q=Array.from({length:5},()=>1+rnd()%5);test(nb,P,Q);holdouts++;
 }
 const fixture=test([1,3,6],[3,2,1],[1,2,3]);
 return {sheets,thresholds,layers,empty,energy,holdouts,fixture};
}
console.log(JSON.stringify(pressureLayersProbe(),null,2));
