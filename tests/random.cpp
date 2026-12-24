#include "../src/Beast.cpp"
#include <cassert>
#include <cstdio>

static int updates=0, changes[43]{};
static float shown[43]{};
static VstIntPtr host(AEffect*,VstInt32 op,VstInt32 i,VstIntPtr,void*,float v){
    if(op==audioMasterAutomate){
        assert(i>=0 && i<43);
        changes[i]++;
        shown[i]=v;
    }
    if(op==audioMasterUpdateDisplay)updates++;
    return 0;
}
int main(){
    AEffect stub{};
    Beast s,reference;
    s.effect_=&stub;
    s.host_=host;
    mpc::ProcessContext ctx{};
    assert(!s.param(43).automatable);
    auto press=[&]{s.set(43,1);};
    auto release=[&]{s.set(43,0);};
    auto check=[&](int count){
        s.process(ctx);
        assert(updates==count);
        if(count){
            for(int i=0;i<43;i++){
                assert(changes[i]==count);
                assert(shown[i]==s.getNormalised(i));
                assert(shown[i]==reference.getNormalised(i));
            }
        }
        assert(s.seed==reference.seed);
    };
    check(0);
    press(); press(); reference.randomize(); check(1);
    press(); check(1); release(); check(1);
    for(int i=0;i<5;i++){press();release();}
    for(int i=2;i<=6;i++){reference.randomize();check(i);}
    check(6);
    press();s.reset();check(6);
    assert(!s.getBool(43));
    puts("Six gestures, six sounds, all 258 host notifications and six display refreshes verified.");
}
