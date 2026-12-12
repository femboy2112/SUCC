// Optional large quantitative witness for FLUX.md. All integer arithmetic.
// g++ -O3 -fopenmp -std=c++17 flux_level18.cpp -o /tmp/flux18
// OMP_NUM_THREADS=3 /tmp/flux18
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using std::uint32_t;
using std::uint64_t;
constexpr uint32_t n = 129140163, d = n/3;  // n=3^17
constexpr uint64_t a = 308351366, b = 828810046, c = 1546614234;
constexpr uint64_t scale = 1ULL << 30;
constexpr int iterations = 90;
static_assert((a+c)<(1ULL<<32) && 12ULL*d < (1ULL<<32));

int main() {
    std::vector<uint32_t> w(n, 1U<<22), z(n);
    uint64_t peak = 0;
    for(int i=0; i<iterations; ++i) {
        uint64_t hi=0;
        #pragma omp parallel for reduction(max:hi)
        for(uint32_t j=0; j<d; ++j) {
            const auto low = [&](uint32_t index) {
                auto r=index%d;
                return std::min({w[r],w[r+d],w[r+2*d]});
            };
            const uint64_t x0=(a*w[(12*j+2)%n]+b*low(4*j))/scale;
            const uint64_t x1=(a*w[(12*j+6)%n])/scale;
            const uint64_t x2=(a*w[(12*j+10)%n]+c*low(2*j+1))/scale;
            hi=std::max({hi,x0,x1,x2});
            z[3*j]=uint32_t(x0); z[3*j+1]=uint32_t(x1); z[3*j+2]=uint32_t(x2);
        }
        if(hi>UINT32_MAX) std::abort();
        peak=std::max(peak,hi);
        w.swap(z);
    }

    // Independent direct check at all 3^18 parent classes y = 2 mod 3
    // modulo 3^19. No dependence on the construction's three-row indexing.
    uint64_t margin=UINT64_MAX, count=0;
    #pragma omp parallel for reduction(min:margin) reduction(+:count)
    for(uint64_t y=2;y<9ULL*n;y+=3) {
        auto w2=[&](uint64_t u) {
            if(u%3!=2) std::abort();
            return w[((u-2)/3)%n];
        };
        const uint64_t odd=(2*y-1)/3;
        uint64_t rhs=a*w2(4*y);
        if(odd%3==1) rhs+=b*w2(2*odd);
        if(odd%3==2) rhs+=c*w2(odd);
        const uint64_t lhs=scale*w2(y);
        const uint64_t threshold=lhs+(lhs+999)/1000;
        if(!lhs || rhs<threshold) std::abort();
        margin=std::min(margin,rhs-threshold);
        ++count;
    }
    const auto mm=std::minmax_element(w.begin(),w.end());
    uint64_t checksum=0;
    for(auto u:w) checksum=checksum*1000003+u;  // diagnostic only, modulo 2^64
    if(count!=3ULL*n || *mm.first==0) std::abort();
    std::printf("{\n  \"k\": 18, \"b\": \"9/10\", \"rounds\": %d, \"scale\": %llu,\n"
                "  \"A\": %llu, \"B\": %llu, \"C\": %llu,\n"
                "  \"peak\": %llu, \"W_min\": %u, \"W_max\": %u, \"W_2\": %u, \"W_8\": %u,\n"
                "  \"checked_lifts\": %llu, \"slack_above_1001_over_1000\": %llu,\n"
                "  \"checksum_mod_2_64\": \"%llu\"\n}\n",
                iterations,(unsigned long long)scale,(unsigned long long)a,
                (unsigned long long)b,(unsigned long long)c,(unsigned long long)peak,
                *mm.first,*mm.second,w[0],w[2],(unsigned long long)count,
                (unsigned long long)margin,(unsigned long long)checksum);
}
