"use strict";
// Standalone exact BigInt rational checks; no dependencies.
function probe(){
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n};
  class Q{
    constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);this.n=n/g;this.d=d/g}
    add(b){b=q(b);return new Q(this.n*b.d+b.n*this.d,this.d*b.d)}
    neg(){return new Q(-this.n,this.d)}
    sub(b){return this.add(q(b).neg())}
    mul(b){b=q(b);return new Q(this.n*b.n,this.d*b.d)}
    div(b){b=q(b);return new Q(this.n*b.d,this.d*b.n)}
    pow(k){return new Q(this.n**BigInt(k),this.d**BigInt(k))}
    cmp(b){b=q(b);const t=this.n*b.d-b.n*this.d;return t<0n?-1:t>0n?1:0}
    mod1(){return new Q((this.n%this.d+this.d)%this.d,this.d)}
    abs(){return this.n<0n?this.neg():this}
    str(){return `${this.n}/${this.d}`}
    num(){return Number(this.n)/Number(this.d)}
  }
  const q=(a,b)=>a instanceof Q?a:new Q(a,b),Z=q(0),O=q(1),half=q(1,2),p=q(8,9),delta=q(1,18),K=q(288,289),c=q(162,289);
  const sum=xs=>xs.reduce((a,b)=>a.add(b),Z),assert=(v,msg)=>{if(!v)throw Error(msg)},eq=(a,b,msg)=>assert(q(a).cmp(b)===0,msg+`: ${q(a).str()} != ${q(b).str()}`);
  let boundary=0,identity=0,energy=0,lag=0,lorentz=0,jet=0;
  const fac=n=>{let r=1n;for(let i=2n;i<=BigInt(n);i++)r*=i;return r};
  function cdf(a,t,k=0){const m=a.length;let val=Z;for(let mask=0;mask<2**m;mask++){let v=t,j=0;for(let i=0;i<m;i++)if(mask>>i&1){v=v.sub(a[i].mul(2));j++}if(v.cmp(0)>0)val=val.add(v.pow(m-k).mul(j%2?-1:1))}return val.div(q(fac(m-k)).mul(a.reduce((a,b)=>a.mul(b.mul(2)),O)))}
  const banks=[[q(1,2)],[q(1,4),q(1,2)],[q(1,3),q(1,3),q(2,3)],[q(1),q(4)],[q(2),q(2)],Array.from({length:7},(_,i)=>q(1,2*i+3))];
  for(const a of banks){const m=a.length,step=a.reduce((x,y)=>x.cmp(y)<0?x:y);const den=a.reduce((a,b)=>a.mul(b.mul(2)),O);for(const t of [step.neg(),Z,step.div(7),step,step.mul(2)]){for(let k=0;k<m;k++){const expected=t.cmp(0)<=0?Z:t.pow(m-k).div(den.mul(fac(m-k)));eq(cdf(a,t,k),expected,"first-contact jet");boundary++}}eq(cdf(a,sum(a).mul(2).add(1)),1,"full escape");boundary++}
  const a=banks.at(-1),tau=sum(a).sub(1),d=cdf(a,tau),flux=cdf(a,tau,1);eq(flux.div(d),q(7).div(tau),"flux ratio");
  // Recover the width multiset from the exact signed distributional jet.
  function atomMap(widths){let M=new Map([[Z.str(),[Z,1n]]]);for(const w of widths){const N=new Map(M);for(const [_,[x,v]]of M){const y=x.add(w),key=y.str(),old=N.get(key)?.[1]||0n;N.set(key,[y,old-v])}M=new Map([...N].filter(([_,v])=>v[1]!==0n))}return M}
  function recover(M,n){let A=new Map(M),out=[];for(let j=0;j<n;j++){const pos=[...A.values()].filter(([x,v])=>x.cmp(0)>0&&v!==0n).sort((a,b)=>a[0].cmp(b[0]));assert(pos.length>0,"jet missing width");const w=pos[0][0];out.push(w);const max=[...A.values()].map(x=>x[0]).sort((a,b)=>b.cmp(a))[0];const B=new Map();for(const [_,[x,v]]of A){for(let y=x;y.cmp(max.sub(w))<=0;y=y.add(w)){const k=y.str();B.set(k,[y,(B.get(k)?.[1]||0n)+v])}}A=new Map([...B].filter(([_,v])=>v[1]!==0n));jet++}assert(A.size===1&&A.get(Z.str())?.[1]===1n,"jet residual");return out}
  for(const aa of banks){const widths=aa.map(x=>x.mul(2)).sort((a,b)=>a.cmp(b));const got=recover(atomMap(widths),widths.length);for(let i=0;i<widths.length;i++)eq(got[i],widths[i],"jet width")}
  const B2=x=>{x=x.mod1();return x.pow(2).sub(x).add(q(1,6))},f=x=>half.sub(x.mod1()),G=x=>B2(x).div(-2),tf=x=>G(x.add(p.div(2))).sub(G(x.sub(p.div(2)))).div(p);
  function lp(x){x=x.add(half).mod1().sub(half);const y=x.abs().sub(delta);return y.cmp(0)<=0?Z:c.mul(2).mul(y).mul(x.cmp(0)<0?-1:1)}
  const primitive=(cloud,t)=>sum(cloud.map(([x,w])=>w.mul(f(t.sub(x))))),signed=(cloud,t)=>sum(cloud.map(([x,w])=>w.mul(lp(t.sub(x))))),recon=(cloud,t)=>K.neg().mul(sum(cloud.map(([x,w])=>{const u=t.sub(x).sub(half);return w.mul(f(u).sub(tf(u)))})));
  function squareIntegral(fun,knots){const xs=[Z,O,...knots.map(x=>x.mod1())].sort((a,b)=>a.cmp(b)).filter((x,i,a)=>!i||x.cmp(a[i-1])!==0);let I=Z;for(let i=1;i<xs.length;i++){const a=xs[i-1],w=xs[i].sub(a),v=fun(a.add(w.div(3))),z=fun(a.add(w.mul(q(2,3)))),u=v.mul(2).sub(z),r=z.mul(2).sub(v);I=I.add(w.mul(u.pow(2).add(u.mul(r)).add(r.pow(2))).div(3))}return I}
  function cloudTest(name,cloud){const knF=cloud.map(([x])=>x),knS=cloud.flatMap(([x])=>[x.add(half),x.add(delta),x.sub(delta)]),kn=[...knF,...knS];for(const t of [...kn,...kn.map(x=>x.add(q(1,113))),q(3,17)]){eq(signed(cloud,t),recon(cloud,t),"seam/primitive identity "+name);identity++}const J=squareIntegral(t=>primitive(cloud,t),knF).mul(2),E=squareIntegral(t=>signed(cloud,t),knS);const Jpair=sum(cloud.flatMap(([x,w])=>cloud.map(([y,v])=>w.mul(v).mul(B2(x.sub(y))))));eq(J,Jpair,"Bernoulli pair "+name);assert(E.cmp(J.mul(q(252,289).pow(2)).div(2))>=0&&E.cmp(J.mul(q(324,289).pow(2)).div(2))<=0,"frame bound "+name);energy++;return {name,J:J.str(),E:E.str(),ratio:E.div(J).num()}}
  const uniform=n=>Array.from({length:n},(_,i)=>[q(i,n),q(1,n)]),results=[];
  for(const n of [1,2,3,7,16]){const r=cloudTest("uniform-grid-"+n,uniform(n));eq(q(r.J.split("/")[0],r.J.split("/")[1]),q(1,6*n*n),"uniform grid J");results.push(r)}
  results.push(cloudTest("signed-pair",[[q(2,13),O],[q(11,13),q(-1)]]));results.push(cloudTest("duplicate/mixed",[[q(1,9),q(2,3)],[q(1,9),q(-1,3)],[q(7,9),q(2,3)]]));
  const r=n=>q(4,8*n-7).sub(q(2,8*n-4)).sub(q(1,8*n-3)).sub(q(1,8*n-2));
  const shells=[];
  for(const B of [4,8,16,32]){let U=Z;for(let n=1;n<=2*B;n++)U=U.mul(16).add(r(n));const cloud=Array.from({length:B},(_,i)=>[U.div(16n**BigInt(i+1)).mod1(),q(1,B)]);const v=cloudTest("literal-BBP-"+B,cloud);shells.push({B,J:v.J,E:v.E,ratio:v.ratio});}
  // Exact arithmetic phase at the first p-primary contact. c is actual native
  // terminal numerator after reduction of R=15U, with clock t represented modulo p^a.
  const mod=(a,m)=>(a%m+m)%m,valuation=(a,p)=>{let k=0;while(a!==0n&&a%p===0n){a/=p;k++}return k},powmod=(a,n,m)=>{let r=1n;for(a=mod(a,m);n;n>>=1n,a=a*a%m)if(n&1n)r=r*a%m;return r};
  let R=Z;const native=[];
  for(let n=1;n<=257;n++){R=R.mul(16).add(r(n).mul(15));if(![65,129,257].includes(n))continue;for(const p of [3n,5n]){const a=valuation(R.d,p);if(a<2)continue;const Qp=p**BigInt(a),co=R.d/Qp;const phi=Qp-Qp/p,c=mod(R.n*powmod(co,phi-1n,Qp),Qp);let checks=0;for(let d=1n;d<=96n;d++){const v=valuation(d,p),k=v+2;if(k>a)continue;const M=p**BigInt(k),inv=powmod(16n,M-M/p-1n,M);for(const t of [0n,1n,7n]){const x=mod(c*powmod(inv,t,M),M),y=mod(c*powmod(inv,t+d,M),M),diff=mod(y-x,M);assert(diff%(M/p)===0n,"preceding level not silent");const unit=diff/(M/p),want=mod(-c*(15n/p)*(d/(p**BigInt(v))),p);assert(unit===want&&unit!==0n,"first-defect oriented exponent");lag++;checks++}}native.push({n,p:String(p),depth:a,checks})}}
  // Rational rapidities represented by u=e^eta; exact boosts and reception.
  for(const u of [q(1,3),q(1,2),O,q(2),q(3),q(7,3)]){const gamma=u.add(O.div(u)).div(2),sh=u.sub(O.div(u)).div(2),L=q(7,5),splus=L.div(u),sminus=L.mul(u);eq(gamma.pow(2).sub(sh.pow(2)),1,"Lorentz norm");eq(splus.mul(gamma.add(sh)),L,"left reception");eq(sminus.mul(gamma.sub(sh)),L,"right reception");eq(splus.mul(sminus),L.pow(2),"proper reception product");const deltaTime=sh.mul(L).mul(-2);assert(deltaTime.cmp(0)===splus.cmp(sminus),"coordinate sign");lorentz++}
  return {boundary,jet,identity,energy,lag,lorentz,first_spill:{tau:tau.str(),tau_decimal:tau.num(),one_sided_defect:d.str(),one_sided_decimal:d.num(),flux:flux.str(),flux_decimal:flux.num(),ratio:flux.div(d).num()},controls:results.map(({name,ratio})=>({name,ratio})),shells:shells.map(({B,ratio,J,E})=>({B,ratio,J,E})),native};
}
console.log(JSON.stringify(probe(),null,2));
