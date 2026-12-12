// Exact six-cell normalization, reversible radix transport, and source-anchored compiler.
function pentadicGateProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const mod=(a,m)=>(a%m+m)%m;
 const T=n=>n%2n?(3n*n+1n)/2n:n/2n;
 const P=(q,c)=>{let a=3*q+c;return [a%2,Math.floor(a/2)]};
 const back=(r,c)=>{let a=2*c+r;return [Math.floor(a/3),a%3]};
 const perm=a=>{let [r,c]=P(Math.floor(a/3),a%3);return 3*r+c};
 let gateChecks=0,reflectionChecks=0,rotationChecks=0,radixChecks=0,carryChecks=0,inverseChecks=0,runChecks=0,sourceChecks=0,portChecks=0,aliasChecks=0,allFiveChecks=0;
 for(let a=0;a<6;a++){
  const q=Math.floor(a/3),c=a%3,[r,d]=P(q,c),[u,v]=back(r,d);
  ck(u===q&&v===c&&3*q+c===2*d+r,"local reversible gate");gateChecks++;
  let [rr,dd]=P(1-q,2-c);ck(rr===1-r&&dd===2-d&&perm(5-a)===5-perm(a),"reflection");reflectionChecks++;
  ck(perm(perm(perm(perm(a))))===a&&perm(a)===(a===5?5:3*a%5),"rotation");
  if(a>0&&a<5)ck(perm(perm(a))===5-a,"interior half turn");rotationChecks++;
 }
 function multiply(x,b,c0){
  let c=c0,r=0n,previous=null,runs=0,active=0,changes=0;
  for(let j=0;j<b;j++){
   let q=Number((x>>BigInt(j))&1n),a=3*q+c,[v,d]=P(q,c);
   if(q!==previous){runs++;if(previous!==null){changes++;ck(a!==0&&a!==5,"change active")}}
   if(a!==0&&a!==5)active++;
   r|=BigInt(v)<<BigInt(j);
   c=d;previous=q;
   ck(r+(BigInt(c)<<BigInt(j+1))===3n*(x% (1n<<BigInt(j+1)))+BigInt(c0),"prefix invariant");carryChecks++;
  }
  ck(changes<=active&&active<=2*runs,"activity bound");runChecks++;
  return {y:r+(BigInt(c)<<BigInt(b)),r,c,active};
 }
 for(let b=0;b<=12;b++)for(let x=0n;x<(1n<<BigInt(b));x++)for(let c=0;c<3;c++){
  let a=multiply(x,b,c);
  ck(a.y===3n*x+BigInt(c),"multiply");
  let v=multiply((1n<<BigInt(b))-1n-x,b,2-c);
  ck(a.y+v.y===3n*(1n<<BigInt(b))-1n,"whole register reflection");
  let out=a.r,d=a.c,y=0n;
  for(let j=b-1;j>=0;j--){
   let [q,cc]=back(Number((out>>BigInt(j))&1n),d);
   y|=BigInt(q)<<BigInt(j);d=cc;
  }
  ck(y===x&&d===c,"reverse stream");inverseChecks++;
 }
 function divide(q,z,s){
  let c=0n,bit=q,p=3n**BigInt(s);
  for(let j=0;j<s;j++){
   p/=3n;let tr=Number(z/p%3n),[r,d]=P(bit,tr);
   ck(3*bit+tr===2*d+r,"same gate in ternary direction");
   c=3n*c+BigInt(d);bit=r;radixChecks++;
  }
  ck(3n**BigInt(s)*BigInt(q)+z===2n*c+BigInt(bit),"division");return [c,bit];
 }
 function compiler(n,steps){
  let z=0n,s=0,G=1n,w=0n,B=0n,actual=n,history=[];
  for(let j=0;j<steps;j++){
   let q=Number((n>>BigInt(j))&1n),old=z,oldG=G,[r,e]=divide(q,z,s);
   ck(e===Number(actual&1n),"source parity");
   z=e?3n*r+2n:r;G*=e?3n:1n;s+=e;
   B=(e?3n:1n)*B+BigInt(e)*(1n<<BigInt(j));w|=BigInt(e)<<BigInt(j);
   actual=T(actual);
   const M=1n<<BigInt(j+1);
   ck(z>=0n&&z<G&&actual===G*(n>>BigInt(j+1))+z,"compiler exact endpoint");
   ck(M*z===G*(n%M)+B,"affine provenance");
   const rr=e?(z-2n)/3n:z;
   ck(!e||z%3n===2n,"append guard");
   const u=2n*rr+BigInt(e);
   ck(u/oldG===BigInt(q)&&u%oldG===old,"reverse compiler");
   sourceChecks++;
   if(n>0n&&j+1>=n.toString(2).length){
    ck(G>=3n&&actual===z&&mod(M*z-B,G)===0n,"ternary halt relay");
    ck((mod(B-M,G)===0n)===(actual===1n),"halt congruence");portChecks++;
   }
   history.push({q,e,s,z:z.toString(),actual:actual.toString()});
  }
  return {z,s,w,history};
 }
 let parityBijections=0;
 for(let b=1;b<=10;b++){
  let seen=new Set();
  for(let n=0n;n<(1n<<BigInt(b));n++){
   let a=compiler(n,b);let key=String(a.w);
   ck(!seen.has(key),"parity injective");seen.add(key);
  }
  ck(seen.size===2**b,"parity onto");parityBijections++;
 }
 for(let n=1n;n<=4095n;n++)compiler(n,n.toString(2).length+12);
 for(let b=1;b<=64;b++){
  let n=(1n<<BigInt(b))-1n,z=0n;
  for(let j=0;j<b;j++){
   let G=3n**BigInt(j),[r,e]=divide(1,z,j);
   ck(z===G-1n&&r===G-1n&&e===1,"maximal five rail");
   z=3n*r+2n;
   ck(z===3n*G-1n,"maximal append");allFiveChecks++;
  }
  let x=n;for(let j=0;j<b;j++)x=T(x);
  ck(x===z,"literal growth rail");
 }
 let mutantChecks=0;
 for(let a=3;a<=15;a+=2){
  for(let q=0;q<2;q++)for(let c=0;c<a;c++){
   let u=a*q+c,r=u%2,d=Math.floor(u/2),p=a*r+d;
   ck(p===(u===2*a-1?u:(a*u)%(2*a-1)),"general shuffle");mutantChecks++;
  }
  ck(((a+1)/2===a-1)===(a===3),"maximal carry selection");
 }
 for(let b=1;b<=8;b++)for(let v=0n;v<(1n<<BigInt(b));v++){
  let x=v+(1n<<BigInt(b)),y=x+(1n<<BigInt(b)),a=compiler(x,b),c=compiler(y,b);
  ck(a.z===c.z&&a.w===c.w&&BigInt(c.history.at(-1).actual)-BigInt(a.history.at(-1).actual)===3n**BigInt(a.s),"high source alias");aliasChecks++;
 }
 return {gateChecks,reflectionChecks,rotationChecks,carryChecks,inverseChecks,runChecks,radixChecks,sourceChecks,portChecks,parityBijections,aliasChecks,allFiveChecks,mutantChecks,example3:compiler(3n,5).history};
}
console.log(JSON.stringify(pentadicGateProbe(),null,2));
