// Exact isolated four-gate code and higher ternary source-digit checks.
function sourceDigitProbe(){
 const ck=(v,m)=>{if(!v)throw Error(m)};
 const mod=(x,M)=>(x%M+M)%M;
 const inv=(x,M)=>{let a=x,b=M,u=1n,v=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}ck(a===1n,"unit inverse");return mod(u,M)};
 let nibble=0,words=0,anchors=0,leaves=0,decodes=0;
 for(let a=0;a<6;a++){let z=a,r=0;for(let j=0;j<4;j++){let e=z%2,q=(z+5*e)/2;ck(Number.isInteger(q),"five ledger");r+=e*2**j;z=q;}ck(z===a&&r===3*a,"four-clock nibble");nibble++;}
 for(let b=1;b<=12;b++)for(let w=0;w<2**b;w++){
  let P=1n<<BigInt(b),G=1n,B=0n;
  for(let j=0;j<b;j++){let e=(w>>j)&1;B=BigInt(1+2*e)*B+BigInt(e)*(1n<<BigInt(j));G*=BigInt(1+2*e)}
  let z=mod(B*inv(P,G),G),x=(P*z-B)/G;
  ck(x>=0n&&x<P&&P*z===G*x+B,"closed word decoder");decodes++;
  let y=x;
  for(let j=0;j<b;j++){let e=(w>>j)&1;ck(Number(y%2n)===e,"legal word");y=e?(3n*y+1n)/2n:y/2n;}
  ck(y===z,"decoded endpoint");words++;
  if(x%3n===0n&&x>0n)leaves++;
  for(let r=1;r<=5;r++){
   let Q=3n**BigInt(r),h=mod(B*inv(P,G*Q),G*Q),d=(h-z)/G;
   ck(d>=0n&&d<Q&&mod(P*d+x,Q)===0n,"higher ternary source digit");
   ck((d===0n)===(x%Q===0n),"leaf class");
   anchors++;
  }
 }
 return {nibble,words,anchors,leaves,decodes};
}
console.log(JSON.stringify(sourceDigitProbe(),null,2));
