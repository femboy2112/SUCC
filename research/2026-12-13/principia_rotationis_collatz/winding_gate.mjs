// Exact independent inverse gap-word compiler, finite weighted winding certificates and long shadow controls.
function probe(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const mod=(a,b)=>(a%b+b)%b;
 const inv=(a,b)=>{let t=0n,u=1n,v=b,w=a;while(w){let q=v/w;[t,u]=[u,t-q*u];[v,w]=[w,v-q*w]}ok(v===1n,"unit");return mod(t,b)};
 const next=x=>{let z=3n*x+1n,k=0;while(z%2n===0n){z/=2n;k++;}return [z,k]};
 const oddpart=n=>{while(n%2n===0n)n/=2n;return n};
 const bitlen=x=>x.toString(2).length;
 let checks=0,bankEntries=0,weightedCases=0,hostile=0;
 const outputs=[];
 for(let H0 of [31,63,127])for(let J of [1,3,5,6]){
  const H=BigInt(H0),cap=bitlen(H)+2*J,seen=new Map();
  function visit(w,B,C,K){
   if(w.length===J){
    bankEntries++;const A=1n<<BigInt(K),M=2n*A,r=mod((A-C)*inv(B,M),M);
    ok(r%2n===1n,"odd residue");
    for(let x=r;x<=H;x+=M){
      let y=(B*x+C)/A;ok(y*A===B*x+C&&y%2n===1n&&!seen.has(String(x)),"legal unique");
      seen.set(String(x),{y,w,K});
    }
    return;
   }
   for(let a=1;K+a+J-w.length-1<=cap;a++)visit([...w,a],3n*B,3n*C+(1n<<BigInt(K)),K+a);
  }
  visit([],1n,0n,0);
  ok(seen.size===(H0+1)/2,"all odd labels");
  for(let x=1n;x<=H;x+=2n){let z=x,ks=[];for(let j=0;j<J;j++){let [y,k]=next(z);z=y;ks.push(k);}
    let v=seen.get(String(x));ok(v.y===z&&String(v.w)===String(ks),"literal comparison");checks++;}
  for(let M of [3n,5n]){
   let norm=0n,raw=0n,G=1n<<64n,passed=0;
   for(let n=1n;n<=H;n++){
    let w=G/((2n*n-1n)**2n);norm+=w;let x=oddpart(n),v=seen.get(String(x)),k=0,pass=x>=M;
    for(let i=0;i<J;i++){k+=v.w[i];pass=pass&&(M**BigInt(i+2)*(1n<<BigInt(k))<=(3n*M+1n)**BigInt(i+1)*x)}
    if(pass){raw+=w;passed++}
    else {let y=x,hit=y<M;for(let i=0;i<J;i++){[y]=next(y);hit=hit||y<M;}ok(hit,"wind exclusion implies root or small hit");}
   }
   // upper of raw weighted head + integral tail, divided by lower norm
   const td=2n*(2n*H-1n);
   const num=(raw+BigInt(passed))*td+G,den=norm*td;
   outputs.push({H:H0,J,M:Number(M),passed,upperNumerator:String(num),upperDenominator:String(den)});
   weightedCases++;
  }
 }
 // Genuine high positive finite shadows of -1 pass the filter for arbitrarily many ticks.
 for(let J of [8,16,32,64,128]){
   let x=(1n<<BigInt(J+2))-1n,y=x,K=0;
   for(let i=1;i<=J;i++){let k;[y,k]=next(y);K+=k;ok(k===1&&y>=3n&&3n**BigInt(i+1)*(1n<<BigInt(K))<=10n**BigInt(i)*x,"high finite shadow");hostile++;}
 }
 return {checks,bankEntries,weightedCases,hostile,outputs};
}
console.log(JSON.stringify(probe(),null,2));
