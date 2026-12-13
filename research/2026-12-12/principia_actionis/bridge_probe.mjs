// Actual integer bridge and prefix-code controls, finite cases only.
function probe(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const mod=(x,m)=>(x%m+m)%m;
 const T=(x,a=3n)=>x%2n?(a*x+1n)/2n:x/2n;
 let wordCases=0,seedCases=0,chronologyChecks=0,reportChecks=0,partialJointCases=0,optimalTrees=0,delayCases=0;
 function mceil(d){let m=0;while((1<<m)<d)m++;return m}
 function minPath(d){let memo=[0,0];for(let n=2;n<=d;n++){let best=Infinity;for(let a=1;a<n;a++)best=Math.min(best,n+memo[a]+memo[n-a]);memo.push(best);}return memo[d];}
 for(let d=1;d<=100;d++){let m=mceil(d);ok(minPath(d)===(m===0?0:d*m-(2**m-d)),"optimal tree");optimalTrees++;}
 for(let mult of [3,5]){
  let A=BigInt(mult);
  for(let L=0;L<=6;L++){
   let P=1n<<BigInt(L);
   for(let v=1n;v<=P;v++){
    let base=v,word=[],counts=[0];
    for(let j=0;j<L;j++){let e=Number(base%2n);word.push(e);counts.push(counts[j]+e);base=T(base,A)}
    let s=counts[L];
    for(let k=1;k<=3;k++){
     let D=mult**k,DD=BigInt(D),m=mceil(D),paths=[];
     for(let h=0;h<D;h++){
      let x=v+P*BigInt(h),a=x,values=[x];
      for(let j=0;j<L;j++){ok(Number(a%2n)===word[j],"same word");a=T(a,A);values.push(a);chronologyChecks++;}
      ok(a===base+A**BigInt(s)*BigInt(h),"affine endpoint");
      let bits="",y=a;for(let j=0;j<m;j++){bits+=String(y%2n);y=T(y,A)}
      paths.push({h,values,bits});seedCases++;
     }
     for(let t=0;t<=L;t++){
      let d=mult**Math.min(k,counts[t]),C=D/d,M=mceil(d);
      let sumDepth=0;
      for(let j=0;j<=M;j++){
       let groups=new Map(),pow=2**j;
       for(let p of paths){
        let z=mod(p.values[t],DD).toString(),key=z+":"+p.bits.slice(0,j);
        if(!groups.has(key))groups.set(key,[]);
        groups.get(key).push(p.h);
        reportChecks++;
       }
       let nCells=C*Math.min(d,pow);
       ok(groups.size===nCells,"joint support");
       ok(groups.size===D ? pow>=d : pow<d,"sharp depth");
       for(let v of groups.values()){
        ok(v.every(h=>h%(C*pow)===v[0]%(C*pow)),"CRT fiber");
        ok(v.length===Math.floor(d/pow)||v.length===Math.ceil(d/pow),"balanced");
        if(v.length===1 && j===Math.max(0,M-1))sumDepth++;
       }
       partialJointCases++;
      }
      let expected=M===0?0:D*M-C*(2**M-d);
      let actual=M===0?0:D*M-sumDepth;
      ok(actual===expected,"adaptive chronological length");
     }
     wordCases++;
    }
   }
  }
 }
 // All-odd input capacity and arbitrary delay: exact integer height.
 for(let L of [1,2,5,12,35,64])for(let k=1;k<=Math.min(L,6);k++){
   let P=2n**BigInt(L),D=3n**BigInt(k),H=P*D-1n;
   ok((H+1n)/P===D&&(H)/P===D-1n,"sharp height bound");
   let x=P-1n,y=2n*P-1n;
   for(let j=0;j<L;j++){ok(x%2n===y%2n&&x%2n===1n,"delay");x=T(x);y=T(y);}
   ok(x%2n!==y%2n,"first return");delayCases++;
 }
 return {wordCases,seedCases,chronologyChecks,reportChecks,partialJointCases,optimalTrees,delayCases};
}
console.log(JSON.stringify(probe(),null,2));
