"use strict";
function screenProbe(){
  const ok=(x,m)=>{if(!x)throw Error(m)};
  function odd(y,a){let z=a*y+1n;while(z%2n===0n)z/=2n;return z}
  const S=[];for(let a of [3n,5n])for(let n=1;n<=31;n++){let y=BigInt(n);while(y%2n===0n)y/=2n;let xs=[];for(let j=0;j<12;j++){xs.push(y);y=odd(y,a)}S.push(xs)}
  let pairs=0,levels=0,tail=0,dyadic=0,alias=0,counts={};
  for(let xs of S)for(let L of [1,2,3,6])for(let u=1;u<=5;u++)for(let v=1;v<=3;v++){
    const a=2n**BigInt(u),b=3n**BigInt(v),M=a*b;let D=0n,Db=0n,Dt=0n,Djoint=0n,Dmixed=0n,miss=0n;
    for(let j=0;j<xs.length;j++)for(let k=0;k<xs.length;k++)if(j%L===k%L){
      // Positive integer proportional geometric weights, no float.
      let w=4n**BigInt(j+k)*5n**BigInt(22-j-k),d=xs[j]-xs[k];
      let B=d%a!==0n,T=d%b!==0n,J=d%M!==0n;
      ok(J===(B||T),"CRT joint equality");
      if(d!==0n)D+=w;if(B)Db+=w;if(T)Dt+=w;if(J)Djoint+=w;if(B&&T)Dmixed+=w;if(d!==0n&&!J)miss+=w;
      if(M>31n*(1n<<BigInt(Math.max(j,k))) && d!==0n){ok(J,"finite height aperture");tail++}
      pairs++;
    }
    ok(Djoint===Db+Dt-Dmixed,"mixed overlap");ok(D-Djoint===miss,"hidden unequal mass");ok(Djoint<=D,"coarsening");levels++;
  }
  // Synthetic escape alias: all integer labels distinct but identical at both fixed places.
  for(let u=1;u<=8;u++)for(let v=1;v<=5;v++){let M=2n**BigInt(u)*3n**BigInt(v),xs=Array.from({length:16},(_,j)=>1n+M*BigInt(j));for(let j=0;j<16;j++)for(let k=j+1;k<16;k++){ok(xs[j]!==xs[k]&&(xs[j]-xs[k])%M===0n,"shift alias");alias++}}
  // Rational dyadic packet shell identity: 2t/(1+t)-2t^2/(1+t^2)
  for(let b=2n;b<=100n;b++)for(let a=1n;a<b;a++){let left=2n*a*(b*b+a*a)-2n*a*a*(b+a);let right=2n*a*b*(b-a);ok(left===right,"dyadic shell numerator");dyadic++}
  return {integer_weighted_screen_pairs:pairs,joint_screen_level_checks:levels,finite_height_checks:tail,synthetic_fixed_screen_alias_pairs:alias,dyadic_shell_identity_checks:dyadic,exact:true};
}
console.log(JSON.stringify(screenProbe(), null, 2));
