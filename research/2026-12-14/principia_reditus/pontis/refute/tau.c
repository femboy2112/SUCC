// Independent Pruefer solver (d'Alembert refutation, scratch). Usage: tau d mu l omega nper [wall]
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long double R;
static R h,C,mu2,Lb,beta,lam2; static int wall=0;
static void geo(R z,R*V,R*dsdz,R*s){
  if(wall){*V=lam2*expl(2*z);*dsdz=1;if(s)*s=z;return;}
  R e=expl(z),y=h+e,D=e*e+2*h*e+0.25L;
  *V=2*e*(mu2+Lb/(beta*y))+e*e/D+2*y*e*(h*e+0.25L)/(D*D);
  *dsdz=sqrtl(D)/(2*y);
  if(s){R sC=sqrtl(C);
    R Ka=acoshl(h/sC)/2+sC*acosl(sC/h)/(2*h)+logl(4*h)/(4*h);
    *s=(h*acoshl(y/sC)+sC*acosl(sC/y)-0.5L*logl((0.25L+h*e+sqrtl(D)/2)/e))/(2*h)-Ka;}
}
static R om;
static void rhs(R z,const R*Y,R*dY){R V,ds;geo(z,&V,&ds,NULL);
  R sn=sinl(Y[0]),cs=cosl(Y[0]);
  dY[0]=(om-(V/om)*sn*sn)*ds;
  dY[1]=(1+(V/(om*om))*sn*sn-(V/om)*2*sn*cs*Y[1])*ds;}
int main(int c,char**v){int d=atoi(v[1]);R mu=strtold(v[2],0);int l=atoi(v[3]);om=strtold(v[4],0);R nper=strtold(v[5],0);wall=c>6;
  h=d-0.5L;C=h*h-0.25L;mu2=mu*mu;Lb=l*(l+1);beta=1/(16*C*h*h+3);
  R sC=sqrtl(C),Ka=acoshl(h/sC)/2+sC*acosl(sC/h)/(2*h)+logl(4*h)/(4*h);
  R Linf=0.5L*logl(2/sC)+sC*M_PI/(4*h)-logl(h+0.5L)/(4*h)-Ka, ap=expl(-2*Linf); lam2=2*mu2*ap;
  // right start: V = 9 om^2 + 3000 (bisection in z)
  R Vt=9*om*om+3000,a=-5,b=60;for(int i=0;i<200;i++){R m=(a+b)/2,V,ds;geo(m,&V,&ds,NULL);if(V<Vt)a=m;else b=m;}
  R zR=b,V,ds,s; geo(zR,&V,&ds,&s);
  // WKB recessive: psi'/psi = -k - k_s/(2k), k=sqrt(V-om^2); k_s via finite diff
  R k=sqrtl(V-om*om),Vp,Vm,dd=1e-6L,tmp; geo(zR+dd,&Vp,&tmp,NULL);geo(zR-dd,&Vm,&tmp,NULL);
  R Vs=(Vp-Vm)/(2*dd)/ds, ks=Vs/(2*k), lg=-k-ks/(2*k);
  R Y[2]; Y[0]=atanl(om/lg); /* tan th = om psi/psi' in (-pi/2,0) */ Y[1]=-1/k;
  R zL= wall? -40.0L : logl(1e-16L*om/(2*mu2+8*h+2*Lb/(beta*h)+1)); if(!wall && zL>-30) zL=-30;
  R z=zR; long n=0;
  while(z>zL){R V2,ds2;geo(z,&V2,&ds2,NULL);R hz=fminl(0.01L,2*M_PI/(om*nper*ds2*1.0L)+0.0L); if(z-hz<zL)hz=z-zL; hz=-hz;
    R k1[2],k2[2],k3[2],k4[2],T[2];
    rhs(z,Y,k1);for(int i=0;i<2;i++)T[i]=Y[i]+hz/2*k1[i];
    rhs(z+hz/2,T,k2);for(int i=0;i<2;i++)T[i]=Y[i]+hz/2*k2[i];
    rhs(z+hz/2,T,k3);for(int i=0;i<2;i++)T[i]=Y[i]+hz*k3[i];
    rhs(z+hz,T,k4);for(int i=0;i<2;i++)Y[i]+=hz/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]);
    z+=hz;n++;}
  geo(z,&V,&ds,&s);
  R cc=Y[0]-om*s, delta=M_PI-2*cc, tau=2*(s-Y[1]);
  printf("%d %.2Lf %d %.10Lg delta=%.15Lg tau=%.15Lg lam=%.15Lg steps=%ld zR=%.4Lf zL=%.2Lf\n",d,mu,l,om,delta,tau,sqrtl(lam2),n,zR,zL);
}
