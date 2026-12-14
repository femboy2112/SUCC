// Exact prefix and ternary-mark preserving ordered carry projection.
function laneConeProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 function run(n,m){let x=n,B=0n,X=1n,G=1n,s=0,w=0;for(let j=0;j<m;j++){let e=Number(x%2n);w|=e<<j;B=(e?3n:1n)*B+BigInt(e)*X;X*=2n;G*=e?3n:1n;s+=e;x=T(x)}return {n,x,B,G,s,w}}
 let checks=0,laneChecks=0,laneWitnesses=0,rows=[];
 for(let m=2;m<=17;m++){
  let X=1n<<BigInt(m),bank=[],records=new Map(),groups=new Map();
  for(let n=X;n<2n*X;n++){
   let a=run(n,m);bank.push(a);
   if((a.w&3)!==3)continue;
   let key=a.s+","+(a.B%(3n*a.G)),b=records.get(key);
   if(!b||a.B>b.B)records.set(key,a);
   if(n%12n===3n){
    let key2=a.s+","+a.x;if(!groups.has(key2))groups.set(key2,n);
   }
  }
  let total=0,survive=0;
  for(let a of bank)if(a.n%12n===3n){
   let b=records.get(a.s+","+(a.B%(3n*a.G))),n=a.n-(b.B-a.B)/a.G;
   ck(n===b.n&&X<=n&&n<=a.n&&n%12n===3n,"same lane minimum");
   ck(groups.get(a.s+","+a.x)===n&&run(n,m).x===a.x,"exact lane future");
   total++;survive+=Number(n===a.n);laneChecks++;
   if(n<a.n)laneWitnesses++;
  }
  rows.push({m,total,records:survive,lower:total-survive});
  if(m<=12)for(let L=1;L<=Math.min(3,m);L++)for(let t=0;t<=2;t++){
   let Q=3n**BigInt(t),mask=(1<<L)-1,max=new Map(),actual=new Map();
   for(let a of bank){
    let key=(a.w&mask)+","+a.s+","+(a.B%(a.G*Q)),b=max.get(key);
    if(!b||b.B<a.B)max.set(key,a);
    let key2=(a.w&mask)+","+a.s+","+a.x+","+(a.n%Q);
    if(!actual.has(key2))actual.set(key2,a.n);
   }
   for(let a of bank){
    let b=max.get((a.w&mask)+","+a.s+","+(a.B%(a.G*Q)));
    let n=a.n-(b.B-a.B)/a.G;
    ck(n===b.n&&n>=X&&n<=a.n&&(a.n-n)%(Q*(1n<<BigInt(L)))===0n,"prefix ternary lock");
    ck(n===actual.get((a.w&mask)+","+a.s+","+a.x+","+(a.n%Q)),"direct minimum");
    checks++;
   }
  }
 }
 return {checks,laneChecks,laneWitnesses,rows};
}
console.log(JSON.stringify(laneConeProbe(),null,2));
