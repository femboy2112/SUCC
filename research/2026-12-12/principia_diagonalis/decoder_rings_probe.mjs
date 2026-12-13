// Exact periodic decoder, multiplier controls, and denominator-charge tests.
function decoderProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const frac=(a,b)=>{if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const eq=([a,b],[c,d])=>a===c&&b===d;
 const mod=(a,m)=>(a%m+m)%m;
 const inv=(a,M)=>{if(M===1n)return 0n;let r=a,s=M,u=1n,v=0n;while(s){let k=r/s;[r,s]=[s,r-k*s];[u,v]=[v,u-k*v]}ck(r===1n,"unit");return mod(u,M)};
 const pw=(a,p)=>a**BigInt(p);
 const parity=x=>Number(mod(x[0],2n));
 const T=([a,b],h)=>parity([a,b])?frac(h*a+b,2n*b):frac(a,2n*b);
 const I=([a,b],e,h)=>e?frac(2n*a-b,h*b):frac(2n*a,b);
 const wordVal=w=>w.reduce((a,e)=>2n*a+BigInt(e),0n);
 const data=(w,h)=>{let B=0n,A=1n,P=1n;for(let e of w){let g=e?h:1n;B=g*B+BigInt(e)*P;A*=g;P*=2n}return {B,A,P,D:P-A}};
 const ord=(D)=>{let p=1,x=2n%D;while(x!==1n){x=2n*x%D;p++}return p};
 let pure=0,rotations=0,preperiods=0,denomChecks=0,chargeChecks=0,obstructionChecks=0,paramChecks=0,dyadic=0;
 const layers=[], examples={};
 for(let p=1;p<=12;p++){
   let n=0,integer=0,positive=0,negative=0,zero=0;
   for(let k=0;k<2**p;k++){
     let w=Array.from({length:p},(_,i)=>(k>>(p-1-i))&1);
     if(Array.from({length:p-1},(_,i)=>i+1).some(j=>p%j===0&&w.every((e,i)=>e===w[i%j])))continue;
     let Q=pw(2n,p)-1n, Dphase=Q/gcd(BigInt(k),Q);
     if(p>1)ck(ord(Dphase)===p,"phase order");
     for(let h of [1n,3n,5n,7n]){
       let {B,D}=data(w,h),x=frac(B,D),y=x;
       ck(x[1]%2n===1n&&gcd(x[1],h)===1n,"cycle denominator");
       let a=x[1];ck((D%a)===0n,"denominator divides determinant");
       ck(mod(a*B,D<0n?-D:D)===0n,"forcing class order");
       if(a>1n){
         let g=gcd(D,B);ck(a*g===(D<0n?-D:D),"minimal order");
       }
       obstructionChecks++;
       for(let j=0;j<p;j++){
         ck(parity(y)===w[j]&&y[1]===a,"marked cycle");
         let ww=w.slice(j).concat(w.slice(0,j)),d=data(ww,h);
         ck(eq(y,frac(d.B,d.D)),"rotation decode");
         y=T(y,h);rotations++;
       }
       ck(eq(x,y),"exact cycle");paramChecks++;
       if(h===1n)ck(eq(x,frac(wordVal(w.slice().reverse()),Q)),"binary base reflection");
       if(h===3n){
         pure++;n++;if(a===1n)integer++;
         if(x[0]>0n)positive++;else if(x[0]<0n)negative++;else zero++;
         if(p<=7&&[3n,5n,7n,15n,127n].includes(Dphase)){
           let key=Dphase.toString();
           if(!examples[key])examples[key]=[];
           if(examples[key].length<10)examples[key].push({word:w.join(""),value:x.map(String).join("/"),q:String(a),D:String(D)});
         }
         // Full preperiod completion up to 3 for all primitive periods <= 8.
         if(p<=8)for(let m=1;m<=3;m++)for(let u=0;u<2**m;u++){
           let v=Array.from({length:m},(_,i)=>(u>>(m-1-i))&1);
           if(v[m-1]===w[p-1])continue;
           let X=x;for(let j=m-1;j>=0;j--)X=I(X,v[j],3n);
           let q=X[1],d=0;while(q%3n===0n){q/=3n;d++}
           ck(q===a,"conserved core");
           let z=X,prev=d;
           for(let j=0;j<m;j++){
             ck(parity(z)===v[j],"preperiod parity");
             let t=T(z,3n),b=t[1],de=0;while(b%3n===0n){b/=3n;de++}
             ck(b===a&&de===Math.max(0,prev-v[j]),"debt transfer");
             prev=de;z=t;denomChecks++;
           }
           ck(eq(z,x),"preperiod anchor");
           // Exact reduced phase denominator, non-dyadic only.
           if(p>1){let r=frac(wordVal(v)*Q+BigInt(k),pw(2n,m)*Q);ck(r[1]===pw(2n,m)*Dphase,"phase preperiod");}
           else dyadic++;
           preperiods++;
         }
       }
     }
   }
   layers.push({p,points:n,integral:integer,positive,negative,zero});
 }
 for(let b=1n;b<=101n;b+=2n)for(let a=-120n;a<=120n;a++){
   let x=frac(a,b),y=T(x,3n),q=x[1],r=y[1],d=0,e=0;
   while(q%3n===0n){q/=3n;d++}while(r%3n===0n){r/=3n;e++}
   ck(q===r&&e===Math.max(0,d-parity(x)),"rational charge");chargeChecks++;
 }
 const w=[1,1,1,0,0,0,0];
 const vals=[1n,3n,5n,7n].map(h=>({h:String(h),x:frac(data(w,h).B,data(w,h).D).map(String).join("/"),det:String(data(w,h).D)}));
 return {pure,rotations,preperiods,denomChecks,chargeChecks,obstructionChecks,paramChecks,dyadic,layers,examples,mutant:vals};
}
console.log(JSON.stringify(decoderProbe(),null,2));
