"use strict";
// Independent pair-polynomial route (same V8 runtime; not an independent referee).
function audit(receipt){
 const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a<0n?-a:a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const g=gcd(a,b)||1n;return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),pow=(a,k)=>Q(a[0]**BigInt(k),a[1]**BigInt(k)),mod=a=>Q((a[0]%a[1]+a[1])%a[1],a[1]),str=a=>a.join("/"),sum=a=>a.reduce(add,Q(0)),cmp=(a,b)=>{const x=sub(a,b)[0];return x<0n?-1:x>0n?1:0};
 const P=Q(8,9),K=Q(288,289),halfP=div(P,Q(2));
 function B(n,x){x=mod(x);switch(n){case 2:return add(sub(pow(x,2),x),Q(1,6));case 3:return add(sub(pow(x,3),mul(Q(3,2),pow(x,2))),div(x,Q(2)));case 4:return sub(add(sub(pow(x,4),mul(Q(2),pow(x,3))),pow(x,2)),Q(1,30));default:throw Error("unsupported")}}
 function kernel(x){const t1=div(sub(B(3,add(x,halfP)),B(3,sub(x,halfP))),mul(Q(3),P));const t2=div(add(sub(B(4,add(x,P)),mul(Q(2),B(4,x))),B(4,sub(x,P))),mul(Q(12),pow(P,2)));return mul(div(pow(K,2),Q(2)),add(sub(B(2,x),mul(Q(2),t1)),t2))}
 const diag=mul(pow(K,2),div(P,Q(12)));if(cmp(kernel(Q(0)),diag)!==0)throw Error("diagonal");
 const F=n=>sum([Q(4,8*n-7),Q(-2,8*n-4),Q(-1,8*n-3),Q(-1,8*n-2)]);
 let U=Q(0),n=0,checks=0,rows=[];
 for(const s of receipt.shells.filter(s=>s.B<=8)){const Bn=s.B;while(n<2*Bn){n++;U=add(mul(Q(16),U),F(n))}const cloud=Array.from({length:Bn},(_,i)=>mod(div(U,Q(16n**BigInt(i+1)))));let E=Q(0),J=Q(0);for(const x of cloud)for(const y of cloud){const d=sub(x,y),v=kernel(d);if(cmp(v,kernel(neg(d)))!==0||cmp(v,diag)>0||cmp(v,neg(diag))<0)throw Error("symmetry or bound");E=add(E,v);J=add(J,B(2,d));checks++}E=div(E,Q(Bn*Bn));J=div(J,Q(Bn*Bn));if(str(E)!==s.E||str(J)!==s.J)throw Error("cross-method mismatch B="+Bn);rows.push({B:Bn,J:str(J),E:str(E)})}
 const ratios=receipt.shells.map(s=>{const [a,b]=s.E.split("/").map(BigInt),[c,d]=s.J.split("/").map(BigInt),ratio=Q(a*d,b*c);return {B:s.B,ratio_floor_12dp:"0."+String(ratio[0]*1000000000000n/ratio[1]).padStart(12,"0")}});
 for(const n of [1,2,3,7,16,31]){const J=div(sum(Array.from({length:n},(_,i)=>B(2,Q(i,n)))),Q(n));if(cmp(J,Q(1,6*n*n))!==0)throw Error("grid");const E=div(sum(Array.from({length:n},(_,i)=>kernel(Q(i,n)))),Q(n));if(cmp(E,mul(J,div(pow(Q(252,289),2),Q(2))))<0||cmp(E,mul(J,div(pow(Q(324,289),2),Q(2))))>0)throw Error("grid bound")}
 return {pair_checks:checks,grid_checks:6,diagonal:str(diag),rows,ratios};
}
console.log(JSON.stringify(audit(require("./quadrature_receipt.json")),null,2));
