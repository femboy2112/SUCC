// Run: node signal_probe.js. Certified bin enclosure, exact carries and descriptive entropy.
function signalProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},mod=(a,m)=>((a%m)+m)%m,ceil=(a,b)=>(a+b-1n)/b,floor=(a,b)=>a>=0n?a/b:-ceil(-a,b);
 function inv(a,b){let r=b,s=mod(a,b),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,b)}
 const Bs=[1021,4099,16387],d=16,M=2*Bs.at(-1)+d+32,bits=4*(M+4),R=1n<<80n,P=[4n,0n,0n,-2n,-1n,-1n,0n,0n];
 function force(n){const t=BigInt(n),a=8n*t-7n,b=8n*t-4n,c=8n*t-3n,e=8n*t-2n;return [4n*b*c*e-2n*a*c*e-a*b*e-a*b*c,a*b*c*e]}
 let lo=0n;for(let n=1;n<=M;n++){let [a,b]=force(n);ok(a>0n,"positive");lo+=((1n<<BigInt(bits-4*n))*a)/b}
 const [a,b]=force(M+1),width=BigInt(M)+ceil((1n<<16n)*a,15n*b),mult=16n**BigInt(d)-1n,prod=lo*mult,w=width*mult;
 function depth(n){let k=0,q=1n;while(5n*q<=8n*BigInt(n)){q*=5n;k++}return{k,q}}
 const H=(counts,N)=>{let s=0;for(const c of counts.values())if(c){let p=c/N;s-=p*Math.log(p)}return s};
 const rows=[];let checked=0,totalAmbiguous=0;
 for(const B of Bs){
   const T=depth(B).q/5n,end=2*B+d-1,Q=depth(end).q,xs=[0n],edge=new Int32Array(end+1);let x=0n;
   for(let n=1;n<=end;n++){
     let s=0n;for(let j=0;j<8;j++)if(P[j]){let m=8n*BigInt(n-1)+BigInt(j+1);if(m%T)continue;let v=Q;while(m%5n===0n){m/=5n;v/=5n}s+=P[j]*v*inv(m,Q)}
     x=mod(16n*x+s,Q);xs.push(x);edge[n]=edge[n-1]+Number(8n*BigInt(n)/T!==8n*BigInt(n-1)/T||depth(n).k!==depth(n-1).k)
   }
   const pad=1n+ceil(w*R,1n<<BigInt(bits-4*(2*B-1)))+ceil(R*16n*BigInt(d),BigInt(8*B+1)*BigInt(8*B+2)*BigInt(8*B+3));
   for(const q of [16,256]){
     const bins=new Map();let N=0,ambiguous=0,bad=0,good=0;
     for(let n=B+(4-B%4)%4;n<2*B;n+=4){
       const E=depth(n+d).q,s=Q/E,num=mod(xs[n+d]-xs[n],Q)/s;ok(mod(xs[n+d]-xs[n],Q)%s===0n,"exact scale");
       const grid=(prod>>BigInt(bits-4*n-80))&(R-1n),z=BigInt(q);
       const lC=floor(z*grid,R),uC=floor(z*(grid+pad),R);
       const lY=floor(z*(grid*E-num*R),R*E),uY=floor(z*((grid+pad)*E-num*R),R*E);
       if(lC!==uC||lY!==uY){ambiguous++;continue}
       const A=Number(z*num/E),Y=Number(mod(lY,z)),C=Number(mod(lC,z));
       ok(C===(A+Y)%q||C===(A+Y+1)%q,"actual raw sum bin carry");checked++;N++;
       const isGood=edge[n]===edge[n+d];if(isGood)good++;else bad++;
       const key=isGood?`${edge[n]}/${n%36}/${num%25n}`:`bad/${n}`;
       if(!bins.has(key))bins.set(key,{N:0,a:new Map(),b:new Map(),c:new Map(),ab:new Map()});
       const g=bins.get(key);g.N++;for(const [m,k] of [[g.a,A],[g.b,Y],[g.c,C],[g.ab,A*q+Y]])m.set(k,(m.get(k)||0)+1);
     }
     let ha=0,hb=0,hc=0,hab=0;
     for(const g of bins.values()){ha+=g.N/N*H(g.a,g.N);hb+=g.N/N*H(g.b,g.N);hc+=g.N/N*H(g.c,g.N);hab+=g.N/N*H(g.ab,g.N)}
     const I=ha+hb-hab;ok(hc+I+Math.log(2)+1e-9>=ha,"finite conditional entropy diagnostic");
     totalAmbiguous+=ambiguous;
     rows.push({B,q,N,good,bad,ambiguous,labelCount:bins.size,carrierConditionalDeficitDisplay:Math.log(q)-ha,residualMutualInformationDisplay:I,outputConditionalDeficitDisplay:Math.log(q)-hc})
   }
 }
 return {sourceTerms:M,checked,totalAmbiguous,rows};
}
console.log(JSON.stringify(signalProbe(),null,2));
