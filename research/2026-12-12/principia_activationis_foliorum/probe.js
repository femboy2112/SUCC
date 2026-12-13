// Standalone exact BigInt replay. Execute with node probe.js.
function probe(){
 const counts={square:0,word:0,rescue:0,clock:0,graph:0,leaves:0,hostile:0};
 const ok=(p,k)=>{if(!p)throw Error(k);counts[k]++};
 const pow=(b,n)=>b**BigInt(n), mod=(a,m)=>(a%m+m)%m;
 function pm(b,e,m){let x=1n; b=mod(b,m);while(e){if(e&1n)x=x*b%m;b=b*b%m;e>>=1n;}return x%m}
 function inv(a,m){let b=m,u=1n,v=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}if(a!==1n)throw Error("nonunit");return mod(u,m)}
 function C(x,k=3n){let y=k*x+1n;while(y%2n===0n)y/=2n;return y}
 function T(x){return x%2n?(3n*x+1n)/2n:x/2n}
 function V(t){return (pow(4n,t)-1n)/3n}
 function Vm(t,M){return (pm(4n,t,3n*M)-1n)/3n}
 function lift(z,e){let t=0n,M=1n;for(let j=0;j<e;j++){let d=mod(z-Vm(t,3n*M),3n*M);if(d%M)throw Error("bad digit");t+=d;M*=3n}return t||M}
 function word(m,d){let s=0,P=0n,w=[];for(let i=0;i<m;i++){let e=(d>>i)&1;w.push(e);P=pow(3n,e)*P+BigInt(e)*pow(2n,i);s+=e;}return {s,P,w}}
 for(let d=0n;d<4096n;d++){ok((2n*d+1n)**2n-(2n*d)**2n===4n*d+1n,"square");ok(3n*(4n*d+1n)+1n===4n*(3n*d+1n),"square")}
 for(let t=0;t<13;t++){let B=pow(2n,t),sum=0n;for(let j=0n;j<B;j++)sum+=(2n*j-(B-1n))**2n;ok(sum===B*V(t),"square");ok(V(t+1)===4n*V(t)+1n,"square");if(t)ok(C(V(t))===1n,"square")}
 for(let m=1;m<=12;m++){let A=pow(2n,m),seen=new Set();for(let d=0;d<2**m;d++){
   let {s,P,w}=word(m,d),B=pow(3n,s),r=mod(-inv(B,A)*P,A);
   ok(!seen.has(String(r)),"word");seen.add(String(r));
   for(let q of [0n,1n]){let x=r+A*q,y=x;for(let e of w){ok(y%2n===BigInt(e),"word");y=T(y)}ok(A*y===B*x+P,"word")}
   if(m<=6){for(let h=0;h<=2;h++){let M=pow(3n,s+h),N=pow(3n,h),t0=lift(mod(inv(A,M)*P,M),s+h);let tset=new Set();
    for(let c=0n;c<N;c++){let t=lift(mod(inv(A,M)*(P+B*c),M),s+h);let y=V(t),x=(A*y-P)/B;
     ok(t>=1n&&t<=M&&mod(t-t0,B)===0n&&!tset.has(String(t)),"clock");tset.add(String(t));
     ok((A*y-P)%B===0n&&x>0n&&x%N===c&&x%A===r,"rescue");
     let z=x;for(let e of w){ok(z%2n===BigInt(e),"rescue");z=T(z)}ok(z===y&&C(y)===1n,"rescue");
    }ok(tset.size===Number(N),"clock");
   }}
 }
 ok(seen.size===Number(A),"word")}
 const L=16383,par=new Map(),sizes=new Map(),pending=new Map();let comps=0,births=0,merges=0,cycles=0,exit=0,rootSnapshot=[];
 function find(x){let r=x;while(par.get(r)!==r)r=par.get(r);while(par.get(x)!==x){let n=par.get(x);par.set(x,r);x=n}return r}
 function join(x,y){let a=find(x),b=find(y);if(a===b)return false;if(a>b)[a,b]=[b,a];par.set(b,a);sizes.set(a,sizes.get(a)+sizes.get(b));comps--;return true}
 for(let H=1;H<=L;H+=2){
   par.set(H,H);sizes.set(H,1);comps++;
   const y=Number(C(BigInt(H)));let before=comps-1;
   const p=pending.get(H)||[];exit-=p.length;
   if(y>H){exit++;if(y<=L){let a=pending.get(y)||[];a.push(H);pending.set(y,a)}}
   if(y<=H){if(!join(H,y))cycles++}
   for(const x of p){if(!join(H,x))cycles++}
   if(H===1){ok(comps===1&&cycles===1,"graph");}
   else{
     ok(p.length===Number(H%3===2),"graph");
     const birth=H%12===3||H%12===7;
     const candidate=H%12===5;
     if(birth){births++;ok(comps===before+1,"graph")}
     else if(candidate){let closed=comps===before;if(!closed)merges++;ok(comps===before-1||closed,"graph")}
     else ok(comps===before,"graph");
     ok(comps===1+births-merges,"graph");
   }
   let low=Math.floor((2*H-1)/3), e=Math.floor((H+1)/4)-Math.floor((low+1)/4);
   ok(exit===e&&comps===exit+cycles,"graph");
   if([63,255,1023,4095,16383].includes(H))rootSnapshot.push({H,components:comps,exits:exit,cycles,root:sizes.get(find(1)),odd:(H+1)/2});
 }
 for(let y=1n;y<16384n;y+=2n){if(y%3n===0n)continue;
   let ch=[];for(let a=1;a<=6;a++){let z=pow(2n,a)*y-1n;if(z%3n===0n&&z%9n!==0n)ch.push(z/3n)}
   ok(ch.length===2&&ch[0]*3n<16n*y&&ch[1]*3n<64n*y&&C(ch[0])===y&&C(ch[1])===y,"leaves");
   let a=1;while((pow(2n,a)*y-16n)%27n!==0n)a++;
   let v=(pow(2n,a)*y-1n)/3n,z=(2n*v-1n)/3n;
   ok(a<=18&&z%12n===3n&&C(C(z))===y&&9n*z<2n**19n*y,"leaves");
 }
 // Deliberate 5x+1 mutation: ambient S graph remains connected, yet 13->33->83->13.
 ok(C(13n,5n)===33n&&C(33n,5n)===83n&&C(83n,5n)===13n,"hostile");
 ok(C(1n,5n)===3n&&C(3n,5n)===1n,"hostile");
 let ex=[];for(let m of [4,6,8,10]){let d=2**m-1,{s,P}=word(m,d),M=pow(3n,s+1),A=pow(2n,m);let t=lift(mod(inv(A,M)*P,M),s+1);let x=(A*V(t)-P)/pow(3n,s);ok(x%3n===0n,"rescue");ex.push({m,t:String(t),seedBits:x.toString(2).length})}
 return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),rootSnapshot,ex};
}
console.log(JSON.stringify(probe(),null,2));
