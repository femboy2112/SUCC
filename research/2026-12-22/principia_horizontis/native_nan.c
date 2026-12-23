/* Local IEEE-style binary64 receipt, not a conformance suite.
 * cc -std=c11 -O0 -frounding-math -fno-fast-math -fno-builtin native_nan.c -lm -o /tmp/succ-nan
 */
#include <float.h>
#include <fenv.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <assert.h>
#pragma STDC FENV_ACCESS ON

static volatile double pinf=INFINITY, ninf=-INFINITY, zero=0., one=1., two=2., huge=DBL_MAX, qnan=NAN;

static double gate(double a,double b) {
    volatile double s=a+b;
    volatile double m=fmax(s,ninf);
    return pinf-m;
}
static const char *cls(double x) {
    if (isnan(x)) return "NaN";
    if (isinf(x)) return signbit(x)?"-Inf":"+Inf";
    if (x==0) return signbit(x)?"-0":"+0";
    return "finite";
}
static void row(const char *name,double x,int last) {
    int flags=fetestexcept(FE_ALL_EXCEPT);
    printf("  \"%s\":{\"class\":\"%s\",\"invalid\":%s,\"overflow\":%s,\"divide_by_zero\":%s}%s\n",
        name,cls(x),(flags&FE_INVALID)?"true":"false",
        (flags&FE_OVERFLOW)?"true":"false",(flags&FE_DIVBYZERO)?"true":"false",last?"":",");
}
int main(void) {
    assert(FLT_RADIX==2 && DBL_MANT_DIG==53 && sizeof(double)==8);
    assert(fesetround(FE_TONEAREST)==0);
    puts("{");
    double a[2]={qnan,pinf};
    char name[24];
    for(int i=0;i<2;i++) for(int j=0;j<2;j++) {
        feclearexcept(FE_ALL_EXCEPT);
        volatile double r=gate(a[i],a[j]);
        assert((isnan(r)!=0)==(i&&j));
        if(!(i&&j)) assert(r==pinf);
        snprintf(name,sizeof name,"gate_%d%d",i,j);
        row(name,r,0);
    }
    feclearexcept(FE_ALL_EXCEPT);
    volatile double r=pinf-pinf;
    assert(isnan(r) && fetestexcept(FE_INVALID)); row("infinity_cancel",r,0);
    feclearexcept(FE_ALL_EXCEPT);
    r=zero/zero; assert(isnan(r) && fetestexcept(FE_INVALID)); row("zero_over_zero",r,0);
    feclearexcept(FE_ALL_EXCEPT);
    r=qnan+one; assert(isnan(r)); row("quiet_nan_propagated",r,0);
    feclearexcept(FE_ALL_EXCEPT);
    r=huge*two; assert(isinf(r) && fetestexcept(FE_OVERFLOW)); row("finite_overflow",r,0);
    feclearexcept(FE_ALL_EXCEPT);
    r=one/zero; assert(isinf(r) && fetestexcept(FE_DIVBYZERO)); row("division_by_zero",r,0);
    feclearexcept(FE_ALL_EXCEPT);
    r=fmax(qnan,one); assert(r==one); row("nan_ignored_by_fmax",r,0);
    feclearexcept(FE_ALL_EXCEPT);
    r=gate(huge,huge); assert(isnan(r)); row("finite_inputs_gate_overflow",r,0);
    feclearexcept(FE_ALL_EXCEPT);
    r=gate(pinf,ninf); assert(r==pinf); row("opposite_inf_hidden_invalid",r,1);
    puts("}");
    return 0;
}
