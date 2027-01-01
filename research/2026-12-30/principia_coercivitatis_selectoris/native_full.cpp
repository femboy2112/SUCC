// Exact full-carry primary scanner for the three declared native epochs.
// Build: g++ -O2 -std=c++17 native_full.cpp -lgmpxx -lgmp -o /tmp/cs_native
// Output is lossless recurrence packets plus unwrapped checkpoint lifts.
// No floating point, no library pi, no word-based rank selection.
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <string>
static mpq_class force(long n) {
    long t=8*(n-1);
    mpq_class r=mpq_class(4,t+1)-mpq_class(2,t+4)
                 -mpq_class(1,t+5)-mpq_class(1,t+6);
    r.canonicalize(); return r;
}
static void check(bool b) { if(!b) throw std::runtime_error("unpaid carry"); }
int main() {
    const long M=256, end=131086;
    mpz_class D=1,a=0,Q=0,R=0,P=mpz_class(1)<<48;
    std::cout<<"C 0 1 0 0 0\n";
    for(long n=1;n<=end;++n) {
        mpq_class r=force(n);
        mpz_class d=r.get_den(),b=r.get_num(),C,ratio,inc,carry,newR;
        mpz_lcm(C.get_mpz_t(),D.get_mpz_t(),d.get_mpz_t());
        mpz_divexact(ratio.get_mpz_t(),C.get_mpz_t(),D.get_mpz_t());
        inc=(C/d)*b;
        a=16*ratio*a+inc;
        mpz_class cross=16*ratio*R+M*inc;
        mpz_fdiv_qr(carry.get_mpz_t(),newR.get_mpz_t(),cross.get_mpz_t(),C.get_mpz_t());
        Q=16*Q+carry; R=newR;D=C;
        check(R>=0 && R<D && mpz_odd_p(D.get_mpz_t()));
        if(n%8192==0 || n==end) {
            check(M*a==D*Q+R);
            std::cout<<"C "<<n<<" "<<D.get_str(16)<<" "<<a.get_str(16)<<" "
                     <<Q.get_str(16)<<" "<<R.get_str(16)<<"\n";
        }
        // Packet retains all signed lanes via clock and the explicit
        // reduced force, conductor ratio and unwrapped quotient carry.
        std::cout<<"S "<<n<<" "<<ratio<<" "<<b<<" "<<d<<" "<<carry;
        if(16384<=n && n<131072) {
            unsigned long w=mpz_fdiv_ui(Q.get_mpz_t(),M);
            mpz_class z=D*w+R;
            check(mpz_divisible_ui_p(z.get_mpz_t(),M));
            mpz_class A=z/M;
            check(A>=0 && A<D);
            mpz_class phase=(P*A)/D;
            // Exact strict seam certificate from monotone literal force.
            mpq_class T=force(n+1)/15;
            bool no_seam=M*T.get_num()*D<(D-R)*T.get_den();
            check(no_seam); // no guessing if this protocol is exceeded
            std::cout<<" "<<phase<<" "<<w<<" 0";
        }
        std::cout<<"\n";
    }
}
