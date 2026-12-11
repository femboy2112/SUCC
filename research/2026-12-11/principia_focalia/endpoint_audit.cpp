// A second source for the census. Compile with -std=c++17 -O2 -lgmpxx -lgmp.
// atan(1/q) = (1/q) sum_{k>=0} (-1)^k / ((2k+1) q^(2k)).
// Here t/r is that sum on [a,b), normalized by the first term of the
// segment. p/r advances to the first term of the next segment.
#include <gmpxx.h>
#include <cassert>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <algorithm>
#ifdef NDEBUG
#error Assertions must be enabled
#endif
using Z = mpz_class;
struct Segment { Z p, r, t; };
Segment binary(long a, long b, long q2) {
    if(b==a+1) {
        Z r=(2*a+3)*q2;
        return {-(2*a+1),r,r};
    }
    long mid=(a+b)/2;
    auto x=binary(a,mid,q2), y=binary(mid,b,q2);
    return {x.p*y.p,x.r*y.r,x.t*y.r+x.p*y.t};
}
constexpr long stop=1L<<21,N=stop+32,P=4*N+80;
Z lower(long q,long rate) {
    // Even term count. Alternating remainder is positive and strictly
    // less than 2^-P, so the scaled arctangent lies in (lo, lo+2).
    assert(q*q>(1L<<rate));
    long terms=2*(P/(2*rate)+1);
    auto s=binary(0,terms,q*q);
    return (s.t<<P)/(q*s.r);
}
// Use the four rational terms themselves, independently of their grouping.
mpq_class source(long n){
    return mpq_class(4,8*n-7)-mpq_class(1,4*n-2)
          -mpq_class(1,8*n-3)-mpq_class(1,8*n-2);
}
int main(){
    assert(sizeof(long)>=8);
    Z a=lower(5,4), b=lower(239,15);
    // Machin's identity. tan(4 atan(1/5))=120/119, and subtracting
    // atan(1/239) gives tangent 1 at an angle strictly between 0 and pi/2.
    Z lo=16*a-4*(b+2), hi=16*(a+2)-4*b;
    assert((lo>>(P-24))==52707178 && (hi>>(P-24))==52707178);
    // BBP gives pi = 16^(1-N) U_N + sum_{j>N}16^(1-j) R_j.
    // |R_j|<1 there, so allow strictly less than 16^(1-N) for the tail.
    Z err=Z(1)<<(P-4*(N-1));
    Z left=(lo-err)>>(P-4*(stop-2)-56);
    Z right=(hi+err)>>(P-4*(stop-2)-56);
    // Equal floors at the deepest mark imply equal floors at every
    // earlier mark by simple right shifts.
    assert(left==right);
    std::ifstream csv("focal_census.csv");
    std::string line, cell;
    assert(getline(csv,line) && line=="B,K,blocks,near_pairs,full,near,far,first,last");
    Z mask=(Z(1)<<56)-1;
    std::cout<<"B,index,phase_before_taps,phase_after_taps\n";
    for(long size=64;size<stop;size*=2){
        assert(getline(csv,line));
        std::istringstream row(line);
        assert(getline(row,cell,',') && std::stol(cell)==size);
        for(int j=1;j<7;j++) assert(getline(row,cell,','));
        for(long n: {size,2*size-1}) {
            assert(getline(row,cell,','));
            Z initial=(left>>(4*(stop-1-n))) & mask, value=initial;
            for(long j=1;j<=12;j++){
                mpq_class term=source(n+j);
                assert(term>0);
                value-=(term.get_num()<<(56-4*j))/term.get_den();
            }
            value&=mask;
            if(value!=Z(cell)) {
                std::cerr<<"endpoint mismatch at n="<<n<<" expected "<<value
                         <<" saw "<<cell<<"\n";
                return 1;
            }
            std::cout<<size<<","<<n<<","<<initial<<","<<value<<"\n";
        }
        assert(!getline(row,cell,','));
    }
    assert(!getline(csv,line));
}
