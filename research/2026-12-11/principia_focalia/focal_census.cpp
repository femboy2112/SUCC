// Integer, zero-seed BBP census. GCC or Clang (128-bit integers), GMP.
// Print the exact centre numerators. See CENSUS.md for the enclosure.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
#include <gmpxx.h>
#ifdef NDEBUG
#error This certificate requires assertions
#endif
using namespace std;
using Z = mpz_class;
using I = __int128;
using U = uint64_t;
constexpr U G=1ULL<<56, R=G/16;
static_assert(sizeof(unsigned long)==8);
string show(I x) {
    if(x<0) return "-"+show(-x);
    string out;
    do {out.push_back('0'+int(x%10)); x/=10;} while(x);
    reverse(out.begin(),out.end());
    return out;
}
// On [a,b) the state transforms to 16^(b-a) times input plus p/q.
struct Affine {Z p,q;};
Affine block(int a,int b) {
    if(b-a==1) {
        Z n=a;
        return {120*n*n-89*n+16,(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3)};
    }
    int m=(a+b)/2;
    auto l=block(a,m),r=block(m,b);
    return {((l.p*r.q)<<(4*(b-m)))+r.p*l.q,l.q*r.q};
}
U tap(U n,int i) {
    I p=120*I(n)*n-89*n+16;
    I q=I(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3);
    return U((p<<(56-4*i))/q);
}
I distance_weight(U a,U b) {
    U d=min((a-b)&(G-1),(b-a)&(G-1));
    return d<R ? I(R-d) : 0;
}
I all_weights(vector<U> v) {
    sort(v.begin(),v.end());
    int n=int(v.size());
    for(int i=0;i<n;i++) {U z=v[i]+G; v.push_back(z);}
    I total=I(n)*R,sum=0;
    int end=1;
    for(int i=0;i<n;i++) {
        while(end<i+n && v[end]<v[i]+R) sum+=v[end++];
        total+=2*(I(end-i-1)*(v[i]+R)-sum);
        if(end>i+1) sum-=v[i+1];
        else ++end;
    }
    return total;
}
void report(const vector<U>& v,const vector<int>& ids) {
    int B=int(v.size()),k=1;
    while(I(k+1)*(k+1)*(k+1)*(k+1)*(k+1)<=B) ++k;
    I close=I(B)*R;
    long long pairs=B;
    for(int i=0,first=0;i<B;i++) {
        while(ids[i]-ids[first]>k) ++first;
        pairs+=2LL*(i-first);
        for(int t=first;t<i;t++) close+=2*distance_weight(v[t],v[i]);
    }
    I all=all_weights(v);
    if (B<=512) {
        I a=0,c=0;
        long long p=0;
        for(int i=0;i<B;i++) for(int l=0;l<B;l++) {
            I w=distance_weight(v[i],v[l]);
            a+=w;
            if(abs(ids[i]-ids[l])<=k) { c+=w; ++p; }
        }
        assert(a==all && close==c && pairs==p);
    }
    I full=16*all-I(B)*B*R, near_sum=16*close-I(pairs)*R;
    assert(full>=0 && all>=close);
    cout<<B<<","<<k<<","<<ids.back()+1<<","<<pairs<<","<<show(full)
        <<","<<show(near_sum)<<","<<show(full-near_sum)<<","<<v[0]<<","<<v.back()<<"\n";
}
int main(int argc,char** argv) {
    int J=argc==2?stoi(argv[1]):20;
    if (argc>2 || J<6 || J>20) return 2;
    const int stop=1<<(J+1), N=stop+32;
    Z z;
    {auto a=block(1,N+1); z=a.p/a.q;}
    vector<U> bits(N/16+4);
    assert(mpz_sizeinbase(z.get_mpz_t(),2)<=bits.size()*64);
    mpz_export(bits.data(),nullptr,-1,sizeof(U),0,0,z.get_mpz_t());
    vector<bool> prime(2*stop,true);
    prime[0]=prime[1]=false;
    for(int p=2;p*p<2*stop;p++) if(prime[p])
        for(int l=p*p;l<2*stop;l+=p) prime[l]=false;
    assert(all_weights({0,0,G-1,R,G-R})==([](){
        I s=0;
        for(U x:vector<U>{0,0,G-1,R,G-R})
            for(U y:vector<U>{0,0,G-1,R,G-R}) s+=distance_weight(x,y);
        return s;})());
    cout<<"B,K,blocks,near_pairs,full,near,far,first,last\n";
    for(int B=64;B<stop;B*=2) {
        vector<U> v;
        vector<int> ids;
        int idx=0;
        for(int n=B;n<2*B;n++) {
            int r=4*(N-n)-56;
            U a=U(((static_cast<unsigned __int128>(bits[r/64+1])<<64)
                    |bits[r/64])>>(r%64));
            for(int i=1;i<=12;i++) a-=tap(n+i,i);
            v.push_back(a&(G-1));
            idx+=(n>B && prime[2*n-1]);
            ids.push_back(idx);
        }
        report(v,ids);
    }
}
