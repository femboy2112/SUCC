// Exhaust central nodes without enumerating 2^n routes. GCC/Clang unsigned __int128.
#include <cstdint>
#include <iostream>
#include <vector>
#include <cassert>
#include <cstdlib>
using U = unsigned __int128;
using V = std::uint64_t;
U powu(U b,int k){U r=1;while(k--)r*=b;return r;}
int main(int argc,char**argv){
    int maxn=argc>1?std::atoi(argv[1]):72;
    assert(maxn>=2 && maxn<=88 && maxn%2==0);
    std::vector<V> cap(maxn+1,0);
    std::vector<std::vector<V>> fails(maxn+1);
    for(int n=2;n<=maxn;n+=2){
        int k=n/2;U a=powu(2,k),b=powu(3,k);
        // exact max threshold: 2^k(3^k-2^k)/(2^(2k)-3^k).
        cap[n]=V(a*(b-a)/(a*a-b));
        assert(n==2 || cap[n]>=cap[n-2]);
        fails[n]={1,2}; // direct shortcut 2-cycle, even n.
    }
    V tested=0,steps=0;
    for(V seed=3;seed<=cap[maxn];++seed){
        ++tested; U x=seed;int k=0;
        for(int n=1;n<=maxn;++n){
            if(x&1){x=(3*x+1)/2;++k;}else x/=2;
            ++steps;
            if(n%2==0 && seed<=cap[n] && k==n/2 && x>=seed)fails[n].push_back(seed);
            // Once at 1 this seed (>2) stays below the seed.
            if(x==1)break;
        }
    }
    std::cout<<"{\n  \"maxn\": "<<maxn<<",\n  \"seeds_gt2_tested\": "<<tested<<",\n  \"shortcut_updates\": "<<steps<<",\n  \"nodes\": [\n";
    for(int n=2;n<=maxn;n+=2){
        std::cout<<"    {\"n\":"<<n<<",\"threshold_floor\":"<<cap[n]<<",\"failures\":[";
        for(size_t j=0;j<fails[n].size();++j){if(j)std::cout<<",";std::cout<<fails[n][j];}
        std::cout<<"]}"<<(n==maxn?"\n":",\n");
    }
    std::cout<<"  ]\n}\n";
}
